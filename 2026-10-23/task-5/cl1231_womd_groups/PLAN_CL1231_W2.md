# CL1231 | WOMD 既有分数分组方案 [N01]
Tier 1 - Incorrect grouping invalidates this analysis. Retain evidence and stop.
Action: run T5\cl1231_womd_groups\w2_groups.sh

科研（9） · 2026-12-15 00:15 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

按负责人授权，用 C15、C16 预设的方式处理 W2。C17 已核开发和 WOMD 的 K、单精度与双精度分档一致。C01 与 C02 为原字节。C02 限开发窗和车辆日，C18 截取原分档、种子、mean、neg、percentile 及零机会核对代码，C10 截取 build_matrix、Draws 与 strict_band。把数据接口和抽样单位适配到原 WOMD 场景。按 C13 既有绑定读取指定名单和顺序，先核原场景共抽矩阵摘要。各臂表只取身份、序号、能否换入、S_F0_total_mm、N6_F0_total_mm。三颗等权。E 为 F0 总误差 S−N6，对应既有收益列 N6 减 S。逐种子及均值核机会与全权重分解、总值及符号。使用已存分数，同一次 CPU 内存汇总，无新评估、无新增原始数据读取、无逐场景输出。各档场景数、配对顺序、文件身份或机会分解不合即停。仅报事后探索数值，不作趋势、反转及因果判断 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C21][N01]。

```access
READ | pc | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md
READ | pc | T5\cl1218_autobot_dev_scene_groups\dev_groups.py
READ | pc | T5\cl1218_autobot_dev_scene_groups\inputs.sh
READ | pc | T5\cl1224_scene_groups_reconciliation\EVIDENCE_CL1224_INPUTS_r2.md
READ | pc | T5\cl1224_scene_groups_reconciliation\REPORT_CL1224_RECOMPOSE.md
READ | pc | T5\cl1224_scene_groups_reconciliation\recompose_r2.py
READ | pc | T5\cl1213_autobot_complexity_dev_plan\REVISED_CL1213_AUTOBOT_COMPLEXITY_STEP3_r3.md
READ | pc | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py
READ | pc | T5\cl436_womd_reader_implementation\code\womdr\common.py
READ | pc | T5\cl436_womd_reader_implementation\code\womdr\draws.py
READ | pc | T5\cl436_womd_reader_implementation\code\womdr\readings.py
READ | pc | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\9046_10.4.42.241\stdout.txt
READ | pc | T5\cl1231_womd_groups\geometry31.sh
READ | pc | T5\cl1231_womd_groups\PLAN_CL1231_INPUT_r4.md
READ | pc | T5\cl1231_womd_groups\CLAIMS_PLAN_CL1231_INPUT_r4.txt
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\9055_10.4.42.241\stdout.txt
READ | pc | T5\cl1231_womd_groups\w2_groups.sh
READ | pc | T5\cl436_womd_reader_implementation\code\womdr\arms.py
READ | pc | T5\cl1209_autobot_complexity_inventory\INVENTORY_CL1209_AUTOBOT_COMPLEXITY_r2.md
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4/config_real.json
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/w/*
READ | 241 | /mnt/evo/thsxw/cl436_a_dev35_02/inputs/census/stage0/windows.jsonl
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/shared/INDEX_RECEIPT.json
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/FINAL_IDS.json
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/ARM_GAINS.csv
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261007/ARM_GAINS.csv
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261008/ARM_GAINS.csv
```

```claims
C01 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C02 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.py | a230ca8f110837de19d22977dbd669c639bda0a749ce12e72e64df4638b5ed01
C03 | sha | T5\cl1218_autobot_dev_scene_groups\inputs.sh | 7a73f5f258e7443a6d7c9457ef2985409e4197fc185b85a637d4dc7303bf5a99
C04 | sha | T5\cl1224_scene_groups_reconciliation\EVIDENCE_CL1224_INPUTS_r2.md | 10d27dd8f54aebc1d61b1db9ba070608360413cb74e52911ca1bd2fa64c20ec2
C05 | sha | T5\cl1224_scene_groups_reconciliation\REPORT_CL1224_RECOMPOSE.md | 4cb51b4fd940fef08209689d5e975a5c603a76b51e8080d5898fdc1c0d75c31e
C06 | sha | T5\cl1224_scene_groups_reconciliation\recompose_r2.py | 18991ad974207a5127e20fe5b6bab65a5bf17265e7a69439eef5b8b77fd402ed
C07 | sha | T5\cl1213_autobot_complexity_dev_plan\REVISED_CL1213_AUTOBOT_COMPLEXITY_STEP3_r3.md | 29a25b304dbb56cc8773477ef49fae35cf2c2fc44a823d44a8cdd44dd7993ba5
C08 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C09 | sha | T5\cl436_womd_reader_implementation\code\womdr\common.py | 6f3e71b559b838f6b5087a3901b976910842efeaf15b7913d191d392b5cf4c3c
C10 | sha | T5\cl436_womd_reader_implementation\code\womdr\draws.py | 526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85
C11 | sha | T5\cl436_womd_reader_implementation\code\womdr\readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
C12 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9046_10.4.42.241\stdout.txt | bdc9c3f8d91c3fc18f502a21f1aa99d38bdc6bb6a4c5ce80225b7ff61b85c3ff
C14 | sha | T5\cl1231_womd_groups\geometry31.sh | c72268f7adf21d950928e771f028f3be0f11c94cea26125cbc6f780f8b944a1c
C15 | sha | T5\cl1231_womd_groups\PLAN_CL1231_INPUT_r4.md | 8334b4ffcedbdd20152d4249cb228c0da78f55363392e9de6885201598548211
C16 | sha | T5\cl1231_womd_groups\CLAIMS_PLAN_CL1231_INPUT_r4.txt | 79396b35273ab5ba4a80ce144befdca20f021b899c5c65fc6297ddb0ad63e348
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9055_10.4.42.241\stdout.txt | ba240eb65866143d39944d9c15a0a02e2fcb163e59dda7888eee96a4f58a8a3a
C18 | exec | T5\cl1231_womd_groups\w2_groups.sh | 898c54f1f63f99998ccc542c296ef9b84b2a9261c22e6ba3d34cccba7f89e52c
C19 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C20 | sha | T5\cl1209_autobot_complexity_inventory\INVENTORY_CL1209_AUTOBOT_COMPLEXITY_r2.md | 70f3b9b27bf81648b4ad49cc8d1e262e42b9431006372c84f83bbd38dfc23836
C21 | plan | CL1231.W2.exploratory-only
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
