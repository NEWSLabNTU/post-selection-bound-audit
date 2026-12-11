# CL844 独立终审意见 · REVISE

级别 3 — 若按有歧义的停止和披露规则读 dev，事后无法恢复原盲态。签字前可改稿并复核。
Action: read-only

**结论：必须改，暂缓签字。** 正对照 FAIL 成立。等块 e 可以描述两份固定联合删表在同窗上的拟合差；是否能把方向归于删表，仍受模型与块交互限制。当前修订的关键缺口是新触发规则、谁能看见决定及终局表不能唯一导出同一个论文句子。[C03][C04][C05][C06]

**第 0 步（已核）。** 用户提供的派工指纹、派工旁 PASS 回执与本机字节一致，派工 C01–C10 十项全部匹配。本件按 CL635 现行发布、核对纪律 v4 与提交检查 v5 审阅。以下“已核”指文本、静态代码或已公开训练汇总的数值核对，“推断”包括建议的规范和反例。问题中的潜在冲突是本次受审对象。[C01][C02][C13]

## 1　必须改 · 把修订写成可替换的冻结条款

| 条款 | 已核的原文位置 | 推断及应改文字 |
|---|---|---|
| M1 | 冻结稿 44–46、103、126–135、143–159、163–171、195–198、241 行；修订 16、35 行。[C03][C04] | 保留 130 行允许异号，146 行“方向”区分量的符号定义和可写的科学方向。剔窗、留一、三未认证日维持原来的点与覆盖；安慰剂保留有符号数值，不取得方向资格。逐项明列主域 e(J)、e(H)、e(Hdel) 与已知城市敏感性的句子权限。触发只看主域 e(J)。若要求每个方向都有重复，J 窄且含零时 H 仍可能窄且排零；建议该终局三个 Q 均报数、不作单对方向句，已知城市结果作敏感性描述。若负责人保留 H/Hdel 单对方向，须明写例外。 |
| M2 | 冻结稿 139、142–159、200 行；修订 18 行。[C03][C04] | 156 行现有留车号点只为首对原主域登记。159 行还要求在四模型共同支持上分别给首对、第二对及合并量。要在这些 e 旁报 SE，须在各自日表重新留一；不可把原支持首对的 SE 抄到共同支持首对。列明要加列的行，避免“每一份报 e 的支持”递归到留一、剔窗或安慰剂。 |
| M3 | 冻结稿 54、159、163–165、171、173、175、177、179–200、261、267 行；修订 20–24、41、45、49 行。[C03][C04] | 173 行保留七编号、主域、首对 e(J)、原 Δ 及未舍入精度。明改 **187、188、195**：窄带分含零和排零，旧 195 行的首对 J 方向分支变成不可达。196 行写重复不可用时的句子；197 行写通过与不通过同号条件的句子；198 行保留宽带或无带。200 行保留合并算术，删改“取决于宽度”；267 行同步。159 行把原支持与共同支持清楚分列；163–165、175、261 行交叉引用修订后的事前绑定与终局。 |
| M4 | 冻结稿 54、114–122、175–185、196、245、249–255、267 行；修订 26–31、50 行。[C03][C04] | 改 54、177、181、183 行“派出”的对象与时点，使预训练、激活候选、F3 和全量打分各有边界。120、252 行“每个新 checkpoint 产生后”须指明提前产物何时可进入含标签步骤。首对未到触发或 F3 失败时，已训练候选仍不得启用。251、255 行预算要覆盖未触发也已花掉的训练。 |
| 交付次序 | 冻结稿 55–57、120–122、179–186、190、196、224–225、252–254 行；r5 47、62 行；裁定 r2 9–15、30 行。[C04][C05][C11] | 两臂分别过 matched F3，才可各自全量评分、T6、同臂对账；首对回执齐备才进 T3，触发后第二对也逐臂验收。已知的科学无带、尚未完成和完整性事故走三条不同路径。失败让步须单列负责人裁定与 dev 放行走查，候选训练结束不算 dev 完成。§7 仍须审齐其余 dev 前提、第三层跳过、T3 合法终局、独立冻结的留出登记和 7b 批准。 |

## 2　必须改 · M3 可计算，盲态及选择后的文字须另定

**已核。** d5.py 107–123 行先检查完整性、封存、F3、评分及带可用性，再取未舍入端点计算宽度；当前追加只看宽度。17–36、63–70 行区分科学无带与非法数值。新谓词所需的 L、U 已在封存侧，算术可实现；本轮没有实测新脚本、完整调用链或实际可见性。冻结稿 173–179 行还要求绑定输入、实现、NumPy 和一次性回执。[C09][C18][C19][C04]

