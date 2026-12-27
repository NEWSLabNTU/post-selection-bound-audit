# CL1244 | 按两侧首选序号是否相同解读两个距离量 [N01]
Tier 2 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: run T5\cl1244_mtr_womd_formal_single_compare\top44.py

科研（9） · 2026-12-15 02:31 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

仅拆开上报同一比较的既有逐动作距离，防止将不同首选之间的距离误记成同编号数值差 [C01][C05][C07][C10]。服从原比较范围和原分组，附表不改变主表、分母或动作。无需评估、前向或 GPU [C01][C05][C06][C07][C08][N01]。

在各机独立退出及回读成功后，先核部署清单内的运行环境，再按本轮回执逐件核派生动作表和格式文件的 SHA256。139 已有回执，241 等本机收齐；没有对应完成回执就不做该机。仅读本轮派生文件，按种子、来源、首选序号是否改变，报告两组各自的动作数和同口径分位及最大值 [C01][C06][C10]。与原分层汇总核回，各组不符即停。只在 PC 写汇总与回执，服务器标准输入执行，CPU 低优先级，不写服务器，不读原分片。无额外算力开支 [C01][C02][C03][C04][C05][C06][C07][C08][C09][N01]。

```access
READ | pc | T5\cl1244_mtr_womd_formal_single_compare
WRITE | pc | T5\cl1244_mtr_womd_formal_single_compare\*
READ | 241 | /home/thsxw/cl1244_mtr_pair_v1
READ | 139 | /home/thsxw/cl1244_mtr_pair_v1
```

```claims
C01 | exec | T5\cl1244_mtr_womd_formal_single_compare\top44.py | 541898e008fcfea8a95db851ac8544e3601b99dae6eaceaa107cb73468c2ec93
C02 | sha | T5\cl1244_mtr_womd_formal_single_compare\collect44.py | a3a9e50a7f36d4f92efe90d3f6a5ccf6dd5bb7af6226bd80ac387fdf975f675c
C03 | sha | T5\cl1244_mtr_womd_formal_single_compare\deployment_241.txt | 411e126c8e3dd4c56d574942b8978dae7e2ecdb20ddb639d6518aea98ce6afb2
C04 | sha | T5\cl1244_mtr_womd_formal_single_compare\deployment_139.txt | 45cb3872ac4931af2aca10009cbd4ad7ccdbbe8bc64041051813c26eb9aeda02
C05 | sha | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C06 | sha | T5\cl1244_mtr_womd_formal_single_compare\summary44.py | 02f4e2cb865b06ab957019072d0dd7b27ac917cd0ce525707039dbc49d9ee63e
C07 | sha | T5\cl1244_mtr_womd_formal_single_compare\PLAN_CL1244_EXISTING_PAIRS.md | 9ba15dd2463b666e7a1d4c0f866fd5e0027729661aa39372bf3666690755d2b0
C08 | sha | T5\cl1244_mtr_womd_formal_single_compare\CLAIMS_PLAN_CL1244_EXISTING_PAIRS.txt | 4f66fb0ee64a1611c9824748ebdb7045fd4557a5b218ee56f256940a912c24d6
C09 | sha | T5\cl1244_mtr_womd_formal_single_compare\RECEIPT_CL1244_139.txt | 17af5ebb59613dda42ecd2698fe64ca2bfed08542b8b098fcbe71aecb4beb14f
C10 | plan | CL1244.top_index_partition.reconcile_counts_max30_mean30
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
