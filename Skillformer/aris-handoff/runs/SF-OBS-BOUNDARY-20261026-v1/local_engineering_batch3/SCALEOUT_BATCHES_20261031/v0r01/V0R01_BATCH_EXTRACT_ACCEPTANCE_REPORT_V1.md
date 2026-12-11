# v0r01 batch-extract engineering acceptance

Verdict: **PASS**.

## Scope

- Contract: `SF-OBS-BOUNDARY-20261026-v1`.
- Role/batch: `V0` / `v0r01`.
- Parent: `2021.07.22.17.54.22_veh-17`.
- Attempt: `v0r01-2021.07.22.17.54.22_veh-17`.
- This is an engineering acceptance only. Numeric arrays were not opened, the loader was not run, and no scientific conclusion is asserted.

## Runner and ordering

- Exactly one `batch-extract` runner invocation returned normally with status `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`.
- Planned/accepted parents: 1/1; no unclosed running parent; `retry_performed=false`; `automatic_cleanup_performed=false`.
- The gate was closed before any extraction evidence was read. Policy SHA after close was `7589384ab6d0fdaeb4f6d9553666f2c07b158dfac4af3c51a876904bf3c27039`; every authorization switch was false and `execution_forbidden=true`.
- Worker SSH interval: `2026-11-04T14:29:44.709915+08:00` to `2026-11-04T14:32:28.674530+08:00`.
- Go decision: `2026-11-04T14:30:17.204921+08:00`, with 8,682.797449 seconds left before the bound stop time.

## Identity and command chain

- Plan SHA: `61ddbf6bb7ebde5795442eef1217ff81101c6ddbafe063472954aeef6ebfe48b`.
- Runtime policy SHA: `3e591a119e71e286a548f8f5b1ccda3509a099a7dbbdf6c67329568f04ad528c`.
- Worker request SHA: `f8f6dd47934c67edaf47d289aa0a306e3af91280bcfd0d9d75b693e173e89e2e`; the recorded SSH argv binds that same remote path and SHA.
- Extraction request SHA: `6ab0ad23c4774bab90cc5f8251212d2cd91668c62504c646037a62f05ac8d142`.
- Control policy SHA: `e69925a05ced1587cc212ceafa3d74f7cd6808758b8097f4775058e9366c55dd`.
- `CUDA_VISIBLE_DEVICES=` occurs exactly once in the pinned extraction argv and its value is empty.
- Local worker stderr is empty. Remote extraction stderr is the reviewed nonfatal exact-warning class: 17,629 bytes, 61 repetitions, whitelist SHA `0f14263bc38e8d512ba58af5fcc948a67952b5b0030a552a6748d06cef60121f`; receipt disposition is `REVIEWED_NONFATAL`.

## Grid and outputs

- Receipt records: 972.
- Formal exclusions: 7.
- Fixed-SHA extractor grid: 979, derived from timeline payload SHA `8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba` using `floor((last_frame_us-origin_us)/5,000,000)+1`.
- `records + exclusions = 979`, exactly matching the extractor grid.
- The `grid_points=978` hard-limit input remains the frozen/preflight planning value and is not used as the extraction-count equality target.
- Receipt status is `ENGINEERING_ACCEPTED`; both inputs and V0 targets manifests are pinned in the receipt. `arrays_checked=false`, `numeric_arrays_read_by_receipt=false`, and `scientific_conclusion=false`.

## Resource gates and limits

- Two recorded server-gate samples both have `hard_pass=true` and `conservative_pass=true`:
  - load1 4.79, MemAvailable 52,194,192 KiB, I/O PSI some/full 0.86/0.65;
  - load1 4.59, MemAvailable 51,310,476 KiB, I/O PSI some/full 0.52/0.39.
- GNU exit status: 0; wall time: 2:10.81; max RSS: 1,379,232 KiB.
- rchar: 27,753,950,176 / 30,182,113,280 = 0.9195495994.
- physical read bytes: 1,787,867,136 / 5,642,174,464 = 0.3168755499.
- output bytes: 166,425,860 / 222,298,112 = 0.7486606994.
- Both recorded processes exited 0 and have complete final measurement records with the `/proc` plus `wait4` physical-I/O cross-check.

## Retry authorization and ledger

- Retry approval sidecar SHA: `9e1a437e82cad4a09d8c79b48f7a52b7adc11a099b40a081ee3196925291ba86`.
- Sidecar decision is `AUTHORIZE_ONE_RETRY`; its parent, previous attempt, new attempt, request SHA and policy SHA all match the executed bundle.
- Ledger revision 266 SHA `309e9c4cc5652f9d949b9b7c65dbd4462b82d5bb8cac545ffea3977db19855d4`: parent is `FAILED_PRESERVED`, one prior history attempt.
- Ledger revision 267 SHA `128d6fbc9aaeec9bc0aa5cfaf4e2f28dc03e5e6f669fa3c5261f115ff004c4d6`: parent is `RUNNING`, active attempt is the approved v0r01 attempt, and `previous_ledger_sha256` equals revision 266.
- Ledger revision 268 SHA `431b0baa2bb257174a253269b19c4439a49e670da089e5298ec4bfb334e1516f`: parent is `ENGINEERING_ACCEPTED`, no active attempt, two history attempts, and `previous_ledger_sha256` equals revision 267.
- The original v0b04 failure record remains unchanged in history. The new terminal record is the accepted parent receipt SHA `e3632b9b4f99cbd7faefe673f71fcfcefb7405b4f33fd4b074d12baaa67662b4` and carries the retry sidecar pin.

## Evidence hashes

- Batch summary: `64ae5f70db4c0b01d342252c2aee30e2f078c7e174dddf81034206ebb54900ef`.
- Parent receipt: `e3632b9b4f99cbd7faefe673f71fcfcefb7405b4f33fd4b074d12baaa67662b4`.
- Worker result: `a99b724205d016d0dbbbeb3794400cdf13b170b88c19283073992d206aeffbdf`.
- Worker stdout: `138c06134c058f03308cfc1e9583afd04b0ad2e2915af46d67a36b8696a60ab7`.
- Worker stderr: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Limits: `fc7e9d63a3148d50c49b6662b0e97a21a7126cbaea71c04375a3382c886fffb4`.
- Handshake timing: `efe6ba0af64f705880eec6bf4f41cf5fddb67270cb48ccc637fe8cfb97873bf5`.

The general full-batch validator v5 was not used as an authority for the retry transition because its reviewed plan gate deliberately admits only `NOT_STARTED` parents, while this separately reviewed path starts from `FAILED_PRESERVED`. The checks above apply the same runtime receipt, grid, resource, control-upload, ordering and ledger-chain criteria, plus the reviewed retry sidecar and new-attempt checks.

