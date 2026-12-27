# CL1280 | 从已存动作距离补两种均值 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: run T5\cl1280_environment_evidence\means80.py

科研（9） · 2026-12-15 16:28 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

按负责人第七项，限定 CL1244 已保存的派生距离。原程序第 107–120 行用每侧全概率首最大，计算两条首选轨迹前 30 帧逐帧欧氏距离的毫米均值 mean_mm。沿用原分母和同机跨机分列。06 汇总在 241，07、08 在 139。原协议只回传汇总。[C01][C02][C03][C04][C05][C06][C07][C08][C11][C12]

只读、单线程低优先级、禁用 GPU。每机调用一次 C13。使用原 top44 的通道，逐机核旧清单与回执中的派生件，不读预测分片。按动作求平均，按窗序先求窗内最大再求窗均值。各来源数、变更计数和峰值与原表逐项核对，独立核每窗只属一个来源，输出必须与全覆盖原表一致，否则停报。仅在 PC 保存小表和执行记录，不在服务器写件，不前向、不评分，不触及 118 或 7b 项目。[C01][C02][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14]

```access
READ | pc | T5\cl1244_mtr_womd_formal_single_compare
READ | pc | T5\cl1278_cross_environment_review
READ | pc | T5\cl1280_environment_evidence
WRITE | pc | T5\cl1280_environment_evidence\*
READ | 241 | /home/thsxw/cl1244_mtr_pair_v1
READ | 139 | /home/thsxw/cl1244_mtr_pair_v1
```

```claims
C01 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 5fa96751b8e1fe8e11470b76f252dc986aad0304927d351e35d06057f8fd4648
C02 | sha | T5\cl1244_mtr_womd_formal_single_compare\PLAN_CL1244_TOP_BREAKDOWN_r2.md | 9ffafa940b888f151564aebb3f8fd576bbb3071e5c22f7f4b7d2628a1ba1b0ab
C03 | sha | T5\cl1244_mtr_womd_formal_single_compare\CLAIMS_PLAN_CL1244_TOP_BREAKDOWN_r2.txt | 3bec3183300d04e9e441fa4179ddf77ac70e92f2593d1dd1b3b443ac8d082d2e
C04 | sha | T5\cl1244_mtr_womd_formal_single_compare\top44.py | 541898e008fcfea8a95db851ac8544e3601b99dae6eaceaa107cb73468c2ec93
C05 | sha | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C06 | sha | T5\cl1244_mtr_womd_formal_single_compare\summary44.py | 02f4e2cb865b06ab957019072d0dd7b27ac917cd0ce525707039dbc49d9ee63e
C07 | sha | T5\cl1244_mtr_womd_formal_single_compare\RECEIPT_CL1244_139.txt | 17af5ebb59613dda42ecd2698fe64ca2bfed08542b8b098fcbe71aecb4beb14f
C08 | sha | T5\cl1244_mtr_womd_formal_single_compare\RECEIPT_CL1244_241.txt | 32ed9bcbf3663a39bb575d72847d22af6c140b97bec4679e7c48cc773ca4c6b9
C09 | sha | T5\cl1244_mtr_womd_formal_single_compare\deployment_139.txt | 45cb3872ac4931af2aca10009cbd4ad7ccdbbe8bc64041051813c26eb9aeda02
C10 | sha | T5\cl1244_mtr_womd_formal_single_compare\deployment_241.txt | 411e126c8e3dd4c56d574942b8978dae7e2ecdb20ddb639d6518aea98ce6afb2
C11 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C12 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_ALL.tsv | 9af205d74c308344a8eae805c8fdf3b068aaf63900176596ded6521e75c6da45
C13 | exec | T5\cl1280_environment_evidence\means80.py | 962074506d4e0006a957ff9c52437276741523a392e2c15c726aea5d082990ea
C14 | plan | CL1280.mean_mm.matched_counts_per_source_cpu_only_no_host_writes_or_forwards
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
