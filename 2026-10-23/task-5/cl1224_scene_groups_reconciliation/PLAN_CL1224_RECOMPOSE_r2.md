# CL1224 | 开发集逐级等权复现与机会分解 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: run T5\cl1224_scene_groups_reconciliation\recompose_r2.py

科研（9） · 2026-12-14 23:11 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

本机开发汇总核对。来源为 C01 至 C12。C13 从 C10 按源码取出 fsum_mean 和 agg3，仅执行这两个原有纯函数 [C10][C13][C14]。读取 C03 的开发输入字段、C04–C06 中既有开发总收益及 C07、C09 汇总。三档分别对本档保留集合计算均值和机会分解。复现总值时改回全体权重，对每档以档外贡献为零的向量调用原函数，再合计，逐种子和总体与原主表比较。比较容差沿用 C01。仅输出分档汇总 [C13][C14]。不改定义、无新抽样、无远程执行，不接入其他集合或原始观测。程序及其输入路径由本计划的绑定块给出 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][N01]。

```access
READ | pc | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md
READ | pc | T5\cl1218_autobot_dev_scene_groups\CLAIMS_LOCK_CL1218_DEV_GROUPS.txt
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\9008_10.4.42.241\stdout.txt
READ | pc | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261006.csv
READ | pc | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261007.csv
READ | pc | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261008.csv
READ | pc | T5\cl259_direction_prior_selection_controls\results\real\out\SUMMARY.json
READ | pc | T5\cl1218_autobot_dev_scene_groups\dev_groups.py
READ | pc | T5\cl1218_autobot_dev_scene_groups\dev_groups.json
READ | pc | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py
READ | pc | T5\cl224_policy_label_variants\v1_2\code\cl162\report.py
READ | pc | T5\cl1218_autobot_dev_scene_groups\REPORT_CL1218_DEV.md
READ | pc | T5\cl1224_scene_groups_reconciliation\recompose_r2.py
READ | pc | T5\cl1224_scene_groups_reconciliation\PLAN_CL1224_RECOMPOSE_r2.md
WRITE | pc | T5\cl1224_scene_groups_reconciliation\RECONCILED_CL1224.txt
```

```claims
C01 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C02 | sha | T5\cl1218_autobot_dev_scene_groups\CLAIMS_LOCK_CL1218_DEV_GROUPS.txt | 6b7d891c1e3d7ee5b76847166bf9fec023a2affcd175cf4a9412fc04db346f43
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9008_10.4.42.241\stdout.txt | 81df57e03ddbc089b5c5a7cb581357d8a32fbe5034a39dabe7827d350b2a1852
C04 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261006.csv | c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15
C05 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261007.csv | a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025
C06 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261008.csv | 9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5
C07 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\SUMMARY.json | 937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b
C08 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.py | a230ca8f110837de19d22977dbd669c639bda0a749ce12e72e64df4638b5ed01
C09 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.json | 9034d5637fb7ae53d6afc63ab88db27bba551b6df0b42f90ff4269009ff8dffb
C10 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60
C11 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C12 | sha | T5\cl1218_autobot_dev_scene_groups\REPORT_CL1218_DEV.md | f3124cdd9a105b9920cb3c405f8ed172debf42e46293e848eb16b6be07ad7f08
C13 | exec | T5\cl1224_scene_groups_reconciliation\recompose_r2.py | 18991ad974207a5127e20fe5b6bab65a5bf17265e7a69439eef5b8b77fd402ed
C14 | plan | CL1224.replay-original-agg3.aggregate-only
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
