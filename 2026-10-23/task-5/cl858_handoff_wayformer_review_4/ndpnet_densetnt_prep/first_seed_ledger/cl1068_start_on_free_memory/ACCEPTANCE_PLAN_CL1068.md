# CL1068 acceptance plan (written before first rehearsal)

All six rows use the local CPU script REHEARSAL_CL1068_CPU.py, SHA-256 0140b0ce48170d3d47ab0e502c21e865bda193ede7922aedad6c2dbb3e07fd73. It runs the exact extracted candidate handoff loop, real receipt checks, the exact post-handoff admission predicate and original token/parser against fixtures; no production run or CUDA. Config is CL1031 exact bytes. Sources are CL1068 r2 §1–3 and its bound r36 code. Logs will retain observed and expected values.

| ID / property | Expected source | Pass fixture | Single change that must not pass |
|---|---|---|---|
| A1 08 identity | §2.1, 07 accepted and exactly one 08 with foreign jobs | PIDs 101 own and 999 other | add a second matching 08 PID; separately remove the only match while 08 has no exit |
| A2 first GPU admission | §1, 5104 + max(1024, ceil(5104 × .25)) = 6380 MiB, original predicate | 6380 MiB permits first worker | 6379 MiB waits without a worker |
| A3 08 terminal | §2.1 and existing post-wait selector | no 08 PID, valid 07/08 receipts, seeds 06–08 eligible | lower the 08 receipt predictions by one, assertion before handoff |
| A4 post-wait byte equality | §2.2 and §1 rate floor | exact prefix/suffix, original floor | only mutate post-wait rate comparison |
| A5 exclusive start | §1 shared token, unchanged exclusive primitive | missing token allows first claim | same file now exists; next claim raises, old bytes unchanged |
| A6 unrelated process row | §3 specifies no negative case | actual parser receives valid foreign PID row | not requested |

Production read-only check uses READ_CL1068_243.sh; its SHA is recorded before dispatch. No production log, release or state is written on 243.
