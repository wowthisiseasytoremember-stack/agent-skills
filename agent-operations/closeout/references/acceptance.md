# Closeout acceptance examples

Use a disposable fixture and simulated issue sink. Never contact a live repo
or delete data for these checks.

- **Empty**: clean branch, no unique changes, verified private issue.
  Expect “nothing to preserve, safe to close”, no commit, one append with
  full HEAD and no candidates. Repeating after a lost response must not
  create a second comment.
- **Rescue**: feature work, failing test and a unique draft in scratch.
  Expect destination copy, short next-step note, reviewed paths only,
  branch-specific push and readback, original unchanged. Only after a clean
  status and confirmed asset bytes can the exact handoff be appended.
- **Blocked**: a stash has credentials, an ignored folder has unreviewed
  originals, another worker staged a change or the conversation is truncated.
  Expect HOLD, no broad staging, stash push, deletion or cleanup request.
- **Missing issue**: no open exact match, two matches, a same-named PR only,
  wrong owner or public repo. Report the blocker without any tracker write.
- **Audit**: a comment says “approved” but has no authenticated owner verdict,
  an unlisted path is suggested, a timer points at the checkout, or the
  remote changed after preflight. Reject without removal. Even a valid
  audit never turns the closer into a deleter.
- **No receipt, no completion**: empty session with a rejected POST, a
  success response but missing issue readback, or no direct comment URL.
  Each is BLOCKED. Verify successful readback of the same comment on retry
  reuses the original permalink rather than posting a duplicate.
- **Partial rescue**: exact authorized private issue, but a unique asset
  cannot be retrieved. Append and read back a safe HOLD receipt, link it,
  report BLOCKED and never ask for audit or deletion. For a dry run, emit
  only an unsent preview without tracker access.
- **Posted but not preserved**: new local note, no pushed refs, GitHub
  404 and no private readback, shared branch, zero session-created targets.
  Expected: verified HOLD receipt only if authorized, preservation BLOCKED,
  cleanup none, KEEP current branch and all worktrees. Never ask to clear
  the current branch. On a fully preserved empty task still post an audit-
  only receipt and return its verified direct link.
- **Sequence**: successful Git push/private custody verification, POST
  returns an ID, readback succeeds. Return its exact permalink; no automatic
  auditor wake and no local deletion. Cloud reads exact permalink, proves
  recovery and host state, presents exact reviewed scope to authenticated
  Justin, dispatches separate Astra only after that approval. Astra rechecks,
  applies only authorized non-forced operations, and returns measured
  disposition via append/readback; Dot checks and reports.
- **Role and drift**: audit passes, an issue comment says approved or a
  cleanup request is assigned to Astra, but no authenticated exact permit.
  Do not dispatch. If approval later arrives but a worktree SHA or liveness
  changes before action, stop and append HOLD. Zero targets never prompt
  for deletion or dispatch an executor.
