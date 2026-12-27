# CL1218 | 按输入预定半径、分位与跨集可计算性 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: run T5\cl1218_autobot_dev_scene_groups\inputs.sh

科研（9） · 2026-12-14 22:10 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

执行限负责人指定的分组准备。241 短时 CPU 低优先级，预定半径 30 米，锚点下标 20，平面距离含边界。合并槽位和候选，去 ego 和填充，非空身份重复即停，使用有效车辆列 6。只取开发历史四数组、逐窗元数据及已有输入表，不接 H5。K 是输入可见车辆数。2915 个开发窗各一票，升序第 972 和 1944 位，等值归低侧，重合则按 r3 合并，空档不改切点。数值写定前不接开发分数 [C01][C02][C03][C04][C05][C10][C11][C12]。

WOMD 核验范围限定为经冻结摘要约束的 Stage A 输入类型、身份、锚点距离和候选覆盖结构。无场景分组输出，不接真值、分数或留出集。缺文件、源不吻合或校验失败停查，不更改口径。本机保留输入映射和审计记录，服务器无输出文件 [C01][C06][C07][C08][C09][C12][N01]。

```access
READ | pc | T5\cl1218_autobot_dev_scene_groups
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | 241 | /home/thsxw/cl131/formal_s20261007/cache_v2/HEADER.json
READ | 241 | /home/thsxw/cl131/formal_s20261007/cache_v2/WINDOWS.jsonl
READ | 241 | /home/thsxw/cl131/formal_s20261007/cache_v2/w/*
READ | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features/eval_windows.csv
READ | 241 | /mnt/evo/thsxw/cl436_a_dev35_02/inputs/census/stage0/windows.jsonl
```

```claims
C01 | sha | T5\cl1216_wf_issuer_metadata\OWNER_SCOPES_1216_1218.txt | 167934cfa5516c8a5a842b1d748afb0460b8bd2563e73f8998346eec72bed927
C02 | sha | T5\cl1213_autobot_complexity_dev_plan\REVISED_CL1213_AUTOBOT_COMPLEXITY_STEP3_r3.md | 29a25b304dbb56cc8773477ef49fae35cf2c2fc44a823d44a8cdd44dd7993ba5
C03 | sha | T5\cl1209_autobot_complexity_inventory\INVENTORY_CL1209_AUTOBOT_COMPLEXITY_r2.md | 70f3b9b27bf81648b4ad49cc8d1e262e42b9431006372c84f83bbd38dfc23836
C04 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C05 | sha | T5\cl156_policy_stage_registration\REPORT_CL156.md | 771d7d1c535dd9fa5541b7853a4358a3619a1e57f1aa157173c1b8268af5573e
C06 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C07 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C08 | sha | T5\cl436_womd_reader_implementation\code\womdr\census.py | aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7
C09 | sha | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C10 | sha | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C11 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C12 | exec | T5\cl1218_autobot_dev_scene_groups\inputs.sh | 7a73f5f258e7443a6d7c9457ef2985409e4197fc185b85a637d4dc7303bf5a99
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
