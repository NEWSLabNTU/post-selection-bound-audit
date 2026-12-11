# K bracket real read reapplication execution report V1

## Outcome

- Entry: `k_bracket_real_v1_read_reapply1`
- Action: `read`
- Final status: `FAILED_NO_RETRY`
- The fixed runner was launched exactly once. No retry, cleanup, automatic reconnect, threshold relaxation, K freeze, A4 start, GPU use, or training occurred.
- The real policy was closed before evidence was read and then recorded as failed. Final policy SHA-256: `b46a5a09f1ffa435fab8885ce8495eb06ef4c6149eb63a41cdf0566e60b82905`.
- All authorization switches are false and `execution_forbidden=true`.
- `read2-final-20261105-hold` remains active and unreleased.

## Bound inputs

- Request SHA-256: `b4e47d0e1f0b671b5ec07de38369d6b18b079bd9d92e42570c5df12adbef2575`
- Read plan SHA-256: `a68f519158bd9b249bb957dfeebccbc37a5d256213a1621e5f651c1c35ed9010`
- Review response SHA-256: `ed5eb1f1aa713a6b14c23e3f55c373778f9bac86278ec86ef991d703e67d2a27`
- Runtime approval SHA-256: `e96200faf69c8a0d65604666203dd5a6da9c61bda6f0691ef884d32734b7f522`
- Remote root: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106`

## Timing and gate evidence

- Local runner interval: `2026-11-06T01:32:52.912707+08:00` to `2026-11-06T01:34:25.461807+08:00`.
- Remote envelope interval: `2026-11-06T01:30:15.270373+08:00` to `2026-11-06T01:31:46.457424+08:00`.
- Reader runtime: `0.906989054998121` seconds.
- Four remote gate samples were preserved. Every sample passed the unchanged hard gate. Samples 1, 3, and 4 passed the conservative gate; sample 2 did not, so the controller correctly continued waiting until two consecutive conservative passes.

| sample | load1 | MemAvailable KiB | I/O some avg60 | I/O full avg60 | hard | conservative |
|---:|---:|---:|---:|---:|:---:|:---:|
| 1 | 5.76 | 41,549,264 | 0.35 | 0.29 | yes | yes |
| 2 | 7.36 | 36,654,968 | 1.30 | 1.18 | yes | no |
| 3 | 7.11 | 41,752,360 | 0.78 | 0.71 | yes | yes |
| 4 | 6.79 | 42,641,224 | 0.47 | 0.43 | yes | yes |

## Failure evidence and interpretation boundary

- Remote envelope status: `FAILED_NO_RETRY`.
- Remote primary error: `reader stderr nonempty`.
- Reader exit code: `2`.
- Returned report size: `0`; report SHA-256: `null`; no K result was returned.
- The local runner summary says `report return size exceeds cap`. This is a secondary validation message caused by the failed envelope carrying no report; it is not the remote primary error.
- Local runner `stderr.bin` is empty. The remote controller writes the child error to `reader.stderr` under the fixed remote root, but that file's content was not included in the returned envelope.
- Consequently, the exact worker failure is unknown. It is not valid to infer a data error, code error, scientific STOP, or completed numeric read from the current evidence. It is also not possible to establish how far the worker progressed into the authorized arrays before exiting.
- The uploaded 261-file set was reverified before the reader launch; no upload SHA mismatch was reported.

## Local evidence hashes

| file | bytes | SHA-256 |
|---|---:|---|
| `METHOD.json` | 1,628 | `6ee19cc0428ffeb4542e506b85a2e87fbdda0afe1d03d3dcb0e31418bc0b5a3b` |
| `stdout.bin` | 29,541 | `c624c2b758e163581487143695f33eb7c946299cb1760b6b4512bc7a01a94b33` |
| `stderr.bin` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `SUMMARY.json` | 728 | `2740e0d37613ec74c589116f2aa3cfa27163e9d5bf2a13582d4fc199fd914ba0` |

## Policy audit hashes

- Init audit: `6638420d9ad5fdd1d89ba86e05cdc1be32eaf1ed76622aa6fea745dbadcb4ad6`
- Open audit: `926d11a4e8a73a2e9bb546158139cace9b46341be7d24ca1c40b59f4db2a45f5`
- Close audit: `dbcf88fe10fb26f17ca7d95324aa3b51440dfb94e62e7c06c005d198c5ab6049`
- Result audit: `6eaab7ff0dc8e7a1b77feda79cfa495e3646a27f2bb919cac48b08af6e75513d`

## Next gate

A new, separately reviewed and explicitly approved whitelist readback is required to retrieve at least the fixed remote `reader.stderr` (and, if approved, the preserved partial `report.json` metadata/content within a strict cap). The failed read itself must not be retried automatically. K remains unfrozen.
