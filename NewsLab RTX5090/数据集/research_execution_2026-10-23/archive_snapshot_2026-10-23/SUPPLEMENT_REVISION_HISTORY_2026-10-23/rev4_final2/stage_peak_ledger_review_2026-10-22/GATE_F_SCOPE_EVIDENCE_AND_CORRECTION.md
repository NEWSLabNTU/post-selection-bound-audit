# Gate F scope evidence and corrected space conclusion

## Frozen-source evidence

`TRAINING_STRIDE_AND_BUDGET_ERRATUM_V1_FROZEN_2026-10-22.md`:

- line 17: the freeze itself does not authorize DB access, conversion, cache build,
  training or confirmation/sealed access; next work is coverage preflight and Gate F
  read-only audit under separate execution authorization.
- line 101: Gate F must audit ScenarioNet, Wayformer H5 and AutoBot H5 before seeing
  pilot output bytes.
- line 117: the pilot manifest is fixed at 15 recordings and bound by SHA256.
- line 119: layer coverage must pass before ScenarioNet pilot; H5 coverage is
  checked later, after Gate C and before Gate H.
- lines 123--141: Gate S is the isolated 15-recording ScenarioNet pilot and its
  0.90 TB full-build decision gate.
- lines 147--163: Gate C precedes Gate H; H5 pilot inputs depend on full-data anchor
  identities selected by Gate C.
- lines 173--174: full Wayformer and AutoBot H5 budgets are 2.25 and 1.10 TB.
- line 188: every execution stage needs a peak ledger; files already represented in
  `df` must not be deducted twice, and the remaining plan must preserve 4 TB.
- lines 193--220: recording-scoped atomic publication, pre-write upper bounds and
  the stage ledger are pilot prerequisites.
- line 253: the frozen execution order is coverage/Gate F, separate Gate S pilot
  authorization, possible full ScenarioNet authorization, Gate C, Gate H coverage,
  Gate H pilot, stride selection, then separately authorized full H5 builds.

`EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`:

- lines 71--84: defines the small cache pilot before any full conversion/build.
- lines 79--80: two train recordings per city and one development recording per
  city; the frozen manifest resolves to 10 train and 5 development recordings.
- lines 115--121: model caches are built sequentially, but retained artifacts and
  stage peaks must still be counted; 4 TB is a decimal reserve.

These clauses support a stage-specific Gate S ledger. They do **not** support
declaring all future H5/checkpoint/7a/7b allocations zero or permanently exempt.
Gate H and full-build stages require their own later ledgers in the frozen order.

## Corrected arithmetic

Keeping all three writers' full hard budgets would require
`0.90 + 2.25 + 1.10 = 4.25 TB`. With the 4 TB reserve, 8.25 TB is committed before
any extra non-writer allocation. Against the verified free space
`8,647,771,299,840`, the residual is only `397,771,299,840` bytes. Sequential
execution does not remove already published retained bytes. The prior statement
that each writer could be checked independently against the initial `df` was
incorrect and is withdrawn.

For the currently next authorized scientific stage, only the Gate S ScenarioNet
pilot is executable. Its adapter cap is 15 recordings x 8,000,000,000 bytes =
120,000,000,000 bytes, with serialized staging included in the recording cap. The
full 0.90 TB ScenarioNet budget is a later full-build gate, not the expected pilot
allocation. H5 pilots cannot validly run before Gate C.

## Gate F verdict

The filesystem/HDF5 mechanism passes, but formal Gate F still cannot be signed PASS
yet. Two implementation facts remain unproven:

1. every server-side Gate S control log and metadata file is either inside the
   recording/global writer limits or has a separate enforced cap;
2. implicit dependency cache/tmp/bytecode writes are redirected into the bounded
   staging tree or fail closed.

Treating these as zero without enforcement would violate line 188/220. Adding a
pilot-only stage ledger is an implementation detail allowed by the frozen
stage-specific sequence; weakening the ledger or omitting hidden outputs would be a
protocol change and is not done here.

Minimum next engineering task: implement and synthetically test a Gate S execution
wrapper that streams stdout/stderr to the client, sets all known tmp/cache locations
to the active bounded staging tree, disables bytecode writes, rejects unknown output
classes, checks free space before each recording, and records a post-run path
closure manifest. It must not run the converter or open a DB during this audit.
