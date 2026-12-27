# MTR nuPlan 开发集种子 07 的 K7 停止与定位

Tier 3 - 若把内部退出误读为通过，会破坏原数值核对。仅解释已有核对及随后获准的汇总〔[C01][C02][C11]–[C14]〕。
Action: none
Kind: supplement

**处置。** MT07NU118_20261222_A01 保持异常中止。原始作业退出成功，比较程序留下结果后外层按全查询最大距离检查拒绝。S005 的外层退出码为 1。不得凭内部 done 继续余项或生产〔[C01] 19–21 [C02] 169–216 [C10][C11][C17]〕。独立行政诊断仅返回原比较文件指定字段，未开放窗口、评分或新前向〔[C12]–[C16][C18][C19]〕。

**实测。** 固定同窗原生输入，分别单独计算、排在自然批首位、轮转到批末位。每窗比较 64 路、前 30 帧平面欧氏距离的最大值〔[C03] 40–74、97–109 [C05]–[C07]〕。

| 比较 | 窗数 | 超 0.1 mm [N01] | 超 1 mm | 最大差 mm |
|---|---:|---:|---:|---:|
| 单条与自然批首位 | 2915 | 11 | 1 | 5.83565667503709 〔[C20][C14]–[C16]〕 |
| 单条与轮转批末位 | 2915 | 11 | 1 | 5.83565667503709 〔[C20][C14]–[C16]〕 |
| 自然批首位与轮转批末位 | 2915 | 0 | 0 | 0 〔[C03][C14]–[C16]〕 |

原比较使用同形状、同类型的数值相等判断。两种成批位置下，每窗各字段都相等，故前两行命中相同窗口，不重复累计。这里不作逐字节一致的断言〔[C03] 44–47、97–109 [C14]–[C16]〕。首选索引、保留顺序和保留集合均未变〔[C14]–[C16]〕。

**定位推导。** 实际选出轨迹与原查询编号在适配器内逐项比对。保留轨迹单坐标绝对差的最大值为 0.06628036499023438 mm，由平面距离公式得保留轨迹同帧差上界 0.09373459108822833 mm〔[C21][C22][C05][C06] 83–102 [C14]–[C16]〕。所以越过查因线的差都在保留六路以外。该定位没有改变对全部查询的原判据〔[C01][C03][C04][C06][C08][C09][C16]〕。

**尚未确定。** 观测能区分本次单条与成批、成批内这两种位置，不能锁定具体算子、批长效应或其他批内样本的作用，也不能外推到全部编辑动作〔[C03][C07][C14]–[C16]〕。概率逐项最大绝对差为 0.000004947185516357422〔[C23][C14][C16]〕。原全模态加权项不另行归一，首选和保留编号相同仍不足以证明加权误差相同〔[C06] 98–102 [C08] 54 [C09][C14]–[C16]〕。待查超线位置、概率质量及对加权量的影响，执行权另计〔[C01][C12][C18][C19]〕。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\MTR07_DEV_CHECK_A01_r2.md | 4be8622918b785073b5d5c4c6e38ca20a7997949f3b60ad0272d484a0737a3b5
C02 | sha | T5\cl1330_keyan10\mt\nuplan07_case\case07.py | 894f4ecff6c050a9ff1b861c11d79e986cbbf74b92302df26f9aef7c06ac9f71
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 686611e57ed7168b177ff736f152e0ba97e05a42be0717f327ffd8dadc924846
C05 | sha | T5\cl1330_keyan10\mt\nuplan07_case\CASE.json | 963dac90cc47953f794adb5d5e970e34bd499da5daca29e4f515ace5cfa28fd9
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived\mtr_adapter_tp.py | 6580fd95caaf7f216aa2072adae5050527f32f97f0fe9aa6505487ef7aab094d
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C08 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C09 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S004.txt | bd8d963a2160b3aae7eac31cc365e72ad622963c7e03a613c255a132abeaeb43
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S005.txt | 767ea1a5041dd7500ac83a8d732f0e13be0b5d6eaa53e3ab27e47c38a2454bc0
C12 | sha | T5\cl_mainline_operations_20261222\MT07_DIAG_01_DIRECTIVE.txt | 157a27b8f959e194b044a6e6f4cec2ece12c5013d28dfb0fdd6b7f759d58df64
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_DIAG_K7_01_request.txt | 8409f4a33707303dc35185a764ab06be05d9fb507e165adac425f216278e4fc2
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_DIAG_K7_01.txt | 6f5ec7117a90db0ba6ef59151d4c05d5a542d0d5e9bd872fc0182f380c399ec0
C15 | sha | T5\cl_mainline_operations_20261222\audit_k7_diag01.py | 26b2c880ad19ac4f4d07a781d11c4dea4b563ebd5fd2c618128f3c95329ff2c1
C16 | sha | T5\cl_mainline_operations_20261222\records\audit_k7_diag01.txt | 64d4f0730cdbab0521ef47b266d9e18071688c9a7277bb3ec22b53d1ae6a6ff1
C17 | sha | T5\cl1330_keyan10\mt\nuplan07_case\CASE07.pyz | 4f9c5584420ee08bfed1e82c0b19a0e7ffc4dbe3f938a75b9b33198e96b13d95
C18 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C19 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C20 | value | T5\cl_mainline_operations_20261222\records\audit_k7_diag01.txt | 3 | max_mm (\d+\.\d+) | 5.83565667503709 | exact | single
C21 | value | T5\cl_mainline_operations_20261222\records\audit_k7_diag01.txt | 5 | kept coordinate max mm (\d+\.\d+) | 0.06628036499023438 | exact | single
C22 | value | T5\cl_mainline_operations_20261222\records\audit_k7_diag01.txt | 5 | Euclidean bound mm (\d+\.\d+) | 0.09373459108822833 | exact | single
C23 | value | T5\cl_mainline_operations_20261222\records\audit_k7_diag01.txt | 7 | probability (\d+\.\d+)e-06 | 0.000004947185516357422 | exact | single | 0.000001
N01 | nonvalue | 0.1 | 原查因阈值，见原单与比较器
```