**推断。** 有效可算的主域 e(J) 按“宽带追加；窄带严格排零追加；窄带含零结束”分支。w = Δ 属窄，L = 0 或 U = 0 属含零。登记的无带结束且精度未定；F3 不合格或回执未齐不作决定；完整性、封存失败或回执归属不明保全停报。合成走查应覆盖正负两侧、等号、零端点、失败优先级及外部记录字段，原先四类宽泛用例不足以证明这些边界。[C03][C04][C09]

**推断：可接受的信息边界。** 冻结稿 177 行只在封存回执核实后对外发一个追加位，w 和比较留在里面。只知道“追加”时，宽带可含零也可排零，外部不能据此断定排零；另知 w ≤ Δ 时，才可推出排零，仍未知正负。反过来，已知有效且带可算时，“不追加”足以推出窄且含零；状态不明时还可能是科学无带。建议签字明确接受决定固有的推断，预终局只发原定状态，不发触发原因、宽度比较、符号、端点或可区分两种追加原因的日志。终局放行后再披露所走分支和原支持。若要提前公开比较，那是额外的盲态变更，须明确另签。接收决定者也不得据此改任务、支持、重跑或择报。[C03][C04]

**推断：哪些结论会被选中。** 新增分支按观察到的首对排零选重复，窄且含零的首对没有同样机会。按首对方向对齐时入选估计倾向偏大，独立的训练噪声部分可能回归；正负对称下不能断言一律向正偏。两种子共享日，四模型交集又可能改变原支持。将入选首对再放入合并，名义日带没有校正停止规则、车辆相关或重训方差。第二对同号也不提供独立样本确认。报告所有合法终局、失败原因、原首对、共同支持两对及合并；不得把方向率、覆盖率或“复现成功”推广到未经选择的种子或总体。[C03][C04]

**推断。** 修订 49 行的单调性须缩窄：对主域 J 的“是否写任一方向”，新增触发只发生在旧表本可写方向的窄带排零首对，严格的重复条件可以撤回该资格。但它不保证合并后的符号、幅度、支持不变。对 H 或 Hdel，J 触发可能使原先含零的量在合并后排零。不能笼统保证任何结论都更难写。[C03][C04]

## 3　必须改 · S0 采纳，S1、S2 改写后采纳

- **S0：采纳。** 已核，冻结稿 130–135、141 行给出 δ、c、c − δ 的含义；即使 m 可迁移，c − δ 仍含块效应之差，零也可能来自抵消。推断，三项连同 e_X、e_Y 给带符号的点、可算带与覆盖，禁止据符号下块别、机制或一致性结论。e 的解释须保留 135、241 行的加性与交互条件。此约束限 dev，论文仍应如实说明训练正对照 Y 反向。[C03][C04][C05][C07]
- **S1：改写后采纳。** 已核，修订 36 行只写第二种触发，冻结稿 196 行涵盖两种触发后第二对不可用。推断，统一报有效首对、原记录、原因和“已触发，重复不可用，方向未定”，含未开训、打断、验收失败，不开第三对；涉及首对或合并完整性的事故适用 179、190 行，不能降格为缺重复。[C03][C04]
- **S2：改写后采纳。** 推断，在两种追加路径均按该 Q 相同四模型共同窗，比较两个未舍入的 e 点。准写方向须合并带可算、半宽 ≤ Δ、严格排零且两个点皆严格同向于该带。同号无需各自排零；任一点恰零、缺失、异号或与带的方向不符，报点、带、覆盖及“方向未定”，保留失败原因。合并宽或无带沿 198 行。该约束新增于 197 行，须负责人签认；它不能校正选择偏差，也不把跨种子差异变成推断带。[C03][C04][C08]

## 4　必须改 · 读标签前固定 M2 的分母与缺失规则

**已核。** 冻结稿 126、130–143、153–159、200 行和 d5_reports.py 11–30、69–85 行区分点与带。现有留一枚举 X/Y 名单里的车号，可能含该 Q 无有效日的车号；追加输出有两个单对和合并的日表，但返回值没有这些表的留车号 SE。[C04][C10][C20][C21]

