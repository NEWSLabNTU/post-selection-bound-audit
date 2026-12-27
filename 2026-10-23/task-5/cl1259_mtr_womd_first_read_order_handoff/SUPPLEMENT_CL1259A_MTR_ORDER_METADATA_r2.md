# CL1259 | CL1259A MTR WOMD original order receipts [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 12:31 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

To MTR WOMD. Resume C01 with research-core and research-analysis. C03 and C04 document gaps in the PC receipts. This supplement allows the original authenticated, logged read-only routes for the named hosts and existing administrative receipts below. The sole purpose is to establish what the paper's order control already has. No new computation of any order, host or model check [C01][C02][C03][C04][C09][C10][C11][C12][C13][N01].

1. Start from the 139 order claims for 07 and 08 and the original queues. For 06 use the 241 order receipts. Use the claimant's production evidence first. Read only pertinent O and O_CERT claim, identity, verification, readback and terminal metadata, logs limited to those events, H-1/H-2 receipts, the existing CERT32_RESULT and the 139 extra check outcome for 08 [C03][C05][C06][C07][N01]. Include identifiers, times, counts and SHA of these small receipts. Use manifest entries for payload identities. If a receipt is absent, identify the exact gap. Never treat a copy as proof of where a run took place [C03][C05][C06][C07][C08][C09][C10][C11][C12][N01].
2. Apply C12 to the observed 08 A/B evidence as written. Distinguish demonstrated disagreement, unobserved results and a sampled match. No authorization for replacement. Return a short gated receipt table for the reader and the first unresolved issue, paths and SHA together. Keep the main comparison and 1,358 windows on hold [C01][C03][C11][C12][C13][N01].
3. No server writes, GPU, predictions, checkpoints, evaluation inputs, data shards or per-action data. No verification script execution on the ledgers, rerun, cleanup, signature, Drive or additional test. Use only existing route logging and new PC receipt files under the original handoff directory [C01][N01]. Stop and report any mismatch or material beyond the listed paths [C01][C03][N01].

```access
READ | pc | T5\cl1259_mtr_womd_first_read_order_handoff
READ | pc | T5\cl829_mtr_formal_training_entry\exec
READ | pc | T5\cl1138_supp_mtr_womd_s06_leg_on_241_gpu1\SUPP02_CL1124_CL1132_CL1123_MTR_WOMD_LEG_ON_241_GPU1.md
READ | pc | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md
READ | pc | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md
READ | pc | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers\SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md
READ | pc | T5\cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b\SUPP01_CL1149_S08_CERT_PART_B_CRITERION.md
READ | pc | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\*
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1
READ | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
READ | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg
READ | 139 | /mnt/wd/thsxw/thsxw_mtr_womd07_139_order_20261214
READ | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_order_20261214
READ | 139 | /mnt/wd/thsxw/thsxw_mtr_womd07_139_ordercert_20261214
READ | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_ordercert_20261214
READ | 139 | /mnt/wd/thsxw/thsxw_mtr_womd08_139_order_20261214
READ | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_order_20261214
READ | 139 | /mnt/wd/thsxw/thsxw_mtr_womd08_139_ordercert_20261214
READ | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_ordercert_20261214
```

```claims
C01 | sha | T5\cl1259_mtr_womd_first_read_order_handoff\DISPATCH_CL1259_MTR_ORDER_RECEIPTS_r2.md | 0cabf6a2c67228220296272e9872814bdf8dfacc20d69f396a31805d711213f2
C02 | sha | T5\cl1259_mtr_womd_first_read_order_handoff\CLAIMS_DISPATCH_CL1259_MTR_ORDER_RECEIPTS_r2.txt | b39447a1cbf1c5650c71eec804c9b00626d0433175b21e22e8ba121b196fad77
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\GAPS_CL1259_r2.md | d44a96f1e6ec2edada78b09fa11fbb407017d6a107214611a8f2081a81df47f9
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\CLAIMS_GAPS_CL1259_r2.txt | 985831376d2173f4ba59e26b977ae1ab614359c7532f63e4b7309447f39bf099
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\make_config.py | 6a4b8510d462315b9d7ac2290d21a49bd40bd82fbccac899b34735cac6ae6c9c
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\zero_queue.py | 26c1cebcbd9641ba0bad8e48ed913ac78de1d4782b94d300529876edd1ec54c9
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\DELIVERY_CL1154_S08_EXTRA_CHECK_AND_MOVE_PACKAGE_20261214.md | abbd147d1096784d42155c8da1189f3189eb49480299a9228196b282ac754167
C08 | sha | T5\cl1138_supp_mtr_womd_s06_leg_on_241_gpu1\SUPP02_CL1124_CL1132_CL1123_MTR_WOMD_LEG_ON_241_GPU1.md | a7cdee2f7cadf5e9b081a6819d773da658d35313cac4e13d2ac39f486684e685
C09 | sha | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | e62b1c882cf96021f816c4b3c93c1b052aef2b381f952457f1502e730800ff6c
C10 | sha | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | f4e4b1ed9ef2bd89ec843ec25834cfe4a2369ca366e84acd9e4aefdcf3359b7b
C11 | sha | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers\SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md | 90dba0e144d7daa78293d3d0a5f73fd4d5749783475e8b17b5a2b5f70ad2401a
C12 | sha | T5\cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b\SUPP01_CL1149_S08_CERT_PART_B_CRITERION.md | 09294cbbbf4b5644bbb351feacf512b8476a12f78dbc611b3b38cdb3b1cb11d9
C13 | sha | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md | 083105e4efa7d1b8d1fa8dffb6ab6456938434a443ad49cda77a799d0750c932
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
