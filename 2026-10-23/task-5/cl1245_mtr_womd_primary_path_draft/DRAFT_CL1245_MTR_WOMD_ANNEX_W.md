# CL1245 | 登记附录 W 修订草案 · MTR WOMD 单行账本为主、原正式批为配对敏感性 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 02:44 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 版本和生效条件 [N01]

**供负责人审阅的草案，尚未签署，不生效。** 只适用于 MTR WOMD 附录 W 的主自车双账本分析。现有登记、两套预测文件、程序及权限均不改变。负责人审阅、签署最终字节并按原规则登记后，方可生效。评分访问和启动仍须单独放行。本稿不签发，未改登记或执行程序 [C01][C02][C06][N01]。

**时序披露。** 负责人在 CL1234、CL1237 r2、CL1238 和 CL1239 的诊断之后、CL1244 全量比较之前提出变更。以 CL1243 核对的签发、接线和交付记录为限，起草时三颗 MTR WOMD 均无已记录的正式评分访问或逐折拟合件，亦未核得 W2。起草已知 CL1244 的预测差异，未据评分择优。现有读回件证明预测产出，不能证明已有评分。若发现早于改动的正式访问或拟合件，以上时序声明须撤回核实，不能按原表述生效 [C02][C06][C12][C18][C20][C07][C08][C09][C10][N01]。

## 一　拟修改的原条款 [N01]

附录 W 第 266–267 行原定正式批账本为主，单行证书仅作敏感性，沿用正式选择和支持。其引入的修订 03 第 1 节第 2 项及第 5A 节第 3、5、8 项原定证书不能替代正式账本，看过比较后不更换主路径。MTR 设计第 10.3 节第 6 项要求保留失败比较，明定证书不升为登记账本，正式摆放的改动由负责人裁定。本草案明确提出一次登记变更。若签署，仅在以下范围内覆盖原来的主次指定及固定选择的来源，不追溯声明这是最初登记，也不把原来的失败改写为通过 [C01][C03][C04][C06][N01]。

1. 原文件名、摘要、生成主机记录与回执保留。C 表示原单行证书账本，每动作独立一次前向。F 表示原正式批账本，窗内按原顺序最多 128 行，末批用实长。对原定双算的 WOMD 主自车读数，C 为主分析预测来源，F 为本次修订在评分前预先指定的成对敏感性分析。此处的预先指定仅相对未来评分而言。全部指定种子适用同一规则，不按种子、动作、主机、差异大小或结果选账本。只在上述范围改变预测来源 [C01][C03][C04][C06][N01]。
2. 主分析从 C 取 S0、候选轨迹和 F0 中依赖预测的各列，沿用相同的历史与场景字段。C-eval、N6、S(F0) 仍按同一登记方法在本地场景折中拟合，使用原有参数网格和门槛规则。各颗可用性按原生误差减恒速误差之 95% 上界严格小于零的原规则，在 C 上判定。F 的对应量并列描述，不另选可用种子。主分析所定的选择、出手、支持、成员、可用种子、校准与修正参数、门槛及尺度统一固定给 F 的配对分析。F 按原双算规则在相同动作键上取本侧预测，不二次拟合，不重复优化或另定策略选择。原先按账本各自求值的上限、排序、保留模态等读数仍按原规则处理。对固定选择的敏感性，不能声称测得重拟合后的策略翻转率 [C01][C04][C05][C09][C17][N01]。
3. 取数物理顺序仍为同颗同一次获准流程中先 F 后 C，分别形成回执。访问之前仍须解决完整性与坐标线问题。双侧原始读数齐备后才按上项派生配对读数。任何一侧缺失、受阻或身份不符，保留已有记录并按原失败条款上报。不得以另一侧自动补主结果、追加访问或隐去失败。CL1177 第 31 行的顺序对照仍双算，亦改为 C 确定选择和支持，F 作敏感性。噪声与非自车独立账本不纳入本次变更，保留原适用基准 [C01][C04][C06][C13][C14][N01]。

