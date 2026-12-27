# 把关记录：深度专项查新（同先验修正）的交付

Tier 1 - 若有错，论文里“同先验修正”这条贡献的措辞和引用会写错；投稿前可以重查改正 [N01]。
Action: none

写于 2026-12-23 21:15，主线总表（二）（Claude 对话）。收件：负责人。被把关的是会话「深度查新（同先验修正）」的交付 [N02]。本件含我封存判断里的概率，不给该会话看 [N02]。

## 一　结论

1. 交付按它的用途收下：五个问题都有答复，卡片能追到存档原文 [N02]。两份文件和派发件的摘要相符 [C01][C02][C03]。我抽了五张 A 级卡片对存档原文，都相符 [C26][C27][C28][C29][C30]。
2. 别的领域已经有这种成对比较，A 级 41 张 [C07]。轨迹预测与运动预测内没有找到 [C06][C08]。按封存判断里事先写定的读法，贡献句限定为“在轨迹预测的对象选择里第一次”，并引用别的领域的先例 [C04][C46]。
3. 我 12 月 23 日上午在台账里写过“支持对照设计是新的”。这句要收窄：把“改输入”和“同样信息修正输出”放在同一个冻结预测器上比，这个做法在别的领域不新；只是在轨迹预测的对象选择里没有见到 [N02]。
4. “轨迹预测内没找到”的检索覆盖，比报告正文读起来薄。范围 1 的 100 条不同检索式里，32 条从未得到接口答复 [C18]。报告（a）节列为主要检索式的 16 条关键词检索里，有 4 条没有答复，报告正文没有注明 [C19]。我在本对话里补跑了其中主题最近的 5 条，按题名没有成对比较 [C49]。这不推翻“没找到”；在补齐之前，“第一次”要带“据我们所知”和检索日期 [N02]。
5. 有一篇定不了级：Peisen Yang 的邻居选择稿，文件封存到 2027 年 10 月 [C22][C25]。摘要列出的对照都在输入侧，正文读不到，不能说它没有做输出修正对照 [C24][N04]。作者单位是同济大学嘉定校区 [C23]。它是目前与我们的设定最近的一篇：冻结预测器、固定个数的邻居、按模型敏感度打分，并做了穷举子集分析 [C50]。论文的相关工作必须处理它 [N02]。

## 二　核对表

表里的“复算记录”是我用自己的脚本从两份交付文件算出来的 [C05]。

| 项 | 出处 | 结果 |
|---|---|---|
| 卡片数 A 41、B 302、C 15、D 10，共 368 | 复算记录第 4 行 [C17] | 与报告相符 |
| 分母表（打开 1103，本可以做 1047，做了 424，没有做 623） | 复算记录第 13 至 17 行 [C16] | 与执行方的分母文件相符；各范围的类别之和等于打开数 |
| 分母是不是论文数 | 复算记录第 18 行 [C20]；报告第 192 行 [C21] | 不是。合并记录 1144 条，按第一个编号去重后 1083 条；“没有做”多数未经主会话复核；74 条读者备注写明只做了关键词扫描、图注扫描或只看摘要 |
| （a）轨迹预测内没找到 | 报告第 11 行 [C06]；复算记录第 7、8 行 [C18][C19]；补查记录 [C49] | 在打开过正文的范围内成立；检索覆盖见结论 4 |
| （b）A 级 41 张 | 报告第 35 行 [C07]；抽核 A06、A24、A25、A35、A37 [C27][C29][C28][C26][C30] | 五张与存档原文相符；其余 36 张我只读了卡片 |
| A 级按更严的口径剩多少 | 报告第 95、99 行 [C09][C10]；复算记录第 55、56 行 [C51] | 输出侧必须是处理同一冻结预测器的输出：29 张；再要求两端拟合时的真值相同：23 张 |
| （c）B 级 302 张，最早一篇 | 报告第 114、3714 行 [C11][C12] | 只读了卡片 B249，没有对原文 |
| （d）D 级 10 张，没有通用表述 | 报告第 128、152 行 [C13][C14] | 读了 D07、D09、D10 三张卡片，没有对原文 |
| （e）十三篇 | 报告第 156 行 [C15] | 读到的 11 篇里没有这种比较；ARNet 与 Who are my neighbors? 没有读到正文 |
| 两处越过机器人验证 | 报告第 5012 行 [C35]；派发件第 20 行 [C38]；复算记录第 19 行 [C48] | 两个网页只出现在报告 3.4 节的清单和第四部分，没有卡片 |
| 存档被覆盖十篇 | 报告第 5011 行 [C36] | 执行方自报；涉及的四张都是 B 级卡片；我没有核 |
| “比较目的”用转述 | 报告第 5002 行 [C37] | 抽核的五张，转述与原文所在行的意思相符 |

