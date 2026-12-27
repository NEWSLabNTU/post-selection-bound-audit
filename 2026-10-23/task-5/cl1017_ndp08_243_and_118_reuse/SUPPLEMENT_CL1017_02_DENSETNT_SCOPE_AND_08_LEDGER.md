# 补充 CL1017-02：DenseTNT/NDPNet 噪声后移到主线读数之后；撤回 139 准备与 118 的 DenseTNT 测试；DenseTNT 08 主账本放 133 GPU0；合同 r3 起草 [C01]

Tier 2 - 判错的代价是 08 主账本写错权重或输入要整份重算（06、07 实测 20–28 小时），或合同 r3 把噪声又挂回主线读数；恢复途径：摘要逐项核，失败停下不重跑；r3 冻结前还有统筹把关与跨族复审 [N01]。
Action: launch [C02]

写于 2026-12-11 19:28，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211_CORR01.md` 的会话 [C03]（「NDPNet 和 DenseTNT 训练准备（2）」）。

**负责人 18:55 原话：“都同意，尽快安排”** [C04]。所同意的是快照里列的三条；其中“删大幅度曲线”已由 19:27 的补充说明改为“保留、后移” [C15]。

SUPERSEDED-OK SERVER_WORK_TO_1229_20261211.md 更正件 CORR01 只更正首小时共卡那一句，本件引用的 S2、S4、S5 行未变 [N01]

## 1 撤回与保留

- **撤回：**
  - `DISPATCH_CL1017_DENSETNT_139_PREP.md` 整份 [C05]；
  - `SUPPLEMENT_CL1017_CL993_TASK3_REPLACED.md` 的第 2 节，即 118 上的 DenseTNT 零幅重现与测速 [C06]。
  已经开始的部署或测试就地停下，记录做到哪一步；已写的目录不删，交付里列出路径 [N01]。
- **保留：** 同一份补充的第 1 节，即停掉 118 上 NDPNet 工时实测的等待程序 [C06]。

## 2 范围与先后（写进合同 r3）

负责人 19:27 补充说明：噪声与三条大幅度曲线都不删，只调整先后，“先把论文主线，结论主句给做好，再补充辅助实验” [C15]。本节以此为准，取代本件早先字节里“删掉曲线”“来不及就不做”两句 [N01]。

1. **每颗一次的真值读取只读主账本上的读数：** W4（E2）、W2（E3）、真值安慰剂 E9，以及合同里同属主账本、不需要噪声产物的读数。不等任何噪声产物。理由是合同 E9 行写明“无新前向” [C07]。
2. **噪声照做，排在主线读数之后：**
   - 先做 0.1 m 读法子集（N1、N1b、N2），再做 0.3、1.0、3.0 m 三条曲线；
   - 时机是各模型主线读数的生产不再占卡之后，有卡就做；
   - 噪声的读数在之后另开读取，每颗一次，计入访问记录；
   - N2 不含 O，照登记第 55 行 [C08]。
3. 合同 r2 K1 行写的“负责人要求”，依据是负责人 11-28 的原话“MTR 及后续模型含第二轮与噪声对照：同意” [C09]。这一条仍然有效；变的只是先后与读取次数，以 18:55 与 19:27 的裁定为准 [C04][C15]。第二轮（round two）不受影响 [N01]。

## 3 DenseTNT 08 主账本（133 GPU0）

- **开跑条件（全部满足才开跑）：**
  - DenseTNT 08 在 118 GPU0 训完，完训回执写着 30 轮（你清单的 S2）[C10]；
  - 133 GPU0 上 MTR WOMD 06 证书的计算已经结束（MTR 线负责，不归你管）；
  - 133 盘的可用字节够放一份主账本，按 07 账本目录大小算 [C10]。
- **做法：**
  - 终态权重与完训回执从 118 拷到 133 的新目录（S4），两端摘要一致；
  - 照 07 主账本单跑的做法（派发 [C11]、交付 [C12]）跑 08，入口、环境、窗口表与 06、07 相同，只换种子、权重和输出目录；
  - 脱离会话启动一次；看到首段进度后放开等待，之后约每 60 分钟只读一次，直到退出记录与回读。
- **失败：** 不重跑，停下报告日志尾、退出码、已提交窗数 [N01]。
- **放行：** 发出本件即是放行。负责人 18:55 同意“DenseTNT 08 主账本照原计划放 133 GPU0” [C04]。

## 4 合同 r3 起草（交统筹把关）

照你清单 A1 行 [C13] 起草 r3。内容是 A1 原列的四项，即并入 E8 三颗、K2 逐条对应、S5 = 5、S6 = 6，再加上第 2 节的四条。写成可冻结的文本：

- 每处改动列出 r2 原文行与新文本；
- 读取器 R1 的改动只写规格，不写代码。

交上来后由我把关，再送跨族复审，然后冻结 [N01]。

## 5 交付（交付后停下）

写在 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\` 下：

- 撤回时各项做到哪一步；
- 08 账本的开跑条件读数、摘要、开跑时刻与首段进度（若已开跑）；
- r3 草稿。

交付末尾附 claims 块，并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下。检查纪律 v4 照旧 [C14]。

**禁止：** 本件范围内跑任何噪声前向（噪声生产另派）；读标签；碰 133 上 MTR 的运行与文件；碰他人进程；用 sudo [N01]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1016_cl1005_dev_gate_and_ndp08_placement\GATE_CL1016_CL1005_DEV_AND_NDP08.md | c4fb617332fc8c35a346ad41b247185e216ef1f793549e20c6d990629d62dd0e
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_133_DENSE07_CONCURRENCY_TRIAL.md | 9ca7af84524abe2ede50159b22b8c894c98b94b87e242fe39d40668569b93232
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211_CORR01.md | 1983555a20a59bf6d2c48382dfeaeeaaaadfca86831aa64133ecb01d7c6d7b46
C04 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
C05 | sha | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_DENSETNT_139_PREP.md | 30ee6671910971f1f7ff7b927988695d6bba1df79bd97316ef8d764c96652ee4
C06 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_CL993_TASK3_REPLACED.md | 15be8f4b7555bd6b583a03cdd7bf2ccec8864bddf51915c4924338488660d5d4
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 60 | contains "Truth-residual placebo"
C08 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "原生、全部合法删除、全部合法替换"
C09 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 12 | contains "MTR 及后续模型含第二轮与噪声对照：同意"
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | ce4c95e2d0eae0f8ec852ac109344eaf1d2402cfa4f03d9da36e1474126a9924
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_133_DENSE07_CONCURRENCY_TRIAL.md | 9ca7af84524abe2ede50159b22b8c894c98b94b87e242fe39d40668569b93232
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\DELIVERY_DENSE07_PREP_20261207.md | 452d3e6b08aac30af623035190339d2b73726a081593725b9fc4bd6a77253de9
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 70 | contains "A1 分析合同 r2 → r3"
C15 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C14 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | coordinator's supplement applying the owner's 18:55 rulings on DenseTNT/NDPNet noise scope and card placement
```