4. 修订 03 第 4、5、5A 节中，最佳动作证明、先验界和端点核对如依赖主分析预测，将其中作为比较基准的预测账本从 F 改为 C，F 为对照，原适用范围、公式与失败处置不变。仍按物理账本身份记录两份原始回执，修订 03 第 3 节的概率间隔校验仍以 F 为原参考侧。CL1152 中按正式选择套到证书的旧调用约定与本草案不符，不能凭此稿启动。既有输入以外的材料未在此稿获准读取 [C01][C03][C04][C17][N01]。

## 二　估计量、分母、折和判据不改 [N01]

- 仍为三颗指定训练的第 40 轮模型，原动作宇宙和原支持规则。L 为 0 仍按原规则进入总体，不因无替换、不同机、两种摆放首选不同或本次诊断身份缺项而重定分母。不可核的输入按原完整性规则处理。五折仍按 SHA256("womd-fold-v1|" + scenario_id) 的整数值模五，排折、嵌套拟合、回退、校准和不出手的处理不变。N6 与 S 共用原 36 列定义，参数分别拟合。C-train 继续使用原训练来源。当前清单窗数不等于已通过全部评估资格的分母 [C01][C05][C09][N01]。
- W4、W2、W1、W3 的主次、符号与解释次序保留。W2 仍为 J(N6) − J(S(F0))。沿用各终点原场景等权分母、种子处置、共用的 20,000 次场景重抽和各自的 95% 带。Δ_MTR_W 仍按附录 W 第 305 行的 1% 公式，从主分析的可用种子和含 L 为 0 的合格场景计算并固定。公式、等号归属和判据不变，账本变化可能改变数值 [C01][C05][N01]。
- 两侧各自以完整 64 路概率取首最大，同分取最小原编号。各自保留六路编号及顺序。保留原双算范围和较窄的先验界适用范围。逐项并列 C、F、配对差 C − F、适用的带和判据是否改变。未定义或缺件分别注明。若结论依赖摆放则如实披露，不据此切换主路径 [C01][C03][C04][N01]。

## 三　提出变更的依据与限制 [N01]

- CL1234 发现 08 两段 R 未过，且 5660 有满批例外。CL1237 r2 的 764 行只证明同卡原样重算可复现。CL1238 表明 S 选择的替换动作可能在后批，N6 使用共同 S0 作下游修正。CL1239 的三窗中，单行与正式批的六模态前 30 帧最大绝对坐标差达 23.538664 mm。对计算形状与行号敏感，具体算子未定位 [C07][C08][C09][C10][C11]。
- CL1244 已核三颗各 5,858 窗的全部动作。按 06、07、08 顺序，同机组的首选编号变化为 162 / 432,760、1,472 / 3,150,786、1,148 / 2,031,875。同一顺序下，首选未变时同机组最大二维位移为 58.682、48.500、67.502 mm。06 只有前 718 窗为同机，07 整颗同机，08 前 3,645 窗同机。06、08 其余证书由 133 生成，保留并披露这部分主机差异。上述计数不测量已选动作、策略或 W2 的变化 [C15][C16][C20][C21][C22]。
- 理由限于控制每个动作的外层批长和批内位置。单行统一为第 0 行、批长 1，并不保证内部有效车辆数、算子形状、硬件或预测精度一致，也不认定某侧更准确。跨机配对只描述两套已存输出的总体差异。同机配对也不据此认定某个具体算子或推断策略收益 [C09][C10][C15][C16][C20][N01]。

## 四　坐标线已触发，保留停止规则 [N01]

原坐标线和完整性约束继续有效。修订 03 第 1 节第 3 项经 MTR 设计第 10.3 节替换后，对应完整 64 路按原编号逐坐标比较。高于 0.1 mm 须查因，高于 1 mm 时，原因查明前不得进入科学判读。首选变化按原条款计数并核对 64 路概率间隔。单独的首选变化不判失败 [C01][C03][C04][N01]。