## 三　与封存判断逐条对照

| 条 | 封存时的判断 | 结果 | 现在的判断与理由 |
|---|---|---|---|
| 1　轨迹或运动预测内有 A 级 | 0.07 [C40] | 没找到 [C06]。驾驶规划有一张 A24，改的是生成器的条件表示，不是场景里的对象 [C08] | 不变。A24 是领域上最近的一张，要引用；它还报告了两侧各自按真值挑的上限 [C31] |
| 2　任何领域有 A 级 | 0.35 [C41] | 41 张；更严的口径下 29 或 23 张 [C07][C51] | 我估低了。我只读过一篇的对照就定了概率；“修正放在输入端还是输出端”在预报后处理里是老问题，这一块我没有想到 [N02] |
| 3　早于 2020 年的 B 级 | 0.65 [C42] | 有，最早核到 2004 年 12 月的一篇 [C12] | 相符 |
| 4　十三篇里至少一篇有这种比较 | 0.15 [C43] | 读到的 11 篇里没有，2 篇未读到 [C15] | 在读到的范围内相符 |
| 5　有 D 级的正面主张 | 0.25 [C44] | 有 10 张卡片，赞成与反对都有；没有一篇用通用说法表述 [C13][C14] | 我估低了。水文里有人主张先看输出端后处理之后提高是否还在 [C34]；驾驶规划里有人主张对方的信息不必送进规划模型 [C32] |
| 6　窄口径的“第一次”仍可写 | 0.85 [C45] | 可写，带两个条件：结论 4 的检索覆盖，结论 5 的那一篇 [N02] | 不变 |

第 2 条的来源，我猜对了一部分：大语言模型示例选择 12 张、多模态上下文学习 3 张、稠密检索 3 张，是我预想的方向 [C55][C56][C54]；天气与光伏后处理 6 张、视觉测试时适配 10 张、时间序列 4 张不在我的预想里 [C52][C53][C57]。

## 四　对论文的含义

### 可以写

- 在固定输入预算的对象选择里，据我们所知，此前没有把“实际换对象”和“同先验的一次前向修正”放在同一个冻结轨迹预测器上比；带结论 4、5 的条件 [N02]。
- 相关工作里写明这类对照的来历，并引用。我建议的一组（入稿前逐条核编号）[N02]：
  - 最早的：2020 年 1 月固定计算公式的一篇（A01），2020 年 9 月固定学出来的模型的一篇（A02）；报告第 35 行起的表 [C07]。
  - 形式最近的（同一个信号，一次用来选输入，一次用来处理输出）：A06 与 A25 [C27][C28]。
  - 同为审计的：A35，它把增益分到各个阶段，结论是更新提示没有可分辨的贡献 [C26]。
  - 时间序列里问“附带信息进模型还是进修正器”的：A37 [C30]。
  - 驾驶里的：A24 [C29]，以及主张类的 D10 [C32]。
  - 方法论主张：D09 [C34]。
- 别的领域里，两侧谁更好并不一致。按报告表里“数值方向”一栏，我自己归类：改输入更好 16 张，改输出更好 13 张，两端都改好于只改输出 1 张，不一致或接近 11 张 [C58]。这是按报告的措辞归的类，不含显著性判断；可以用在讨论里，说明这类比较在各领域都没有先验的方向 [N04]。

### 不可以写

- “提出同先验（或同信息）基线这一做法”，或不带领域限定的“对照设计是新的” [N02]。
- 把“选择类方法应当先与输出修正比较”写成由我们首先提出；各领域已有人这样主张 [C13]。
- 用分母表写比例，例如“多少比例的工作没有做这种对照”；分母不是论文数，“没有做”多数未经复核 [C20][C21]。
- “轨迹预测里确认没有”；只能写没有找到 [C06]。
- 不带限定的“输出修正能拿到选择的收益”。D07 的一个命题说，作用在中间表示上的每一个残差修正都对应一个输出端的修正 [C33]。由此推断：不限制形式时，同样信息下输出端不会更差，这个比较就没有内容；所以论文要写明我们比的是一次前向、限定形式的修正，“换对象减修正”量的是多做前向、真的改输入多买到的部分 [N04]。

### 给主线的提示（假设，待检验）

- 按卡片所记，41 张 A 级里只有 A24 报告了两侧各自的事后上限 [C31]；B068 用“随机 1000 次里最好的一次”作输入侧的上限 [C47]。没有见到用安慰剂未来给事后上限定标的。我们的整套账（事后上限、安慰剂未来的比值、同先验修正、实际换对象）在读到的卡片里没有对应物。依据是卡片，不是 368 篇原文，只作内部判断，不进论文措辞 [N04]。
- 别的领域方向不一，也很少有人给出“什么时候改输入更值”的可检验判据；A36、A37 的题目在问这个，我没有读它们正文里的回答 [N04]。总表（五）第 5、8 节已有我们自己的候选判据和封存的预测。若后两个模型的首读与封存预测一致，论文可以多一句机制性的结论，分量比“第一次做这个对照”重。现在只有三个 WOMD 格，不能当结论 [N02]。

