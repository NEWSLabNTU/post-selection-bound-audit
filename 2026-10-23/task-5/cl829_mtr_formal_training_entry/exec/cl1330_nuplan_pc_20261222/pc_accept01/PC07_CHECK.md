# MTR nuPlan 07 · 118 GPU1 无标签核对候选 [C03][C07][C08][C12][C13]
Tier 3 - 仅核本机候选与既有合成结果。准入和生产分别待批。[C11][C12][C13][N01]
Action: none
Kind: supplement

**拟核准的最小范围仅为七个核对作业、四组比较。** 限 118 原 GPU1、RTX 4090、种子 20261007 第 40 轮、原软件栈和固定开发窗口。须按 C07、C08 的顺序和摘要点名程序、作业、环境与一次执行权限，并逐作业核准新增显存。补充第 15–38 行指定设备和前置核对，原放行第 22–34 行仅放 06 生产，要求 07 另做 K5 至 K8。检查作业代码不索取生产票，本身不授予执行权。生产另审。[C03][C07][C08][C09][C11][C12][C13][N01]

- 按 C03 第 296–314 行核对 GPU1 编号、UUID、型号与实时可用显存。可用量须覆盖本作业全部并行进程的额外需求，包括上下文和框架外分配，另计尚未兑现的并行承诺，已占用量不重复扣。同卡已有其他进程不单独否决。保留原存储检查。程序在启动工作进程前查询一次，无自动重发。[C03][C04][C11][N01]
- C04 第 2–8 行将作业摘要逐一对应到 06 同型历史记录，C10 列原证摘要。各进程历史预留峰值之和无法给出设备同一时刻的完整增量。C15 第 1–7 行均有 `signed_increment=UNSET HOLD`。C01 第 47 行仅以人为偏移构造边界样例，不得作为现场预算。现时资源、逐作业预算与权限未核准。[C01][C04][C10][C11][C15][N01]

**原合成可核范围。** C14 是事先记录的程序清单。C01 第 29 行替代查询，第 91–92 行替代两处账本数据来源。模拟恰好足量、少一单位、编号不符和查询失败，核对七项配置摘要。按 C08 将正式与证书、置换、批量变化分别送入原比较函数，再对单独、首位、末位的原生动作作三路比较。C15 第 8–11 行的前三组各 32 窗、18832 动作，K7 为 2915 窗。第 12 行记录超线、检查点和模拟未来字段异常的识别。未来字段仅模拟判定输入，未跑模型。第 13–14 行明确仅合成且正常退出。沿用原件，未重跑、未接站，未测真实设备、输入或分片读回。[C01][C02][C03][C05][C06][C07][C08][C14][C15][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\synthetic07.py | 39c09e19f0250203f64360b7aac39d2d3dc0fe47e902656a962baa08d1add812
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\PLAN.txt | 5845c9fb6b27fdf8c1ed17e8a9fcebc61505321bb4b3a6c48c6a1f7186428d1c
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\increment07.tsv | 0afce870c5010423e5a3c78cf92a09dccdaa145a061d624b3e54a01303c11558
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\tools\judge07.py | c0620b9be9a33968ce01684b90b6f9a99a4bd0995774dc55d034d8b48cdba889
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\ORDER.txt | 600a182cb6385ab4bbbd7cff81a892a32474edea7d7886eacc98b05ded4ec05a
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\PAIRS.txt | f29fb3058f7e4c4e5a2edb3352efe999b12381bcf174cc81808ea931ce661fa7
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\SHA256SUMS | 47ea1e2f467fd85c98745e4e8e2fa42b9faa759a9bf1d506181be66d47b54b72
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\INDEX07.sha256 | 9b6402339ea806a81300358c37f8162a7c21550789818a010efda8619f2f9c20
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\BOUNDARY_07.txt | ca01b22bc35892bf20a74fd83709262b52bdb9ee27780475616784b7c68efab1
C12 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4
C13 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_S06_PRODUCTION.md | 5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\PRE_07.sha256 | fda7c930f30cb0ef2f18427e9646d6a815817bfea69801db9a0cc805ff336061
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\RUN_07.txt | 913433c4adc8c2972de40907aa5849fbdd0e174cea2d3838d219ac6c6a0cd5e9
N01 | nocode | Local synthetic scope, interpretation, limits and proposed decisions. No execution authority.
```
