# Minimal C/E integration differences — owner coordination required

Read actual E v0.11 and C v1.8, not summaries alone. No C/E file was modified.

## E changes that D cannot implement by argument adaptation

E `code/run_dynamic_autobot_sample.py`, SHA
`d98f6aa75c3fa59158208dbc7d1cb06f6047e1f8df6fef9404daada1173dff7e`:

1. Lines 269–276 require formal SHA
   `ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4`
   and the matching one of its 20 complete batch identity/sample hashes.
   The authorized E2E uses the previously frozen **two tiny batches, four anchors
   (42/36 targets)**. They are not those ordinary-batch samples. Need an explicit
   hash-bound tiny-cohort branch, reusing the already registered tiny inputs and
   deriving complete A targets; never relabel a tiny cohort as full batch 0002.

2. `native_inputs` checks `inside(mapped, root)` where root is `scenario_root`.
   C v1.8 returns `scene_root=batch_root/index` and mapping values
   `../recordings/000000/scenarios`. Those valid physical paths are inside
   `batch_root`, but outside `batch_root/index`, so E rejects them. Minimal fix:
   separately bind the allowed batch artifact root, enforce resolved containment
   there and exact equality to the hash-bound manifest file. Keep reader root at
   returned index; do not flatten, copy scenes, rewrite C indexes or remove path
   traversal protection.

3. Lines 262–265 and 282–300 currently enable only concrete isolated execution
   and an isolated ledger/socket. This is safe for current tests, but is not the
   future approved production writer. Add a separately verified production
   approval contract later, without enabling it in this turn. This gap need not
   delay tiny E2E once items 1 and 2 are repaired, but must not be hidden in a
   claim that the final production chain is ready.

All six E code hashes checked against its HANDOFF exactly match. E's local 11
tests are not evidence of fileobj native compatibility; that remains an explicit
required observation in the actual four-anchor E2E.

## Adaptations D can own; no C source rewrite requested

C dispatcher SHA
`394ccd7f47cc99f177ea3eca74f036ebdda070d97215cc3e20cc73ac645ff829`:

- Call `RecordingDispatcher.dispatch` from a dedicated D wrapper, with its
  sidecar, exact old HELD validator where applicable and actual admission evidence.
  C owns all per-recording and index RPC reserves/commits; D must not reserve an
  entire scene batch before it.
- Preserve returned `scene_root`, `products`, recordings and `index_commit`;
  map real receipts to D's result contract, derive allocated per-anchor scene
  costs from the returned manifest files, without counting them again as writes.
- D must supply existing SDK timestamp/start-token runtime rows and full
  recording sublists; C intentionally does not guess or discover them.
- C PRODUCTION validation (lines 144–146) expects flags in the plan; D's plan
  keeps flags false and checks separate approval. D needs an explicit derived
  execution envelope bound to both exact external approval and unchanged formal
  plan, or C may accept that equivalent external approval directly. **No true
  production envelope/approval was created in this turn.**

E actual CLI needs `--plan --plan-sha256 --batch-id --reservation-token`, then
returns its final actual commit receipt on stdout. D can provide the pre-reserve
via existing scheduler RPC, capture return code/stdout, and normalize the receipt.
This is not permission to call E before it can accept the registered tiny cohort.
E's `limits_for` function should supply the operational logical limit; shared C
function still supplies reservation capacity. D's preliminary capacity estimates
are not to override E's execution contract.

Both owners explicitly leave outer sidecar/stdout accounting to D. D must bind
that accounting before server E2E; it is pending, not implicitly free overhead.
