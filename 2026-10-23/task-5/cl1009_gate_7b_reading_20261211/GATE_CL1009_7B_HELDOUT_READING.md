# 把关记录 CL1009：留出线 7b 对留出集登记汇总的解读（AutoBot，nuPlan 留出录制）[C01]

Tier 1 - 判错的代价是论文按错的读法写留出集主结果，或主线句沿用留出集不支持的措辞；恢复途径：汇总在本机、带摘要，解读可重做，不涉及再读标签 [N01]。
Action: none
写于 2026-12-11 14:20，会话「科研（6）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

## 1 核对表

| 项 | 原件 | 结果 |
|---|---|---|
| 解读件摘要与回执 | 解读件 [C01]，回执 RESULT: PASS | 一致 [N01] |
| 27 个取回文件的摘要 | 摘要清单第二版 [C02]，我用 Claude Science 在 summaries 目录下逐个重算 | 27 个相符，0 个不符 [N01] |
| 主终点 N6 − C-med | 对照表 [C03]，我的脚本读出 | 三系统 +2.530；逐系统 +1.587、+2.866、+3.136；两条带与解读件一致；等于三个系统的算术平均 [N01] |
| 关键次要终点 S − N6 | 同上 | 三系统 +3.794；逐系统 +5.001、+4.545、+1.837；零在两条带下方，Δ 在两条带内，点值大于 Δ [N01] |
| S − C-med 等于前两项之和 | 同上 | 四行的差都在 1e-15 以内 [N01] |
| 登记的读法 | 留出登记 v1.0 第 3.1、4.1、4.4 节 [C04] | 主终点：超过 0，未超过 Δ；关键次要终点：超过 0，点值超过 Δ，带不能把它与 Δ 分开 [N01] |
| 补充分析三系统带的缺陷 | 补充件 b [C05]，我的脚本 | 三系统行的带端点等于三个系统带端点的算术平均，属实；逐系统的带可用 [N01] |
| minADE@6 下的 N6 − C-med | 同上 | 逐系统 −2.381、−2.252、−1.580，三个系统的两条带都在零以下；S − N6 逐系统 +2.995、+3.271、+1.660，两条带都在零以上 [N01] |
| 上一项的构造 | 补充分析计划第 3 节 (b) [C06]；代码 join_supp.py 第 113 行起 | 把按 Top-1 拟合的同一平移施加到全部六个模态，是计划自己的构造选择，不是登记定义 [N01] |
| 投影—符号 L（留出集） | 补充件 c [C07] | 逐系统 0.918、0.914、0.915，均值 0.916 [N01] |
| 同一量在开发集 | CL490 结果 [C08]，我的脚本读出 | 逐颗 0.922、0.919、0.913，均值 0.918；解读件标未核的这一项至此已核 [N01] |
| 留出集 L 的身份 | 负责人 12-07 13:03 的安排 [C09]；附录 v0.10 第 5 节 S2 [C10] | 按负责人的安排是描述性补充分析；附录要求的登记修订没有做，K、p、切换拆分与供体对照在留出集上没有算 [N01] |

## 2 结论

- 解读件的数值、带与情形判定经我独立重算一致，接受 [N01]。
- 7b 提的两点都成立：补充分析三系统带不可引用，不重读；主结果的范围是三秒 Top-1 ADE [N01]。
- 统筹补充一：按登记的比较，留出集上 S − N6 超过 0 且点值超过 Δ。12-07 主线句后半“基本等于”在这个站点不成立，须改写；改写建议见给负责人的回复，未裁定 [N01]。
- 统筹补充二：minADE@6 下的负值依赖计划的构造选择，只能说明这一构造下的结果，不能写成“修正在 minADE@6 下无效” [N01]。
- 统筹补充三：留出集的 L 按描述性补充结果写；附录 v0.10 的 S2 行写作读数不可得并说明原因，另列这一描述值。待负责人确认 [N01]。

## 3 没有读的

- 解读件第 3 至 5 节所引的其余汇总文件（难度表、O18、位移份额等）我没有逐格重算，只核了主对照表、O11 与三份补充件 [N01]。
- 取回过程的两份交回（停下报告、补充 01、02）我读了开头与结论，没有逐条核其声明 [N01]。

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | cdf79483b09f9afd576943a002d05c307f9504c339b1ed72dc14b81edb41cf60
C02 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | regex json | exactly 27
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C04 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\b.json | 2bf92bf14a900f4ecde650d208b8cd67a5ae0aecd44027b5f058e5cbf8bbcff9
C06 | sha | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 02e6fcfd8e03dd8ecbe0285b2148709e692a2650806547966150adf0db39886d
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\c.json | 2598aaacd420b18732dac34d4ff9a108eb8d023bc5333c8f39bf6c57ff567cef
C08 | sha | T5\cl490_anchor_step2\RESULTS_CL490.json | f2b53480b6cbe02d33b5b7012e7231d8cd62acfc39e465e0a7b2a759f126153a
C09 | line | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 6 | contains "只作描述，报点值与登记里同样的两条名义带，不对 0 或 Δ 下结论"
C10 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 157 | contains "Requires a versioned amendment of that registration, bound at 7b"
N01 | nocode | gate record of the 7b held-out reading; states what was recomputed and what was not read
```
