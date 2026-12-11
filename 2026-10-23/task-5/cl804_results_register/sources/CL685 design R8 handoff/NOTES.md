# CL804 第 1 步：CL685 design R8 handoff 会话的结果源清单

级别 1 - 写错的代价是登记表指向错的数或漏掉本会话算出的派生量；恢复途径是登记表可随时补行重建，下面每一行都能由脚本重读。
Action: none
写于 2026-11-30 15:15，CL685 design R8 handoff 会话（由交接 CL685 开出，负责 MTR 设计页 r8、r9，方向读法问询，Wayformer 修订 02 草稿 r1–r3，植入信号对照问询 CL700–CL703；之后交给 CL705 交接的新会话）。会话名由负责人 11-30 15:15 给定，目录名照用。依据：第 1 步 r2 [C01]。

## 1 列了什么

本会话没有负责任何一条在 AutoBot、nuPlan、开发集上产生结果的实验线。列进 CSV [C02] 的 8 行，都是我自己写脚本、从 AutoBot 策略阶段报告 [C03] 的已存数值再算出的派生描述量，并在把关记录或设计页里用过：

- CL693：四个登记策略逐种子的已实现收益名义带，12 条里上端达到 Δ 的条数（1 行）。脚本 [C04] 读报告里四个策略各自的带行，逐条与报告里的 Δ 比较；输出 [C05]。用在 Wayformer 修订 02 的复审把关记录 [C06]，后来进了植入信号问询包。
- CL686：四个预登记机制量（θ1–θ4）三系统平均带的半宽（4 行），以及 12 条逐种子带里最窄、最宽的半宽和最宽与 Δ 之比（3 行）。脚本 [C07] 按报告 A.3 表的三系统平均值逐位相等定位到各自的表行（θ1、θ2 在删除策略表，θ3、θ4 在替换策略表），半宽 = (上端 − 下端) / 2；输出 [C08]。用在设计页 r8 作为带半宽先验 [C09]。

本轮我把三个脚本都在当前源文件上重跑了一遍，输出与已存的那份逐字节相同（u_bands、theta_bands、sign_probs 三者）。

- 这 8 行的 gate_ref [C02]：CL693 那行是我写的复审把关记录 [C06]；CL686 那 7 行没有单独的把关记录，写的是用到它们的设计页 r8 [C09]，它只过了提交检查，没有第二方核过。第 2 步若要求 gate_ref 必须是把关记录，这 7 行请标为问题，不要替我改。
- nature 都写 descriptive，registration_ref 都写 none [C02]：名义带本身是登记 P7 规定要报的 [C11]，半宽与“达到 Δ 的条数”不是登记的量。

## 2 没有列的，及原因

- 策略阶段报告里的原始数（各策略逐种子与三系统平均的已实现收益、带、θ 点值）：由产出与把关那份报告的会话列，本会话只是读者。
- 方向读法问询里算的符号概率（sign_probs 输出 [C10] 的前七行）：它们是在正态近似下对“另一个模型会给出什么符号”的预测，不是 AutoBot 开发集上的结果。
- 同一输出最后一行的 θ1 跨种子标准差（1.165）与三种子均值的标准误（0.673）：只出现在输出文件、我的回复与台账里，没有进任何报告或把关记录，按第 1 节范围不列。
- 植入信号问询包 r7 第 4 节表里的逐种子已实现收益半宽：那张表由打包脚本直接从策略阶段报告生成，只存在于问询包里，没有独立的输出文件；它们是报告里带端点的简单换算，产出报告的会话列了带，第 2 步需要时可从那里算。
- MTR 开发集账本体积估计（ledger_volume）：工程读数，且属于 MTR。
- MTR 输入先建一批的候选段计数：属于 MTR，把关记录也不是本会话写的。

## 3 拿不准的

- 无。上面没列的几项都是按范围或按性质排除，不是因为拿不准数值。

```claims
C01 | sha | T5\cl804_results_register\INSTRUCTION_STEP1_RESULT_SOURCES_r2.md | a25576ba8d24dda8609d989df0f2b44b2d0ca1e1dc3c84be0458bbaceda3a6ea
C02 | sha | T5\cl804_results_register\sources\CL685 design R8 handoff\RESULT_SOURCES.csv | 0d52112a01c24c2071f002567d3fb4f195a605fbee23bdceecd5c06afaccf817
C03 | sha | T5\cl231_policy_stage_real_run\REPORT_CL231.md | acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f
C04 | sha | T5\cl693_wayformer_amendment_02_draft\u_bands_cl693.py | b7fc9175acda03bb2052e674321d06203605815e27cd363b0c74eb7e2f084bae
C05 | sha | T5\cl693_wayformer_amendment_02_draft\u_bands_cl693_run1.txt | 3cb19816f63457ab1ecb8e33fe9be4452bd3509459b67f970f480663ebc42513
C06 | sha | T5\cl693_wayformer_amendment_02_draft\GATE_CL693_CODEX_REVIEW_r2.md | 837e76426735d6ec0c436db6a39f2734f848690e559f90490f63a187201ff470
C07 | sha | T5\cl686_design_r8\theta_bands_cl686.py | 0e505991a485b1a6557d5effe03189736d378092f4e566ef60ffd8a3ecc929ea
C08 | sha | T5\cl686_design_r8\theta_bands_cl686_run2.txt | aaf3386d1115db6288f15563de36b45761313eae07f46b700e1f5502aefc474e
C09 | sha | T5\cl686_design_r8\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r8.md | 610f71556b4cec93a4471e2b6eab6ab6dddade9bd726d3c493aa291402f68460
C10 | sha | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | b41597fd7231f817e89e6fdd6a634ddb59f160b33450c7b6952d3afd1bcfc282
C11 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 176 | contains "名义的重抽带（登记的城市分层日级学生化重抽"
```
