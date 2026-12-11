# CL417 tight/wide 结果补记 — 2026-12-05 13:41:47（台北）
Tier 1 - if this is wrong we lose research-record accuracy; recovered by source-bound correction.
Action: none
输入：所列已有原件；写入目标：既有假设台账与研究日志；下游用途：科研解释及既有留出准备；无计算/访问消费。
本条替代本日旧记录及 CL962 交接中“tight/wide 待交付”的进度描述，旧记录保留。此次接受已核对的普查、首对剔窗点值及覆盖结果，预定 dev 缺项已补齐。[C01][C04][C07][C11]
沿用 research-core、research-analysis；现行环境为 ENVIRONMENT 所载发布与审查工具 v6，本次只追加研究记录，不改变冻结方法、评分或访问授权。[C12][N01]


来源：执行方在 243 按已批准清单只读提取 72064 个登记历史锚点，其中训练 69149、dev 2915，来自 6588 个 DB；原训练池 m0、实际训练名单 mX、mY 的锚点数依次为 69149、58149、57649。绝对坐标留在 243，回取安全键与汇总；首对已有评分切片按原摘要复用，最终 P6 通过。[C01][C02][C05][C06]


档位 | 原训练池核实命中 | 核实未命中 | 不可判定（保留） | 剔后共同窗 | 录制 | 有效车日 [C03]
tight | 10 | 2804 | 101 | 2905 | 146 | 40 [C03]
wide | 71 | 2698 | 146 | 2844 | 146 | 40 [C03]

指标 | 首对原 e | tight e | tight 相对原值 | wide e | wide 相对原值（均为 mm，全精度） [C02][C03]
J | -2.590457144649771 | -2.5621814369898894 | 0.028275707659881633 | -2.2639413246349935 | 0.3265158200147775 [C02][C03]
H | -2.512119510774311 | -2.4812558750818994 | 0.030863635692411684 | -2.4122921646767215 | 0.09982734609758959 [C02][C03]
Hdel | -1.4417331670233566 | -1.3816832971075796 | 0.06004986991577699 | -1.2940249845424825 | 0.14770818248087414 [C02][C03]

原点值与剔窗点值全表（mm；e、e_X、e_Y、c 保留 JSON 原精度）[C02]
指标 | 支持 | e | e_X | e_Y | c [C02]
J | original | -2.590457144649771 | 10.113539330689068 | -15.29445361998861 | 14.075709143105858 [C02]
J | tight | -2.5621814369898894 | 10.113539330689068 | -15.237902204668847 | 13.665927017279431 [C02]
J | wide | -2.2639413246349935 | 10.71001955539886 | -15.237902204668847 | 13.748184683664409 [C02]
H | original | -2.512119510774311 | 4.793643942350149 | -9.817882963898771 | 0.08616118691412732 [C02]
H | tight | -2.4812558750818994 | 4.793643942350149 | -9.756155692513948 | 0.23369217930030015 [C02]
H | wide | -2.4122921646767215 | 4.931571363160505 | -9.756155692513948 | -0.08431023936289225 [C02]
Hdel | original | -1.4417331670233566 | 2.8209005496628823 | -5.7043668837095955 | -0.4638785997788518 [C02]
Hdel | tight | -1.3816832971075796 | 2.8209005496628823 | -5.584267143878042 | -0.29899427254674965 [C02]
Hdel | wide | -1.2940249845424825 | 2.9962171747930766 | -5.584267143878042 | -0.29050022794152613 [C02]
三名单普查（每格为命中/核实未命中/不可判定窗）[C03]
tight m0: 10/2804/101 [C03]
tight mX: 10/2863/42 [C03]
tight mY: 10/2871/34 [C03]
wide m0: 71/2698/146 [C03]
wide mX: 69/2794/52 [C03]
wide mY: 71/2806/38 [C03]
tight X/Y/其余窗数 915/699/1291；录制 46/35/65；有效车日 16/10/14，没有剔空日。[C03]
wide X/Y/其余窗数 913/699/1232；录制 46/35/65；有效车日 16/10/14，没有剔空日。[C03]
X 块 mX 残余命中两档均为 0，Y 块 mY 两档均为 1；后者为跨日期标签的邻近，不反驳按登记编号/日期执行的删表。[C03][C04]

核对结论：同摘要独立复算记录未发现差异，已核逐窗安全状态、三名单三态计数、命中包含关系、覆盖、块点值的算术及原支持点值对照。三项 e 的最大绝对变化为 0.3265158200147775 mm（wide、J）。这里的最大值只指 e。[C03][C04]
科学解释：按冻结的历史锚点邻近定义剔除核实命中窗后，首对 J、H、Hdel 的 e 仍为负，支持首对负点值并非由这批核实邻近窗单独支撑。wide 的命中主要在其余对照块，直接进入 e 的 X/Y 目标块合计仅剔 3 窗，应分别解释 e 与 c，不能用总剔窗数夸大主对比受到的扰动。[C02][C03][C04][N01]
两对主分析终局保持：J、H 未达冻结精度目标；Hdel 达到精度目标但方向未定。首对与第二对的点值异号仍需在论文中解释为跨训练种子的稳定性支持不足；本项只按冻结方法汇总首对剔窗点值与覆盖，没有重算两对主估计及其带。[C04][C07][C13][N01]
不可判定窗按冻结规则保留，科学解释限定于已核实的历史锚点邻近集合。本项不证明已排除全部共同观测，也不单独识别暴露机制；这些解释边界不产生追加实验要求。[C03][C04][C07][N01]
复核边界：本机沿用已完成的同摘要代码/回执审阅与独立计数、算术复核，没有重新读取现场绝对坐标、原始 DB 或真实标签，也没有从服务器原始逐窗评分重做聚合。此次更新直接提取原 JSON 全精度数值并核对差值，不重跑实验。[C02][C03][C04][N01]


