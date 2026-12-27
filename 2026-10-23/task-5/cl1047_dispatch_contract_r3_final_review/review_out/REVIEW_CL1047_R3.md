# CL1047 跨族终审意见｜NDPNet 与 DenseTNT 的 WOMD 分析合同 r3 和 R1

Tier 1 - 误判会使下一版保留错误的读取条件或论文句。冻结前可通过改文恢复 [N01]。
Action: none

**建议修改后再定稿。** 最先要改的是 R1 第 13 行的“走原联合路径”。按字面执行，即使三颗主读取都成功，W4 和 W2 也会等噪声。两道待定题建议按“通过者保留数值，未做本颗噪声读取就不进曲线”处理。以下是文本审查，不批准运行、访问、补读或冻结。[C01][C02][C03][C21][C22][C23]

## 0 范围与第 0 步

按 CL635 的 research-core、检查纪律 v4 与审查工具 v6 审查，仅在本派发的 review_out 新建意见、核对材料及回执。派发 r2 旁的回执末行通过，记录摘要、实收字节、来信摘要一致。派发 C01–C20 各自的摘要或指定行均相符，合同与 R1 也各有与原字节相符的通过回执。未见文件推翻派发理由。12 月 11 日较早的建议有删曲线选项，后续原话明确保留曲线并调整优先级，12 月 12 日再同意曲线另读。以下反例针对候选及所引旧路径。[C01][C02][C03][C04][C05][C24][C25][C26]

行号指候选原文件。A04 是 WOMD 补充说明 04 冻结版，噪声登记是 CL275 冻结版。下文 .py 均指 CL436 的 code/womdr，另有说明者除外。“旧路径”指直接沿用这些代码时的后果，未运行模型或推断未来适配器已经存在这些错误。英文为建议加入的条文，R1 修订保留在伴随件。[C02][C03][C04][N01]

## B 两个待定问题

### B1 有种子未过可用性门

**过门者可以做后两次，失败或门值未定义者到主读取为止。** A04 第 234、262、391–394 行把“只报通过者的数值”和三颗才能套用的读法分开。原来同一次已算完这些量，拆开后若全停，会丢掉原本要报的数值。对失败者再开两次则没有可解读的新增量。跳过失败者是对新时序的建议，原登记未逐次授权。[C04][C27][C28][C29][C30][C31]

> On the three-seed path, subject to the unchanged model-wide product gates and separate releases, proceed to noise and then curves only for seeds that passed their own main-read usability gate, report their available numerical results, and issue no item 9 or 10 reading unless all three pass.[C32][C33][C31][C34]

产品闸和可用性门分开计。T3 仍核三颗的产品闸回执和完整子集封存，T4 仍核三颗回执与事前列名的曲线封存。失败种子也不免产品证据。主读取中途失败按停止条款处理，不能归入门未过。无需把“本颗主读已过”加码成“三颗主读均已过”才开第一颗噪声。[C35][C36][C37][C38][C32]

例如三颗主读完成、两颗通过、其余放行条件齐时，分别做三次主读、两次噪声、两次曲线。保留通过者之间有定义的单向量和普通种子对。每个通过者只有一个合格入向来源，T、S、T′、S′ 均记 NA，不用失败者补足。只有一颗通过时保留其数值，无人通过时不再读取。E8 主读前已决定的两颗后备另按 r2 签核，不能套用这个例子。[C05][C39][C31][C40][C41][C42][C43][C44]

### B2 本颗没有做噪声读取

**现条文下不能做这颗的曲线。** 合同 104、R1 第 12 行及 CL1035 第 41–45 行都把本颗噪声放在曲线之前。A04 第 234 行原为一次，第 254 行只排除曲线的论文句门槛，均未给出跳步权。12 月 12 日原话也未单列跳步例外。曲线在统计上可独立计算，访问次序仍然有效。[C33][C38][C45][C46][C27][C47][C26][C48]

> Open a seed’s curve read only after its own authorized noise read has completed successfully, and if that noise read was omitted, leave its curves unscored with no curve-access entry unless the owner expressly authorizes a different sequence.[C49][C45][C33]

就当前候选的歧义而言，“未封存”和“已封存但未列名”须区分。前者若属于必需子集，T3 的模型级前提不成立，任何一颗都不能先读。后者若整颗无可评分项，不开空读取凑次数。下文 A3 建议在模型放行前一并查出漏列，届时也不得先开别颗。若一次合法噪声读取已完成而某个统计量为 NA，不等于没读。曲线块缺少按 T4 的事前规则处理，不能凭迟到的产物重开。[C05][C32][C33][C38][C49][C50]

## A 其余影响执行或结论的缺口

### A1 主联合会卡在噪声上，且主读交接清单未列逐窗收益

合同 56–58、62、73、101、117 与 R1 第 11、13 行。joint_main.py 第 25–29、66–68、175 行在核三份状态之外，还逐颗索取两组扰动动作、窗口、描述表共六个文件。第 256–290 行先走 N2 和第 1a 步，之后才做第 11 项及汇总。三颗 T1 全齐、T3 产物尚未就绪就是反例。A04 第 214、389、400 行要求联合阶段先定参照、同场景配对。[C22][C51][C52][C53][C54][C55][C56][C57][C58][C59]