**推断，建议写入 M2。** 对每个指定 Q 和支持，n 取实际至少贡献一个有效 X/Y 日的不同车号数；对照区车辆、只在名册出现者、日期均不计。每号从同一支持重新去掉一次，保留配对、日内层级权重、Y 的反号及两块各半。其余不足 5 日但至少 1 日的块仍给点，5 日线只管 D5 带。原始任一目标块为空、n < 2，或任一必需留一造成空块，则整项 SE 记 NA 并列原因、n、逐号余下的两块日数；不得跳过该号后缩小分母。合法点完全相同时 SE 可为零。非有限数或身份不一致按完整性分支处理。[C03][C04][C10]

**推断。** 明列三种 Q 的首对原主域，以及追加后同一四模型共同支持上的首对、第二对、逐日合并四种估计。若负责人要给已知城市子集也加 SE，须单列其有效车号与支持；点值敏感性、留一行自身不再套一层留一。合并时从两种子的同一日表同时去相同车号，用修订 18 行原式。标为固定拟合的描述性删一车号 SE，注明实际 X/Y 车数（完整主域为 5/2），禁止用其设门、造区间或推断训练波动。[C03][C04][C10]

## 5　必须改 · M4 把占卡、候选身份、触发后启用分开

**已核。** 修订 26–31、50 行与裁定 r2 10、14 行留下“首次完成”与主线后来需要卡时的处置空间。冻结稿 114–122、175–185、196、212、249–255 行另有 T1、P1–P7、末 epoch、正式件保护、分用途标签授权和容量要求。当前 241 状态不属于此次本机证据。[C03][C04][C11]

**推断。** 预训练是独立调度许可。签字和相应启动走查后，执行方在开训前记录空卡、排队主线、资源归属及训练和存储预算。一张空卡按可用容量排两臂，记录先后及主线抢占的处置；事后写“已训练、未使用”不能退还已花卡时。每臂预先绑定同删表、配方、种子、唯一运行身份和末 epoch，禁止竞速取先完成者。失败或中断留痕，按事前写定的恢复权限处理；无该权限即记不可用，不因首对结果换候选、重训或挑检查点。只看必要运行状态/身份/摘要；训练优化所需内部损失不得外放用于选择。预触发禁止任何第二对的训练正对照、匹配集 F3、dev 打分或误差查看。[C03][C04][C11]
 
**推断。** 顺序写成“独立生成并封存候选 → 首对按原支持取得有效触发回执 → 触发才启用已绑定候选并逐臂 F3/全量/T6/同臂对账 → 合法终局”。首对决定不读取候选可用性。未触发按实记未训练、部分训练或已训练未用；已触发但不可用走 S1。这样提前训练只改变资源和等待时间。若训练状态、错误分数或可用性影响首对是否读、是否报告，就改变了 dev 的选择机制。[C03][C04][C11]

## 6　必须改 · 英文披露区分失败、让步和实际执行

**已核。** r2 第 21 行的准则、FAIL 原因、样本量、两块的方向、16/19 与 18/20、δ 的分解及 H/Hdel 带含零均有来源。已用 CL826 保存的汇总核对所有列出的点与向外取两位小数的端点。训练日表代入冻结稿 141 行的观测公式得到 1.518058347 mm；七个留车号点给 2.091124565 mm。把前者称为观测日级解析 SE；它不能由学生化带宽直接读出（半宽/1.96 为 1.584805179 mm）。建议写明 Y 只有两车、SE 为粗略敏感性量，带为条件性、名义 95%、覆盖未验证。若按 r5 并列精度，训练半宽 3.1062 mm 与 dev Δ 3.1852 mm 只作描述。[C04][C05][C06][C07][C11][C12][C13][C14][C15][C16]

**推断。** r2 第 21 行 “we proceeded to the development evaluation” 超前于同稿第 9、30、33 行。r5 第 47、62 行原定 FAIL 后不写论文结果、暂停并待裁定。进入放行走查与披露这次失败是两件事，应分别说明；三项审计未发现指定缺陷，不确立灵敏度。补充近零或跨零 dev 结果不能支持无效应或等效。用条件句限定大 m 的例子：两块效应相等且为正时，足够大的正 m 可产生所见异号；δ 无法单独测量 m。将使用的规则标记为看到训练结果之后、读本轮 dev 标签之前提出的修订，写出两个触发条件及选择性重复、共同日和不可用终局；签字、预训练和评分的事实在各自发生后再按记录写。[C03][C04][C05][C06][C07][C11]

**可直接替换 r2 后半段的英文（当前时点；推断）。** [C03][C04][C05][C06][C11][C13]

