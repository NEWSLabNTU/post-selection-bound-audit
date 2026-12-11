# V0 preserved-failure retry tooling — evidence-only fix V3

Status: `LOCAL_EVIDENCE_FIX_COMPLETE; CLAUDE_REREVIEW_REQUIRED; NOT_EXECUTABLE`

This revision closes only B1 from the fresh Claude Opus 5.5 review whose
response SHA-256 is
`2196bbf4a5bfc9a22a49eb3ac91c58f4af267411ba7fd8c965a98944bb9a5afc`.
No candidate tool, test, old evidence directory, real policy, or server state
was changed.  No server connection, real-data/array read, or GPU use occurred.

## Preservation inventory

`FAILED_ATTEMPTS_AND_WORKTREES_MANIFEST_V3.json` has SHA-256
`3b7a0e42b55ea45c27200d940ae373525bea77a7e515307678e8a7ec66c3fd7d`.
For each preserved directory it records the absolute path, file count, total
size, and a deterministic tree SHA-256 over sorted relative paths, sizes, and
individual file SHA-256 values.  It covers:

- all six failed evidence directories (`V2_CHAIN`, then attempts 2–6);
- the supporting attempt-5 and attempt-6 worktrees; and
- the required passing `rtv2_v7` worktree.

The manifest reports nine present directory trees.  The six failed evidence
directories contain 1,130 files and 35,871,649 bytes in total.  The passing
`rtv2_v7` worktree contains 558 files and 17,889,008 bytes.

## Corrected attempt enumeration

The V2 report incorrectly compressed six failed attempts into five causes.
The corrected record is below.  Where the historical console exception was
not persisted, this report does not reconstruct or guess it.

1. `V2_CHAIN`: the validation spec points to the request-shaped
   `batch_spec.json`, not a generated canonical batch spec.  No validation
   result was produced.
2. `V2_CHAIN_ATTEMPT2`: canonical preparation completed inside the long
   package evidence path, but the computed evidence path exceeded the strict
   path ceiling.  No validation result was produced.
3. `V2_CHAIN_ATTEMPT3`: the attempted short output root was outside the
   approved local work root.  Only the two input records were written.
4. `V2_CHAIN_ATTEMPT4`: the transient runner adapter lacked the helper needed
   to invoke the real driver.  The preserved package evidence reaches gate
   open, but no worker worktree was created.
5. `V2_CHAIN_ATTEMPT5`: the driver stopped with the preserved summary reason
   `policy does not bind the exact retry approval record`.  This is the
   per-parent retry-pin lifecycle failure subsequently addressed by driver
   v16.
6. `V2_CHAIN_ATTEMPT6`: fake-worker artifacts were created, but neither a
   driver batch summary nor a final test result was written.  The exact local
   test-harness exception was not persisted and therefore remains unknown.
   This is a distinct failed attempt, not a sixth inferred product defect.

`V2_CHAIN_ATTEMPT7` is the passing run and is not included among the six
failed attempts.  Its prior result remains unchanged.

## Scope and remaining gates

The candidate code and the V2 PASS test are unchanged.  The six non-blocking
notes from the Opus review are recorded but deliberately not repaired in this
evidence-only round.  A real retry still requires a cross-family PASS, a fixed
user approval record, a reviewed real bundle/request, real-policy
initialization, and a separate user approval for every server action.

