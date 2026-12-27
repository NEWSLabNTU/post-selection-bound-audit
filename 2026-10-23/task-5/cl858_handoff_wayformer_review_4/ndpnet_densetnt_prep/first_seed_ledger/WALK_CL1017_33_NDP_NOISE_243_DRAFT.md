# CL1017-33 · 243 NDPNet noise release walk (candidate; no launch)

Tier 1 - incorrect binds can invalidate comparisons or slow the primary ledger; correct the candidate before any release.
Action: none. Local preparation only. This file does not authorize placement, starting a waiter, any forward, reading labels, or deletion. [C01]

## Run order and bindings
- Host 243 GPU0, UUID GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb. Start 06 after 07 exit 0 and original verifier's NDP07_FORMAL_READBACK_COMPLETE with its 5,858-window receipt; only the exact running 08 compute process may remain. No start without separately issued release matching the executable, configuration and output identities. If 08 has already ended before this condition is met, report the changed precondition rather than silently using a different start rule. 07 follows accepted 06, 08 follows accepted 07 and its own complete ledger/readback. [C01]
- 06: zero checks first; for V compare N2:0 to the original same-seed ledger over all its 3,299,254 actions (including original order keys as checks, not as positive-noise evidence); compare bytes of xy30 projection, scores and Top-1. For R compare N1:0 and N1b:0 against their respective original S0 using frozen limits (max absolute path difference <= 1e-3 m, identical Top-1, disclose max mode score difference). R forward sharing is only possible if the existing P-zero input equivalence is enforced and documented in the verifier; otherwise materialize both. No positive stage until zero receipts pass; any gate failure stops without retry. [C01][C03]
- Positive: N1:0.1, N1b:0.1, N2:0.01, N2:0.1. N2 positive actions are S0/D/R only (3,150,786 per epsilon); no separate order-control run. N1 and N1b each 2,996,460; sum 12,294,492 positive forwards per seed. Larger amplitudes held for later. Retest compares R(0.01) >= R(0.1) after separate authorization to score; the unlabeled runner must not open truth or report those scores. [C01][C03][C04]
- Original r3 entry is unchanged upstream. At r3 line 117 N2 consumes the full actions() stream including O at both zero and positive amplitude; the release candidate must remove O from *positive N2 only*. Keep the zero comparison on the full original ledger, amplitudes/RNG/float32 writeback/64 KiB pages unchanged. Shards use the exact original frozen input index and its global scenario ordering to derive stream indices before any window filtering. [C02][C04]

## Waiter and first-hour measurement
1. Detached waiter must consume **no GPU context** while waiting. Read exact 07 exit and PASS markers, full verifier receipt binding, GPU UUID, and exact 08 compute identity; only start once when all prerequisites and separate release are present. A nonzero exit, conflicting receipt, changed input, or duplicate output is a stop. No fallback relaunch. Record observation time, PID identity and release SHA. [C01]
2. Record 08 committed action count and server monotonic time immediately before noise starts. At one hour capture 08's committed counter and elapsed seconds, without touching its database or process. The 07/08 parallel baseline was 107,960 actions / 5,396 s (20.0074/s), from 243's same-run progress records. Provisionally the 60% floor is 12.0044 actions/s (do not round before comparison). At equality continue; below the floor, stop scheduling new noise segments after the current segment is durably committed, preserve artifacts and wait for verified 08 end per issued release. Missing or invalid count is not a pass. If 08 terminal during the interval, verify its terminal receipt and report no comparable one-hour rate. [C01][C05][C06]
3. Use predetermined disjoint contiguous window slices; record slice IDs/counts, verify no omissions or overlaps, and resume only at the first unsubmitted slice after an authorized pause. Read-only receipt and storage audit, no automated deletion. Noise must not change the 07/08 ledger or kill processes. [C01]

## Acceptance plan for review
| Property | Passing case | Single-point violation |
|---|---|---|
| Exact release / no duplicate | signed executable/config/output match, no prior start | alter one byte of the released launcher |
| 07 handoff / 08 owner | exit 0, original full verifier receipt and only bound 08 GPU worker | 07 exit 0 but terminal PASS marker absent |
| V zero | byte-equal aligned path prefix, scores and Top-1 for all same-seed action keys | change one score byte |
| R zero | native S0 and draw agree within registered path tolerance and identical Top-1 | move one xy30 scalar by 0.002 m |
| Positive coverage | exact window and product key sets, no O in N2 positive, all true landed-displacement fields match the r3 writer checks | insert one O row into positive N2 |
| 08 speed | 3600 s and 43,217 actions is above floor | same interval with 43,216 or fewer is below floor |
| Storage safety | bound active disk has enough room for the segment, residual main write and archive reservation | startup free bytes below the signed reserve |
| Score gate separation | no truth opened; later signed reader compares R once available | a launched noise config points to a truth mount |

## Disk and schedule
- The old matched-layout 64 KiB simulation is a planning estimate (about 81 GB/seed without O under shared-zero assumptions, 82.47 GB if O also included in the simulated N2 branches). Account for current full zero V, any separately computed R0 branch, fragment/page/manifest overhead, and current 08 write reserve. Do not count both source and archive copies as reclaimed space; 243 local availability and archive permissions are separate. At the prior readback /home NVMe available 254,338,437,120 B; /mnt/disk1 available 2,991,277,596,672 B, not quotas. Proposed initial per-seed reserve 125 GB plus current main writes and any copy overlap, conditional on the binding check; this is a sizing estimate, not a quota or a guarantee. No retention cleanup assumed. [C05][C07]
- At nominal shared 20 actions/s, the 12,294,492 positive forwards alone are about 171 hours per seed; zero gates and verification are additional. This is **not** NDPNet noise throughput or a delivery ETA; use real stage telemetry after release. [C04][C05]
- Remote stage bindings still require direct 243 evidence: actual entry descriptor, pool and source tree digests, exact matching interpreter, per-seed originals/indices and receipt identities. Until those bindings, the release-specific comparator and waiter are fully assembled and validated, keep **HOLD / not signable**. No production session was started. [C01]

```claims
C01 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_33_NDP_NOISE_ARMS_AND_START.md | e3d0357033c5f2ca10a5cff4f2cf4cd1a132729a3b69fa23c14387fe595c28d4
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 05657435c8ebc7aab1b301273521e0e5c9fb64d4713d2aaacbb65ea13c674061
C03 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 128 | contains "3,150,786 forwards per seed per epsilon"
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6977_10.4.42.243\stdout.txt | f5d915f917b6eade21ea5aea50a3a48bf5100f19c409a1dcc9bb7873969c8075
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6932_10.4.42.243\stdout.txt | regex windows=1995 actions=1186268 | exactly 1
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_FIRST_HOUR_20261211.md | 40 | contains "81.00 GB"
```

