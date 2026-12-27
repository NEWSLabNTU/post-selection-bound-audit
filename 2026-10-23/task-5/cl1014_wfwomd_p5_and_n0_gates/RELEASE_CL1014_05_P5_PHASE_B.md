# Release CL1014-05: phase A accepted with the map-tie exception; phase B, the Wayformer WOMD evaluation-input build on 241, is released [C01]

Tier 1 - if this is wrong Wayformer's evaluation inputs differ from the training transform, or the build reads a future field; recovered by: the build is "build, not a read" under the owner's 11-29 rule and takes about ten minutes to redo; no truth access is spent [C02][C03][N01].
Action: run [C04]

Written 2026-12-11 21:43, session 「科研（7）」 (coordinator), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [N01].
Recipient: the session that delivered `T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\DELIVERY_P5A_CL1014_04_20261211.md` [C01] (「Wayformer WOMD 缓存构建执行」).

## 1 Gate of the CL1014-04 delivery

| Item | Source | Result |
|---|---|---|
| Port against numpy's non-SIMD argsort, 1,500 tie-heavy cases | 241 and 142 consoles | 1,500 of 1,500 on both hosts [C05][C06] |
| Negative case: 241 default SIMD order | 241 console | 1,497 of 1,500 differ [C07] |
| 32 P4 records against 142 | T2 compare | 448 of 448 equal [C08] |
| All ego-centred records of shard 00008 | T3 compare | 4,898 of 4,900 equal; 2 records differ in `map_polylines` [C09] |
| Those 2 records in the training branch on 241 | branch file | 14 of 14 fields equal 142 [C10][C11] |
| What the 2 differences are | diag console | two tied segments swap slots; direction components -0.999133527 and -0.999209046 trade places; centres and masks equal [C12][C13][C14] |
| Why the branches differ | `base_dataset.py` 757 and diag console | padding to the largest segment count over all centres gives 302 columns with 12 centres against 241 with the ego alone [C15][C16] |

**Ruling: proposal A is accepted.** Agent fields are byte-equal across hosts, including the 15 records that had differed [C08]. The map exception is a swap of two segments at the same centre and the same distance. Their values differ in the fourth decimal of a direction component [C13][C14]. Inside training itself, the order of such ties depends on how many centres a scene has [C15][C16], so the model has met both orders [N01]. The exception is written into the delivery record, not into the paper [N01].

## 2 Phase B

**Builder.** `scripts\p5code_r4b\build_eval_wf_r4.py` [C17], with `scalar_argsort.py` [C18], in a copy with these changes and no others [N01]:
- `ALLOWED_WRITE_PREFIX` points at the phase B folder;
- start and end access lines (below);
- `mode build`, `converted_shard_count 20`, same `builder_config.json` [C19].

**Inputs on 241** [C20][C21]:
- the registered list `/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl`, cde6c99c..., 5,858 windows;
- the scenes it names under `/mnt/evo/thsxw/womd_eval/formal_v1/converted`, futures cleared on load as rehearsed.

**Output.** A new folder `/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014`. Resolve it once, as the rehearsal did; it must not exist before the run [N01].

**Properties, all as rehearsed:**
- P1 equality;
- P2 clearing;
- P3 readback;
- the scan-all-then-stop rule. Any raising window is listed, no cache is written, and you stop [N01].

**Additional reading, reported, not a stop.** The number of windows, with their keys, in which line 788 has a tie across the 384th position, i.e. the 384th and 385th distances are equal [N01]. At such a tie the kept set of segments, and not just their order, can depend on the branch, as your section 4 says; its frequency was not measured [C22].

**Access accounting.** As the MTR build did [C23][C24]:
- write a start line before the first scene is opened and an end line after the readback, into `INPUT_PROCESS_ACCESS.jsonl` in the output folder;
- label them "build, not a read";
- include registered windows, deserialized and stored counts, and the stored future-field count.

The PC log `T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md` stays forbidden to you. I append the published entry from your two lines after gating the delivery [N01].

**Deliver and stop:**
- the readback result;
- the digests of `0.h5` and `file_list.pkl`;
- the receipt and imported sources;
- the two access lines and the tie count;
- time and disk.

After delivery the cache stays on 241 [C03].

## 3 Not now

- No forward, no model, no GPU [N01].
- `raw` stays forbidden [N01].
- The 12-12 morning read of `read_s08_waiter_142.sh` stands as before [N01].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1014_wfwomd_p5_and_n0_gates
READ   | pc  | T5\cl722_mtr_trial_dispatch\records\supp06_20261129
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
FORBID | 241 | /mnt/evo/thsxw/womd_eval/raw
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl992s_wayformer_womd_sealed_prior
```

SUPERSEDED-OK ssh_log.py its newer sibling ssh_log_cl447_s15.py belongs to the CL447 line; this line's 241 wrapper is ssh_log.py [N01].

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\DELIVERY_P5A_CL1014_04_20261211.md | 327a7bf32e3708092e2b0102d83ab219685c1e8bad1dcfee950271e05476c21c
C02 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "WOMD 评估输入在 241 上建"
C03 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "评估分片不离开 241"
C04 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 18 | contains "cases=1500 equal=1500 differing=0"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\SELFTEST_142_r4b_console.txt | 5 | contains "cases=1500 equal=1500 differing=0"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r4b_console.txt | 14 | contains "cases=1500 equal=3 differing=1497"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\T2_142_32_vs_R4b_compare.txt | 1 | contains "fields_compared=448 equal=448 differing=0"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\T3_142_all_vs_R4b_compare.txt | 1 | contains "fields_compared=4900 equal=4898 differing=2"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\T3_BRANCH_VS_142.txt | 2 | contains "365ffc9d326b93f3 C fields 14 differing 0"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\s4\T3_BRANCH_VS_142.txt | 4 | contains "99e1708f44271f93 C fields 14 differing 0"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 17 | contains "tied_columns [103, 107]"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 11 | contains "A -0.999133527 C -0.999209046"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 9 | contains "map_polylines_center shape [384, 3] [384, 3] equal True"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 757 | contains "max_segments = max([len(x) for x in segment_index_list])"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\S4_DIAG2_241_console.txt | 6 | contains "C centres 12 ego_row 11 argsort_lines [624, 788] dist_shape [12, 302]"
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r4b\build_eval_wf_r4.py | 550d5a6f14e5248fc3ff0f2d79025f784ffd50844b9d88d87a9c74e0dc2edfc9
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r4b\scalar_argsort.py | e434ec2915f2ec12d50f812f340ac9e3e4bb046afe07a825ea9245571907a206
C19 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r4b\builder_config.json | 92b797b5eda0a185dc9159dc542ab64a5a84d4588fc4fd2d7068f777108ee03f
C20 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 11 | contains "5858"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\DELIVERY_P5A_CL1014_04_20261211.md | 49 | contains "I have not measured how often a tie meets the cut"
C23 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_published_access_append_20261130.md | e48f1810531f18a183f110ec2022d662b22b6b2c1aeeee41eb80dcb240ecbb59
C24 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_published_access_append_20261130.md | 5 | contains "build, not a read"
N01 | nocode | coordinator's gate of the CL1014-04 delivery and release of the phase B build
```