R1 第 11 行列的逐动作 ADE 和汇总量不足以替代每个场景的校准及修正臂收益。arms.py 第 122–133 行写出这些收益，readings.py 第 172–182 行按场景对齐后取种子均值。只存臂均值会丢掉配对重抽所需的场景差。A04 第 557 行明确允许逐窗收益和各次重抽的分子分母。第 73 行的原始 T 也只依赖主账本，不能连同 S 一起等 N2。[C60][C61][C62][C63][C64][C65][C66][C67][C68]

**改 R1-3、R1-5。** [C60][C21]

> Persist keyed per-scene arm gains for each required view, gate outcomes, fold and final-order identities, the shared draw identity and required ratio components at T1.[C66][C63][C69]
> Run the main joint analysis from the signed main products alone, including W, eligible pairs, item 11, original T where defined and the projection summaries, then join noise products separately after every seed has a documented disposition.[C23][C27][C70]

### A2 K31 适配只点名了一个 reshape，旧核对会拒真或放错

合同 26、30–31、71、116、118，R1 第 9、11–12 行。建议在 R1-1 增加以下两条适配边界，避免只改 items18.py 第 80 行。[C71][C72][C73][C74]

- **菜单与前缀。** preflight.py 第 59、64–66 行仍按含自车 15 槽检查，seed_main.py 第 169、173、224 行在进入读取后再验 14L，wrappers.py 第 20、67 行也锁定 14。即使读前改对了，L 为 1 时读内仍会拿 14 对 31。receipts.py 第 429 行又按每抽 14 个 N1b 向量核 U。noise.py 第 285–287、356–358 行读前与打分都验 448。L 为 32 时 N1 选出 992 会被拒，N1b 取 448 却会通过自己的旧检查，改变匹配总体。[C05][C75][C76][C77][C78][C79][C80][C81][C82][C83][C84][C85][C86][C87]
- **原生分数。** preflight.py 第 131–135 行及 scoring.py 第 55–57 行都把和为一当作条件，后者由 seed_main.py 第 232–233 行的逐模态路径触发。六个相等的半值 sigmoid 分数有合法首位赢家，和为三。DenseTNT 的对数分数也不满足概率和条件。若为过检查擅自改用归一化权重，还会改变 P7 的可报告范围。[C05][C88][C89][C90][C91][C92][C93][C94][C95][C96][C97][C98]

> Use the physical K31 roster throughout preflight, in-read counts and pair joins, verify 31 angles per N1b draw, and check and score the same 992 matched draws by the K2 indices at each applicable amplitude.[C87][C71]
> Validate finite native scores and their first maximum without a unit-sum test, preserve per-mode ADE and minADE, and keep legacy probability outputs unavailable.[C99][C89][C100]

### A3 分次放行须明确哪一套清单能开门

合同 101–104、119，R1 第 11–14 行。A04 第 564、572–574 行原来核三颗共 30 套。release.py 第 225–232、253 行和 seed_main.py 第 144–150 行把噪声放进原入口，noise.py 第 37、153–154、333 行按全幅度验收并遍历。若沿用整包检查，T1 仍等噪声，T3 仍等曲线。若只核“列出的都已封存”，漏列一项也能通过，甚至空清单也能通过。T3 没有 T4 那条预定缺块范围的规则。[C36][C101][C102][C103][C104][C105][C106][C107][C108][C109][C110][C32][C33]

**改 T3 和 R1-3、R1-4。** 把“缺一项只影响自己的比较”限于已合法取得的数据及判读层。保留适用于相应阶段的原有各闸和评分器等价要求，不让清单本身定义完整性。若拟容许不完整的 T3 子集先读，须明示对三颗完整子集条件的偏离。[C111][C38][C102]

> Check the exact model, seed, method and original amplitude-index sets before access, with no noise dependency at T1, all four T3 products sealed and inventoried for each of the three seeds before the first T3 access, and the outcome-independent named curve scope at T4.[C112][C113][C114][C32][C33]
> Verify the applicable gate receipts and digest bindings separately for each stage, require the same ordered final scene and action identities as at T1 for shared comparisons, and open no empty scope.[C38][C36][C69][C115]

### A4 曲线展示不能任选是否汇总，匹配窗口要过最终过滤

合同 71、102、104 与 R1 第 12–13 行。T2 说展示形式已写定，R1-5 却允许只逐颗展示。噪声登记第 43–49 行给两法每个幅度的五类输出及三颗算术平均。A04 第 406–408 行指定逐颗带、跨窗秩相关及三颗平均只报点值，不能把只作展示解释成只留比值或任选三颗平均。readings.py 第 388、406–424 行按方法、幅度、统计量汇总。[C04][C114][C21][C116][C117][C118][C119][C120][C121][C122][C123]

K2 的 1,121 是输入名单数。A04 第 212、408、558 行限定最终评分窗及同窗原 U32。若其中一窗无效，支持数就变成 1,120。R1-3 应保留原 U32 行及区间，不能把它按噪声区间重新计算。[C05][C87][C124][C125][C126][C127][C128]