## 五　交付里的偏差与处置

1. “比较目的”用转述代替原句：收下。原句可按卡片给的行号在存档里查到 [C37]。
2. 两次越过机器人验证：违反派发件第 20 行 [C38]。经过是取文脚本拿到验证页后，子代理改用普通 curl 打开了同一网址 [C35]。禁令为什么没有起作用：未查到。第三轮子代理的任务书里有这条禁令 [C39]；第一、二轮的任务书没有存档；三份越界扫描文件里按主机名没有查到这两条命令，所以不知道发生在哪一轮 [N04]。后果：两个网页没有卡片，没有进任何结论 [C48]。以后的检索派发里写两条：子代理任务书全文存档；禁令按行为写，同一网址一旦对取文脚本返回验证页或拒绝，本次运行里任何工具都不再请求它 [N02]。不要求重做 [N02]。
3. 子代理写到目录外、读自己的后台输出、覆盖十篇存档：执行方自报并自查，称没有打开 T5 的其他目录、没有连接服务器；我没有核 [C36][N04]。不要求重做 [N02]。
4. 检查纪律点名的扫描脚本没有运行：本件是只读检索，不涉及服务器与真值，收下 [N02]。
5. 报告（a）节把没有得到答复的检索式列在主要检索式里而没有注明 [C19]。日志本身如实标了空值 [C18]。由补充件补齐 [N02]。

## 六　没有核的

- A 级 36 张、B 级除 B068 与 B249 外、C 级全部、D 级除 D07、D09、D10 外：只到卡片或没有读 [N04]。
- 执行方对卡片题名、作者和小数的脚本核对：执行方自报 [N04]。
- Peisen Yang 一稿的正文；ARNet；Who are my neighbors? [N04]。
- 要进论文的每条引用的 DOI 或 arXiv 编号：没有核，入稿前另做一次引用核对 [N04]。
- 我补跑的 5 条检索只看了题名，除两篇外没有打开正文 [C49]。

## 七　下一步

1. 补充件一（另一个目录，已过门）：请原会话把 32 条未答复的范围 1 检索式补跑，打开新命中的正文，另出一份补充报告。Tier 0，可重做；由负责人转发 [N02]。
2. Peisen Yang 一稿：读到正文或问到作者才能定级。是否联系作者由负责人定 [N02]。
3. 论文写作备忘和面谈文档里这条贡献的措辞，等负责人看过本记录、同意后再改 [N02]。