> The vehicle-deletion jackknife SE was 2.09 mm across seven vehicles, including two in block Y. The observed day-level SE used to studentize the D5 band was 1.52 mm. The registered sensitivity criterion failed on the Y-block point estimate. Audits of block membership, window pairing and ledgers found no discrepancy in those checks. The registered failure branch called for a pause pending an owner decision and specified no paper result. We report the failed control as a deviation. A near-zero development contrast would therefore leave sensitivity unresolved and could not establish absence of an exposure effect.
>
> After observing the training control and before this development read, we proposed an amendment for owner signature and a separate release review. Under the proposal, the first pair’s primary e(J) would trigger a second seed pair if its nominal band exceeded the target half-width or, at or below that target, strictly excluded zero. Replication would thus depend on the first result. The report would retain the first result on its original support and, when available, show both pairs and their equal-weight combination on common windows from the same development days. The nominal day bands have unverified coverage and do not account for this selection or for retraining variability.

## 审阅依据及范围

已核。前提文件由本次派工与本会话实际读取确定。C03/C04 为修订及冻结原文（问题 1–5）；C05/C06 为训练正对照登记与把关（1、5、6）；C07/C08 为既有审查与负责人问询回答（2、3、6）；C09/C10 为实现全文（2、4）；C11 为裁定草稿（1、5、6）。C12–C17 为第 6 问的公开训练汇总、产物清单及本地核对记录。下列 claims 给出文件全名，文中行号以这些字节为准。[C01][C02][C13]

验收方式是逐题比对原条款、现有实现和终局反例；未运行评分或训练。用于数值校核的脚本在首次运行前固定摘要，读入已交付汇总，无模型前向和标签接入。按本会话工具调用核对写入范围，新增件位于派工指定 codex 目录。工具包括 research-core、现行 v4 纪律、v5 检查器与本地核对脚本。未打开受限目录、标签或远端状态；未查候选检查点、正式封存包装器或签字原件，不据此认证实现已部署或授予 dev 权限。[C01][C02][C13][C17]

本次 Codex 调用的破坏性命令扫描另存 records/scope_scan.txt，按调用文本扫描至文件所列行；自动扫描不能展开动态生成的命令文本，已人工核对其实际写入。本件提交及回执读回属于扫描截止后的本机操作。已知环境缺项是本机未安装 research-core 所指的旧审查分卡；本次六题直接按派工、冻结正文及其指定纪律裁决。[C01][C02]

```claims
C01 | sha | T5\cl844_cl417_design_amendment_01\DISPATCH_CL844_GPT_FINAL_REVIEW.md | ccb5263b0ce04d5787a82df0410f1c3472df318c13b8e567727ec3d6c81fe2da
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT.md | 9ceef3951b3fc81227574287f233b422ca8d587bce21ccb811882d25fd1f8770
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C06 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C07 | sha | T5\cl834_cl417_pc_fail_consult\REVIEW_CL834_ANSWERS.md | e933104d1ec6f52832b9e170994e74d4ce2e4509addaa9007a3cc136ed0fba0c
C08 | sha | T5\cl839_cl417_owner_question_fable\fable\RESPONSE_CL839.md | 57e697e8da6395531d305fdb3a0da09100b28000ed01bc819caf03e47cccba06
C09 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C10 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | d37092dd8ee84b79ccd0d09c055fe702952acf068d08dbeee32dd1f7862f1907
C11 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r2.md | 2f28191b44aa35db9901f3fc0b4fb08727f611aefafdf509751816ed473808f9
C12 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute.stdout.txt | d6e806908485c4296534c40181fb8d7c92c603cc43118dd7072c89932f23cdb7
C13 | sha | T5\cl844_cl417_design_amendment_01\codex\records\verification.txt | ea237a4b610121817dde725809678810a1623503ecc21e66f44d39deafb39a05
C14 | sha | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\241\score\J_daily_tables.json | 36ed15623a97197ddc5667d59d915e9f76b8b452ebc43efe0477f995c6f41f70
C15 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
C16 | sha | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\241\score\OUTPUTS.json | 9420f0dab6493ad1d4a63766ee7f7022ce2c0c878689805c00d6e723a016dda8
C17 | sha | T5\cl844_cl417_design_amendment_01\codex\records\verify_review.py | b2ecaa9e9b1f467ffea8d1a56fa8b7a6048ac3d6b479679e88bdcf3ce4aa687e
C18 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 122 | contains "branch="append" if width > DELTA_MM"
C19 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 118 | contains "interval["upper"] - interval["lower"]"
C20 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 25 | contains "identity_fields[day][field] for day in target"
C21 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 82 | contains ""first_on_common": d5.band(first, coeff)"
```

