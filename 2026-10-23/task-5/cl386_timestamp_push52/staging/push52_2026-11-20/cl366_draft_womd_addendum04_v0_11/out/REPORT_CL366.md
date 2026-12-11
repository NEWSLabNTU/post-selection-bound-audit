# CL366 回报：WOMD 补充说明 04 v0.11（草稿）

- 写于 2026-11-19 23:0x（本机时钟，UTC+08:00）。执行方：Claude Code。
- 依据：`DISPATCH_CLAUDE_CODE_DRAFT_WOMD_ADDENDUM04_v0_11.md`（`a4e8ef06b3416b89a5ecf981ae286e4512800036d0839c349745f93c143a8396`，本机重算相符）。
- WOMD 评估真值没有读过。
- 记号：T5 = `D:\Codex\2026-10-23\task-5\`；"v0.11 第 n 行"指 `out\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_11.md`；"Pn"指 `out\PENDING_ITEMS_v0_11.md` 的待确认项。

## 0. 过程与边界

### 对派发第 10 行的偏离（经用户准许）

- 派发第 10 行写"不用 workflow skill，不开子代理，不做多代理编排"。
- 用户在本会话里先后写道 "You can use workflow to help yourself do efficiently." 和 "No.I permit you to use workflow in this task espeacially."。据此本任务用了两次只读的 workflow：
  - 第一次 4 个子代理，分头从输入里摘事实，每条附 file:line 与原文。
  - 第二次 5 个子代理，各从一个角度挑错：逐字与比较、裁定的符合、承接清单的覆盖、引用的准确、待确认项。
- 子代理一律只读：不写文件，不连服务器，不跑程序。
- 四份交付文件都由本会话一人起草、修改。凡写进交付文件的事实，本会话都回原文核过。

### 边界

- **服务器**：没有连。
- **没有读的东西**：WOMD 评估真值、逐窗结果、任何 `results\`、`remote\`、`wave1\` 目录、封存的预测、confirmation 与 sealed。
- **做过的操作**：只算 sha256 与比较文本（`diff`，以及用 `grep`、`sed` 打印行）。没有改任何已有文件，只写了 `out\`。
- **v0.11 的做法**：先把 v0.10 原样复制到 `out\`（SHA 不变），再逐处定点改。

### 停止条件

没有触发：
- 列出的文件都在，SHA 全部相符（第 6 节）。
- 没有两条裁定在终点、层级、水平或真值读取安排上冲突。
- 没有哪条要求必须读禁止的内容。

### 输入清单之外读过的文件（第 6 节另列 SHA）

- **用于正文**：A1 准许用推送记录核 v0.10 的留档，第 9 节"时间戳推送"一行按核到的写。为此读了：
  - `cl322_timestamp_push50\` 的回报、派发与推送清单；
  - `cl316_timestamp_push49\` 的回报与推送清单。
- **只用于待确认项与本报告**：
  - `cl326_gate_round25_26\GATE_RECORD_ROUND25_26_v1.md`（P1）；
  - `cl320_rulings_round24\RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md`（P6）；
  - `cl359_rulings_cl168_permits\RULINGS_2026-11-19_2037_cl168_permits.md` 第 1–3 行（P2）；
  - `cl360_cl286_amendment03\PROMPT_CL286_AMENDMENT_03_DISPATCH.md` 第 6–7 行（P2）。
- **子代理还只读打开过**：
  - `cl347_timestamp_push51\` 的派发、清单与回报；
  - `cl286_noise_controls_execution\CODE_FREEZE_CL286.md` 第 1–10 行；
  - `cl337_noise_addendum03\NOTES.md` 与 `CHANGES_v0_1_to_v0_2.md`；
  - `cl308_womd_noise_controls_presealing\PROMPT_CL308_WAVE1_RESUME.md`。

  这些内容没有写进交付文件。

## 1. A1–A9 → v0.11 的位置

| 条目 | v0.11 位置 | 状态 | 说明 |
|---|---|---|---|
| A1 版本表加 v0.11 一行，"写于"留"[起草时间]" | 第 21 行 | 已做 | 留档写"未推送" |
| A1 v0.10 一行的留档 | 第 20 行 | 已做（已核） | 第 50 次推送，提交 `d9b5642b…`，13:00:57；推送清单第 4 行列着 v0.10 的 SHA（P2） |
| A1 "v0.11 相对 v0.10 的改动" | 第 25–38 行 | 已做 | 依据附 SHA；逐条列改动；末条写明没改的与改了的 |
| A1 "哪些内容是看到 nuPlan 开发集结果之后定的" | 第 118–119 行 | 已做 | 第 25 轮与方案 C 的由来；补充说明 03 冻结（16:58 裁定，冻结版写 16:59，`ab5ca9e5…`）；三件事的先后 |
| A1 第 134 行的 nuPlan 进度 | 第 199 行 | 已做（部分未核） | 写到 16:58 记录为止；之后的重新冻结、真值阶段与读取写"未核"（P2） |
| A1 标题与第 3 行的版本号 | 第 1、3 行 | 已做 | 派发没有逐字列出；交付完整的 v0.11 须改版本号 |
| A2 第 9、10 项总引与读法 | 第 131、144、145–190 行 | 已做 | 英文句逐字（第 3 节自查）；WOMD 搜索句的限定（位置待确认，P4）；重测句是否加限定待确认（P3.1） |
| A2 聚合与带（T′、S′、H̄′/H̄） | 第 133、292、293 行 | 已做 | 0.01 m 的带照冻结文本（P3.2） |
| A2 动作、方向与零分母 | 第 137、140、141 行 | 已做 | 缺键的后果待确认（P9） |
| A2 三颗种子的可用性、缺数与逐支判读 | 第 144、281、282 行与"读法"一段 | 已做 | 搜索缺带专条待确认（P5） |
| A2 读取与存储 | 第 142、392、395 行 | 已做 | 第 8 节第 2 条撤回了初稿加的闸 K 一句（P3.3） |
| A2 读取器与冻结交接 | 第 9 节第 419–421 行 | 已做 | 见 A8 |
| A3 W1 与层级照现稿，只记在第 10 节与改动说明 | 第 31 行、第 440 行 | 已做 | 正文未改；正文与 15:46 记录没有出入（第 4 节问题 15） |
| A4 两条描述读法：固定 95%，旁列 98.75%，"取决于水平" | 第 291、350 行 | 已做 | P13、P14 判分规则未改；第 365 行措辞的出入见 P6(ii) |
| A5 ML 课约束 | 第 8 节第 7 条（第 398–401 行）；第 0 节第 125 行 | 已做 | 13:17 记录第 1–3 条全部写入 |
| A6 第 10 节追加 | 第 437–443 行 | 已做 | 13:04、13:17、15:46 两条、15:53、16:44、16:58，各附记录文件名；原有条目不动 |
| A7 附录 A：披露 | 第 455–491 行 | 已做 | 8 条逐字；标题下注明待确认（P1）；与正文的重叠见第 3 节 |
| A8 第 9 节 | 第 405–425 行 | 已做 | 表头已改；表前说明状态来源；各行附 file:line，核不到的写"未核"并照录 v0.10；新增三行（未写 / 未写 / 未派发）；"用户裁定冻结"仍为"未做" |
| A9 其他不动 | — | 已做 | 表外 340 行与 v0.10 逐字节相同（`CHANGES_v0_10_to_v0_11.md` 第二节）；其余想改的写在第 5 节"建议" |

## 2. 承接清单第 1–7 条的覆盖

| 条 | 要求 | v0.11 落点 | 情况 |
|---|---|---|---|
| 1 | 版本沿革、第 25 轮与方案 C 的由来、补充说明 03 的冻结身份；更新 nuPlan 进度；区分三件事的先后 | 第 20–21、25–38、118–119、199 行 | 已覆盖。"最终状态须由执行记录核实"的部分写"未核"。"之后的预测封存"按 WOMD 的 CL308 写（第 119 行），因为 nuPlan 的封存早于这些裁定 |
| 1（§10 小条） | 第 10 节补 15:46、15:53 | 第 439–441 行 | 已覆盖，另照派发 A6 补了 13:04、13:17、16:44、16:58 |
| 2 | 总引加补充说明 03；搜索的次序、门槛与等号；两句英文；√14 限定；"nominal 98.75%"与场景独立限定；U32 单列；不设 WOMD 预测 | 第 131、144、148–164 行 | 已覆盖。限定的位置待确认（P4）；U32（v0.10 第 118 行）与"不设预测"保留未改 |
| 3 | T′、S′ 两幅度的带；H̄′/H̄ 点值；同一张 20,000 行矩阵逐行重算；更新带宽一句；第 7 项的带照旧 | 第 133、292、293 行 | 已覆盖。第 7 项的带（第 139 行）未改 |
| 4 | 动作键与赢家规则；Q′、T′、S′；旧 T 的分母不变；不倒推；附加在原→扰动方向上；零分母例外扩及新增量；`m_mm` 无关 | 第 137、140、141 行 | 已覆盖。缺键的后果清单没有说，列为 P9 |
| 5 | 三颗都过 CV 门才判；缺数；搜索缺带专条；第 1、1a、2–6 支；英文句"及场景独立限定"；0.01 m 不进判读；入向来源缺一条不补 | 第 144、166–190、281、282 行 | 已覆盖。"场景独立限定"用于重测句与 15:46 记录不一致，列为 P3.1；搜索缺带专条与 WOMD 的一般缺数规则的取舍列为 P5 |
| 6 | 每颗一次读取内兑现、跨种子查表、同一行序；不落盘禁写的量；读前替身通跑、解决行键停止项、确认封存、再冻结 | 第 142、392、395 行 | 读取与存储已覆盖。"解决行键停止项、确认封存、再冻结"的先后没有裁定依据，未写进正文，列为 P3.3 |
| 7 | 取数接入包装移植接口与整合读取器；替身验证；CL307 的认证范围；第 9 节的复审、推送、冻结状态 | 第 409–425 行（新增第 419–421 行） | 已覆盖。第 419 行按清单原意写逐场景的 H′ 与 H |

## 3. 8 条披露的覆盖与正文的重叠

8 条都在附录 A，逐字相同（`grep -xF` 各一行，v0.11 第 463、467、471、475、479、483、487、491 行）。正文的内容没有删，与附录相同或相近的地方如下（v0.10 行 → v0.11 行）：

| 条目 | 附录 A 行 | 正文里相同或相近的说明 | 正文没有、只在披露里的 |
|---|---|---|---|
| 16.2（MUST） | 463 | v0.10 第 93、99、186 行（v0.11 第 108、114、251 行）：W2 的对照由 v0.3 的规则定出（N1–N6 中增量最大、1e-6 mm 内取编号小）；v0.3 由"要看带"改为"按点值取最大"；早于 CL259 的结果 | v0.2 的规则是"与选择的配对上界低于 Δ"；"After round 16"；"Both rules select N6 on the delivered results" |
| 16.4（MUST） | 467 | v0.10 第 309–311 行（v0.11 第 375–377 行）：P6–P8 的概率 0.65、0.80、0.70。v0.10 第 218 行（v0.11 第 283 行）：两颗通过时照判。v0.10 第 144 行（v0.11 第 207 行）：供体的抽取与缩放 | 第 16 轮把安慰剂描述为"another matched future"；"两颗通过时判分是后来的扩展" |
| 20.1（MUST） | 471 | v0.10 第 190、194、284 行（v0.11 第 255、259、349 行）：供体照 S_donor（同 P3 速度层、别的场景、名次最近）；M2 的模型排除集与门槛重判；读法只说 M2 这个策略 | "审查方选了"现有的名次邻近供体池；"不限训练折" |
| 21.4（SHOULD） | 475 | v0.10 第 96、284 行（v0.11 第 111、349 行）：M2 在 WOMD 上的读法写于 CL290 之后、与 CL290 设计的写法不同；出手窗口与模型可能跟着不同 | "CL290 登记的两个分支都不适用于整个为负的 M2 带" |
| 22.1（MUST） | 479 | v0.10 第 120 行（v0.11 第 138 行）：`m_mm` 的规则、参照种子与没有种子通过时的处理；nuPlan 的出处 CL189 第 23 行 | "审查方把这条指示当作满足了 Fable 由 D 改 B 的条件" |
| 22.3（MUST） | 483 | v0.10 第 119、121 行（v0.11 第 137、139 行）：第 7 项 95% 为主、98.75% 为辅，同一行不同字段；比值只报点值；N2 在同一批行内重算，前 2,000 行与普通种子对相同 | "继承的可用性门用 95% 带的上端"（正文第 133 行只说可用性门的带照 CL197） |
| 23.1（MUST） | 487 | v0.10 第 94、225、268 行（v0.11 第 109、290、333 行）：98.33% → 98.75% → 95% 的沿革；"复现"只用于 W1、W4 为甲；同一批行上 98.75% 判甲者 95% 也判甲 | "较窄的带可以新增甲"的一般说法 |
| 23.5（MUST） | 491 | v0.10 第 37、221–224 行（v0.11 第 52、286–289 行）：20,000 行与前 2,000 行；任何一次所需的重抽无定义即带报 NA；CL314 的覆盖率核对 | "扩展会改变带是否可得，而不只是百分位的稳定" |

## 4. 发现的问题（正文没有因此改动，除非注明）

1. **v0.10 第 299 行（v0.11 第 365 行）"只用于判分的带"已不准确。**
   - A4 之后，同一条 98.75% 带也列在两条描述读法旁边。
   - 措辞出自 12:22 裁定（`cl320…\RULINGS_…_1222…md` 第 12 行）。A4 规定判分规则不变，本稿没改（P6(ii)）。
2. **"行键停止"被读成了失败。**
   - 第 25 轮材料包第 115 行只写 WOMD 第一波"在键的往返核对中停下"，没写原因。
   - Fable 据此当作失败（`response_fable52\RESPONSE_ROUND25.md` 第 52、63 行），承接清单第 6 条写"解决行键停止项"。
   - 实情是以 YIELD 让出：训练保护线越线、用时预估越线（`REPORT_CL308_WAVE1.md` 第 7、9–16 行；14:49 记录第 28 行）。台账快照第 34 行也记了这处含糊。
   - v0.11 按实情写（第 119、416 行）。
3. **承接清单引用 v0.10 行号的错处。**
   - 第 3 行引 "v0_10.md:29–47"：那里是 v0.10、v0.9、v0.8 的改动说明，起点在 v0.10 改动块中间（该块为第 24–31 行）。
   - 第 1 条标题写"第 100、107 行"，引用写"100–107"，两处不一致；第 101–105 行与此无关。
   - 第 4 条标题写"第 116–119、122 行"：第 116–118 行是窗口序号、账本格式与 U32，与动作、方向和零分母无关；应是第 119–122 行。
   - 第 6 条引"326–331"，含了与此无关的第 328 行（C-train 表的封存）。
4. **承接清单漏写之处。**
   - 没有记 15:46 记录第 38 行的"句子用 Fable 的写法"，也没有记第 40 行的"第 1、2、6 支不变"。
   - 第 10 节只要求补 15:46、15:53，没有提 16:44、16:58（v0.11 照派发 A6 都补了）。
   - T′ = 1 只出现在第 7 条的测试里，没有对应的条款（v0.11 第 140 行补上）。
   - v0.10 第 217 行"N2 的第 0 步"的旧编号没有列出（v0.11 第 282 行已改）。
   - "每条规则都要求三颗种子"（v0.10 第 125、216 行）在补充说明 03 第三节之后要按各支的量词读（v0.11 第 144、281 行加了限定）。
5. **v0.10 第 9 节的状态与本节的状态来源不符或核不到。**
   - CL307 写"v0.3 在写"，实际 v0.3 已执行并有条件通过（`REPORT_CL307.md` 第 9、11、34 行）。
   - CL308 只写"v0.2 已出"，实际第一波已跑并停在闸 K（`REPORT_CL308_WAVE1.md` 第 7 行）。
   - v0.10 引的 `8371a071…`、`ff6a9e4c…`、`49209555…` 在本节的状态来源里都找不到。
6. **v0.10 第 106 行（v0.11 第 123 行）"近来每个 epoch 约 45 分钟"已过时。**
   - epoch 50–52 为 37.96、32.73、34.10 分钟，epoch 56 为 65.70 分钟（`REPORT_CL308_WAVE1.md` 第 107–108 行）。
   - epoch 57–62 约 17–23 分钟（`REPORT_CL307.md` 第 56 行）。
   - 第三颗种子是否训完：未核。A9，未改。
7. **版本表 v0.9 一行仍写"随第 49 次推送（计划）"（v0.11 第 19 行），与第 9 节"时间戳推送"一行（第 424 行）不一致。**
   - 后者按推送记录核到：`SHA256SUMS_push49.txt` 第 3 行，`REPORT_CL316.md` 第 4–5 行。
   - A1 只授权改 v0.10 一行（P2）。
8. **把关记录与核对报告的披露条数不同。** `cl326…\GATE_RECORD_ROUND25_26_v1.md` 第 56 行写"12 条披露（含降级的 21.4）"，`VERIFY_AUDIT_MUSTS.md` 总表是 13 条（8 + 5）（P1）。
9. **15:46 记录"之后"第 3 条（第 59 行）列 v0.11 要写的内容，只有第 26 轮第 1、2、4 问、披露附录与 ML 课约束。** 没有列第 25 轮与方案 C；重测句与方案 C 用于 WOMD，靠的是派发 A2 与承接清单（P7）。
10. **索引与台账快照与原文的出入**（快照只作线索，正文以原文为准）：
    - 台账第 35 行写"第 26 轮四问照现稿"；原文只有第 1、2 问照现稿，第 3 问改了 nuPlan 的草稿（15:46 记录第 21–26 行）。
    - 索引第 131 行 13:19 的更新写"写进约束一节"；原文是"'先后顺序'或'约束'一节"（13:17 记录第 14 行），也没有列 20 个分片号。
    - 两份快照都没有写补充说明 03 冻结于 16:59。
    - 索引第 131 行一处写访问记录"现为 42 条"，同一行 11:37 的更新写"末条为第 46 条"。
11. **12:24 之后另有一条适用于 WOMD 的用户决定，不在派发 A6 的清单里。** 索引第 131 行记"用户 12:26 同意回头审计第 16–23 轮的问询材料包……补充说明冻结前须处理完审计里的 MUST 条目"。原记录本次没有核，未写进第 10 节（建议 6）。
12. **CL308 规格是对着补充说明 04 v0.8 写的**（`SPEC_CL308_v0_2.md` 第 3 行），全文引的是 v0.8 的行号。
13. **CL307 报告第 201 行请审查方确认内存判据。**
    - 审查方 16:29 的把关记录已裁定（`cl341…\GATE_RECORD_CL337_REVIEW_AND_CL307.md` 第 55–59 行）。
    - 该记录不在派发第 2.6 节的状态来源里，第 9 节写"未核"（建议 7）。
14. **CL308 有两个停止时刻，指的是不同的事件。** `REPORT_CL308_WAVE1.md` 第 7 行与 14:49 记录第 28 行是 14:35:07（YIELD）；`REPORT_CL307.md` 第 54 行是 14:36:03（链在 k 处停止）。v0.11 用 14:35:07。
15. **A3 的核对。**
    - v0.11 第 314–317 行的终点表：W4 主正面、W2 关键次要、W1 与 W3 次要；W1 = S(F0) − C-eval。
    - 与 15:46 记录第 21–22 行一致，没有出入。
    - 第 26 轮第 1、2 问用户没有另提，按审查方的建议；第 10 节第 440 行照此写明。
16. **起草中由复核查出并已改正的问题**（记下，供冻结前的独立复审参照）：
    - 初稿在第 199 行引了 14:49 记录，超出派发"只用于第 9 节"的范围；已删。
    - 第 8 节第 2 条加的闸 K 一句没有裁定依据；已撤回，改列 P3.3。
    - 第 9 节 F0 一行把 v0.10 的"已完成"当作现状；已改为按 CL307 第 38 行核到的折表加"未核"。
    - CL298 一行漏了冻结记录第 5、94 行对 B 的记载；已补。
    - "续跑 16:37 派出"没有本机出处；已改为未核。
    - CHANGES 初稿把 v0.10 的行数写成 372（实为 371）；已改。

## 5. 建议（都不进正文，供审查方定）

1. 把版本表 v0.9 一行的留档改为"第 49 次推送，提交 `7126a963…`，11:42:51"（问题 7）。
2. 冻结时更新第 0 节的状态句（v0.11 第 123 行）：第三颗种子的训练与前向、epoch 用时、CL308 与 CL268 第二阶段（问题 6）。
3. 定 P6(ii)：第 365 行"只用于判分的带"的措辞。
4. 第 26 轮两份回答都要求披露两件事：层级是在 CL259、CL290 之后定的；S(F0) 是同一批日子上三个特征集里最好的一个（`response_fable52\RESPONSE_ROUND26.md` 第 25 行；`response_codex\RESPONSE_ROUND26.md` 第 7 行）。v0.11 第 314 行只披露了 N6 是六个里最好的。这不在 8 条 MUST 披露里，A3 也不许改正文。是否补一条披露，请审查方定。
5. 两份第 26 轮回答都把终点的带描述为"假定场景彼此独立"（`response_codex\RESPONSE_ROUND26.md` 第 7 行；`response_fable52\RESPONSE_ROUND26.md` 第 27 行）。v0.11 第 296 行只写以 checkpoint 为条件。15:46 的裁定只给第 9 项的搜索句加了这一限定。是否在第 7 节"带"里加一句，请审查方定。
6. 核读 12:26 用户同意的原记录；若属于 WOMD 的裁定，下一版补进第 10 节（问题 11）。
7. 若审查方认可 `cl341…\GATE_RECORD_CL337_REVIEW_AND_CL307.md` 作为状态来源，第 9 节 CL307 一行可写上 16:29 对内存判据的裁定（问题 13）。
8. 本稿冻结后，CL308 规格与跨种子包装的移植规格（CL306）应改绑 v0.11 的行号与第 1a 步（问题 12；第 9 节第 419–421 行）。
9. 冻结前再按当时的执行记录核一遍第 9 节：CL308 续跑、第三颗种子、CL268 第二阶段、统一入口。
10. 冻结前的独立复审请一并看 `PENDING_ITEMS_v0_11.md` 的 P1–P9。

## 6. 输入文件的 SHA-256（本机重算，全部相符）

### 派发第 2 节所列（33 份，`sha256sum -c` 全部 OK）

| 文件（T5 下） | SHA-256 |
|---|---|
| `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` | `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9` |
| `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` | `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313` |
| `cl323_verify_audit_musts\RULINGS_2026-11-19_1304_reasks_and_must_verification.md` | `09e8bb2bca3774f1fc5a270ed7d173964892d2351b809f55786fa945d91542a0` |
| `cl325_ml_course_womd_hold\RULINGS_2026-11-19_1317_ml_course_womd_hold.md` | `704fe96c3a8a614a307c4105f58d5e7789ed505db6c70d24789bb1d7ebfdcba2` |
| `cl329_cl308_stop_and_cl286b\RULINGS_2026-11-19_1449_cl308_wave1_stop_and_cl286b.md` | `5634f7cf50ac1bbe7cfdca1302683a529bd826f7fb4e9dad61bbd316d01aaf89` |
| `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md` | `0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e` |
| `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1553_option_C_and_round27.md` | `9f80de30087e9d58545132750f86f7eef374aedd28c07351d088b8927c9c2301` |
| `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1644_branch2_diagnostic_literal.md` | `d578998f5f364eb870d1481dad116bd06803341dd14eae51391651e26133daac` |
| `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1658_addendum03_freeze.md` | `e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc` |
| `cl265_womd_addendum04\RULINGS_2026-11-19_1142_endpoint_level_and_gpu_rule.md` | `88b08b5cd32950f1da8de50495970d9717120a16535deac4f458e2182d444154` |
| `cl337_noise_addendum03\WOMD_CARRYOVER_FOR_ADDENDUM04_v0_2.md` | `d481a2e1c5be74fe0534f2415c18d18fd18f14197830647f527a2993004b2057` |
| `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` | `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79` |
| `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` | `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89` |
| `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md` | `9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820` |
| `cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` | `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504` |
| `cl337_noise_addendum03\DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md` | `f8f6f3c7064370263d3c28ad4320fec9aa44187117a884483f4393067bdaaad1` |
| `cl337_noise_addendum03\SPEC_CL286_AMENDMENT_01_v1_0.md` | `c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85` |
| `cl341_gate_cl337_review\GATE_RECORD_CL337_REVIEW_AND_CL307.md` | `a4c2b38855ded6d57166b7ae1eaa38d9f4685423c2c73d69cbe428b2cfa6beb3` |
| `cl345_gate_cl337_final\GATE_RECORD_CL337_FINAL.md` | `c59762d992a6b1430e3d969b66cde2a458890f0ff60c7b823c85159bdb79c50e` |
| `cl168_cross_seed_s2_s3\cl168_cross.py` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` |
| `cl334_external_view_round25\PACKET_ROUND25.md` | `9d7f20864eb4c878eebdd6b0db938728ff2f6266215e6248129ac1b77d2046ad` |
| `cl334_external_view_round25\response_codex\RESPONSE_ROUND25.md` | `ad7ae5bd85fc36cf8a8c9a4bda89b18fb5ecc6f0e91e9804d5c85e8dcbf76992` |
| `cl334_external_view_round25\response_fable52\RESPONSE_ROUND25.md` | `6bb1ef2611787aa3140fd93b3ce6f79bd11061e9d7a3e7cf3b0b63680a3e9555` |
| `cl335_external_view_round26\PACKET_ROUND26.md` | `f09c60e96ab008aa27575708cbf384c25c9f18b048429edcaaf9d11fa08f89c0` |
| `cl335_external_view_round26\response_codex\RESPONSE_ROUND26.md` | `54670998b32d6c71c71f4e77e17c499cc134edb3beb43df5b83e99f0fd5420fb` |
| `cl335_external_view_round26\response_fable52\RESPONSE_ROUND26.md` | `27fe8820fef4f2f4fdcb401568b6b77624373fa1d49325cac0e4ca51d4adf2a0` |
| `cl323_verify_audit_musts\VERIFY_AUDIT_MUSTS.md` | `ead3ab16fa1c7e3a854a5b9ee32bff4201852ac2bc39811da504dcfcddd1728c` |
| `cl307_womd_independent_recomputation\REPORT_CL307.md` | `2ac070ac257c8f418976cef68572010ef2c2dcf55bee0d8aa9cf67dee37a0a73` |
| `cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md` | `5e17c74b63200563d022682f3b3bcd22d02fe2ac136e584b7d89c6e81d43c88b` |
| `cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1.md` | `4e2547800305274843fef7cf4d92b3a5c4c4bd4c2122493b254074d3d8e28fd9` |
| `cl298_womd_one_forward_port\CODE_FREEZE_CL298_v3.md` | `83e952e98ef3cd8101a5f37bf1e2ae476c0937d364daeafa73c3c844fdf5b33c` |
| `cl365_draft_heldout_registration_v0_2\inputs\INDEX_SNAPSHOT_2026-11-19_2147.md` | `af3f643673545c4255e3a2b88dbaec0de878dac9ab1ec65f3aa14e25d8259457` |
| `cl365_draft_heldout_registration_v0_2\inputs\LEDGER_SNAPSHOT_2026-11-19_2147.md` | `0dcfc2b9352722104a855da133be985a67fbbc38cbedbe32a4391ad28e3a5319` |