> For every named N1 and N1b amplitude, retain the registered per-seed summaries and intervals and report the three-passer arithmetic means as points when defined, otherwise mark the affected means unavailable without averaging a subset.[C129][C119][C120]
> Match on final scored windows with L ≥ 32 and reuse the corresponding original U32 row and interval, treating 1,121 as a pre-filter count.[C125][C87]

### A5 “受影响比较停止”不能缩小第 1a 步的停止范围

合同 73、103–104、119 与 R1 第 13 行。按“只影响自己的比较”局部处理时，一个幅度只有一个赢家键错绑，另一处负上端仍可能被写成重测句。A04 第 218、220、226–234、282 行规定整项停止优先于负见证，较小幅度也一样。反过来，已说明的输入缺失不等于错绑，等待三次实际读取齐全也会卡住 B1 的合法数值。step1a.py 第 173–183 行记录失败，readings.py 第 329–335、554–564 行先扣住句子再处理见证。[C61][C33][C21][C130][C50][C115][C131][C132][C133][C27][C134][C135][C136][C137][C138][C139][C140]

> Close the noise join on explicit per-seed input statuses, apply the precedence rules in A04 lines 218–234 and 280–282, suppress every item 10 sentence after any integrity stop at either amplitude, and hold interpretation for owner disposition if an original ledger or winner is implicated.[C50][C133][C141][C142]

### A6 两处可能改变论文句的判读顺序和文本来源

- **合同 61。** A04 第 413、417–419 行规定按顺序取首个满足的状态。若点值和 Δ 同为 10，带为 [3,9]，甲和丙的文字条件同时成立。百分位带不保证包含点值。这是构造例，旧读取器第 82–86 行转交原状态函数，不能据此认定旧实现判错。[C05][C143][C144][C145][C146][C147]
  > For finite inputs, assign the first matching state in A–E order as in A04, even when the point estimate lies outside its percentile interval.[C144][C148]
- **合同 71、83–86 与 R1 第 12–13 行。** 候选英文去标注后与 A04 第 244、248 行按两处替换所得一致。但 readings.py 第 522–527 行直接取 A04 原句，只换方法名。若 R1 沿用它，高支仍会写 14L，单独 N1b 达标还会写 √14。应改输出取句处，不改 A04 原件。[C05][C149][C150][C151][C152][C153][C154][C155]
  > Render the item 9 high branch from the K31 literals in this contract with the qualifying method names and the N1b-only qualifier when applicable, leaving the other A04 sentences unchanged.[C71][C156]

## 不建议改

保持 W4、W2 的角色和配对定义，保持现有 K31 前向预算、S5/S6 次要站点和 item 12 实抽供体。原账本、噪声子集和曲线的算术与当前计数表相容。未独立复点输入名单。不因可用性门失败就启动 E8 后备，不给曲线增加判读阈值，也不把后续假设变成 T1 新实验。派发第 4 节已列五项不再报。[C01][C05][C157][C158][C43][C159][C160][C47][C161][C162][C163]

## C 缺的事实和未读项

B1、B2 的建议不需要实测通过数、真值或封存看法。现有原话未单独裁定失败颗是否另开或 T3 跳步。若已有专门例外，需该裁定的原文及适用模型。以下为两份候选直接所引、访问块外的文件，未探测其是否存在。完整路径见 records/audit.txt 的 UNREAD 行。这里列的是独立核实的边界，不把补件设为本次意见成立的前提。[C01][C05][C26][C48]

| 未读来源（编号指原候选声明） | 限制 |
|---|---|
| CL205 WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md（C01、54、88） | 不能逐字复核基础第 1–8 项及种子对原句 |
| CL991 outputs/K31_COUNTS.txt（两件 C74、合同 C73） | 未独立复核 1,121 及动作计数的首份输出 |
| CL993 LEDGER_SNAPSHOT_20261206_1450.txt、CRITICAL_PATH_NDPNET_DENSETNT_20261206.md（C56、R1 C203） | 早期三项同意及 R1 分工原文 |
| CL699 RULINGS_2026-11-28_1139_strengthening.md、CL698 OPINION_CL698_STRENGTHENING.md、CL156 的 POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md 与同名 06（C03、89、23、39、40） | 加强要求和植入信号适用边界 |
| CL162 features_v1.py、CL279 features.py、CL248 cl244_core.py 与 cl248_core.py、CL259 cl243_core.py 与 cl259_core.py（C28、05、06、09、27、38、33、36、37） | 原特征、权重、岭回归、选择与修正的代码细节 |

另未读 A04 第 564 行转引的 CL308 SPEC_CL308_v0_2.md 及 CL418 AMENDMENT_01_SPEC_CL308_v0_2.md，因此不对各闸底层容差作独立认证。A04 第 413 行所指 cl253_core.state 原件也不在本次核读证据里，A6 以该行明文为依据。[C36][C144]

## 验收计划、前提文件与工具范围

