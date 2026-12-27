# CL1218 | 开发集既有分数计算入口 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: run T5\cl1218_autobot_dev_scene_groups\dev_groups.py

科研（9） · 2026-12-14 22:15 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

本机 CPU 一次分析。使用现有开发分数 C06–C09、锁定输入 C03 及原主程序 C04，执行 C10。依 C01、C02 锁定三档、两种方向、单位、支持度、层级重抽和解释。C05 是总体回对的依据。断言失败停查，不删旧件。无服务器任务、无真值、无另两集逐场景结果，输出本目录 dev_groups.json 和本机控制台记录 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][N01]。

```access
READ | pc | T5\cl1218_autobot_dev_scene_groups
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\9008_10.4.42.241\stdout.txt
READ | pc | T5\cl224_policy_label_variants\v1_2\code\inputs\stat_inference.py
READ | pc | T5\cl894_preread_resolution_check\exec\preread_resolution.py
READ | pc | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261006.csv
READ | pc | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261007.csv
READ | pc | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261008.csv
READ | pc | T5\cl259_direction_prior_selection_controls\results\real\out\SUMMARY.json
WRITE | pc | T5\cl1218_autobot_dev_scene_groups\dev_groups.json
WRITE | pc | T5\cl1218_autobot_dev_scene_groups\run.txt
```

```claims
C01 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C02 | sha | T5\cl1218_autobot_dev_scene_groups\CLAIMS_LOCK_CL1218_DEV_GROUPS.txt | 6b7d891c1e3d7ee5b76847166bf9fec023a2affcd175cf4a9412fc04db346f43
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9008_10.4.42.241\stdout.txt | 81df57e03ddbc089b5c5a7cb581357d8a32fbe5034a39dabe7827d350b2a1852
C04 | sha | T5\cl224_policy_label_variants\v1_2\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C05 | sha | T5\cl894_preread_resolution_check\exec\preread_resolution.py | 55805c2e72b11ce01a4cd48d49d7e6536678b6dd542b378eda09fbe77eb11e5d
C06 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261006.csv | c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15
C07 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261007.csv | a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025
C08 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261008.csv | 9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5
C09 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\SUMMARY.json | 937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b
C10 | exec | T5\cl1218_autobot_dev_scene_groups\dev_groups.py | a230ca8f110837de19d22977dbd669c639bda0a749ce12e72e64df4638b5ed01
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
