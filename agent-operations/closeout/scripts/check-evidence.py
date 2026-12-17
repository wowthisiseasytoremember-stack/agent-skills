#!/usr/bin/env python3
"""Read-only evidence gate. It never posts, pushes or approves deletion."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
from urllib.parse import quote

TITLE = "Session closeout coordination"
MAX_FILE_BYTES = 128 * 1024 * 1024
MAX_INPUT = 64 * 1024
MAX_OUTPUT = 12 * 1024 * 1024
MAX_ITEMS = 20
SHA = r"[0-9a-f]{40}"
DIGEST = r"[0-9a-f]{64}"
REPO = r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"
REF = r"refs/heads/[A-Za-z0-9_.@/-]+"
LINK = rf"https://github[.]com/({REPO})/issues/([1-9][0-9]*)#issuecomment-([1-9][0-9]*)"
SAFE = r"[A-Za-z0-9_.:-]{1,80}"


class Hold(Exception):
    pass


def require(condition, code):
    if not condition:
        raise Hold(code)


def matches(pattern, value):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None


def exact_path(s, *, absolute):
    require(isinstance(s, str) and 0 < len(s) <= 4096 and not any(ord(c) < 32 for c in s), "path-invalid")
    require(s.startswith("/") == absolute, "path-invalid")
    pieces = s.lstrip("/").split("/")
    require(all(p not in {"", ".", ".."} for p in pieces), "path-invalid")
    return pieces


def valid_ref(s):
    return matches(REF, s) and not any(x in s for x in ("..", "@{", "//")) and not any(
        p in {"", "."} or p.startswith(".") or p.endswith((".lock", ".")) for p in s.split("/")
    )


def sha256(s):
    return hashlib.sha256(s).hexdigest()


def raw_command(command, error, *, cwd=None):
    env = dict(os.environ, GH_PROMPT_DISABLED="1", GIT_OPTIONAL_LOCKS="0")
    try:
        r = subprocess.run(command, cwd=cwd, env=env, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=12, check=False)
    except (OSError, subprocess.TimeoutExpired):
        raise Hold(error) from None
    require(r.returncode == 0 and len(r.stdout) <= MAX_OUTPUT, error)
    return r.stdout


class GitHub:
    def __init__(self):
        self.cache = {}

    def get(self, endpoint):
        if endpoint not in self.cache:
            raw = raw_command(["gh", "api", "--hostname", "github.com", "-X", "GET", endpoint],
                              "github-read-failed")
            try:
                value = json.loads(raw)
            except ValueError:
                raise Hold("github-response-invalid") from None
            require(isinstance(value, dict), "github-response-invalid")
            self.cache[endpoint] = value
        return self.cache[endpoint]


def probe_remote(api, repository, item):
    require(matches(REPO, repository), "repo-invalid")
    ref, commit = item["ref"], item["commit"]
    require(valid_ref(ref) and matches(SHA, commit), "remote-ref-or-sha-invalid")
    parts = exact_path(item["path"], absolute=False)
    require(len(parts) <= 10, "path-too-deep")
    base = "repos/" + repository
    full = quote(ref.removeprefix("refs/"), safe="/")
    head = api.get(f"{base}/git/ref/{full}")
    require(head.get("ref") == ref, "remote-ref-mismatch")
    tip = head.get("object", {}).get("sha")
    require(matches(SHA, tip), "remote-tip-invalid")
    if tip != commit:
        cmp = api.get(f"{base}/compare/{commit}...{tip}")
        require(cmp.get("merge_base_commit", {}).get("sha") == commit
                and cmp.get("status") in {"ahead", "identical"}, "remote-commit-not-reachable")
    # Contents endpoints can follow symlinks; prove a normal file at this exact commit.
    snap = api.get(f"{base}/git/commits/{commit}")
    require(snap.get("sha") == commit, "remote-commit-mismatch")
    tree = snap.get("tree", {}).get("sha")
    for i, part in enumerate(parts):
        require(matches(SHA, tree), "remote-tree-invalid")
        listing = api.get(f"{base}/git/trees/{tree}")
        require(listing.get("sha") == tree and not listing.get("truncated"), "remote-tree-unverifiable")
        candidates = [row for row in listing.get("tree", []) if row.get("path") == part]
        require(len(candidates) == 1, "remote-path-absent")
        entry = candidates[0]
        final = i == len(parts) - 1
        require((entry.get("type"), entry.get("mode")) in
                ({("blob", "100644"), ("blob", "100755")} if final else {("tree", "040000")}),
                "remote-path-not-regular-file")
        tree = entry.get("sha")
    require(matches(SHA, tree), "remote-blob-invalid")
    require(tree == item.get("blob_sha"), "remote-blob-mismatch")
    # A Git blob is not proof that an LFS payload is recoverable. If this is
    # declared media/LFS, use private custody + independently verified bytes.
    return {"git_blob_verified": True}


def local_file(path, roots, expected):
    parts = exact_path(path, absolute=True)
    require(matches(DIGEST, expected), "local-sha-invalid")
    require(any(root != Path("/") and Path(path).is_relative_to(root) and Path(path) != root for root in roots),
            "local-path-outside-approved-root")
    # Resolve each component by descriptor without following any link, including
    # intermediates. O_NONBLOCK prevents hanging on a substituted FIFO.
    fd = os.open("/", os.O_RDONLY | os.O_DIRECTORY)
    try:
        for step in parts[:-1]:
            new = os.open(step, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = new
        def fingerprint(st):
            return (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)
        filefd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        with os.fdopen(filefd, "rb") as f:
            before = os.fstat(f.fileno())
            require(stat.S_ISREG(before.st_mode) and before.st_size <= MAX_FILE_BYTES,
                    "local-file-not-regular-or-too-large")
            h = hashlib.sha256()
            remaining = before.st_size
            while remaining:
                data = f.read(min(remaining, 1024 * 1024))
                require(bool(data), "local-file-changed")
                h.update(data)
                remaining -= len(data)
            after = os.fstat(f.fileno())
            live = os.stat(parts[-1], dir_fd=fd, follow_symlinks=False)
            require(fingerprint(before) == fingerprint(after) == fingerprint(live), "local-file-changed")
            require(h.hexdigest() == expected, "local-hash-mismatch")
            return True
    except OSError:
        raise Hold("local-file-unavailable") from None
    finally:
        os.close(fd)


def receipt(api, spec, repo):
    require(isinstance(spec["permalink"], str), "receipt-link-invalid")
    m = re.fullmatch(LINK, spec["permalink"])
    require(m and m[1] == repo, "receipt-link-invalid")
    require(matches(DIGEST, spec["body_sha256"]) and matches(SAFE, spec["author"]), "receipt-proof-invalid")
    base = f"repos/{repo}"
    repo_data = api.get(base)
    require(repo_data.get("full_name") == repo and repo_data.get("private") is True, "repo-not-verified-private")
    issue = api.get(f"{base}/issues/{m[2]}")
    require(issue.get("title") == TITLE and issue.get("state") == "open" and not issue.get("pull_request")
            and issue.get("html_url") == spec["permalink"].split("#", 1)[0], "issue-mismatch")
    comment = api.get(f"{base}/issues/comments/{m[3]}")
    expected_issue = f"https://api.github.com/{base}/issues/{m[2]}"
    require(comment.get("id") == int(m[3]) and comment.get("html_url") == spec["permalink"]
            and comment.get("issue_url") == expected_issue and comment.get("user", {}).get("login") == spec["author"],
            "receipt-readback-mismatch")
    body = comment.get("body")
    require(isinstance(body, str) and sha256(body.encode()) == spec["body_sha256"], "receipt-body-mismatch")
    return body


def marker(body, value):
    return isinstance(value, str) and bool(re.search(r"(?<![A-Za-z0-9._/@-])" + re.escape(value)
                                                     + r"(?![A-Za-z0-9._/@-])", body))


def checked_items(value):
    require(isinstance(value, list) and len(value) <= MAX_ITEMS, "evidence-bounds-invalid")
    return value


def target_identity(d):
    kind, name = d["kind"], d["name"]
    if kind == "branch":
        require(valid_ref(name) and matches(SHA, d["head"]), "branch-identity-invalid")
        return (kind, name, d["head"])
    require(kind in {"worktree", "scratch"}, "target-type-not-supported")
    exact_path(name, absolute=True)
    if kind == "worktree":
        ref = d.get("ref")
        require((ref == "detached" or valid_ref(ref)) and matches(SHA, d["head"]),
                "worktree-identity-invalid")
        return (kind, name, d["head"], ref)
    require(matches(DIGEST, d["sha256"]), "scratch-identity-invalid")
    return (kind, name, d["sha256"])


def check_targets(spec, body):
    proposed = [target_identity(i) for i in checked_items(spec["targets"])]
    created = [target_identity(i) for i in checked_items(spec["session_created"])]
    held = {target_identity(i)[:2] for i in checked_items(spec["baseline_or_shared"])}
    require(len({x[:2] for x in proposed}) == len(proposed), "duplicate-target")
    for identity in proposed:
        require(identity in created and identity[:2] not in held, "target-not-exact-session-created")
        require(all(marker(body, v) for v in identity[1:] if v != "detached"), "receipt-target-not-named")
    return len(proposed)


def check(api, p, *, custody_roots=()):
    repo = p["repo"]
    require(matches(REPO, repo), "repo-invalid")
    require(checked_items(p["unresolved"]) == [], "unresolved-items")
    require(matches(SAFE, p["session"]) and matches(SHA, p["head"]), "session-or-head-invalid")
    files, private = checked_items(p["remote_files"]), checked_items(p["private_files"])
    require(type(p["empty"]) is bool and p["empty"] == (not files and not private), "preservation-evidence-inconsistent")
    remote_issue = p["receipt"]
    body = receipt(api, remote_issue, repo)
    require(marker(body, p["session"]) and marker(body, p["head"]), "receipt-session-or-head-mismatch")
    # A HOLD receipt is never VERIFIED. Require the new explicit first line
    # (not arbitrary case-insensitive prose) for both empty and rescue receipts.
    require(body.splitlines()[0].startswith("Closeout | "), "receipt-not-a-handoff")
    for i in files:
        probe_remote(api, repo, i)
        require(all(marker(body, i[x]) for x in ("ref", "commit", "path", "blob_sha")), "receipt-remote-proof-not-named")
        require(i.get("kind") == "git-blob", "remote-kind-not-git-blob")
    for i in private:
        require(matches(SAFE, i["id"]) and marker(body, i["id"]) and marker(body, i["sha256"]),
                "receipt-custody-proof-not-named")
        local_file(i["path"], custody_roots, i["sha256"])
    targets = check_targets(p, body)
    if not targets:
        require("Cleanup: none; KEEP all branches and worktrees." in body, "receipt-zero-targets-not-explicit")
    return {"status": "VERIFIED", "receipt": remote_issue["permalink"], "remote_files": len(files),
            "private_files": len(private), "targets": targets,
            "next": "independent workspace rescue and retirement audit",
            "deletion_authorized": False}


def args_main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--custody-root", type=Path, action="append", default=[])
    ap.add_argument("--probe-remote", nargs=5, metavar=("REPO", "REF", "COMMIT", "PATH", "BLOB"),
                    help="only check an exact remote Git file (not a full closeout)")
    ap.add_argument("--probe-receipt", nargs=3, metavar=("REPO", "PERMALINK", "AUTHOR"),
                    help="test-only reopen; prints exact body SHA256, never content")
    a = ap.parse_args()
    try:
        api = GitHub()
        if a.probe_receipt:
            repo, link, author = a.probe_receipt
            m = re.fullmatch(LINK, link)
            require(m and m[1] == repo, "receipt-link-invalid")
            c = api.get(f"repos/{repo}/issues/comments/{m[3]}")
            require(isinstance(c.get("body"), str), "receipt-body-missing")
            fingerprint = sha256(c["body"].encode())
            receipt(api, {"permalink": link, "author": author, "body_sha256": fingerprint}, repo)
            result = {"status": "receipt-readback-only", "body_sha256": fingerprint, "deletion_authorized": False}
        elif a.probe_remote:
            repo, ref, commit, path, blob = a.probe_remote
            result = dict(status="remote-probe-only", deletion_authorized=False,
                          **probe_remote(api, repo, dict(ref=ref, commit=commit, path=path, blob_sha=blob)))
        else:
            raw = sys.stdin.buffer.read(MAX_INPUT + 1)
            require(len(raw) <= MAX_INPUT, "evidence-input-too-large")
            payload = json.loads(raw)
            result = check(api, payload, custody_roots=[p.absolute() for p in a.custody_root])
    except Hold as e:
        print(json.dumps({"status": "HOLD", "reason": str(e), "deletion_authorized": False}))
        return 2
    except (AttributeError, IndexError, KeyError, TypeError, ValueError):
        print(json.dumps({"status": "HOLD", "reason": "evidence-format-invalid", "deletion_authorized": False}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(args_main())
