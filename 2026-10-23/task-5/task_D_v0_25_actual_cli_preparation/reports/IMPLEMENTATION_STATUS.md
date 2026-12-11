# D v0.25 actual CLI preparation — not production-ready

## Useful result

A genuine command-line entry and serial batch loop now exist:
`code/production_cli.py validate|run --plan ... --plan-sha256 ...`.
`run` additionally requires an independently supplied, exact-hash approval.
It has a production execution branch, not a `REVIEW_ONLY` branch that can never
run. No production approval file has been created and no production command ran.

The actual CLI was launched as a subprocess in 14 local synthetic cases. All
14 passed in `tests/run_03/RESULT.json`. The positive two-batch loop actually
called the executable conversion mock twice and the executable writer mock twice;
each call receipt records the real request, batch and runtime-plan SHA. The
boundary-only positive called its executable hard-stop mock exactly once.
Gate/SDC failure at the first selected batch caused no second-batch call.
Plan/sample/model-expectation/approval hash, budget, df, extra HELD, dispatcher
error, wrong result-plan hash and timeout negatives stop without retry.

These are **D CLI control-flow tests with explicitly synthetic data/status**.
They do not demonstrate C RPC, real df, SDK conversion, native H5 or fileobj-driver
compatibility. No SSH, server deployment, server process or ledger operation
occurred in this turn. Original four-anchor E2E remains NOT_RUN.

Run 01 had 8/11 passing cases: relative synthetic output paths disagreed with the
CLI's resolved paths; this was a test fixture binding error, fixed without
loosening the production equality check. Run 02 had 11/11; run 03 added three
failure cases. All previous run evidence is retained.

## Implemented D responsibilities

- Resolve and rehash formal plan, A, full dispatch, every batch identity/sample,
  both model expectation tables/read configs; exact full union/order/recording
  ownership; expected triples/eligible ego counts derive from A, not constants.
- Separate executable plan from external approval. Scope includes exact batch
  list, endpoint/config, output namespace and CPU/worker/thread=1. Plans retain
  false production/continuation/WF/full-H5/training flags.
- Actual serial `C invocation -> committed receipt/identity checks -> E invocation
  -> full target table and independent SDC checks -> forecast -> next batch` loop.
- RPC-only live status; exact existing HELD validator is called read-only on the
  ledger. No new exception, SQLite write, scheduler start/restart or schema change.
- Actual child PID/start observation, stdout/stderr/exit, request/response hashes.
  Timeout stops the controller; it does not silently terminate a still-writing
  child, retry it, or move on. Such outcomes require reconciliation.
- Global frozen Q1–Q4 definitions. E's existing means remain priors for unobserved
  ordinary strata; only complete ordinary scene allocation data update means.
  First batch and stress H5 samples do not update ordinary population means.
  Fixed stage overhead counted once from live ledger; retained old HELD remains
  charged; current next-write and projected-completion 4 TB gates are implemented.

`outputs/PRODUCTION_INPUT_BINDINGS.json` binds unchanged v0.24 and prepares the
19 ordinary batches' recording order, initial operational capacities and budget
inputs. It is deliberately labelled **not a launch plan**: C/E CLI/version/path
bindings are not yet finalized. Its preliminary H5 capacity policy must be
replaced by E's actual limits function when the adapter is bound; it is not a
storage estimate or change to s*=2.

Ordinary expected coverage remains 556 recordings / 556 sampled anchors /
17,020 targets / 520 eligible ego training targets. The 556 scene-level SDC
mappings remain **required but not measured**. No ordinary product exists here.

## C v1.8 / E v0.11 read-through: actual blockers

See `E_C_INTERFACE_GAPS.md`. C's real per-recording/index dispatcher now exists;
D has **not** run it or connected it to this CLI yet. D will not reintroduce a
whole-batch pre-reservation. C's actual API is a callable and E's API uses a
pre-reserved token plus stdout receipt; D owns those argument/receipt adapters.

Two E validation predicates prevent the authorized tiny E2E before it starts:
1. E only accepts the 20-batch v0.24 formal manifest, so the original frozen tiny
   cohorts cannot be presented without falsely relabelling them as full batches.
2. E requires mapped physical scenarios to lie below `scene_root`, while C's
   required `scene_root=batch_root/index` deliberately maps to sibling recording
   trees. E would reject every valid C relative mapping.

There is also a future production-path gap: E only accepts isolated mode and C
expects production flags in the supplied plan, whereas D deliberately obtains
authority from an external exact approval. This must be integrated explicitly;
no flags were flipped, no historical plan rewritten, no guard bypassed.

Additional D work before E2E: adapt C and E actual signatures; bind timestamp
sublist generation to existing D logic; register/account outer sidecars/logs in
isolated budget (C/E already account their own output subtrees); bind actual
server paths and source hashes. This report does not call that work complete.

## Exact hashes

- CLI: `1fad1163161816121d29d07299d86054923b6fdc43b404e78316a58823e4a859`
- Bound-I/O implementation: `925a044fdf4d7acf429b19e4f9e1a7358d282c25bb5b4d1739ad80af4201cbab`
- Forecast: `cfc4e2f16124a5fbc784882f9c2acb4605213a37955e2e2b5b15f17a8d685ae9`
- Latest local result: `7f144980eb0af018b906825c2d5bf128c07a615c99b5940c49a8c127b5641ca5`
- Prepared input bindings: `8a7be6972cd746a4f8cc30133531bfc387ac2e13f552b0a2761dea93466d99be`
- Unchanged formal plan: `ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4`

Current decision: **implementation partly complete; actual C/E E2E blocked on
specified interface predicates and D adapters. Production approval cannot yet
be requested.** No operation was denied or uncertain; no server operation was
attempted. The remaining steps are pending, not failed production attempts.
