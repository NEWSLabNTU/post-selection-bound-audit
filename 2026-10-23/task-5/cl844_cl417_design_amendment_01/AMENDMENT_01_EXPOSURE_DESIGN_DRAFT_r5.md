# 冻结暴露设计 v1.0 修订 01 草稿 r5：方向只来自重复过的一对、e 旁报车号刀切标准误、第二对增加触发条件、第二对可提前训练

级别 3 - 写错的代价是在一次性的 dev 读数上用错读法、错的追加规则或错的盲态边界，读后不能改；恢复途径是签字前可改，签字后、本轮 dev 标签读取前仍可另出修订。
Action: none
写于 2026-12-01 16:34，CL765 M_Y terminal originals handoff(2)。使用已同步 research-core [C29]、CL635 核对纪律 v4、提交检查 v5。本页替代未签 r4 [C28]；相对 r4 只补 M3 暂定状态中的等待启动，以及它与不可用的边界。M1–M4 的其余科学规则保持 r4；实现缺口另外走放行走查。输入与理由见下文和前序绑定；写入本新件；无运行或花费；经负责人按确切字节签字后生效。[N01]

## 0 两轮 GPT 意见的处置

终审 CL844 的处置沿用 r2 第 0 节，下列各项按差异确认改正 [C21][C22]：

| 差异确认的意见 | 处置 | 理由 |
|---|---|---|
| "不追加"推不出"三个 Q 的带都含 0"：辅助指标可能科学上无带 | 采纳，M3 写成按可用带判定，缺带记 NA、不阻塞 | r2 默认三条带都存在，不对 [N01] |
| 终局逐 Q 不明确：合并窄带而端点为 0、合并宽带与点值条件的先后 | 采纳，终局改为逐 Q 的有序表 | 每个 Q 对应一句主句 [C17][C20] |
| M4 漏了"有空卡且无主线排队才可提前开训"的硬条件；未提前训练时触发后怎么办 | 采纳 | 负责人 14:37 第 4 条原话就是硬条件，r2 写成"开训前记录"，是我把他的条件弱化了 [N01] |
| r2 第 0 节说"本修订不改第 179–198、267 行"，与 M3 改写第 187–198 行矛盾 | 采纳，改为优先关系 | 我自相矛盾 [C14][C20][C06] |
| 选择偏差的表述过宽；单调性的说法要收窄 | 采纳 | 偏差只针对触发排零的那个 Q、沿其观察方向 [N01] |
| S3 原则可接受 | 保留，仍待负责人确认 | — |
| M2 补 ē 定义与单位 | 采纳 | 小改 |
| 英文披露（"任何 dev 标签"、单数的 band、"is trained"、机制句缺条件） | 采纳，改在裁定草稿 r4 | "任何 dev 标签"不成立：其他线已经读过 dev 标签，我写错了 [N01] |

## 1 改动

**M1 方向的资格。** 修改 T2（第 171 行）[C08] 与终局表（第 187–198 行）[C09]：
- 只有主域的等块 e（J、H、Hdel 各自）可以写方向，而且按下文终局表的"重复可用、合并窄带"一行写。单独一对拟合，无论哪个 Q，都不写方向 [N01]。
- e_X、e_Y、δ、c、c − δ 只报带符号的点值、可算的名义带与覆盖，不写方向，不据符号作块别、机制或一致性结论 [N01]。第 130 行允许 e_X、e_Y 异号、第 146 行"方向"列的符号定义，都不变 [C10][C11]。
- 剔窗、逐个去掉、已知城市子集、三个未认证日、安慰剂只报数值，不取得方向资格 [N01]。

**M2 车号刀切标准误（描述，不进任何决定）。**
- 计算位置：对每个 Q 的
  - 首对原主域；
  - 追加后同一四模型共同支持上的首对、第二对、逐日合并。

  只在这四处计算，不对逐个去掉、已知城市子集等敏感性行再套一层 [N01]。