- 验收计划见 plan.txt，首次运行前记录摘要。audit.py 从 T5 以 Python 的 -B -X utf8 运行，原始输出 records/audit.txt。重核派发全部 20 条绑定，逐行读合同正文 1–125 与 R1 正文 1–15。合同 C 声明 156/176、R1 为 28/30 在范围内完成来源核对，N 声明不计。这些分数表示出处核对覆盖，不表示语义均正确。代码反例为文本与算术推演。[C05][C06][C07][C08][C09]
- 前提映射与破坏性命令扫描见 records/scan.txt 原样输出，来源为本 Codex 会话自身的工具调用。共 37 次工具调用，19 个字面命中都在会话第 208 行写入 scan.py 的匹配式，未执行其中列出的命令。扫描截点至扫描调用，之后限本件成稿、过闸与回读。未用子代理、未连服务器、未打开保护材料。接收派发时还随技能加载做过根目录 AGENTS.md 是否存在的单文件探测，未返回文件内容，未作研究依据。未发现范围内应有而缺失的前提文件。[C10][C11][N01]
- 第 0 步依据派发、相邻回执及两候选。A1–A6、B 的前提以各段行标和 audit.txt 同号原文为准。先前评审和原 r2 用作沿革与后备范围，未将通过回执当作科学结论。工具为 CL635 环境、纪律 v4、v6 两个模块和本件脚本。[C04][C05][C10][C11][C12][C13][C14]

