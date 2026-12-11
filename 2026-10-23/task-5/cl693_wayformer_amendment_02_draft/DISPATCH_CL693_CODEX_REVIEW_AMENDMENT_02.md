# CL693 派发：Wayformer 计划修订 02 草稿的跨家族复审（给一个新开的 Codex 会话）

级别 1 - 写错的代价是一份与裁定或登记原文不符的修订条文送到负责人面前签字，登记后再改就要再出一份修订；恢复途径是换新文件名重写草稿后重审。
Action: read-only
写于 2026-11-28 10:58，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C09]。收件：一个新开的 Codex 会话（不是参加过读法问询的那个会话）。输入：本文件与下面点名的文件。写入目标：`T5\cl693_wayformer_amendment_02_draft\` 下由你新建的 `REVIEW_CL693_AMENDMENT_02.md` 与 `REPORT_CL693_REVIEW.md`，别的文件一律不动。下游：审查方按你的意见改草稿，负责人对确切字节签字后推外部时间戳。可能的花费：你的会话额度；不连服务器，不联网，不运行任何模型代码。

发送条件：负责人把本派发发给你，即批准你照做。

## 0 这项工作服务于论文的哪句话

论文要写固定预算下事后挑选对象的收益空间不可靠，并在另外几个模型上按登记的读法并列报告。跨模型结果表里四个 θ 的“同向 / 方向相反”三行此前没有定义；负责人已裁定一条读法 [C02]，草稿 [C01] 把它写成对已登记的 Wayformer 计划的修订。

## 1 草稿里哪些是裁定、哪些是审查方的措辞

- 负责人裁定的：把关记录 [C03] 第 2 节的五条规则；对 Δ 的位置也用带判；第 1 格与新多出的第 4 格的句子逐字写定，含带阳性对照说明的位置句，以及 θ1 的带整体在 0 之上时的点名句；修订点明改的是登记里“不设新的门槛”那一句；Wayformer 的开发集打分等修订登记完再做。原话在 [C02]。
- 审查方的措辞（负责人还没有看过确切字节）：草稿里所有英文句子的具体写法，包括第 2、3、5 格三句（登记行的中文原句在 [C04] 与 [C05]）、披露段、带不可用时的处置、端点相等时的归属。

## 2 你要做的事

1. 第 0 步：核本派发旁的回执，再用脚本核下面每个文件的摘要。任何一项不符就停下。
2. 通读草稿 [C01]、裁定记录 [C02]、把关记录 [C03]、计划第二稿 [C04] 的读法一节与讲带的一段、草稿 v0.2 [C05] 的第 6 节、修订 01 [C06]、AutoBot 开发集 θ 的脚本输出 [C07] 与符号概率输出 [C08]。
3. 逐项回答下面五个问题，写进 `REVIEW_CL693_AMENDMENT_02.md`。每条意见给出所据的文件与行（行号由脚本读出），并标成“必改”或“可改”。必改限于：与裁定原话不符；与登记原文或已登记的数不符；格子不穷尽或有重叠；某个固定句子在某种状态组合下写出来是假的；一个检查不可能不通过的条件。其余归可改。
   - 草稿是否忠实于裁定原话的每一句，有没有多出裁定里没有的规范性内容而没有标明。
   - 第 2 节的状态定义与第 3 节的五格，对两个模型各自的三种对 0 状态、三种对 Δ 状态以及“没有状态”的全部组合，是否每种组合落进一格且只落进一格。请用脚本枚举。
   - 每个固定句子，在它适用的每一种状态组合下是否为真；花括号里的选项是否够用。
   - 第 1 节对被修改的登记句子的指认是否准确；第 1 节里“约一半”的说法与 [C08] 是否相符，条件是否写全。
   - 披露段里关于 AutoBot 开发集数值的三句陈述与 [C07] 是否相符。
4. 写一份简短的 `REPORT_CL693_REVIEW.md`：第 0 步结果、打开过的文件清单、你写的脚本与输出、破坏性命令扫描。然后停下。

## 3 约束（不可变）

- 不改草稿与任何被点名文件的字节；你认为该改的地方写进复审文件，可以给出替换文字。
- 不重新讨论读法本身该不该这样定；那已经裁定。你若认为规则有会让论文句子出错的缺陷，单列一段写明情形，不展开方案。
- 不打开假设与推理台账、研究日志、T5 下名字里带 sealed 的目录、`T5\cl689_direction_reading_consultation\` 与 `T5\cl690_direction_reading_codex_answer\`（问询的往来，不是本次复审的依据）。只打开本派发点名的文件，不做目录检索。
- 不读任何受保护的标签、分数。不写测试套件；枚举状态组合的那一个脚本之外，不另加检查。

要防的失误：把可改的意见列成必改；因为条文与登记原句的中文不是逐字对应就判不符（修订的固定句子是英文，登记行是中文短语）；看不懂时猜。拿不准就停下问。

```claims
C01 | sha | T5\cl693_wayformer_amendment_02_draft\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r2.md | 431babeae31d0da7730d8cb8b27055ec7973c34177f367f7c690c16278194c84
C02 | sha | T5\cl692_rulings_direction_reading\RULINGS_2026-11-28_1051_direction_reading.md | 04cdb06e96026fb6424541e8decca83586b084dc12c2ad7e00a13f45b0ad0253
C03 | sha | T5\cl691_direction_reading_answers_gate\GATE_CL691_CODEX_REPLY.md | f041b2f30db59a9b7c624710621b933a476a090d59d010147351e4ed5bb134aa
C04 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C05 | sha | T5\cl192_wayformer_plan\WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md | ac4365c715d394b55473c610d5906bf0a12449d476ae7fbed93942781aefb3af
C06 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C07 | sha | T5\cl686_design_r8\theta_bands_cl686_run2.txt | aaf3386d1115db6288f15563de36b45761313eae07f46b700e1f5502aefc474e
C08 | sha | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | b41597fd7231f817e89e6fdd6a634ddb59f160b33450c7b6952d3afd1bcfc282
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