- 计算方法：
  - n 取该 Q、该支持里实际至少贡献一个有效 X 或 Y 日的不同车号数；
  - 每次从同一支持去掉一个车号的全部日子重算 e，保留配对、日内权重、Y 块取负与两块各半；
  - 合并时，两种子同时去掉同一车号。
- 公式：SE_jack = √((n − 1)/n · Σ_i (e_(i) − ē)²)，其中 e_(i) 是去掉第 i 个车号后的 e 点值，ē 是这 n 个值的算术平均；SE 与 e 的单位都是 mm [N01]。
- 记 NA 的情形：原支持里任一目标块为空；n < 2；任一次去掉造成某块为空。记 NA 时列出原因、n 和每次去掉后两块各剩几日 [N01]。
- 某块不足 5 日但至少 1 日时，照给点值（5 日线只管 D5 带）；非有限数或身份不一致按完整性分支处理 [N01]。
- 标注："固定拟合的、删一车号的描述性 SE，完整主域 X 5 车、Y 2 车"。不用它设门、造区间，也不用它推断训练波动 [N01]。

**M3 第二对的触发。** 修改第 54 行 [C12]、T3（第 173 行）[C13] 与触发表第 187、188 行 [C14][C15]。判定由同一个封存触发脚本对未舍入值作出，按下面的顺序取第一条适用的 [N01]：
1. 完整性或封存事故：保全记录，停下，等负责人裁定（原第 179 行）[C23]。
2. 门或回执未齐：未到触发，不作决定（原第 181–185 行）[C24]。
3. 首对 e(J) 科学上无带：不追加，终局"精度未定"（原第 186 行）。即使 H 或 Hdel 的带排除 0，也不替 J 触发 [C25][N01]。
4. e(J) 的半宽 w > Δ：追加（原条件，第 173 行的七编号、主域、未舍入比较都不变）[C13]。不论 H、Hdel 有没有带。
5. w ≤ Δ，且 e(J)、e(H)、e(Hdel) 中至少一条**可用**的主域带严格排除 0（L > 0 或 U < 0，端点为 0 算含 0）：追加 [N01]。H 或 Hdel 科学上无带时记 NA 和原因，既不算含 0，也不阻塞另一条带的排零。把 H、Hdel 纳入这一条是审查方补充 S3，待负责人确认 [N01]。
6. 其余：不追加。

对外只公布第 177 行的"追加／不追加"一位；w、比较、触发原因、各带是否可用都留在封存记录内，日志不得区分追加原因 [C05][N01]。已知 J 有带时，"不追加"只说明 w ≤ Δ 且可用的带都没有排零；只有另知三条带都可用，才能推出三条都含 0。这一点照记、披露 [N01]。接收决定的人不得据此改任务、支持、重跑或择报；终局放行后再披露走的是哪一支 [N01]。

**终局（逐个 Q，按顺序取第一条适用的，每个 Q 只有一句主句）。**

| 状态（已排除完整性事故与回执未齐） | 该 Q 的主句 |
|---|---|
| 首对 e(J) 科学上无带（上面第 3 条） | 三个 Q 都写"精度未定"（由 J 无带导致的程序终局），逐项列可算的点、缺带原因与覆盖（原第 186、194 行）[C25] |
| 首对有带，未追加（第 6 条） | "方向未定（单对）"，列可算的带、缺带原因与覆盖（改原第 195 行）[C09][N01] |
| 已追加，第二对仍待启动、训练或验收完成，且尚未确定不可用 | 首对原支持与原记录标"暂定"，不放行方向（两种触发都适用）；这是过程状态，不是终局句子 [N01] |
| 已追加，第二对不可用 | "已触发，重复不可用，方向未定"，列原因，不做第三对；完整性事故仍按第 179、190 行停报（改原第 196 行）[C16][C23][N01] |
| 第二对可用，该 Q 合并带宽于目标或科学上无带 | "在登记的设计日、两对种子下未达精度目标"，列覆盖与带或缺带原因，不再看点值（原第 198 行优先）[C20][N01] |
| 第二对可用，该 Q 合并带半宽 ≤ Δ | 同时满足以下两条才写方向，按该 Q 的原定义写"名义上更高／更低"：合并带严格排除 0；两对在同一四模型共同窗上各自的未舍入 e 点值都严格与合并带同号。其余情形（含 0、端点为 0、任一点为 0、缺失、异号、与合并带方向不符）一律写"方向未定"，并列出原因（改原第 197 行）[C17][N01] |

