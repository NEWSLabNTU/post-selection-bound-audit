# CL992 — formal 06 submission receipt

Tier 2 — this run holds GPU1 and uses formal training budget.
Action: launch completed for seed 20261006 only; no rerun or follow-up seeds authorized by this receipt.

Owner selection: “单独放行正式 06”, chat message Sentinel_8836197fd87481919660d5c088555251.
Verified local prelaunch evidence: WALK_EVIDENCE_CL992_S06_R2.md and CLAIMS_WALK_EVIDENCE_CL992_S06_R2_3.txt, RESULT: PASS.
142 preflight #2497: 00:19:34 Taipei, correct non-MIG GPU1 with no compute PID, 1602288926720 bytes available; launcher, entry, and existing seed-06 read-check manifest byte digests validated.
142 submission #2498: 00:20:08 Taipei; remote rc 0. GPU1 remained empty before launch, available bytes 1602170191872. The submitted seed-06 config and launcher both matched retained digests. /proc readback confirmed PID 4191517 executing the existing entry with --mode train and the expected seed-06 config SHA (2d98a0c1ff691048c2d16dbfd679d8624f6a0c3c04e91af8ae7c1f70ace39cf7). That readback establishes process entry, not completed batches.
The first readback is scheduled at 00:25:30 Taipei; inspect run_start and compare against the existing same-seed ordered manifest, not the P10 seed-08 order.