### 派发第 2.6 节要求重算后记入的

| 文件（T5 下） | SHA-256 |
|---|---|
| `cl268_womd_training_ego_bias\REPORT_CL268_STAGE1.md` | `c8e24e6fcbea1279f5afa76e4af030813b17f7f2f9ff4826615b780632815db7` |

### 派发本身

| 文件（T5 下） | SHA-256 |
|---|---|
| `cl366_draft_womd_addendum04_v0_11\DISPATCH_CLAUDE_CODE_DRAFT_WOMD_ADDENDUM04_v0_11.md` | `a4e8ef06b3416b89a5ecf981ae286e4512800036d0839c349745f93c143a8396` |

### 输入清单之外、本会话读过并在交付文件里引用的

| 文件（T5 下） | SHA-256 | 用处 |
|---|---|---|
| `cl322_timestamp_push50\REPORT_CL322.md` | `d938fdea413e973df1c27d480e7877daf527749ad6b6983dfa354a411c372845` | v0.10 的留档（A1、A8） |
| `cl322_timestamp_push50\staging\push50_2026-11-19\SHA256SUMS_push50.txt` | `b77a9aa45cb4c486e58c2a7d9bff6c8f05d781cd162742410b79c07330a6076f` | 同上；与派发指定值相符 |
| `cl322_timestamp_push50\PROMPT_CL322_timestamp_push50.md` | `e4936d7fec3e519be0b6423e07c14b720a071aae3a25043df826fd1c75eee8a3` | 清单 SHA 的指定值（第 17 行） |
| `cl322_timestamp_push50\verify\push50_2026-11-19\cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` | `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9` | 推送核验克隆里的 v0.10，与原件相同 |
| `cl316_timestamp_push49\REPORT_CL316.md` | `eab2380052017fb2503cd5333bffc24e9f7ed3faf1303af51b27e6fdc2db7257` | v0.9 的留档（A8 第 9 节） |
| `cl316_timestamp_push49\staging\push49_2026-11-19\SHA256SUMS_push49.txt` | `1e8d02dae00f372e1a9ea4f382425816b39a6fd65980fd62641172d272d78739` | 同上 |
| `cl326_gate_round25_26\GATE_RECORD_ROUND25_26_v1.md` | `79de518f9bade12468a6474b9e083df7af316a97efdfa17ad9febc4a8c327b4e` | P1、问题 8 |
| `cl320_rulings_round24\RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md` | `57310db7877abaf5fdb598f4b1b936ac9353242946fa346e45cea06898bb8468` | P6、问题 1 |
| `cl359_rulings_cl168_permits\RULINGS_2026-11-19_2037_cl168_permits.md` | `8ed97f179d0f9b4b34a5a9f1c42e370703fdee7273abb81cfd988e24d5d9ff78` | P2（只读第 1–3 行） |
| `cl360_cl286_amendment03\PROMPT_CL286_AMENDMENT_03_DISPATCH.md` | `08ec78c3f6057547b47c8b26646af37ef93ccf0f969c356a48c3ec29ac7c1203` | P2（只读第 6–7 行） |