等待资源或启动本身不构成“第二对不可用”；按事前权限/恢复规则已确定不能合法完成时，转不可用行，不能继续暂定；完整性事故仍优先停报。本说明覆盖原第 196 行“未启动”的等待情形，不增加运行、重训或第三对权限。[C16][C23][N01]

第 200 行：合并算术不变；"停在一对或两对取决于宽度"改为"取决于 M3 的第 4、5 条"[C18][N01]。

**M4 第二对可提前训练（独立的调度许可）。** 修改第 54 行 [C12]：
1. 修订签字并完成相应启动走查后，执行方只读核实两件事：241 有未被占用的卡；没有已排队的主线任务（Wayformer、MTR、CL286 等）。两件同时成立才可提前开训 [N01]。核实结果与资源归属、训练和存储预算一起记录。只有一张空卡时两臂先后训练，并事先写明主线需要这张卡时怎么处置 [N01]。
2. 任一件不成立，就不提前训练，等有效触发 [N01]。
3. 每臂事先绑定：删表（与首对相同）、配方、种子 20261008、单一运行身份、第 100 个 epoch 的末轮检查点 [N01]。每臂一次运行，不比快、不挑检查点。中断按开训前写定的恢复规则续跑；没有对应权限就记为不可用，不因首对结果换候选或重训 [N01]。
4. 第二对任何时候都不做训练窗口正对照（负责人 14:37 第 1 条）。触发前也不做 matched F3、dev 打分，不看任何误差 [N01]。
5. 首对取得有效触发回执；首对的决定不读取第二对是否存在或可用 [N01]。
6. 追加后：已提前训练的，启用已绑定的候选；未提前训练的，按第 3 条的绑定开训。两种情况都逐臂过 F3、全量打分、T6、同臂对账，再到合法终局 [N01]。
7. 未触发时，按实际情况记为"未训练／部分训练／已训练未使用"。已花的卡时照记，不能退回 [N01]。

**与原条款的优先关系。** 第 177、181、183 行的"派出第二对"，在 M4 下指"启用第二对作 dev 评价"；第 187、188、195–198、200 行按本修订；第 267 行"先一对按精度至多追加一对"改按 M3 的第 4、5 条 [C05][C06][N01]。其余次序（逐臂 F3 → 全量 → T6 → 同臂对账、§7 其余 dev 前提、留出登记与 7b 批准）照原文 [C06][N01]。

## 2 审查方补充（待负责人确认，非已裁定内容）

- **S3：** M3 第 5 条扩到 e(H)、e(Hdel)。不扩，则 H 单独排零时不能要求重复，只能写"方向未定（单对）"。H 是预言机余量本身，它的方向对论文比 J 更重要 [N01]。

## 3 不改的

Δ、D5 的估计与带、T2 的禁止用语、合并算术、F3 与其余 dev 前提、第三层跳过、留出登记与 7b 批准，都不改 [C06][N01]。

## 4 实现

