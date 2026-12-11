# Evidence inventory: 07 disposition and 08 certificate continuation

Tier 2 - losing launch or disposition identity would obstruct later interpretation; preserve distinct inputs, launch records and original stops.
Action: none

Written: 2026-12-06 11:08
Research-core and reviewer-tools v6 r3 apply [C01][C02].

| Needed by | Object and exact producer | Lifetime and consumer | Status |
|---|---|---|---|
| Registered packing disposition | Exact owner.json, decision.json and investigation.json, deployed with controller/config byte readback [C01][C02][C03] | Existing access_gate verifies all binding fields and referenced digests before its result [C02] | Kept as separate immutable files [C01][C02] |
| 07 completed disposition and downstream admission | access_check.json from existing access_gate result, plus new S07_ADJUDICATION and original-format DELIVERY [C02] | 08 launch verifies settled/include, decision hash and packing hash, and binds the access artifact [C02] | Captured before 08 submission [C02] |
| Retained original failure | Original S07_SCOPE.terminal and S08_SCOPE.terminal hashes in configuration, original certificate terminal left in place [C02][C03] | Every controller mode verifies old scope-stop identities, no old terminal is rewritten [C02] | Retained [C02][C03] |
| Existing 08 formal and model identity | S08_FORMAL_READY, HEADER/INDEX/COMPLETE, formal.gpu, model_check and final checkpoint/lineage [C02] | Original ledger_ref and final_checkpoint verify before certificate, worker loads its checkpoint under unchanged r7 path [C02][C04] | Reused and rechecked before spend [C02] |
| Site admission and process lineage | Original gpu_preflight writes new preflight stdout/stderr, new launch records command, PID, start ticks, config/source, MIG and predecessor access [C02] | Immediate pre-submit check, then original parallel/audit preflight and guards [C02][C04] | Captured at actual launch [C02] |
| Certificate completeness and serial equivalence | Original r7 per-window payload/receipt pairs, worker results, SERIAL_AUDIT, HEADER/INDEX/COMPLETE and GPU receipts [C04] | Original worker/read_worker/same_shards/write_complete and CPU checks retain the original order [C04] | Kept by unchanged route [C04] |
| Final comparison or investigation stop | Original compare RECEIPT/DIFFERENCES, access_check when ready, and distinct continuation terminal [C02][C04] | Original numerical investigation stops remain in force, without fabricated owner rulings [C02][C04] | Kept by the run [C02][C04] |

The earlier real-run WALK and evidence retain their established scope and are credited rather than re-running GPU rehearsals [C04][C05].

The only additional evidence capture is for the orchestration revision, explicit owner decision and preserved-stop lineage [C01][C02][C03].

```claims
C01 | exec | cl788_wayformer_ledger_stage_b/records/deploy_s07_disposition_s08_continue_20261206_01_142.sh | 764b433846fe52d1ed081de6f8ef7549f0dd97ceb181a8ae9f56577c64909dec
C02 | exec | cl788_wayformer_ledger_stage_b/records/continue_s07_disposition_s08_certificate_20261206_01.py | 72422a074c8cfa67d2a5612051b7104b440bd20f1801734fa5fb8620cf69c036
C03 | sha | cl788_wayformer_ledger_stage_b/CONTINUATION_S07_S08_20261206_01.json | c05ffc7e915bcdb3683148de09d2b1f155123557f349c309abbe281f1f163102
C04 | exec | cl788_wayformer_ledger_stage_b/records/run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C05 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_SUPPLEMENT_05_20261130.md | 562cea580ac1ced511454e5c6c36f732c6c157dd2560a2e55c8f1210e7e2015a
```
