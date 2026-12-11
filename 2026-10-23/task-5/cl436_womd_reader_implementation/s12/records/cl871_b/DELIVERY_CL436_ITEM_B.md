# CL436 item B local preparation delivery

Tier 1 - An incorrect exposure count could misdirect the rehearsal A decision. The count is reviewable against authenticated inputs and the retained synthetic evidence.

Action: none. Local preparation under dispatch r2, CL635 discipline v4 and reviewer gate v5 [C01].

## 1. Deliverables

- [Counting script](count_tie_exposure.py). SHA-256 `8b3354a40875589c37403d31f643de54a295f5ad3feb5b53d26cd48ab4d0c936` [C02].
- [Per-seed invocation and local fixture invocation](INVOCATIONS.md), [input/output manifest](PATH_MANIFEST.md) and [predeclared acceptance plan](ACCEPTANCE_PLAN.md). The plan SHA was recorded before the first fixture exercise and verified unchanged afterward [C04][C06][C07].
- [Original fixture results](FIXTURE_RESULTS.txt), with raw synthetic inputs, window tables and administrative receipts under `synthetic_fixture_evidence/`. The fixture driver and counting script were hashed before execution and verified unchanged afterward [C02][C03][C05][C15].
- The proposed host execution is pending script review and separate authorization [C01][C12].

## 2. Implementation and intended boundaries

The script binds the seed-specific original index and header and the common identity file to the CL250 report digests. It uses the dispatch's metadata and leaf scope. The POSIX input code opens known path components as directory descriptors and opens the indexed regular leaf relative to those descriptors. It makes zero directory listings. The bytes are authenticated and then parsed in memory [C01][C02][C09][C10][C11][C18][N01].

The metadata and stored arrays reconcile the seed, unique superset windows, action identities, indexed action and shard coverage, six-mode stored shapes, finite values and first-argmax Top-1. The authenticated shard has the unique original S0 and its full stored projection. The count selects winning trajectories of distinct swaps. Excluded deletions, order controls and alternative modes still exercise the fixture [C02][C08][C11][C13][C14][C15][C17].

The first accumulator keys the complete stored Top-1 trajectory representation. For finite coordinates of a single stored float dtype, the numerical key canonicalizes signed zero and retains the other bits. Each group contributes its unordered pair count. The exposure accumulator drops the numerical S0 group. The fourth seed total sums the indicator that exposure is positive for each distinct window [C08][C15][C16].

Each successful seed writes an administrative receipt and a five-column window table. The three aggregate pair totals and the fourth window total are returned on seed stdout. Host tables and input records remain on 241 during a future authorized run. The proposed host paths and runtime have no current host observation [C01][C06][C07][C15][C19][N02].

## 3. Synthetic evidence

All 25 comparisons passed in Python 3.9 with NumPy 2.0.2. The four design witnesses yielded byte / numerical / exposed counts of 1/1/1, 0/1/1, 1/1/0 and 0/0/0, in the order of identical non-S0, signed-zero non-S0, equal-to-S0 and finite one-bit difference. The concentrated fixture yielded 3/3/3 in one window [C03][C05][C15].

| Synthetic seed | Byte-identical pairs | Numerically equal pairs | Exposed pairs | Distinct exposed windows |
|---|---:|---:|---:|---:|
| 20261006 | 5 | 6 | 5 | 3 |
| 20261007 | 4 | 4 | 3 | 1 |
| 20261008 | 0 | 0 | 0 | 0 |

Each indicator total was checked against its saved per-window rows. The seed labels and results in this table refer to the three fixture runs. The incorrect later argmax, altered shard digest, altered index pin and duplicate action identity each produced a failed receipt and zero successful window rows [C03][C05][C15].

The inference governs a structural class. Under the same deterministic scoring inputs, equal winning trajectories give equal gains. A pair triggers the CL176 rule if both reach a positive maximum. Distinct trajectories can still yield the same ADE. This delivery has synthetic counts and source-based interpretation [C01][C08][C11][C20][C21].

## 4. Premises and local audit