T3 现有实现只按 J 的宽度追加 [C19]。签字后，M2、M3 的实现走放行走查：先在合成输入上演练，每类给出预期分支，再冻结实现摘要。演练覆盖 [N01]：
- 完整性失败与回执未齐的优先级；
- J 无带，而 H 排零；
- w > Δ（辅助带有或无）；
- w = Δ 与 w < Δ 两侧：
  - J 排零（正、负两侧）；
  - 只有 H 排零；
  - 只有 Hdel 排零，且 H 无带；
  - H 无带、Hdel 含 0；
  - 三个 Q 都含 0；
- 端点恰为 0；
- 对外记录只有一位；
- 合并窄带而端点为 0、两点同号；
- 合并宽带而两点异号。

## 5 风险与限制

- 第 5 条按首对结果选择是否重复：触发排零的那个 Q，其入选估计存在沿观察方向被选择的偏差风险，合并的名义日带不校正这一选择、车号相关或重训方差。三个 Q 相关，两种子共用 dev 日。论文报出所有合法终局、原首对、共同支持上的两对与合并，不把"复现成功"推广到未经选择的种子或总体 [N01]。
- 每个 Q 都失去单对写方向的资格；各 Q 最终取得方向的机会可能改变，例如 H 触发重复后，J 的合并结果也可能得到方向 [N01]。
- 提前训练若最终未用，卡时照算 [N01]。

签字：＿＿＿＿（负责人，按本文件确切字节）

SUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md 本文件替代它，旧稿保留用于精确差异核对
SUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT.md 本文件替代它
SUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r2.md 本文件替代它
SUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r3.md 本文件替代它

```claims
C01 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT.md | 9ceef3951b3fc81227574287f233b422ca8d587bce21ccb811882d25fd1f8770
C02 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C03 | sha | T5\cl844_cl417_design_amendment_01\codex\REVIEW_CL844_CODEX.md | b064d32defb6df0e14e294d19e5ae5fbc8187d971cab591348c24c1704ca0bb0
C04 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C05 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 177 | contains "w 及比较保存在封存记录内"
C06 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 267 | contains "第三层跳过"
C08 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 171 | contains "仅在带严格排除 0 时描述方向"
C09 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 195 | contains "终局才检查 **w ≤ Δ 且（L > 0 或 U < 0）**"
C10 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 130 | contains "允许异号"
C11 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 146 | contains "各行注明 Q、种子或模型对、方向"
C12 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 54 | contains "只有 T3 可触发 20261008 一对"
C13 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 173 | contains "唯一触发量是 20261007 首对在七编号 26 天主域上"
C14 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 187 | contains "首对有效、带可算，w ≤ Δ"
C15 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 188 | contains "即使首对带全在零的一侧也只按宽度决定"
C16 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 196 | contains "已触发追加，但第二对因任何原因不可用"
C17 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 197 | contains "第二对可用，合并带可算且半宽 ≤ Δ"
C18 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 200 | contains "停在一对或两对取决于宽度"
C19 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 122 | contains "if width > DELTA_MM else"
C20 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 198 | contains "第二对可用，合并带可算但半宽 > Δ"
C21 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r2.md | 86a3658639cff84cf1f25b60c68898ae9009d5cf5c680316203ddd18541d9f4a
C22 | sha | T5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r2_CODEX.md | 289590ec50491240bdf635679b36312a1f161fee332e3cf3cd6561de15d67ca7
C23 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 179 | contains "完整性或封存事故优先于常规分支"
C24 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 183 | contains "未到触发"
C25 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 186 | contains "科学上无带"
C26 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r3.md | a3317dac533b8a6cd7023270f507da5a94f7c035656b5a315a8c537fd4120120
C27 | sha | T5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r3_CODEX.md | b47738000b85bbe31c8ed5f4db1c362cc23d1bc11eb58319f307929187f53ad3
C28 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md | 53dba5e57f5e90bbbaf5ba1c55f1147857770103060490be65b6f7142d839bb2
C29 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
N01 | nocode | owner's stated opinions, reviewer's dispositions of the GPT review rounds and proposed amendment wording; not statements about code behaviour
```