已核。CL1244 的变号首选间距不能当作同编号差。同号时，峰值除以 √2 是同一查询至少一个分量的绝对差下界，三颗同机组均足以证明超过 1 mm。该证明不提供全部查询的最大值或超限总数。保留失败记录。即便本附录生效，仍须按原规则查明原因、核对完整性和坐标线，方能另议后续访问和科学解释。不得以统一批长为由跳过检查 [C01][C03][C04][C20][C21][N01]。

08 的两个零幅段共 1,358 窗仍暂缓并入，保留原 R 处置。CL1244 覆盖所有预测窗仅为诊断，不据此删窗或放行。MTR WOMD 主比较继续不进入论文及台账结论。本草案不涉及 Wayformer 或 nuPlan 的授权 [C07][C11][C13][C18][N01]。

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C02 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C03 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C04 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C05 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C06 | sha | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md | 083105e4efa7d1b8d1fa8dffb6ab6456938434a443ad49cda77a799d0750c932
C07 | sha | T5\cl1234_mtr08_r_diagnostics\REPORT_CL1234_MTR_R_r2.md | d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5
C08 | sha | T5\cl1237_mtr_zero_mechanism_241\REPORT_CL1237_ZERO_r2.md | 21874d90ac5b79f66b968b1e8cb15a5bc06b8605007a153cc89c96eb5485e82b
C09 | sha | T5\cl1238_mtr_womd_batch_provenance\REPORT_CL1238_MTR_S_N6_BATCH.md | 3ee2c1a60823cb168a03b349ae65ca6220f011de7727e182427301c3acc43071
C10 | sha | T5\cl1239_mtr_position_length_241\REPORT_CL1239_POSITION_LENGTH.md | ac5db3ad6c49aa1c133460cfdd436bddd3334619f81651f893d9ec66ee103c7c
C11 | sha | T5\cl1242_mtr_womd08_step1_binding\REPORT_CL1242_CL1239_NOTE_CL1240_HOLD_r2.md | ba55fd804612256664c37f420feed6a402dc86381ed3ac9d83c504c44a138f32
C12 | sha | T5\cl1243_mtr_womd_scoring_artifact_audit\REPORT_CL1243_MTR_WOMD_FITS_AND_W2.md | 57711d20c3ff74b8988b1f0e00f24d3459767b44e45cb903e2d11024e6f859fb
C13 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md | 68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9
C14 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_certificate__MERGE.json | 170b43c3675032d2d92eaa3d7d49867422ecb8391d10b2a3287299f4972a2e77
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\cert08_m3\RUN_IDENTITY.json | 96877d12e9cf8ca5eae8a3af26bea7b6ced18740d8967c2637adaa1ad271716d
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\paired_mtr.py | 89a0ae8501b96d78528e67f6e83860e109e06faf9e2a7574dea748c186cd2f6b
C18 | sha | T5\cl1244_mtr_womd_formal_single_compare\PLAN_CL1244_EXISTING_PAIRS.md | 9ba15dd2463b666e7a1d4c0f866fd5e0027729661aa39372bf3666690755d2b0
C19 | sha | T5\cl1244_mtr_womd_formal_single_compare\CLAIMS_PLAN_CL1244_EXISTING_PAIRS.txt | 4f66fb0ee64a1611c9824748ebdb7045fd4557a5b218ee56f256940a912c24d6
C20 | sha | T5\cl1244_mtr_womd_formal_single_compare\REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE_r2.md | ecff35989fe612ba9484e51a18e9cde09e2faa17a9d10915c12de48feddf08d5
C21 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C22 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_ALL.tsv | 9af205d74c308344a8eae805c8fdf3b068aaf63900176596ded6521e75c6da45
C23 | sha | T5\cl1244_mtr_womd_formal_single_compare\CLAIMS_REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE_r2.txt | a7aa6c1955c635bbfeb906768fd75438a4d8aa10cb170b5c90885bb7fb884e26
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