- Step 0 matched the received dispatch bytes and final PASS. Its CL250 premises agree on the seed run roots, digests and report coverage. The staged reader schema and first-argmax rule agree with section B, and the wrapper's tie predicate agrees with the stated conditional interpretation. The CL873 gate supplies the distinct-window aggregate. No contrary source was found within the reviewed scope [C01][C08][C09][C10][C11][C12][C13][C14][C20][C21].
- Premises for sections 1–3 are the dispatch, the targeted design section, producer report excerpts, bound reader/wrapper code, script and acceptance evidence. The generated fixtures exercise the Windows authenticated file read branch and the shared parser, counter and output pipeline. The POSIX descriptor branch is available for review and remains unexercised on the host. The fixtures do not establish host path occupancy, access, runtime or ledger totals [C01][C02][C03][C05][C07][C08][C15][N03].
- The Codex local audit covers exact-file reads, schema excerpts, the new local files, the single synthetic harness invocation and the report gate. Deletes 0, moves 0, overwrites of existing task files 0, process signals 0, SSH calls 0. The invocation document was clarified after fixtures to short-circuit on a failure. That change was outside the frozen test plan and executable. The raw fixture results retain the planned refusal cases [C03][C04][C05][C07][C15].
- The three original ledgers, protected paths and names, access records, rehearsal A inputs and formal bodies were outside local reading. The work stops at this delivery for script review [C01][C06][C07][N04].

```claims
C01 | sha | cl871_handoff_autobot_womd_access_review/DISPATCH_B_LABEL_FREE_TIE_EXPOSURE_r2.md | 3d810104368516960cdfef045d46f9188df3ce9a2ed4ac0fa946e092c707d4fd
C02 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/count_tie_exposure.py | 8b3354a40875589c37403d31f643de54a295f5ad3feb5b53d26cd48ab4d0c936
C03 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/exercise_fixtures.py | 1dfc206be11e9b578bbc0b5e8077360a57a1c49540639bc8164f6e5c6d485f80
C04 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/ACCEPTANCE_PLAN.md | 5e25c3e884fc1631203f44f31c4993603dd10a004d4d5d3aeb96c67831edf693
C05 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/FIXTURE_RESULTS.txt | e4b50c381a6d37ad0743507aa01d640e63a770b5a7dda08a409ee5446e6731ac
C06 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/PATH_MANIFEST.md | 11ead443d3547276ec67eadb23759decc7a5aa241c60102959d775a6e64a2e66
C07 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/INVOCATIONS.md | 3c7f725967bfc78023b094e73f50dcaf04a4a40f7fff5a697f1dc6eda2a492d3
C08 | sha | cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C09 | sha | cl250_womd_eval_ledger_forward/REPORT_CL250_PHASE_B.md | 2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958
C10 | sha | cl250_womd_eval_ledger_forward/REPORT_CL250_SEED3.md | b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8
C11 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C12 | sha | cl873_keyan2_gate_autobot_womd_r2/GATE_CL873_AUTOBOT_WOMD_R2_AND_B_DRAFT.md | b8cafe70d22233a25b6905b0b95265a0057c08f66efece67789bbfbb8114a56c
C13 | sha | cl436_womd_reader_implementation/s12/stage/dev33/womdr/inputs.py | 9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99
C14 | sha | cl436_womd_reader_implementation/s12/stage/dev33/womdr/preflight.py | 91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f
C15 | output | cl436_womd_reader_implementation/s12/records/cl871_b/FIXTURE_RESULTS.txt | regex ^FIXTURE PASS$ | exactly 1
C16 | line | cl436_womd_reader_implementation/s12/records/cl871_b/count_tie_exposure.py | 206 | contains "sum(row[4] > 0 for row in rows)"
C17 | line | cl436_womd_reader_implementation/s12/records/cl871_b/count_tie_exposure.py | 122 | contains "np.argmax(probs, axis=1)"
C18 | line | cl436_womd_reader_implementation/s12/records/cl871_b/count_tie_exposure.py | 181 | contains "authenticated(root, entry['file'], entry['sha256'], 'shard')"
C19 | line | cl436_womd_reader_implementation/s12/records/cl871_b/count_tie_exposure.py | 228 | contains "print(json.dumps(totals, sort_keys=True))"
C20 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/wrappers.py | 331 | contains "flat == flat.max()"
C21 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/wrappers.py | 422 | contains "cl176_positive_tie"
N01 | nocode | Data scope and descriptor behavior of the reviewed source are described with its pin and authenticated-leaf line.
N02 | nocode | The host transfer boundary is a proposed operational constraint, with no current host action.
N03 | nocode | This is a statement about coverage of the local fixture invocation and the unobserved host.
N04 | nocode | This is the executor's local tool scope declaration.
```
