# CL1231 | 两端 30 米边界与 WOMD 原序核对 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: run T5\cl1231_womd_groups\geometry31.sh

科研（9） · 2026-12-15 00:12 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

已锁定 C01 的半径、切点和 E 方向。按 C03、C04、C08 对第 20 帧有效非自车车辆计次，槽与候选合并，平面距离 ≤30 m。按原双精度距离离 30 m 不超过 0.001 m 的对象逐次比较单精度与双精度，按原窗各报两种分档与迁移。此为已有历史坐标的精度敏感性，不能追溯缓存生成前舍入。WOMD 取正式最终序列，普查表为主，临界场景核历史坐标、身份、有效性、距离。开发取原历史缓存。只读，短时 241 CPU，先不取任何分数，输出仅汇总 [C15][C14]。失败停查 [C01][C02][C03][C04][C08][C12][C13][C14][N01]。

预定后续读法。沿用 C02 的分档、均值、分位和 C05 全体权重与机会分解。C07 在 WOMD 要求场景等权、三颗共抽，不虚构车辆日。档至少 30 场景，≤4 的小格只计数。按 W2 既有 20000 次共用场景索引报 A95、AF 和高减低，另用 C02 的 PCG64 种子 20261021 共抽 10000 次场景给等尾 98.75% 描述带。分档以实际支持重新归一，空抽次不补。三颗均保留 L=0，非零差即停。只作事后探索，按负责人要求不作趋势、反转或因果判读 [C01][C02][C05][C06][C07][C09][C10][C11][N01]。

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
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4/config_real.json
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/w/*
READ | 241 | /mnt/evo/thsxw/cl436_a_dev35_02/inputs/census/stage0/windows.jsonl
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/shared/INDEX_RECEIPT.json
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/FINAL_IDS.json
READ | 241 | /home/thsxw/cl131/formal_s20261007/cache_v2/HEADER.json
READ | 241 | /home/thsxw/cl131/formal_s20261007/cache_v2/WINDOWS.jsonl
READ | 241 | /home/thsxw/cl131/formal_s20261007/cache_v2/w/*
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
C14 | exec | T5\cl1231_womd_groups\geometry31.sh | c72268f7adf21d950928e771f028f3be0f11c94cea26125cbc6f780f8b944a1c
C15 | line | T5\cl1231_womd_groups\geometry31.sh | 59 | contains "near32_64_bin32_64"
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
