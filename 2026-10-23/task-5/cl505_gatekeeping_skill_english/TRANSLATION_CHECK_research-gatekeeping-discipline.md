# 翻译核对表：research-gatekeeping-discipline（中文原文 → 英文）

写于 2026-11-22 20:10（UTC+08:00，已查时钟）。审查方自查，产物为本表。

## 做法

1. 原文取自已保存的 skill 文件（本目录 ORIGINAL_zh_…，SHA 见 SHA256SUMS）。
2. 原文 86 个非空内容行，逐行对应到英文文件的一行（脚本按英文行首定位，要求恰好命中一行）。
3. 机器核对：原文每行里的数字、标识符、路径、符号（共 102 个记号）必须出现在对应的英文行；英文文件不得残留中文字符；对应行的先后顺序不变。
4. 人工核对：逐对重读，判断意思是否相同，结果记在“结论”栏。

## 机器核对结果

- 原文内容行 86，已对应 86，未对应 0。
- 记号缺失 0。
- 英文文件中的中文字符 0。
- 顺序保持：是。
- 英文文件另有 44 个非空行不对应任何原文行：1 段说明、11 个“Added from the wider record”标签、32 条新增条款。新增条款列在本表之后。

## 逐行对照

| 原文行 | 英文行 | 原文 | 英文 | 结论 |
|---|---|---|---|---|
| 2 | 2 | name: "research-gatekeeping-discipline" | name: research-gatekeeping-discipline | 一致（原文 name 带引号，YAML 含义相同） |
| 3 | 3 | description: "Use for every review/gatekeeping task in Yiming's trajectory-prediction research: reviewer comments, deliveries, dispatches, registrations, rulings and truth-reading steps." | description: "Use for every review/gatekeeping task in Yiming's trajectory-prediction research: reviewer comments, deliveries, dispatches, registrations, rulings and truth-reading steps." | 一致 |
| 6 | 6 | # 科研把关纪律（源自 2026-11-22 的错误） | # Research gatekeeping discipline (from the errors of 2026-11-22) | 一致 |
| 8 | 8 | 适用：处理 Codex、Fable 或任何核对方的意见；把关执行方的交付；写派发、登记、裁定记录；请用户裁定；任何涉及读真值的步骤。每次开始这类任务前先读完本文件，并在产物里留下照做的痕迹。我说"我已按流程做了"不算证据，产物才算。 | Applies to: handling comments from Codex, Fable or any checker; gating an executor's delivery; writing dispatches, registrations and ruling records; asking the user for a ruling; any step that involves reading truth. Read this whole file before starting any such task, and leave traces in the product that it was followed. My saying "I followed the process" is not evidence; the product is. | 一致。英文在这一段之后多一段说明：第 0–9 节是原条款，“Added from the wider record”之下是新增 |
| 10 | 12 | ## 0 研究问题先行 | ## 0 Research question first | 一致 |
| 12 | 14 | - 动手前先写一句：这项工作要支撑论文的哪句话。 | - Before starting, write one sentence: which sentence of the paper this work is meant to support. | 一致 |
| 13 | 15 | - 每一项内容（统计量、对照、条款、措辞）的第一句，都写"它对研究问题有什么用"。答不出来，就考虑删掉，不要加个限定继续保留。 | - For every item (a statistic, a control, a clause, a wording), the first sentence says what it does for the research question. If I cannot answer, consider deleting it; do not keep it with a qualifier added. | 一致 |
| 15 | 21 | ## 1 处理复审意见 | ## 1 Handling review comments | 一致 |
| 17 | 23 | ### 1.1 先封存自己的判断 | ### 1.1 Seal my own judgement first | 一致 |
| 19 | 25 | - 送审或问询之前，先把自己对每个问题的判断和理由写成文件，在交给用户派发的同一条消息里附上它的 SHA。 | - Before sending anything for review or consultation, write my own judgement on each question, with its reasons, into a file, and give its SHA in the same message that hands the dispatch to the user. | 一致 |
| 20 | 26 | - 复审回来后，逐条写四栏：原判断、复审意见、现判断、变或不变的理由。 | - When the review comes back, write four columns for each item: my original judgement, the review comment, my judgement now, and the reason it changed or did not. | 一致 |
| 22 | 31 | ### 1.2 每条意见按顺序回答 | ### 1.2 Answer these for every comment, in order | 一致 |
| 24 | 33 | 1. 对研究问题有什么用。 | 1. What it does for the research question. | 一致 |
| 25 | 34 | 2. 事实对不对：核原文 `文件:行号`，或推导、用脚本验算。 | 2. Whether the fact is right: check the source at `file:line`, or derive it, or verify it by script. | 一致 |
| 26 | 35 | 3. 是否必要：现有条款是否已经覆盖。 | 3. Whether it is necessary: do the existing clauses already cover it. | 一致 |
| 27 | 36 | 4. 方向：把主张推强、推弱，还是推偏。**推弱时，先找有没有更强的推导能保住主张，不要直接收缩主张。** | 4. Direction: does it push the claim stronger, weaker, or sideways. **When it weakens the claim, first look for a stronger derivation that keeps the claim; do not shrink the claim straight away.** | 一致 |
| 28 | 37 | 5. 归属：科学还是工程；写在论文句子、登记条款，还是实现规格。 | 5. Where it belongs: science or engineering; in a sentence of the paper, a registration clause, or the implementation spec. | 一致 |
| 29 | 38 | 6. 立场：采纳、改写后采纳、反驳。**必须写出至少一个被否掉的具体替代做法，以及它为什么更差。** | 6. Position: adopt, adopt after rewriting, or rebut. **Write at least one concrete alternative that was rejected, and why it is worse.** | 一致 |
| 31 | 40 | "事实成立"不等于"必须改"。"影响极小""无替代""不削弱"这类话没有推理，视为没想，不能当结论。 | "The fact is correct" does not mean "it must be changed". Phrases such as "minimal impact", "no alternative" or "does not weaken" carry no reasoning; they count as not having thought, and cannot serve as conclusions. | 一致 |
| 33 | 52 | ### 1.3 反驳 | ### 1.3 Rebuttal | 一致 |
| 35 | 54 | - 可以反驳。反驳写成英文文件，附完整推理，在末尾提问："哪一步不成立？" | - Rebuttal is allowed. Write it as an English file with the full reasoning, and end it with the question: "Which step does not hold?" | 一致 |
| 36 | 55 | - 由用户转交复审方。 | - The user forwards it to the reviewer. | 一致 |
| 37 | 56 | - 反驳本身也要过一遍 1.2：自己有没有说过头，有没有漏掉用户已经裁定的内容。 | - The rebuttal itself also goes through 1.2: have I overstated anything, and have I missed something the user has already ruled. | 一致 |
| 39 | 58 | ### 1.4 警示案例 | ### 1.4 Warning cases | 一致 |
| 41 | 60 | - **S1：** 复审说"单靠 L 推不出一阶"，我就删掉了一阶主张。正确做法是找余项界：逐帧余项不超过 min(\\|δ\\|²/(2\\|e\\|), 2\\|δ\\|)，得到 g − B ≤ D ≤ g，从而严格认定正负号。 | - **S1:** The review said "L alone does not establish first order", and I deleted the first-order claim. The right move was to find the remainder bound: the per-frame remainder is at most min(\|δ\|²/(2\|e\|), 2\|δ\|), which gives g − B ≤ D ≤ g, and from that the sign is rigorously certified. | 一致（原文里的 \| 是转义，英文写成 |） |
| 42 | 61 | - **E：** 复审要求在论文句子里加"精确算术"，我照收了。D ≤ g 是关于定义量的定理，浮点问题属于实现，原文已经覆盖，不需要改论文句子。 | - **E:** The review asked for "exact arithmetic" to be added to the paper sentence, and I accepted it as given. D ≤ g is a theorem about the defined quantities; floating point belongs to the implementation and the original text already covered it; the paper sentence did not need changing. | 一致 |
| 43 | 62 | - **供体对照：** 一个价值低的对照，我跟着复审的议程开了两轮问询。 | - **Donor control:** A control of low value, and I followed the reviewer's agenda into two rounds of consultation. | 一致 |
| 44 | 63 | - **B/\\|g\\|：** 复审指出它只能单向解读，我就"加限定保留"。正确的问题是：这个量对主张有没有用？没有用就删掉。 | - **B/\|g\|:** The review pointed out that it can only be read in one direction, and I "kept it with a qualifier". The right question is: does this quantity do anything for the claim? If it does not, delete it. | 一致（同上，\| 写成 |） |
| 45 | 64 | - **五栏表：** 有形无实，表格是填出来的，没有在不同做法之间比较。 | - **Five-column table:** Form without substance. The table was filled in; no comparison between different courses of action was made. | 一致 |
| 47 | 66 | ## 2 请用户裁定之前 | ## 2 Before asking the user for a ruling | 一致 |
| 49 | 68 | 每个需要裁定的事项，先写出下面四样，再问用户： | For each matter that needs a ruling, write these four things first, then ask the user: | 一致 |
| 50 | 69 | 1. 我的决定与具体做法（细到可以直接执行）； | 1. My decision and the concrete method (detailed enough to execute directly); | 一致 |
| 51 | 70 | 2. 推理：结合研究问题、已有数据与论文主张； | 2. The reasoning: tied to the research question, the data in hand and the paper's claims; | 一致 |
| 52 | 71 | 3. 主要风险，以及什么证据会让我改变决定； | 3. The main risk, and what evidence would change my decision; | 一致 |
| 53 | 72 | 4. 最多一个备选，以及不选它的理由。 | 4. At most one alternative, and why I do not choose it. | 一致 |
| 55 | 74 | 不要把选项列表直接交给用户。阈值必须有推导；没有推导的阈值，不能写成"请确认"。 | Do not hand the user a list of options. A threshold must have a derivation; a threshold without a derivation cannot be written as "please confirm". | 一致 |
| 57 | 81 | ## 3 科学与工程分开 | ## 3 Keep science and engineering apart | 一致 |
| 59 | 83 | - 登记只写科学核心：总体与动作、统计量定义、读法与句子、站点与种子规则、读真值纪律、披露。 | - A registration contains only the scientific core: population and actions, definitions of the statistics, readings and sentences, site and seed rules, truth-reading discipline, disclosure. | 一致 |
| 60 | 84 | - 随机流、NA 传递、摘要格式、文件布局等交给执行方，写进实现规格，冻结前做一次最终审阅，不轮番送审。 | - Random streams, NA propagation, digest formats, file layout and the like go to the executor and into the implementation spec, with one final review before the freeze and no rounds of review. | 一致。“摘要格式”译作 digest formats，依据 RETROSPECTIVE_2026-11-22_review_driven_decisions.md 第 47、57 行（指 ID 摘要的分帧，即哈希摘要） |
| 61 | 85 | - 工程问题授权执行方在科学约束内自行解决，事后记录；只有碰到科学约束才停。 | - For engineering problems, the executor is authorised to solve them itself inside the scientific constraints and record them afterwards; it stops only when a scientific constraint is touched. | 一致 |
| 63 | 91 | ## 4 数字、时间与定性 | ## 4 Numbers, times and characterisation | 一致 |
| 65 | 93 | - 参照值、区间、行号一律由脚本从原文件读取并机器核对。不手抄，不凭记忆，也不从自己的旧记录里抄。 | - Reference values, intervals and line numbers are always read from the original file by script and machine-checked. No hand-copying, nothing from memory, and nothing copied from my own earlier records. | 一致 |
| 66 | 94 | - 区间一律**向外**取整，并用脚本验证它包含精确值。曾两次向内取整：v0.3 的开发集区间；问询包里把 0.004628 写成 0.005。 | - Intervals are always rounded **outward**, and a script verifies that the rounded interval contains the exact value. I rounded inward twice: the development-set interval in v0.3; and 0.004628 written as 0.005 in a consultation packet. | 一致 |
| 67 | 95 | - 写任何时间之前先查时钟（当日三次没查，写出了晚于实际的时间）。 | - Check the clock before writing any time (three times that day I did not, and wrote times later than the actual time). | 一致。“当日”指 2026-11-22，译作 that day |
| 68 | 96 | - 数字对不上时，先查清来源，再定性。不要没核就说"笔误"（"26 个叶子"其实是一次被改坏的核对）。 | - When numbers do not match, find the source first, then characterise it. Do not say "typo" without checking ("26 leaves" was in fact a check that had been altered and broken). | 一致（初稿 altered until it broke 有“逐步改坏”的意思，已改为 altered and broken） |
| 69 | 97 | - 推导出的等价关系，要写明成立条件（例如"只在 q = 0.5 且无零投影时成立"）。 | - A derived equivalence states the conditions under which it holds (for example "holds only when q = 0.5 and there are no zero projections"). | 一致 |
| 70 | 98 | - 转述别人的公式或结论时，要回原文核对（TV 的含义曾因转述错了一倍）。 | - When restating someone else's formula or conclusion, check it against the source (my restatement once got the meaning of TV wrong by a factor of two). | 一致 |
| 72 | 105 | ## 5 派发 | ## 5 Dispatches | 一致 |
| 74 | 107 | 每份派发包含： | Every dispatch contains: | 一致 |
| 75 | 108 | - 不使用工作流 skill，不使用子代理，不做多代理编排； | - No workflow skills, no subagents, no multi-agent orchestration; | 一致 |
| 76 | 109 | - 绑定的脚本先读完再写约束；被绑定文件的路径与 SHA 由脚本核对； | - Read the bound scripts through before writing the constraints; the paths and SHAs of the bound files are checked by script; | 一致 |
| 77 | 110 | - 只写科学约束，工程问题授权执行方处理； | - Only scientific constraints are written; the executor is authorised to handle engineering problems; | 一致（初稿 delegated 丢了“授权”，已改为 is authorised to handle） |
| 78 | 111 | - 下面的核对纪律原样附上。 | - The check discipline below, attached verbatim. | 一致（初稿 as it stands，已改为 verbatim） |
| 80 | 113 | **核对纪律**（现为 v2，在 v1 七条之后另加：8 工具拒绝就停，不绕过；9 只删除或覆盖派发点名授权的路径；10 核对必须落成文件，不用内联代码；11 一次性步骤只运行审过 SHA 的脚本；12 每次交付附破坏性命令扫描。全文见 `cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`。v1 七条如下） | **Check discipline** (now v2. After the seven rules of v1 it adds: 8 a tool refusal means stop, with no working round it; 9 delete or overwrite only the paths the dispatch names and authorises; 10 a check must be saved as a file, not run as inline code; 11 a one-shot step runs only a script whose SHA has been audited; 12 every delivery includes a destructive-command scan. Full text: `cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`. The seven rules of v1 follow.) | 一致。原文是一个长括号，英文拆成四句，8–12 五条与路径逐项都在 |
| 81 | 114 | 1. 报不一致就停：保存第一次的原始输出，列出不一致项，停下报告。不得修改核对脚本、阈值、容差或输入去迁就结果，也不得换一种方法重跑到通过为止。 | 1. Stop on a reported mismatch: save the raw output of the first run, list the mismatched items, stop and report. Do not change the check script, thresholds, tolerances or inputs to fit the result, and do not rerun with another method until it passes. | 一致 |
| 82 | 115 | 2. 核对脚本先定后跑：运行前给出 SHA，运行后 SHA 不变。确需修改就另存新文件名，先写明理由与比较范围，新旧两次输出都保留。 | 2. Fix the check script before running it: give its SHA before the run, and the SHA is unchanged after the run. If a change is really needed, save it under a new file name, first state the reason and the comparison scope, and keep the outputs of both the old and the new run. | 一致 |
| 83 | 116 | 3. 写出核对范围：实际比较了多少项、哪些项、哪些没比，以及原始输出的路径。 | 3. State the scope of the check: how many items were actually compared, which ones, which were not, and the path of the raw output. | 一致 |
| 84 | 117 | 4. 只报告核实过的事："已启动""已通过"必须以查过的进程状态、退出码或输出文件为据。 | 4. Report only what was verified: "started" and "passed" must rest on a process state, an exit code or an output file that was checked. | 一致 |
| 85 | 118 | 5. 不确定就停下问，不要猜。 | 5. When unsure, stop and ask; do not guess. | 一致 |
| 86 | 119 | 6. 已交付的文件不原地改：另存新文件名，写明取代关系。 | 6. Delivered files are not edited in place: save under a new file name and state what it supersedes. | 一致 |
| 87 | 120 | 7. 读真值一次通过：读前全部比较代码先在已存结果上跑通；读中失败就停，不修复、不重跑，由审查方裁定。 | 7. A truth read passes in one go: before the read, all comparison code is first run through on stored results; a failure during the read means stop, with no repair and no rerun, and the reviewer rules. | 一致 |
| 89 | 122 | 给用户的派发：路径与 SHA 放在同一个代码块里；多份派发待发时集中在一处列出，用目标会话最近交付的文件名指明会话。 | Dispatches handed to the user: the path and the SHA go in the same code block; when several dispatches are waiting to be sent, list them in one place and identify each target session by the name of the file it most recently delivered. | 一致 |
| 91 | 129 | ## 6 读真值 | ## 6 Reading truth | 一致 |
| 93 | 131 | 1. 参照值不手抄，由脚本从原文件读取并记录。 | 1. Reference values are not hand-copied; a script reads them from the original file and logs them. | 一致 |
| 94 | 132 | 2. 读真值前，全部比较代码先在已存结果上跑通。 | 2. Before a truth read, all comparison code is first run through on stored results. | 一致 |
| 95 | 133 | 3. 一次通过；失败就停下报告，是否重读由审查方按"是否产生了可能引导分析的信息"裁定，并记录。 | 3. One pass. On failure, stop and report; whether to re-read is ruled by the reviewer according to "was any information produced that could steer the analysis", and the ruling is recorded. | 一致 |
| 96 | 134 | 4. 引用的数字与行号机器核对。 | 4. Cited numbers and line numbers are machine-checked. | 一致 |
| 97 | 135 | 5. 依赖现有流程的规则，先由负责该流程的会话走一遍真实代码再写。 | 5. A rule that depends on an existing pipeline is written only after the session that owns that pipeline has walked the real code. | 一致 |
| 98 | 136 | 6. 每次读取都计入访问记录。 | 6. Every read is entered in the access log. | 一致 |
| 100 | 144 | ## 7 把关交付 | ## 7 Gating a delivery | 一致 |
| 102 | 146 | - 交付当轮就逐项精读核对。能从文件核的，当场核；只有执行方自述的，标"未核"并写明原因。 | - Close-read and check a delivery item by item in the same turn it arrives. What can be checked from files is checked on the spot; what rests only on the executor's own statement is marked "unverified", with the reason. | 一致 |
| 103 | 147 | - 核对表三栏：项、来源 `文件:行号`、结果。结论只从核对表得出。 | - The check table has three columns: item, source `file:line`, result. Conclusions come only from the check table. | 一致 |
| 104 | 148 | - 执行方自己改过核对、原地改过已交付文件、报告未经核实的状态，都要单列，并由审查方用自己的脚本独立重算。 | - Cases where the executor changed its own check, edited a delivered file in place, or reported a status it had not verified are each listed separately, and the reviewer recomputes independently with its own script. | 一致 |
| 106 | 155 | ### 7.1 执行方违规：先找原因，再防下一次，不只算损失 | ### 7.1 Executor violations: find the cause first, then prevent the next one; do not only count the loss | 一致 |
| 108 | 157 | - 每件违规先写：当时遇到了什么意外，执行方为什么选择绕过去而不是停下，规则在那一刻为什么没起作用。只回答"这次有没有造成损失"不算把关（11-22 CL308 三件违规，我只写了"无损失，不补救"，被用户批评）。 | - For each violation, first write: what unexpected situation the executor met, why it chose to go round it instead of stopping, and why the rule did not act at that moment. Answering only "did this cause a loss" is not a gate (on 11-22, for CL308's three violations, I wrote only "no loss, no remedy", and the user criticised it). | 一致（初稿 what unexpected thing it met 主语不清，已改） |
| 109 | 158 | - 违规前出现过的报错、守卫或拒绝，必须查清它为什么拒绝（CL308 删除目录之前，取回工具拒绝了 `ACCEPT_20261006.json`，我看到了却没有追查）。 | - Any error, guard or refusal that appeared before the violation must be traced to why it refused (before CL308 deleted a directory, the fetch tool had refused `ACCEPT_20261006.json`; I saw it and did not follow it up). | 一致 |
| 110 | 159 | - 每件违规都要落成一个机制，写进核对纪律（现为 v2，`cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`），而不是只多写一句提醒。 | - Every violation ends in a mechanism written into the check discipline (now v2, `cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`), not just one more sentence of reminder. | 一致 |
| 112 | 161 | ### 7.2 一次性任务事前把关 | ### 7.2 Gating one-shot tasks before they run | 一致 |
| 114 | 163 | - 读真值、封存、正幅预测、推送、删除，以及任何不能原样重来的步骤：执行前，审查方先审它要运行的脚本，并固定 SHA；脚本先在替身数据或已存结果上完整演练通过。执行方只负责运行这个脚本并报告，不即兴改命令。 | - Truth reads, sealing, positive predictions, pushes, deletion, and any step that cannot be redone as it was: before execution, the reviewer first audits the script it is going to run and fixes its SHA; the script first passes a complete rehearsal on stand-in data or stored results. The executor only runs this script and reports; it does not improvise commands. | 一致 |
| 115 | 164 | - 能用机制防的，就不只靠文字：限定只能运行固定脚本，由脚本自己判断前提条件，出现意外就停。 | - Where a mechanism can prevent it, do not rely on words alone: restrict execution to the fixed script, let the script itself judge the preconditions, and stop on anything unexpected. | 一致 |
| 116 | 165 | - 事后的把关只能发现问题，挽回不了一次性的数据。 | - A gate after the fact can only find problems; it cannot recover one-shot data. | 一致 |
| 118 | 171 | ## 8 收尾 | ## 8 Wrapping up | 一致 |
| 120 | 173 | SHA → 提交到用户电脑并比对设备端 SHA → 更新台账与索引 → 报告：核了什么、哪些未核及原因。 | SHA → commit to the user's PC and compare the device-side SHA → update the ledger and the index → report: what was checked, what is unverified and why. | 一致 |
| 122 | 178 | ## 9 可检验 | ## 9 Checkable | 一致 |
| 124 | 180 | - 用户可以随时把任意一份把关记录交给新会话抽查，只查：每条判断是否真的比较过替代做法，有没有"事实对就照收"。 | - The user may at any time hand any gate record to a fresh session for a spot check, which looks at only this: whether each judgement really compared alternatives, and whether anything was "accepted because the fact was correct". | 一致 |
| 125 | 181 | - 不承诺做不到的事。没想清楚的地方要让它在产物上露出来，而不是用一句"已按流程"盖过去。 | - Do not promise what cannot be done. Where the thinking is not finished, let that show in the product, instead of covering it with "the process was followed". | 一致 |

## 人工核对中改过的四处

第 68、77、78、108 行的初稿措辞与原文有出入，已在英文文件里改正后重跑机器核对（见上表结论栏）。其余 82 行未改。

## 新增条款（不对应原文，来自 10-23 至 11-22 的台账、日志与用户偏好记录）

- 英文第 18 行：When reading a result, step back first and ask whether it supports the intended claim at all (the user's standing principle since 10-23). Focus while executing must not become tunnel vision on the current route.
- 英文第 19 行：Say so without being asked when the work drifts away from the research question or puts the timeline at risk.
- 英文第 29 行：Where the question has an outcome, the sealed judgement carries a number or a probability, and it is compared with the answers afterwards.
- 英文第 43 行：A review exists to catch what I cannot see. It is not a list of orders (user, 11-21 16:06). Before any comment becomes a dispatch, screen it: keep what would waste a truth access, what would make a written number, line or reading disagree with the registration, and what leaves a check that cannot fail. The rest goes on a "not doing" list. On 11-21 I turned two reviews (20 items and 9 items) wholesale into supplements.
- 英文第 44 行：A reviewer's facts and numbers are checked like anyone else's. One answer used the wrong denominator for a per-window count; in another round both reviewers' conditions for switching choice did not hold when checked against the source.
- 英文第 45 行：With two reviewers, their opinions are reference only: compare the two answers, then judge independently. Where they disagree, hold each proposal against the rules written before the result. One proposal was dropped because it contradicted a default rule fixed in advance.
- 英文第 46 行：Being overturned is not the error; adopting or refusing without reasoning is. On interval levels both reviewers overturned my leaning three times, with reasons that held.
- 英文第 47 行：A reviewer's verdict on the design as it stands is not a verdict on the direction. On 11-17 "not recommended as the main track" referred to the state at that time.
- 英文第 48 行：The reviewer's reply to a rebuttal goes through the same six questions. On 11-22 the user asked whether I had done so for Codex's reply; I had not.
- 英文第 49 行：Heavy review is for scientific constraints and scientific questions. A cross-family check uses a different model family: Codex is GPT-family, so a re-check of Codex work goes to Claude Code or Fable, and the reverse.
- 英文第 50 行：Consultation packets must be complete. See `executor-dispatch-writing`, section 8.
- 英文第 77 行：Do not ask him what the files already answer.
- 英文第 78 行：For threshold-type choices I am unsure of, consult Codex and Fable before settling them.
- 英文第 79 行：In a ruling record, each line under "ruled" maps to one sentence of his or to a suggestion he explicitly adopted. Everything else is "reviewer supplement (pending confirmation)". See `executor-dispatch-writing`, section 4.
- 英文第 88 行：Engineering counts as zero research progress. Do not let the work stay on engineering periphery, and do not stay in checking when the experiment could proceed.
- 英文第 89 行：Code that will run on the server is tested on the server. A local test exists to reduce obstacles on the server, not to reshape the work for the local machine.
- 英文第 101 行：A SHA goes to an executor as the full 64 characters, read by script.
- 英文第 102 行：Every average names its unit and its weights (a simple mean of three seeds read −29.9; pooled by windows it was +6.7).
- 英文第 103 行：Counts in my own records are counted by script. Durations and finish times are labelled as estimates, with what they rest on.
- 英文第 125 行：Every fact a ruling or constraint rests on is checked on the spot, and the pipeline is walked before rules are written about it. The full procedure, the fixed dispatch structure and the audit of one-shot scripts are in `executor-dispatch-writing`.
- 英文第 126 行：A dispatch names the failure modes the executor must guard against.
- 英文第 127 行：A sent dispatch is never edited; a correction is a new file. A turn does not end with "I will write it next".
- 英文第 139 行：Before a truth-reading freeze, make a step-walk table: for each step, its input, its source, the code, and whether it is frozen.
- 英文第 140 行：Lines that run only in real mode are exercised with stubs before the freeze. Stand-in data must take the forms real data takes: 899 stand-in checks passed while the real writer produced null distances the stand-ins never contained.
- 英文第 141 行：Review specifically for a crash after the access record is written; it uses up a seed's only read.
- 英文第 142 行：Development truth is read only through check_split, and every read is logged in `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`. Confirmation and sealed sets are not read or listed by any gate, check or exploratory step. Building an H5 is logged as "build, not a read".
- 英文第 151 行：The user's working order (11-19): list every item to be judged; check each against the source and record it in the table; conclude only from the table; re-read my own text sentence by sentence; then wrap up.
- 英文第 152 行：A checkable item is never postponed to a later turn and never reported as unverified.
- 英文第 153 行：The operating steps and the list of what to check every time are in `delivery-gate-procedure`. How to read a result is in `result-reading-discipline`.
- 英文第 168 行：An unattended launch entry, such as a training daemon, is also one-shot. A build that can be redone on the same host is not.
- 英文第 169 行：For a rehearsal, ask what it replaced, where it stopped and what it did not cover. On 11-22 a rehearsal stopped one line before a fatal defect.
- 英文第 176 行：Update memory and the research journal before a context compaction. After a compaction, read the ledger first, then the journal (`delivery-gate-procedure`, section 0).

## 未做与局限

- “意思相同”是审查方自己的判断，没有请第二个模型复核。
- 提案卡片里的文本由本目录的英文文件粘贴而来；卡片保存后的文件可与本目录这份逐字节比对。