## 7. 交付文件的 SHA-256

| 文件（`T5\cl366_draft_womd_addendum04_v0_11\out\` 下） | SHA-256 |
|---|---|
| `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_11.md`（491 行） | `233a4916f90f810a9a781f981acd09dc346d2c2ecf282b3ef84cfa539e02c774` |
| `CHANGES_v0_10_to_v0_11.md` | `b4147519586bbedac6e31f75b2cf20954c59f2b8a33088723c8b4398a71109a1` |
| `PENDING_ITEMS_v0_11.md` | `5399d672cac576c5af46ab152b7f8aa3df9fc2c65ff4fa0ef542f4adc4caf458` |

本报告自身的 SHA 在回复中给出。

## 8. 交付前自查（派发第 5 节末）

- A1–A9 每条都有落点：见第 1 节。
- 英文句与冻结文本逐字一致：
  - 补充说明 03 的 8 句：v0.11 第 152、156、160、172、174、178、182、186 行与原文逐字相同，字符串比较全部相同。
  - 8 条披露：`grep -xF` 各一行。
- 表外文字与 v0.10 逐字一致：`diff -d` 只有 22 个差异块，全部在改动表内；v0.10 其余 340 行逐字节相同。
- 没有把 nuPlan 专属的裁定搬进来：
  - 第 26 轮第 3 问、nuPlan 待办、第 27、28 轮、CL168 写表区间、桌面端门槛、cl365 都没有进正文。
  - 14:49 的审查方裁定只用在第 9 节。
  - cl359 只在 P2 里作为线索提到，没有进正文。
