# Optional read-only evidence probe

Use after the real workspace rescue. It verifies the receipt and explicit
claims, not omitted material, session ownership, custody rights, a restore
drill, current liveness, approval or actual retirement. The checker never
writes and all results have `deletion_authorized: false`. Do not make a
manifest or repeat the inventory just to feed it. Pass a bounded transient
JSON object on stdin, or use the two targeted read-only switches. Other
custody systems require their own authenticated readback; use this script
for an approved local custody file or a fresh readback in such a root.

```sh
python3 scripts/check-evidence.py --custody-root /exact/approved/private/root
```

Supply `repo` (owner/name), `session` (unique ID shown in the comment),
`head` (full Git SHA), `empty` (true only for no unique work after inspection),
`unresolved` (must be empty), and `receipt` with `permalink` (exact
`#issuecomment-…`), `author` (verified GitHub login), `body_sha256` (SHA-256
of the intended exact body in UTF-8, not a digest copied from a wrong or
changed comment). The skill's handoff header starts with `Closeout | `.

- `remote_files`: zero or more `ref` (full refs/heads/…), `commit`, `path`,
  `blob_sha` (full Git blob SHA), and `kind` = `git-blob`. Include the ref,
  commit, path, and blob SHA in the handoff for these claims. The verifier
  uses the current ref and exact Git tree and compares the blob identity.
  This does not verify that a pointer such as LFS identifies a recoverable
  payload. Use actual payload hashes and private/approved readback for those.
- `private_files`: zero or more `id` (safe ID named in the receipt),
  `path` (absolute, never in the issue if sensitive), and `sha256`
  (actual file checksum named in the receipt). Provide a separately authorized
  absolute stable root via `--custody-root`; never pass / as a root.
- `targets`, `session_created`, `baseline_or_shared`: exact candidate,
  observed-created and known KEEP arrays. Branch uses `kind: branch`,
  `name` (full ref), `head`; worktree uses `kind: worktree`, `name`
  (absolute path), `head`, `ref` (full ref or `detached`); scratch uses
  `kind: scratch`, `name` (absolute path), `sha256`. Every target must
  match a session-created identity, be absent from KEEP, and be named in
  the receipt. Zero targets is valid; receipt must say
  `Cleanup: none; KEEP all branches and worktrees.`.

`VERIFIED` means these bounded claims passed. Even with zero targets, the
agent must inspect the real workspace before saying there is nothing to
retire. `HOLD` explains a failed verification; rescue and correct what
you safely can. No checker is required when equivalent proofs are recorded.

For one path only:
`python3 scripts/check-evidence.py --probe-remote OWNER/REPO refs/heads/BRANCH COMMIT PATH BLOB`.
For metadata-only receipt readback:
`python3 scripts/check-evidence.py --probe-receipt OWNER/REPO PERMALINK AUTHOR`.
These probes do not judge or approve the handoff. GitHub errors print no
response body, credential or private content.