```claims
C01 | sha | T5\cl1047_dispatch_contract_r3_final_review\DISPATCH_CL1047_CONTRACT_R3_FINAL_REVIEW_r2.md | 73452e324d49dea0b34f0b7ac9d195aea790777b990e9d6f1d48f44ef16b585f
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | e914be0656e8ae70d225c8424dfc956b211d4d32b2e60fea8ec0d65b741c7d1c
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 42d864987074835096c6865ea9764568376f9ce66a061db80035045d71a8e189
C04 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C05 | sha | T5\cl1047_dispatch_contract_r3_final_review\review_out\records\audit.txt | 91af6232a34644a63cd7d10eb86044768455a3aabb098225a1621f8defc8db4d
C06 | sha | T5\cl1047_dispatch_contract_r3_final_review\review_out\audit.py | 288712057001ea06902d97a8994d41974626e6f0fa641b4ab84e80a0dd1dfcb7
C07 | sha | T5\cl1047_dispatch_contract_r3_final_review\review_out\plan.txt | 3c1f702b493bf19ba17f2eeac6814ef4484e9a29efdf51837ace1674289f5875
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.txt | 1efaef862729df7e46ab8c9056b543083e23357ac8ce20d015196be1e536267d
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1043_2.txt | 46739c611b0fb756b02d7c1cfb5fd0a8c9ca115a95c9ef037acd8132d10090ca
C10 | sha | T5\cl1047_dispatch_contract_r3_final_review\review_out\scan.py | 595a4948198736b0851ca71a0d949359695f33f069e29695d8d54bafa863d3cd
C11 | sha | T5\cl1047_dispatch_contract_r3_final_review\review_out\records\scan.txt | 36595c18beff2753a53ac9b4d1b1a2a845bfb7954c1c9bb610296488a1aee773
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C14 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 13 | contains "- **R1-5 联合**：三颗主读取齐时走原联合路径；原入口要求三份完成的种子状态记录 [C83]。三颗噪声读取齐后，用已保存的标量另算登记的噪声联合与 T′、S′ 等"
C22 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 28 | contains "'eps0/actions.csv', 'eps0/windows.csv', 'eps0/T1_B1.csv', 'eps1/actions.csv', 'eps1/w"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 101 | contains "T1 \| Each seed's first truth read computes the main-ledger readings: W4 (E2), W2 (E3)"
C24 | line | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 3 | contains "科研（7）18:5x 的建议原文（编号照原文）：1. 现在就删掉 DenseTNT 和 NDPNet 的三条大幅度曲线。2. 合同 r3 里，每颗那一次真值读取只读主账本"
C25 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "回复原文：同意照今晚同一条原则：噪声不拖主线读数，但是不代表噪声不做了，也不代表三条大幅度曲线不做了，而是调整优先级，先把论文主线，结论主句给做好，再补充辅助实验。"
C26 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C27 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "6. **真值读取的安排**。噪声对照补充说明 01 第 6 项为 nuPlan 规定了 15 次读取。WOMD 上不另开读取：在第 8 节规定的每颗种子唯一的一次读取里"
C28 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 262 | contains "任一颗种子的可用性门不通过或算不出 \| 搜索读法不适用；只报通过的种子的数值。噪声对照的带缺失不算可用性门不通过 \|"
C29 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 391 | contains "- **只有一颗通过**：Δ_W 与合并的量记 NA；W1–W4 不判状态（记"无法判定"）；本节的描述读法（描述臂、偏差的方向、12a）也都不套用。只报这一颗的数值。"
C30 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 393 | contains "- 没通过的种子：它的误差类量照冻结版存档、不解读；缺失的种子对逐一列出。"
C31 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "- 第 9、10 项的读法每条都要求三颗种子（噪声对照登记第 5 节；指三颗都须通过可用性门，各支的量词照补充说明 03 第三节）。有任何一颗没有通过可用性门：这些读法记"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 103 | contains "T3 \| The second read per seed is independently released and logged [C219]. Score only"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 104 | contains "T4 \| Display-only N1 and N1b curves at 0.3, 1.0 and 3.0 m are the third read per seed"
C34 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 42 | contains "3. 第三次读取之前要齐的东西照改 2 的口径，范围是整个模型：三颗的闸回执，加上清单所列曲线块带摘要的封存 [C07]。清单缺某个曲线块时，范围要在放行前定下，且与已看"
C35 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "6. 真值运行只做一次；中途失败即停，不改代码重跑。"
C36 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "8. **第 9、10 项的闸先于读真值**（用户 2026-11-20 10:47 裁定，P3.3；照第 31 轮 Fable 回答第 55 行）：CL308 规格（`"
C37 | line | T5\cl1026_contract_r3_review\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | 47 | contains "- 问题：A04 要求三颗种子的闸都有签收的通过回执、全部正幅预测封存之后，才读任何一颗 [C11]。负责人 12-11 同意的是另开一次读取 [C04]，没有说把这一条"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 12 | contains "- **R1-4 第二次噪声读取与第三次曲线读取，两个独立入口**：[C219][C220] 噪声入口在本颗主读取之后。第一颗打开前核本模型三颗闸签收的通过回执、读法子集"
C39 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 392 | contains "- **没有一颗通过**：报三颗的可用性门结果；Δ_W、合并的量等不可用的量记 NA；第 9、10 项的读法记"不适用"，其余读法记 NA（解决核对 SHOULD 6）。"
C40 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 140 | contains "src = [A for A in others if A in passers] if B in passers else []"
C41 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 159 | contains "tb['ordinary']['T'] = {'point': None, 'A98': None, 'reason': 'two passing incoming so"
C42 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 196 | contains "'reason': 'two passing incoming sources required'}"
C43 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 62 | contains "E8 R/A \| Scope is the three registered seeds 20261006/20261007/20261008 for each new"
C44 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59 | contains "E8 A \| Scope is seeds 20261006/20261007 for each new model; proposed both-passing sum"
C45 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 43 | contains "4. 某颗的曲线读取不早于它自己的噪声读取 [N01]。"
C46 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 45 | contains "6. T2 的披露句扩到曲线：每颗曲线的封存发生在它的主读取、噪声读取之前还是之后，如实记录并披露。曲线的随机流、幅度、展示形式在首次主读取之前由本合同写定，这一点现文已"
C47 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 254 | contains "3. 其余只报两种方法的数值。更大幅度的曲线及候选数对齐版（第 4 条）均无论文句门槛。"
C48 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "记录人（科研（8））的说明：负责人的原话只有第 5 行那一句。“每颗三次，依次是主读数、0.1 m 噪声、曲线”是科研（8）建议里的写法，负责人答的是同意这条建议。写进登"
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 14 | contains "- **R1-6 访问记录**：每颗的主读取、噪声读取、曲线读取分三种，各为独立放行和访问条目，写明类型；未放行或不适用的不产生该类访问记录。分别记录并披露每颗、每项封存"
C50 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 220 | contains "- **〔裁定：11-20 12:19，Q12〕** 输入缺失（某个来源的赢家集或某个目标账本因写明的原因不可用）：不是停止。写明原因的输入缺失只让依赖它的量记 NA，不"
C51 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 66 | contains "for nm in REQUIRED_PRODUCTS:"
C52 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 68 | contains "raise Stop('seed_products', 'required seed product not listed')"
C53 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 175 | contains "P = Products(root)"
C54 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 260 | contains "pl = load_ledger(P, s, 'eps%d' % ei, final)"
C55 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 284 | contains "stage = 'item11'"
C56 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 290 | contains "out = assemble(cfg, root, final, passers, complete, agg, results, pairs, n2, D, R, de"
C57 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 214 | contains "- **门槛 `m_mm`**（`wrap_cl168.py` 只在表 4 第 2 项的三档计数与恰在边界的计数里用到它；这一项在 nuPlan 上是事后指定、不在登记内"
C58 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | contains "- Δ_W = 0.01 × 通过可用性门的各颗种子 S0 的 Top-1 ADE 在最终评估窗口集上的场景等权均值的平均（与 nuPlan 的 Δ 同一规则）。它在全部"
C59 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 400 | contains "- **重抽**。本稿定义的量（第 9、10、12 项与第 13–15 项）用一张 20,000 行的场景重抽索引矩阵，百分位区间（`numpy.quantile` 线性"
C60 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 11 | contains "- **R1-3 主读取入口（每颗一次）**：进入前核 T1/E8 的模型级主账本回读，或负责人预先入账的两种子后备与相应签核；算 T1 的范围；[C210] 写出噪声读"
C61 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 73 | contains "K3b R/A three-seed incoming transfer \| Original incoming cross-seed transfer averages"
C62 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 126 | contains "cols += ['%s_total_mm' % nm, '%s_increment_mm' % nm]          # authorized keys and g"
C63 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 133 | contains "ctx['W'].csv('seed/%d/ARM_GAINS.csv' % seed, cols, rows, 'KJ')"
C64 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 172 | contains "rows = P.csv(s, 'ARM_GAINS.csv')"
C65 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 182 | contains "v = np.mean(np.stack([gains[s][x] - (gains[s][z] if z else 0.0) for s in passers]), a"
C66 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "4. 三颗种子全部训练结束之后，才做评估真值的读取；每颗种子读一次，真值留在该进程的内存中，本补充说明与冻结版登记的全部打分与描述量都由这一份真值算出（第 9、10 项见"
C67 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 149 | contains "g = np.array([r['g_' + d] for r in pairs[p]['cl168']['rows']])"
C68 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 154 | contains "T = (Qd[src[0]] + Qd[src[1]]) / 2.0"
C69 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 185 | contains "if finals[s]['ids'] != final or finals[s]['ordered_ids_sha256'] != ids_digest(final)"
C70 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 37 | contains "282 · S1 · Site value \| PS §2, §3, §5 \| Equal-seed means over gate passers, intervals"
C71 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 71 | contains "K2 R/A \| Registered additive and count-matched menu controls (D/U1/U32/Uall and adjac"
C72 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 116 | contains "K31 vs legacy reader \| CL436 items18 has a reshape using 14, while the dispatch requi"
C73 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 9 | contains "- **R1-1 items18 的菜单形状**：`items18.py` 第 80 行写死 `reshape(14, L)` [C82]。新模型按登记的物理身份把替换收"
C74 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 80 | contains "D = (J[0] - J[1 + n_occ:]).reshape(14, L) if L else np.zeros((14, 0))"
C75 | line | T5\cl436_womd_reader_implementation\code\womdr\preflight.py | 59 | contains "if r.get('status') != 'cached' or len(sl) != 15 or any(x is not None for x in sl[nv:]"
C76 | line | T5\cl436_womd_reader_implementation\code\womdr\preflight.py | 64 | contains "if int(m['n_occ']) != k or int(m['L_w']) != L or k > 14 or (L > 0 and k != 14):"
C77 | line | T5\cl436_womd_reader_implementation\code\womdr\seed_main.py | 169 | contains "W.seed_state(seed, 'access')                                  # state recorded before"
C78 | line | T5\cl436_womd_reader_implementation\code\womdr\seed_main.py | 173 | contains "for sid, valid, gt in prov.scan(seed, prenative):"
C79 | line | T5\cl436_womd_reader_implementation\code\womdr\seed_main.py | 224 | contains "if n_actions != 1 + n_occ + 14 * L + n_occ or len(arrays['a_type']) != 1 + n_occ + 14"
C80 | line | T5\cl436_womd_reader_implementation\code\womdr\wrappers.py | 20 | contains "K = 14"
C81 | line | T5\cl436_womd_reader_implementation\code\womdr\wrappers.py | 67 | contains "if len(dele) != n_occ or len(swap) != n_occ * L_w or (L_w >= 1 and n_occ != K):"
C82 | line | T5\cl436_womd_reader_implementation\code\womdr\receipts.py | 429 | contains "exp.update({'U_vectors_N1b_%d' % i: 14 * tot['sum_kL'] for i in range(4)})"
C83 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 285 | contains "pre = (q % L < 32) if method == 'N1' else (q < 448)"
C84 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 286 | contains "if int(pre.sum()) != 448:"
C85 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 356 | contains "pre = (q % L < 32) if method == 'N1' else (q < 448)"
C86 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 357 | contains "if int(pre.sum()) != 448:"
C87 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 65 | contains "候选数对齐版 \| L_w ≥ 32 的窗口上 N1 每槽取抽次 0–31，共 14 × 32 次；N1b 取前 448 次；与同窗 U32 并列 [C29][C30] \|"
C88 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 30 | contains "P6 A sensitivity \| **F0-36-weight6** restores six q values and largest-minus-second-l"
C89 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 31 | contains "P7 R unavailable \| Literal pwADE = sum_k p_k ADE(T_k,y), not ADE(sum_k p_k T_k,y); F1"
C90 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | 89 | contains "scores = out["pi"][center].sigmoid()"
C91 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | 605 | contains "scores = F.log_softmax(scores, dim=-1)"
C92 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils.py | 1003 | contains "pred_probs.append(scores[i])"
C93 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 108 | contains "top=int(scores.argmax());xy=np.asarray(xy,dtype='<f8');scores=np.asarray(scores,dtype"
C94 | line | T5\cl436_womd_reader_implementation\code\womdr\preflight.py | 131 | contains "if t1.dtype.kind != 'i' or not np.array_equal(t1.astype(np.int64), np.argmax(p, axis="
C95 | line | T5\cl436_womd_reader_implementation\code\womdr\preflight.py | 134 | contains "if abs(math.fsum(row.tolist()) - 1.0) > TOL_PSUM:"
C96 | line | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | 55 | contains "if abs(math.fsum(p.tolist()) - 1.0) > 1e-6:                              # CL152:53,2"
C97 | line | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | 57 | contains "pw[j] = math.fsum(float(p[k]) * float(pm[j, k]) for k in range(6))       # CL152:224"
C98 | line | T5\cl436_womd_reader_implementation\code\womdr\seed_main.py | 233 | contains "per_mode=True)"
C99 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 26 | contains "P2 R/A \| Native Top-1 is the first maximum of each action's stored scores; J_a = 1000"
C100 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 118 | contains "Native scores vs probability consumers \| Main F0-29 and the sole labelled weight6 sen"
C101 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 572 | contains "- 正幅生产与逐种子封存，各记日期；三颗种子共 30 套封存在签署的全种子根清单里核对一致（`SPEC_CL308_v0_2.md` 第 11 行）。"
C102 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 574 | contains "5. 最终放行读取器（读取器放行）：要求三颗种子都训完、本补充说明已打时间戳、封存与闸的回执齐全并签收、整合打分程序与替身等价。之后每颗种子读一次真值；运行失败即停。"
C103 | line | T5\cl436_womd_reader_implementation\code\womdr\release.py | 229 | contains "if keys != sorted((s, m, a) for s in SEEDS for m, a in CL308_PARTITIONS) or"
C104 | line | T5\cl436_womd_reader_implementation\code\womdr\release.py | 232 | contains "raise ReleaseRefused('CL308 root does not list the 30 sets')"
C105 | line | T5\cl436_womd_reader_implementation\code\womdr\release.py | 253 | contains "MANDATORY_STAGES = ('arms', 'item12', 'noise')"
C106 | line | T5\cl436_womd_reader_implementation\code\womdr\seed_main.py | 144 | contains "gates = RC.bind_noise_gates((cfg.get('noise_gates') or {}).get(str(seed)), seed,"
C107 | line | T5\cl436_womd_reader_implementation\code\womdr\seed_main.py | 149 | contains "if not ns or ns != gates['positive_seal']['sha256']:"
C108 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 37 | contains "CL308_PARTS = [(m, a) for m in ('N1', 'N1b', 'N2') for a in range(len(AMPS[m]))]"
C109 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 153 | contains "if sorted(self.by_part) != sorted(CL308_PARTS):"
C110 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 333 | contains "for ai, amp in enumerate(DELTAS):"
C111 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 119 | contains "Perturbation, retest and round two \| Bind repeated/perturbed outputs and their K31 pr"
C112 | line | T5\cl436_womd_reader_implementation\code\womdr\common.py | 17 | contains "EPSILONS = (0.01, 0.1)                          # N2 amplitudes, index 0, 1"
C113 | line | T5\cl436_womd_reader_implementation\code\womdr\common.py | 18 | contains "DELTAS = (0.1, 0.3, 1.0, 3.0)                   # N1 / N1b amplitudes, index 0..3"
C114 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 102 | contains "T2 \| Noise production follows main-ledger production, not access to the main readings"
C115 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 226 | contains "- 触发：先要求每个来源在每个期望的场景（最终评估窗口集的每个场景）上恰有一条明确的赢家或弃权记录；对已到位的输入，任何意外缺失的记录或动作、重复、身份不符都是完整性停止"
C116 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 43 | contains "- **N1b：全对象同时扰动（v0.3 新增；用户 2026-11-18 13:22 裁定加入）**。第 17 轮两份回答各自指出同一个偏向：N1 的 14 × L_w"
C117 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 44 | contains "- **报告的量**（每颗种子、每个 δ；另报三颗的算术平均）："
C118 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 49 | contains "5. 候选数对齐的版本（保留，用户 2026-11-18 12:42）：在 L_w ≥ 32 的窗口上，N1 每个非 ego 占用槽位只取抽次 0 … 31（共 14 ×"
C119 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 406 | contains "- 第 9、10 项每颗种子的量用 98.75%（见第 9、10 项第 1 条；用户 12:22 确认）：均值类的量（P̄、平均收益、最坏损失、原生误差的变化、窗内 Sp"
C120 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 407 | contains "- 只报点值的：第 9、10 项跨窗口的 Spearman（P 对 H、H 对 H′）；第 9、10 项三颗种子的算术平均（噪声对照补充说明 01 第 5 项）；第 10"
C121 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 388 | contains "SEARCH_STATS = ('P_bar', 'signed_gain', 'worst_loss', 'rho', 'P_vs_H_spearman_replace"
C122 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 409 | contains "if len(passers) < 3:"
C123 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 420 | contains "for amp in DELTAS:"
C124 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 212 | contains "4. **候选数对齐版**。照噪声对照登记第 2 节第 5 项原文：在 L_w ≥ 32 的窗口上，N1 每个槽位取抽次 0–31，N1b 取前 448 次，各取窗内最大"
C125 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 408 | contains "- 候选数对齐版所并列的 U32：并列冻结版第 5 项对应的 U32 行及其原有区间，在同一批 L ≥ 32 的窗上复用（复审意见 7；第 9、10 项第 4 条）。"
C126 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 558 | contains "5. 每颗种子的读取里，先套用"自车第 21–50 帧有效"的资格过滤（2026-11-17 23:26 裁定），得到最终评估窗口集与它的序号（排序规则见第 9、10 项"
C127 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 329 | contains "u32 = ctx['aggregates']['items_1_8'].get('alignment_abstain_U32')"
C128 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 442 | contains "'item5_abstain_U32': u32}, int(sup.sum()))"
C129 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 43 | contains "- 三颗种子的算术平均只报点值，不另给带；读法只看各颗种子自己的带（冻结版第 5 节）。"
C130 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 218 | contains "- **第 1a 步缺记录或缺动作键**（用户 2026-11-20 10:47 裁定，P9；照第 31 轮 Fable 回答第 181–206 行）。完整性停止之后，重"
C131 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 229 | contains "- 这一失败与"动作网格已核对"的前提相矛盾，而三颗种子时每个 S 与 S′ 都用到每颗种子的赢家，所以任何一支都不出重测句。任何 u < 0 都列进失败报告，作为没有发"
C132 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 230 | contains "- 0.01 m 上的失败同样结束判读，因为它使 R(0.01 m) 这一前提存疑。"
C133 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 231 | contains "- 只用键的核对若把故障定位到原账本或赢家记录，范围扩及用到它的每个量，包括搜索的比值；这种情形须先有用户裁定，才能作任何判读。"
C134 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 173 | contains "Dp, cnt, fail, impl = join_source(final, winners[A], A, led[A], x['ledger'], '%d/eps%"
C135 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 182 | contains "integ['integrity_stop'].append({'target': B, 'epsilon': eps})"
C136 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 331 | contains "if integ.get('original_implicated'):               # spec 505: lead disposition befor"
C137 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 335 | contains "readings[k] = {'reading': hold, 'sentences': [], 'withheld': readings[k]}"
C138 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 554 | contains "if (results.get('integrity') or {}).get('integrity_stop'):"
C139 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 557 | contains "return {'reading': 'integrity stop', 'label': LIT_ITEM10_INCOMPLETE, 'sentences': [],"
C140 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 562 | contains "sent = [w['sentence'] for w in witnesses(F, tg, passers)]"
C141 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 232 | contains "- 照报的输出：未受影响的 R(ε)、T 与 S 的点值与带，H̄′/H̄ 的点值，未受影响的 T′ 与 S′ 的点值与带，各在登记的幅度上（复审意见 4；H̄′/H̄"
C142 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 282 | contains "- **第 2 支，优先判**：第 1 步通过后，任一颗种子的 S 或 S′ 有定义的上端 u < 0，即仅报该种子的 R 低于触发分支的迁移参照（S 对 T，S′ 对"
C143 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 61 | contains "E7 R/A \| Delta_W = 1% of passing seeds' mean all-final native Top-1 ADE in mm, fixed"
C144 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 413 | contains "**状态**（以 `cl253_core.state` 为准，按下面的顺序判；Δ 换成 Δ_W）"
C145 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 417 | contains "甲 \| 带下端 > 0，点值 ≥ Δ_W \|"
C146 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 419 | contains "丙 \| 带下端 > 0，带上端 < Δ_W \|"
C147 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 86 | contains "return K5.state(point, b[0], b[1], delta)"
C148 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 423 | contains "点值或带缺失、非有限：该终点记 NA，它的读法记"无法判定"，其余终点照报。"
C149 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 85 | contains "<!-- [C211] --><pre>For each of the three checkpoints, the best of 31L [single-object"
C150 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 86 | contains "If only N1b qualifies as high, its √31-larger displacement prevents attributing the c"
C151 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | contains "> For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1"
C152 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 248 | contains "> If only N1b qualifies as high, its √14-larger displacement prevents attributing the"
C153 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 522 | contains "txt = F.quote(244)"
C154 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 525 | contains "sent.append(txt.replace('[single-object / all-object]', word))"
C155 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 527 | contains "sent.append(F.quote(248))"
C156 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 252 | contains "> With the same number of tries, 0.1 m translations of one object or of all objects t"
C157 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 429 | contains "W4 \| 主正面终点 \| N6 − C-eval \| +5.12 [2.44, 7.80]（CL259；N6 是六个一次前向对照里事后最好的一个） \|"
C158 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 430 | contains "W2 \| 关键次要终点 \| S(F0) − N6 \| +2.50 [0.63, 4.37]，乙（CL259）。另：CL290 的 E1 = T2 − T1 = +1.36"
C159 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 75 | contains "K5 R/A extension sites \| Sites S5 (NDPNet) and S6 (DenseTNT): WOMD evaluation set, se"
C160 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 103 | contains "- 供体：直接用该模型 item 12a 实际抽到的供体，不重抽 [C41]。原代码的流是 `SeedSequence([20261118, 12, sidx, lexi"
C161 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 2 | contains "main ledger per seed 3299254 (S0 5858 D 148468 R 2996460 O 148468)"
C162 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 4 | contains "reading subset per seed (N1 0.1, N1b 0.1, N2 0.01 and 0.1, no O) 12294492 ratio to ma"
C163 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 5 | contains "curves per seed (N1, N1b at 0.3/1.0/3.0) 17978760 ratio to main 5.4493"
N01 | nocode | 评审建议、任务范围、审查方式及未实施事项
```