下一步（依据已签文件）：CL417 暴露线按冻结安排完成本轮 dev 第一、第二层及 tight/wide 缺项，第三层仍按冻结安排跳过；应把本次结果、既有两对终局与设计/修订来源接入留出登记 7b 凭据清单的第 7 项。[C04][C07][C08][C13][N01]
CL962 已安排“留出线7b”负责留出准备，其既定第一步是核清原有 13 项凭据现状。该会话采用已冻结的留出登记 v1.1（版本页、原 v1.0、位移份额补充），复用已有把关证据，处理实际未完成项；本会话不另建并行派发或扩展 CL417 实验。CL962 中 tight/wide 待交付一条由本记录更新。[C08][C09][C10][C11][N01]
原有 7b 凭据就绪后再呈交既定的一次性批准，之后进入登记的留出评估。这是下一科研阶段；本条不是 7b 批准，也没有逐项重新核实其他线的当前完成状态。[C08][C11][N01]


来源原件（路径与 SHA-256 成对；下列均为已有原件）：

[C01] D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\TIGHT_WIDE_DELIVERY.json
SHA-256 3b231a18b0db2398d135fb5668f4b3a26acc4fe798d0d1be956e55187b5b6bb6 [C01]

[C02] D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\TIGHT_WIDE_EXCLUSION.json
SHA-256 0f84c02e6108065fbd0d2c80cfcc29364a96c47cbb9b4139bf3b1cbc055330ea [C02]

[C03] D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\recomputation.json
SHA-256 dd71cb5e4ec32ed4c53c2846f7d4ca991fc4879fa566961dab3409022c9ca53e [C03]

[C04] D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\REVIEW_TIGHT_WIDE_RESULTS.md
SHA-256 7bde8917840e9a9ad26d7f65f6b6e23bbb793f8212ddc1566276f8f5d1580013 [C04]

[C05] D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\PROJECTION_RECEIPT.json
SHA-256 df85dd7e93a8fe423c2f6b5e0fc37e72e70be038d363eb1c5740eda5813ae5e4 [C05]

[C06] D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\P6_after_terminal.json
SHA-256 875f4dc9b5bcb37ab8afd79637fa0cb78ca7e1b0c72ed899db1ac168ed4d4b91 [C06]

[C07] D:\Codex\2026-10-23\task-5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md
SHA-256 bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e [C07]

[C08] D:\Codex\2026-10-23\task-5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
SHA-256 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87 [C08]

[C09] D:\Codex\2026-10-23\task-5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md
SHA-256 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164 [C09]

[C10] D:\Codex\2026-10-23\task-5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md
SHA-256 d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052 [C10]

[C11] D:\Codex\2026-10-23\task-5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md
SHA-256 a62e59212b00270fe17398fe28ae4ab5c2aa205af24d7ef72a715d7dd8fee68d [C11]

[C12] D:\Codex\2026-10-23\task-5\cl635_skills_release_active\ENVIRONMENT.md
SHA-256 e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c [C12]

[C13] D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_report.json
SHA-256 69afbf4895a37d86a949f6f3d750446ef2e2052b181b0a77a7ab1ebbebd5641a [C13]

```claims
C01 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\TIGHT_WIDE_DELIVERY.json | 3b231a18b0db2398d135fb5668f4b3a26acc4fe798d0d1be956e55187b5b6bb6
C02 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\TIGHT_WIDE_EXCLUSION.json | 0f84c02e6108065fbd0d2c80cfcc29364a96c47cbb9b4139bf3b1cbc055330ea
C03 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\recomputation.json | dd71cb5e4ec32ed4c53c2846f7d4ca991fc4879fa566961dab3409022c9ca53e
C04 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\REVIEW_TIGHT_WIDE_RESULTS.md | 7bde8917840e9a9ad26d7f65f6b6e23bbb793f8212ddc1566276f8f5d1580013
C05 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\PROJECTION_RECEIPT.json | df85dd7e93a8fe423c2f6b5e0fc37e72e70be038d363eb1c5740eda5813ae5e4
C06 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\P6_after_terminal.json | 875f4dc9b5bcb37ab8afd79637fa0cb78ca7e1b0c72ed899db1ac168ed4d4b91
C07 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C08 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C09 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C10 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C11 | sha | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md | a62e59212b00270fe17398fe28ae4ab5c2aa205af24d7ef72a715d7dd8fee68d
C12 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C13 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_report.json | 69afbf4895a37d86a949f6f3d750446ef2e2052b181b0a77a7ab1ebbebd5641a
N01 | nocode | 研究记录、科学解释及依既有登记确定的下一阶段；不授权新增运行或访问，不报告未读取的现场状态。
```
