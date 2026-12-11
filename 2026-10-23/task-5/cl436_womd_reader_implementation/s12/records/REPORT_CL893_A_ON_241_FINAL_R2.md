# CL893 dev35 stand-in rehearsal A on 241

Tier 1 - Closeout of the released rehearsal. The recorded results can be reviewed again.

Action: none

## Controller and phase exits

The read-only check at 2026-12-05 20:22:57 +08:00 matched supervisor 4033716 and the admitted launch envelope in the same attempt root. The controller recorded completion on 2026-12-05 at 04:39:09 Taipei time and its exit code was 0. The reread SHA-256 of `audit/RESULT.json` matched the completion record [C01].

| Phase | Child start, Taipei time | Child exit, Taipei time | Exit code | Arm-kernel end VmRSS, GiB | External wait4 peak, GiB |
| --- | --- | --- | ---: | ---: | ---: |
| 20261006 | Dec 4 19:34:49 | Dec 4 22:42:22 | 0 | 3.833 | 9.529 |
| 20261007 | Dec 4 22:43:27 | Dec 5 01:43:29 | 0 | 3.830 | 9.645 |
| 20261008 | Dec 5 01:44:45 | Dec 5 04:30:12 | 0 | 3.838 | 9.657 |
| Joint | Dec 5 04:31:25 | Dec 5 04:38:57 | 0 | Not applicable | 9.349 |

The timestamps come from the controller registry. The three arm-core readings are the direct end observations and each is within the 12 GiB bound. The controller separately recorded the external peaks and empty sampling error lists for all four phases [C01][C04].

## Joint result and acceptance receipts

- The output review and endpoint review both returned PASS. The joint manifest review reported zero mismatches. The endpoint review verified the joint manifest binding, matching final roster order and fold digest and support from all three passing seeds across 5,858 scenes [C01][C04].
- The endpoint review verified the two joint rows, `W4_FDE` and `W2_FDE`, against the passing-seed means and the joint point-value schema. The units and support are checked through the endpoint schema [C01][C04][C08].
- The output review observed all three Item 11 pairs, six directed Step 1a prefixes, incoming and combined Step 1a branches, the pooled W identity, the Projection Sign site reading and 72 defined three-seed mean table rows [C01].
- The prelaunch Amendment 02 r5 acceptance receipt records PASS for original FDE, paired FDE, the action key, small-cell suppression and retention, refusal and record order, and frozen bytes. The same-input dev34 comparator also passed. The controller consumed the bound acceptance and comparator receipts before the first seed [C01][C02][C05].
- After the joint phase the launcher checked that cumulative logical and allocated task writes were below the CL888 ceiling before issuing the control and terminal receipts. The readback records PASS for each named phase capacity check [C01][C05][C07].

## CL888 disk capacity

| Measure | Recorded bytes | Receipt and field | Sampling point, Taipei time |
| --- | ---: | --- | --- |
| Available on 241 `/mnt/evo` before deployment | 63,063,134,208 | SSH receipt 5585, `free_evo_bytes` [C11] | 2026-12-04 18:41:55, predeployment snapshot |
| Available on 241 `/mnt/evo` after joint | 54,732,255,232 | `audit/CONTROL_RECEIPT.json`, `cl888_final_capacity.free_evo_bytes` [C12] | Post-joint capacity sample |
| Task logical file bytes | 8,293,438,541 | `audit/CONTROL_RECEIPT.json`, `cl888_final_capacity.written_bytes` [C12] | Same post-joint sample |
| Task allocated bytes | 8,311,812,096 | `audit/CONTROL_RECEIPT.json`, `cl888_final_capacity.allocated_bytes` [C12] | Same post-joint sample |

The controller sampled the final fields after the joint child exited at 04:38:57 and before terminal publication at 04:39:09 on 2026-12-05. The capacity object has no separate sample timestamp [C01][C05][C12][C13]. The original counter covers both `cl436_a_dev35` and `cl436_a_dev35_02`. Logical bytes are file lengths and allocated bytes are the recorded filesystem blocks of each scanned entry. The values are direct counters [C12][C13].

The 54,843,830,272 available bytes in SSH receipt 5908 are from `phase_capacity.free_evo_bytes` in the joint reader's startup check, before joint execution [C01][C13]. The rehearsal wrapper set the reader's 70 GB reserve to 20 GB in process. The candidate archive retained its accepted bytes [C05][C07][C13].

## Coverage limits

The full path exercised the three-passing-seed branch in stand-in mode. Joint paths for zero, one or two passing seeds and the formal evaluation provider path were outside the observed full-path branches. Fabricated r5 cases supply separate evidence for their covered refusal and suppression cases. The numerical residual list remains on 241. The output reviewer explicitly marks measurements for the statistics core, scorer decomposition, scorer T6 and probability sum as unavailable in that list [C01][C02][C06][C10].

The single 241 readback returned administrative receipts and aggregate verification fields. Scene-level products remain in the rehearsal root on 241 [C01][N01].

```claims
C01 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5908_10.4.42.241/stdout.txt | 475322b1c1c53f4315106a0526efb75b726552823739594c5b61e29d483bb3ae
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5606_10.4.42.241/stdout.txt | 4a3e1463f0a579e895a4f7d5f662a75f9c7be95094eb2b6cc81f872584ba2a5c
C04 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/check_a_endpoint_receipts.py | 12992078a968ebf8e2dc0f514cc799c326b5207a1a5cd308ef7c6fea7e6c686e
C05 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/launch_a_cl893.py | c79faf79a16c0623a428af9dfc2f1ef724fc06c2d48bc6ed7ae71e93757e1563
C06 | line | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r2/a_output_review.py | 98 | contains "unavailable_measured_residual"
C07 | sha | cl888_keyan2_supplement_a_disk_override/SUPPLEMENT_CL888_A_DISK_OVERRIDE.md | 964f2e796a95dc83dc0923ebbdc9c4075022231632718729708ca70f20876836
C08 | line | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/endpoints.py | 7 | contains "W4_FDE"
C10 | sha | cl893_keyan2_supplement_inventory_inputs/SUPPLEMENT_CL893_INVENTORY_INPUTS.md | 12b878031860244bfca57714bcf7a3c81f1516142908dd2d374d004e6611b127
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5585_10.4.42.241/stdout.txt | 3b1f1001fc614fa748808dbc8fb0a5c2c8b04ce04fb352ceadddd7b2a2c35a71
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5912_10.4.42.241/stdout.txt | 71c9f9b25d4c261d4dda0dfcd3b2692199f7812d72e46594db1cbf45cc13d6ff
C13 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/cl888_rehearsal_capacity.py | 55d227ae9cd0fbd235706b66ff8a8f589e58b35ef104edfff12d6b969cf37a75
N01 | nocode | Scope of the operator's single read-only terminal request.
```