```claims
C01 | sha | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 8779889d864e9bdab9410ad633ae246f611555d0e8058b5279bec38c0730d6b0
C02 | sha | T5\cl_mainline_novelty_deep_20261223\out\SEARCH_LOG_NOVELTY_DEEP_20261223.json | 33e1888ecb21b5d3bfb6904e1709a669ca9137857efffb45c41856c40b371f66
C03 | sha | T5\cl_mainline_novelty_deep_20261223\DISPATCH_NOVELTY_DEEP_20261223.md | c551345b728c78bf8c461a53c0fc28aaa7027c7d30b87f5b65df808f2e376daa
C04 | sha | T5\cl_mainline_sj_20261223\SJ_NOVELTY_DEEP_20261223.md | 8b79dd46f33079d248635028936b795636b794432ff0036db41e63a93f259c08
C05 | sha | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 4b3444ef5d09d27104865997461426a6c96b29dcd91bc52092a0fdb7996df8f1
C06 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 11 | contains "没找到"
C07 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 35 | contains "找到，41 篇"
C08 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 45 | contains "轨迹与运动预测里没有 A 级"
C09 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 95 | contains "剩 29 篇"
C10 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 99 | contains "这六篇会降到 B 级"
C11 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 114 | contains "找到，302 篇"
C12 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 3714 | contains "是核到的最早一篇"
C13 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 128 | contains "找到，10 张卡片"
C14 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 152 | contains "这样通用的说法来表述"
C15 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 156 | contains "2 篇未能访问"
C16 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 17 | contains "totals: opened 1103, could 1047, did 424, A 41, B 302, not done 623"
C17 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 4 | contains "A 41, B 302, C 15, D 10, total 368"
C18 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 7 | contains "100 distinct query texts, 68 answered at least once, 32 never answered"
C19 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 8 | contains "20 = 16 keyword + 4 web; keyword ones with no answered record: 4"
C20 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 18 | contains "1144 entries, 1083 unique by first identifier; reader notes naming a keyword scan, caption scan or abstract: 74"
C21 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 192 | contains "多数由子代理判断，我没有逐篇复核"
C22 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 15 | contains "文件封存到 2027-10-09"
C23 | line | T5\cl_mainline_novelty_deep_20261223\out\fulltext\zenodo2026loo\page.txt | 7 | contains "Tongji University (Jiading Campus)"
C24 | line | T5\cl_mainline_novelty_deep_20261223\out\fulltext\zenodo2026loo\page.txt | 9 | contains "ADE-trained scorers can outperform the student"
C25 | line | T5\cl_mainline_novelty_deep_20261223\out\fulltext\zenodo2026loo\page.txt | 13 | contains "October 9, 2027"
C26 | line | T5\cl_mainline_novelty_deep_20261223\out\fulltext\sukumar2026audit\text.txt | 113 | contains "Selection accounts for 18.94 percentage points"
C27 | line | T5\cl_mainline_novelty_deep_20261223\out\fulltext\ma2023fairness\text.txt | 117 | contains "Relation to Calibration-before-use"
C28 | line | T5\cl_mainline_novelty_deep_20261223\out\fulltext\adapttoken2026\text.txt | 1070 | contains "informed token selection rather than for post-hoc response aggregation"
C29 | line | T5\cl_mainline_novelty_deep_20261223\out\fulltext\zhang2026r2vla\text.txt | 2120 | contains "Their joint finite-pool oracles reach"
C30 | line | T5\cl_mainline_novelty_deep_20261223\out\fulltext\wang2026correctivefeatures\text.txt | 1054 | contains "whether to feed covariates directly to a backbone"
C31 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 508 | contains "按真值挑的上限分别为 90.39 和 95.05"
C32 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 4662 | contains "来自另一方的信息不必送进预测或规划模型"
C33 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 4623 | contains "都对应一个输出端的修正"
C34 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 4649 | contains "在做了流量后处理之后是否还在"
C35 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 5012 | contains "这一步不该做"
C36 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 5011 | contains "覆盖了存档"
C37 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 5002 | contains "没有抄录原句"
C38 | line | T5\cl_mainline_novelty_deep_20261223\DISPATCH_NOVELTY_DEEP_20261223.md | 20 | contains "不绕过付费墙、禁运或人机验证"
C39 | line | T5\cl_mainline_novelty_deep_20261223\out\records\r3_prompt_h4_llm1.md | 27 | contains "do not bypass paywalls, embargoes or CAPTCHAs"
C40 | line | T5\cl_mainline_sj_20261223\SJ_NOVELTY_DEEP_20261223.md | 7 | contains "0.07"
C41 | line | T5\cl_mainline_sj_20261223\SJ_NOVELTY_DEEP_20261223.md | 8 | contains "在任何领域找到 A 级：0.35"
C42 | line | T5\cl_mainline_sj_20261223\SJ_NOVELTY_DEEP_20261223.md | 9 | contains "0.65"
C43 | line | T5\cl_mainline_sj_20261223\SJ_NOVELTY_DEEP_20261223.md | 10 | contains "0.15"
C44 | line | T5\cl_mainline_sj_20261223\SJ_NOVELTY_DEEP_20261223.md | 11 | contains "0.25"
C45 | line | T5\cl_mainline_sj_20261223\SJ_NOVELTY_DEEP_20261223.md | 12 | contains "0.85"
C46 | line | T5\cl_mainline_sj_20261223\SJ_NOVELTY_DEEP_20261223.md | 21 | contains "A 级只出现在别的领域"
C47 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 1533 | contains "1000 次随机里最好的一次作上界"
C48 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 19 | contains "[4825, 4899, 5012]"
C49 | sha | T5\cl_mainline_novelty_gate_20261223\OWN_SEARCHES_20261223.md | fc96982aeb06ffc090b868066f3a9b1aec526b95a381c79a7f119b2fe75dded9
C50 | line | T5\cl_mainline_novelty_deep_20261223\out\fulltext\zenodo2026loo\page.txt | 9 | contains "Exhaustive subset analysis on 946 scenes per seed"
C51 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 56 | contains "all inside the previous set: True; left: 23"
C52 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 37 | contains "6 篇"
C53 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 39 | contains "10 篇"
C54 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 40 | contains "3 篇"
C55 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 41 | contains "12 篇"
C56 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 42 | contains "3 篇"
C57 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 38 | contains "4 篇"
C58 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 58 | contains "input side better 16, output side better 13, both ends better than output only 1, mixed or close 11"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断、建议与次序
N04 | nocode | 推断或未核，原因写在句内
```
