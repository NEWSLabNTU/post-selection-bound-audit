# Task D v0.6 result

Status: **the machine-readable training conversion plan is closed, and both authorized isolated real tiny tests passed. Production first-batch approval remains false.**

## Plan

- Frozen A input remains 69,149 anchors, 564 recordings, and 705,826 targets per model at `s*=2`; source SHA-256 `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`.
- The plan has 20 fixed batches: the unchanged eight-recording first batch (1,416 anchors; 15,772 targets) plus 19 ordinary batches formed by the fixed recording order and the deterministic 3,500-anchor close rule. Exact union/disjointness closure remains PASS with zero missing, extra, or duplicate identities.
- Executable conversion concurrency is **1**. `future_four_process_capability` is `NOT_IMPLEMENTED_NOT_VERIFIED_NOT_ENABLED`; C v1.2 does not contain a bound multi-worker recording dispatcher.
- Each recording is committed independently. At batch end one index is generated in place for gate reading. Gate PASS registers that same index for training use; no copy or alternate index is created. The manifest keeps index SHA, artifact SHAs, and manifest SHA as distinct fields.
- Updated machine-plan payload SHA-256: `9fadfa1e149ae32d0c30e77dd3c591847521f1b28330284c68311231a3c642a8`.
- First production batch: **not approved and not started**.

## Isolated conversion and budget evidence

Server root: `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10`.

Attempt 3 used a fresh isolated SQLite ledger, Unix socket, output roots, work directory, and temporary directories. Both fixed two-anchor cohorts converted successfully with zero conversion stderr:

| Batch | Anchors | Targets/model | Ledger state | Allocated bytes |
|---|---:|---:|---|---:|
| isolated-tiny-01 | 2 | 42 | COMMITTED | 7,970,816 |
| isolated-tiny-02 | 2 | 36 | COMMITTED | 7,262,208 |

The isolated ledger contains exactly two reservation-created and two reservation-committed events, one artifact per batch, and no duplicate charge. Attempt 4 performs no ledger access or reconversion.

Attempt 3 then failed before `load_data` because the conversion Python environment did not contain `h5py`. This is an execution-environment interface failure, not a conversion or identity failure. The converted artifacts and failure logs were retained. Attempt 4 used the existing UniTraj environment with `CUDA_VISIBLE_DEVICES=""`, reused the attempt-3 batch directories read-only, and created fresh cache/work/result roots. It did not install anything.

## Required five-part read evidence

1. **One real simultaneous load per model:** AutoBot and Wayformer each instantiated `BaseDataset` once and made one real `load_data` path over both batch directories. Each actual `data_loaded` set contains 78 records. Record-internal `scenario_id` maps uniquely to anchor identity and then to D's fixed batch: 42 and 36. For both models, missing=0, unexpected=0, duplicate=0, and unmapped=0.
2. **Ego mapping:** each model has four exact ego rows. For every scene, the expected ego target maps through that scene's concrete `metadata.sdc_id`; every exact triple occurs once.
3. **Read controls:** actual `max_data_num=[42,36]`, `starting_frame=[0,0]`, unique final directory names `isolated-tiny-01` and `isolated-tiny-02`, worker=1, and both model cache roots were proven absent before creation.
4. **Isolation and worker patch:** attempt-3 conversion used only `attempt3/ledger/isolated.sqlite3` and `attempt3/ledger/isolated.sock`; attempt-4 cache/work/results are under `attempt4`. The production ledger was not opened for negative proof. The E worker patch SHA-256 is `2464fb2d6412e2dc37157803db0e87ce5289eab1813ac4d525038eb099cef2f2`.
5. **Execution cap:** `maximum_conversion_processes=1`; four-process capability is not implemented, not verified, and not enabled.

The combined two-model verifier is PASS: both expected identity sets are equal, both actual identity sets are equal, and actual equals the fixed expected 78 triples.

The loaders emitted 12 `object type ... not a selected type` informational warnings per model while filtering non-selected objects; exact expected target closure still passed. AutoBot also emitted a Matplotlib font-cache informational message. Neither produced missing or unexpected targets.

## H5 retained

All four test H5 files remain on the server; none was deleted:

- AutoBot: 42-group file SHA `751a90cac9a16111e988abcbafa15cf808102e7f4ac9d7c068870feb71e90944`; 36-group file SHA `1e4107884fc25d0942f79fd15e6f310cb4b19e48369bdd1614fd33da2d6dcbd5`.
- Wayformer: 42-group file SHA `eea9cc2491fe8e81e3d16bb566c5de4cf89f50cb36c777529eb4af98c3c9161f`; 36-group file SHA `13aca670db8f8c12fbce4324991172cf43baf4717c73212a905683dea3551cf4`.

## Attempt history and scope

- Attempt 1: launcher could not start because its log directory did not yet exist; no process or outputs.
- Attempt 2: isolated scheduler started, but system Python lacked NuPlan; no scene or H5 output.
- Attempt 3: both conversions committed; read import failed before `load_data` because `h5py` was absent.
- Attempt 4: CPU-only read retry passed and exited 0. It reused the already charged attempt-3 conversions and did not reconvert.

No production ledger, production HELD, production scheduler, or training job was changed. No H5 was deleted. The failed-smoke residual remains outside this task and charged as required.

Primary evidence: `outputs/MACHINE_PLAN.json`, `outputs/REAL_TINY_TEST_STATUS_V0_6.json`, `server_results/attempt4/reports/FINAL_RESULT.json`, the two `*_data_loaded.json` reports, the two H5 inspection JSON/CSV pairs, `server_results/attempt3/LEDGER_RECONCILIATION.json`, and `server_results/DETACHMENT_EVIDENCE.json`.
