# Stage 2 Action Semantics — Synthetic Reference v0.1

Self-contained Python reference and tests for a fixed-slot delete/append action.
It uses only deterministic synthetic JSON and the Python standard library. Tests
run on CPU and do not load user files or project source, credentials, networks,
models, or model weights; no model forward is performed.

## Contract

- There are exactly `K` slots. Occupied slots form a compact prefix and padding
  occupies only the suffix.
- `S0` is the ordered sequence of occupied IDs before an action.
- The ego is protected by **ID**, may occur at any occupied index, and its index
  is recomputed after every permutation.
- Delete is legal only for an occupied, non-ego ID. It removes that record,
  compacts survivors in their original relative order, and adds a zero/false
  trailing pad.
- A primitive single swap first validates incoming is external to the original
  `S0`, then deletes outgoing, compacts, and appends incoming as the last occupied
  slot. It never sorts or tie-breaks.
- Every representative per-agent field moves as one record: `history`
  `[agents,time,features]`, `history_mask` `[agents,time]`, `future`
  `[agents,time,features]`, `future_mask` `[agents,time]`, and `static`
  `[agents,features]`.
- Occupancy is defined by the `occupied` flag plus ID, not numeric content.
  An all-zero, all-masked real member remains occupied and is eligible outgoing.
- Real occupied IDs are unique. `PAD_ID` is `"__PAD_SLOT__"`; padding arrays are
  numeric zero and masks are false. Padding cannot be selected or received.
- Mismatched leading axes, time/feature shapes, mask types, nontrailing padding,
  invalid IDs, duplicate IDs, or a missing ego are rejected.

### Registered population operation

`registered_truncation_swap(population, K, outgoing, incoming)` is deliberately
narrow: the active population must have no padding and must satisfy `N > K`.
`S0` is the first `K` records; incoming must be an active record in the suffix
after `S0`. This is the registered one-swap/truncation case.

For `N < K`, primitive delete, append, and swap are independently legal on a
padded batch and keep `K` fixed, but the test suite does **not** mislabel such a
case as a registered population/truncation swap. The registered operation rejects
`N <= K` explicitly.

## Files

- `src/action_semantics.py` — small fixed-schema reference implementation.
- `generate_fixture.py` — deterministic synthetic fixture generator (seed
  `20261024`).
- `fixtures/fixture_seed_20261024.json` — generated seven-agent population,
  including a fully masked/all-zero real member and tied static values.
- `tests/test_action_semantics.py` — semantic and validation tests.
- `run_tests.py` — runner that emits full JSON and a readable Markdown table.
- `test_results.json`, `TEST_RESULTS.md` — captured test evidence.
- `synthetic_input_manifest.json` — fixture configuration and source/data hashes.
- `SHA256SUMS` — hashes of internal files, excluding itself to avoid a
  self-referential digest.
- `finalize_package.py` — regenerates manifests and deterministic archive/hash.

## Reproduce

Run from this directory with CPython 3.10+:

```text
python3 generate_fixture.py
python3 run_tests.py
python3 finalize_package.py
```

The finalizer writes the deterministic tar archive and its external checksum one
directory above this folder:

```text
stage2_action_semantics_synthetic_v0_1.tar.gz
stage2_action_semantics_synthetic_v0_1.tar.gz.sha256
```

The tar stream uses sorted paths, uid/gid 0, empty owner names, fixed modes, and
mtime 0. Re-running only `finalize_package.py` against unchanged content produces
the same archive bytes. Re-running tests refreshes timestamps/timings in the
evidence files, so it intentionally creates a new reviewed snapshot.

## Test coverage

The suite covers full `K`, padded `N<K` primitive behavior, the legal registered
`N>K` population case, identity-multiset equality, protected ego, synchronized
arrays and masks, exact no-op roundtrip, deterministic fixtures, slot-vs-active
count, stable order under ties, fully masked real members, invalid incoming and
outgoing IDs, duplicate IDs, padding rejection, and schema mismatches. See
`TEST_RESULTS.md` for one row per executed test.

## Limitations and review gate

This is representative synthetic semantics only. It does **not** claim parity
with the deployed UniTraj tensor schema, preprocessing, candidate registration,
device/dtype behavior, batching, or model execution. Before integration, review
the code and SHA-256 hashes, map each representative field to the actual schema,
and rerun equivalent tests against the integration adapter. Deployment still
requires a separate code/hash review and model-level validation.

