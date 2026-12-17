import contextlib
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("check_evidence",
    Path(__file__).parent.parent / "scripts/check-evidence.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
S = "a" * 40
T = "b" * 40
B = "c" * 40
R = "example/demo"
I = f"https://github.com/{R}/issues/11"
U = f"{I}#issuecomment-22"
REF = "refs/heads/session"
PREFIX = f"repos/{R}"


class Fake:
    def __init__(self, rows):
        self.rows = rows
        self.calls = []
    def get(self, endpoint):
        self.calls.append(endpoint)
        if endpoint not in self.rows:
            raise mod.Hold("github-read-failed")
        return self.rows[endpoint]


class Gate(unittest.TestCase):
    def setUp(self):
        self.p = dict(repo=R, session="demo-1", head=S, unresolved=[], empty=True,
                      remote_files=[], private_files=[], targets=[], session_created=[],
                      baseline_or_shared=[], receipt=dict(permalink=U, author="author", body_sha256=""))
        self.a = Fake({
            PREFIX: {"full_name": R, "private": True},
            PREFIX + "/issues/11": {"title": mod.TITLE, "state": "open", "html_url": I},
            PREFIX + "/issues/comments/22": {"id": 22, "html_url": U, "user": {"login": "author"},
                "issue_url": f"https://api.github.com/{PREFIX}/issues/11"},
            PREFIX + "/git/ref/heads/session": {"ref": REF, "object": {"sha": S}},
            PREFIX + f"/git/commits/{S}": {"sha": S, "tree": {"sha": T}},
            PREFIX + f"/git/trees/{T}": {"sha": T, "truncated": False, "tree":
                [{"path": "draft.md", "sha": B, "type": "blob", "mode": "100644"}]},
        })
        self.body("Cleanup: none; KEEP all branches and worktrees.")

    def body(self, extra):
        b = f"Closeout | demo-1\nHEAD: {S}\n{extra}"
        self.p["receipt"]["body_sha256"] = hashlib.sha256(b.encode()).hexdigest()
        self.a.rows[PREFIX + "/issues/comments/22"]["body"] = b

    def remote(self):
        self.p["empty"] = False
        self.p["remote_files"] = [dict(ref=REF, commit=S, path="draft.md", blob_sha=B, kind="git-blob")]
        self.body(f"{REF} draft.md {B}\nCleanup: none; KEEP all branches and worktrees.")

    def test_verified_empty_never_authorizes_cleanup(self):
        res = mod.check(self.a, self.p)
        self.assertEqual(res["targets"], 0)
        self.assertFalse(res["deletion_authorized"])
        self.assertEqual(res["receipt"], U)

    def test_missing_exact_remote_path_fails(self):
        self.remote()
        self.assertEqual(mod.check(self.a, self.p)["remote_files"], 1)
        self.a.rows[PREFIX + f"/git/trees/{T}"]["tree"] = []
        with self.assertRaisesRegex(mod.Hold, "remote-path-absent"):
            mod.check(self.a, self.p)

    def test_same_path_symlink_rejected(self):
        self.remote()
        self.a.rows[PREFIX + f"/git/trees/{T}"]["tree"][0]["mode"] = "120000"
        with self.assertRaisesRegex(mod.Hold, "remote-path-not-regular"):
            mod.check(self.a, self.p)

    def test_unreachable_ref_fails(self):
        self.remote()
        self.a.rows[PREFIX + "/git/ref/heads/session"]["object"]["sha"] = T
        self.a.rows[PREFIX + f"/compare/{S}...{T}"] = {"merge_base_commit": {"sha": T}, "status": "diverged"}
        with self.assertRaisesRegex(mod.Hold, "remote-commit-not-reachable"):
            mod.check(self.a, self.p)

    def test_private_readback_missing_then_exact_and_tampered(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "copy"
            h = hashlib.sha256(b"abc").hexdigest()
            self.p["empty"] = False
            self.p["private_files"] = [dict(id="copy-1", path=str(f), sha256=h)]
            self.body(f"copy-1 {h}\nCleanup: none; KEEP all branches and worktrees.")
            with self.assertRaisesRegex(mod.Hold, "local-file-unavailable"):
                mod.check(self.a, self.p, custody_roots=[Path(d)])
            f.write_bytes(b"abc")
            self.assertEqual(mod.check(self.a, self.p, custody_roots=[Path(d)])["private_files"], 1)
            f.write_bytes(b"changed")
            with self.assertRaisesRegex(mod.Hold, "local-hash-mismatch"):
                mod.check(self.a, self.p, custody_roots=[Path(d)])

    def test_declared_vs_shared_no_approval(self):
        target = dict(kind="branch", name=REF, head=S)
        self.p["targets"] = [target]
        self.body(f"proposed: {REF} {S}")
        with self.assertRaisesRegex(mod.Hold, "target-not-exact-session-created"):
            mod.check(self.a, self.p)
        self.p["session_created"] = [target]
        R = mod.check(self.a, self.p)
        self.assertEqual(R["targets"], 1)
        self.assertFalse(R["deletion_authorized"])
        self.p["baseline_or_shared"] = [dict(target, head=T)]
        with self.assertRaisesRegex(mod.Hold, "target-not-exact-session-created"):
            mod.check(self.a, self.p)

    def test_missing_receipt_readback_even_when_empty(self):
        del self.a.rows[PREFIX + "/issues/comments/22"]
        with self.assertRaisesRegex(mod.Hold, "github-read-failed"):
            mod.check(self.a, self.p)

    def test_receipt_edit_fails(self):
        self.a.rows[PREFIX + "/issues/comments/22"]["body"] += "\nchanged"
        with self.assertRaisesRegex(mod.Hold, "receipt-body-mismatch"):
            mod.check(self.a, self.p)

    def test_public_repo_rejected_before_comment_read(self):
        self.a.rows[PREFIX]["private"] = False
        with self.assertRaisesRegex(mod.Hold, "repo-not-verified-private"):
            mod.check(self.a, self.p)
        self.assertEqual(self.a.calls, [PREFIX])


if __name__ == "__main__":
    unittest.main()
