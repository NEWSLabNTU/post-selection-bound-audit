# 派发 CL958 r2：审查方工具 v6（M1 原子比对、M2 期望由执行得到、M4 统一入口），只在 PC 上做

级别 1 - 写错的代价是新工具对冻结类文本误拦或漏拦，或改坏现行 v5；恢复途径是 v5 目录本件一字节不动，v6 交付后由审查方终审，负责人决定是否启用。
Action: run commit_gate.py [C03]
写于 2026-12-05 11:39，会话「防错架构」。接收会话：新开的 Codex 会话，只在 PC 上做 [C33]；建议会话名「审查工具v6」，以负责人命名为准。本件取代未发出的首版 DISPATCH_CL958_REVIEWER_TOOLS_V6.md，首版作废。T5 = `D:\Codex\2026-10-23\task-5`。

## 0 发送条件与依据的裁定

- 负责人原话：“M4 与 M1 合成一份派发，范围限于你提案里写的三种文件，不扩到日常把关记录。”[C01] 以及“新版提交检查交付后做一次终审再启用，启用前现行 v5 不变。”[C02]
- 负责人 11:35 原话：“M2 做。把它并进 CL958，一轮做完：范围限于 Action 为 run、approve、release 的派发。”[C31] 以及“写明 P8 只读顶层名字用于取号，不打印、不进入、不读内容。”[C32]
- 发送本件即生效。本件不启用 v6：交付后由审查方终审，环境说明与现行 v5 都不在本件里改。[N01]
- 设计来源是提案 CL955 第 4 节 M1、M2、M4 三段 [C04][C37][C05]；本件按负责人限定的范围落实，M3 不在本件。[N01]

## 1 支撑论文哪一句

不直接支撑某一句。它保护冻结类文本（登记、补充、勘误、披露、版本页）、裁定记录与冻结或放行建议里的数字与负责人归属，使写进这三种文件的数与原件一致、归属与原话一致。12-04 冻结并推送的 WOMD 补充说明 05 里，带的下端向内取整、点值写成零、建议理由写成裁定，三处都是现行 v5 放过的 [C06][C07][C08]。[N01]

## 2 绑定的文件（执行方第 0 步用脚本逐个核摘要，不符即停）

- 现行工具：提交检查 v5 [C03]、其 README [C09]、v5 自测脚本 [C10]、替代检查 [C11]、访问块检查 [C12]、交付摘要 [C13]。
- 冻结件处理的依据：已知缺陷说明 CL910 [C14]，其第 3 节四项见 [C15]。
- 真实文本上的应失败情形：05 冻结候选稿 r3 [C16]，源值所在的执行方原报告 REPORT_CL900 [C17]。
- 量代价用的语料：留出补充候选 r11 [C18]、版本页候选 r8 [C19]、勘误 r4 [C20]、两份裁定记录 [C21][C22]。
- M2 真实文本上的应失败情形：派发 CL949 [C36]。
- 设计与裁定：提案 CL955 [C23]、负责人 11:03 裁定记录 [C24]、11:35 裁定记录 [C38]。检查纪律见第 8 节。

## 3 不变的约束

1. v5 目录 `T5\cl801_reviewer_tools_v5` 与另外三个工具目录一字节不改。v5 自测脚本会在自己的目录里删改文件 [C25]，所以不得在原处运行它：先把 commit_gate.py 与 selftest 目录整份复制进 v6 目录再跑。[N02]
2. 语料文件一字节不改。commit_gate 会在被检文件旁写回执、并把 2026-12-05 11:39 填进文件 [C26]，所以一律复制到 v6 目录的工作区里再跑，不在语料原目录运行任何检查。[N02]
3. 不连任何服务器。受保护路径一律不打开、不列、不 grep：名字含 truth、真值、sealed、封存、DEV_TRUTH、confirmation、judgement 的文件或文件夹，名字形如 clNNNs_* 或以 _s 结尾的文件夹，两个访问日志。例外只有一处：P8 为取号可以读取 T5 顶层的文件夹名字本身，不打印、不进入、不读内容 [C32]；P8 的拒绝与打印行为一律在 v6 目录里造的合成根目录上测，对真实 T5 只跑一次取号，输出只有那个号码。[N01]
4. 范围外的文件（既不在 M1 范围、Action 又不是 run、approve、release 的，如日常把关记录、阅读记录、问询材料）在 v6 下的判定与 v5 相同：同样的输入，退出码与旗标列表相同（回执抬头的版本号除外）。[N01]

## 4 要实现的性质（实现方式由执行方定；语法定下后写进 README_v6）

**M1，在 commit_gate v6 里，只对范围内文件生效。**

- P0 范围。文件抬头有一行 `Kind:`，取值为 registration、supplement、erratum、disclosure、version-page、ruling、freeze-request 之一，即为范围内。文件名含 CANDIDATE、REGISTRATION、ADDENDUM、ERRATUM、VERSION_PAGE 或以 RULINGS_ 开头而没有合法 Kind 行的，拒绝。其余文件不做 M1 检查。[N02]
- P1 数值声明。新增声明种类 value，字段至少有：原件路径、行号、一个带一个捕获组的正则、正文里写出的那个数、方向（point、lower、upper、exact）、口径。检查做三件事：从原件行取出源值；在打了这个标签的句子里找到正文写出的那个数；按方向比对。point 为源值按正文的小数位数四舍五入（远离零）后相等；lower 为按该位数向下取整后相等；upper 为向上取整后相等；exact 为相等。百分数按声明里给的倍数换算后再比。汉字“零”写成“为零、等于零、是零”时按 exact 0 比对，不按位数取整。[N02]
- P2 数字触发。范围内文件声明块以外的句子，含小数、百分数，或含“为零、等于零、是零”的，须带 value 标签，或带一个新的说明标签 `Nnn | nonvalue | <理由>`（理由非空，回执逐条打印）。版本号、节号、日期时刻、摘要前缀、声明编号不触发；豁免规则由执行方列进 README_v6，豁免不得放过第 5 节真实文本上的两个应失败数。[N02]
- P3 归属触发。范围内文件里，提到负责人并带“裁定、同意、批准、原话、确认、答复、决定、说”之一的句子，须含引号“…”里的原话并带 ruling 标签；检查逐个比对：句中每段引号内文字须原样出现在该标签所绑的那一行。没有引号的归属句，拒绝。[N02]
- P4 口径比较。一句话带两个以上 value 标签、口径字段不同、且含“等于、相等、一致、相同、对上、equal、match”之一的，拒绝。口径从封闭词表选：per-system、mean-of-ratios、ratio-of-means、pooled、single，或 registered:<名称>。[N02]
- P5 冻结建议。Kind 为 freeze-request 的文件须有一条 sealed 声明（字段为 64 位摘要与概率，不打开文件，回执打印）；含“建议冻结、可以冻结、建议放行”的句子须同时写出与 sealed 声明相同的概率，否则拒绝。[N02]

**M2，在 commit_gate v6 里，只对 Action 为 run、approve、release 的文件生效（launch 等其余 Action 不做）。**

- P10 期望句。范围内文件里，v5 已判为期望类的句子，以及含“等于……（存值、存档、结果文件、报告）里的”“应为”“应当等于”“should equal”的句子，须带下列之一的标签：output 声明；新种类 plan（`Cnn | plan | <验收性质编号>`，表示期望值由执行方的验收计划给出，回执逐条打印）；或指向管辖文本的 line 声明（所绑文件名含 FROZEN、REGISTRATION 或 SPEC）。只挂 sha、普通 line 声明或 nocode 说明的，拒绝。[N02]
- P11 应失败句。范围内文件里含“应失败、被检出、必须失败、must fail”的句子，须带 plan 或 output 标签；句中若说某份文本“写明、规定、列出”了应失败情形，还须带指向该管辖文本的 line 声明，否则拒绝。[N02]
- P12 探针模板 mutation_probe.py。给定模块路径、生产函数名、要在该函数内替换的中间量与替换值（或替换函数），运行指定的核对函数，报告核对是否失败；注入故障后核对仍通过时，退出码非零并打印 check did not fail。模板只附一个合成示例模块（一个恒等式核对、一个正确核对），不接任何真实生产代码。[N02]

**M4，统一入口 gate_all.py 与新建文件夹 new_folder.py。**

- P6 次序。一条命令依次跑访问块检查（文件含 access 块，或 Action 为 run、approve、release、launch 时；后一种缺 access 块即拒绝）、替代检查、提交检查 v6、交付摘要；前一步非零即停，后一步不跑；拒绝时先打印 README_v6 里该条规则的原文，再打印细节。[N02]
- P7 冻结件。文件名含 FROZEN 时不跑提交检查，改为核 CL910 第 3 节的四项（冻结件摘要、候选稿摘要及其 PASS 回执、自指定行起逐字节相同、推送报告存在）[C15]；参数给出候选稿、其回执、推送报告与起始行；回执写进参数指定的目录，该目录等于冻结件所在目录时拒绝；冻结件所在目录里不新增任何文件。[N02]
- P8 新建文件夹。按 T5 下现有最大 clNNN 加一取号，过程中不打印别的文件夹名；名字含第 3 节第 3 条的受保护词或形如 clNNNs_ 的，拒绝；该号已有文件夹的，拒绝。[N02]
- P9 Action 为 freeze 或 push 的文件，须有分别指向 WALK_ 开头与 EVIDENCE_ 开头文件的 sha 声明，否则拒绝。[N02]

## 5 验收（执行方写验收计划：每条性质一行，含检查脚本路径与摘要、期望值及其出处、一个应通过与一个单字段改动应失败的情形；首跑前记下计划的摘要）

- A1（不伤 v5）：v5 的 26 个自测用例加 3 个附加情形，在复制进 v6 目录后用 v6 跑，结果与 v5 相同；若某个用例的差别正是一条新的 M1 或 M2 拒绝，报告逐个列出该用例与触发行，不改用例。[N02]
- A2（真实文本应失败）：r3 的复制件加 `Kind: supplement`。第 76 行写下端 0.111 [C07]，绑原报告第 29 行的源值 0.11092149 [C27]、方向 lower，v6 须拒绝；同一行“第三个系统的点值为零”[C07] 绑原报告第 26 行的 −0.01878722 [C28]，v6 须拒绝；第 72 行“负责人已裁定不为它改读取器”[C08] 没有引号，v6 须拒绝。对应的应通过情形：下端改为 0.110、点值改为 −0.019（point），第 72 行改为带引号且逐字出现在所绑裁定行里的原话。[N02]
- A3（代价测量，不设通过线）：r11、r8、r4 与两份裁定记录的复制件各加相应 Kind，用 v6 跑，逐份报告新增旗标数（按数字、归属、口径分），以及其中多少能由 value 或 ruling 声明了结、多少须用 nonvalue 说明。这是给终审判断负担的数，不是验收门槛。[N01]
- A6（M2 真实文本应失败）：派发 CL949 的复制件（Action 为 run）。第 41 行的期望句只挂 sha 声明 [C34]，v6 须拒绝；第 42 行说“补充文本在该项下写明的应失败情形”，只挂 nocode 说明 [C35]，v6 须拒绝。对应的应通过情形：第 41 行改挂 plan 声明；第 42 行改为“七项的应失败情形由验收计划给出”并挂 plan 声明。同一复制件把 Action 改为 none 时，这两行按 v5 判定。[N02]
- A7（M2 单项）：P10 的 output、plan、管辖 line 各一个通过，sha、普通 line、nocode 各一个失败；P11 带 plan 通过、只带 nocode 失败、“写明”句缺管辖 line 失败；Action 为 launch 的文件不做 M2；P12 合成示例里恒等式核对报告 check did not fail 且退出码非零，正确核对报告失败且退出码为零。[N02]
- A4（范围外不变）：取十份近期范围外文件的复制件（含提案 CL955、阅读与把关记录各若干，名单由执行方定并在报告里列出；不含本件，本件 Action 为 run，属 M2 范围），v5 与 v6 的退出码与旗标列表相同。[N02]
- A5（单项）：P1 四个方向与百分数各一个通过、一个失败（例：源值 0.11092149，lower 写 0.110 通过、0.111 失败；源值 1.78063847，upper 写 1.781 通过、1.780 失败；源值 −0.01878722，point 写 −0.019 通过，“为零”失败）；P3 引号内文字不在所绑行时失败；P4 口径不同加“等于”失败、口径相同通过；P5 缺 sealed 声明或概率不一致失败；P6 人为造一个访问块拒绝时，提交检查不运行、不产生新回执；P7 用 05 冻结件、r3、其回执与推送报告的复制件通过，改动一个字节失败，回执目录指向冻结件目录失败；P8 名字含受保护词失败、号已占失败；P9 缺 WALK 或 EVIDENCE 声明失败。[N02]
- 要防的故障：在 v5 或语料原目录运行任何会写文件的脚本；为让用例通过而改用例或期望；把豁免规则写宽到放过 A2 的数；Windows 下编码与换行（一律按 UTF-8 读、去掉回车，与 v5 的读法一致 [C29]）。[N02]

## 6 交付

在 `T5\cl958_reviewer_tools_v6\` 下：commit_gate.py（v6）、gate_all.py、new_folder.py、mutation_probe.py 与其合成示例、README_v6.md（规则原文、新声明语法、豁免清单、A3 代价表）、selftest_v6\（脚本与结果）、验收计划、报告 REPORT_CL958.md。报告带声明块，过现行 v5 提交检查（v6 未启用）。交付后停下，不改环境说明，不启用 v6。[N01]

## 7 授权与停止

- 工程问题在第 3 节约束内自己解决，事后记入报告。可以用子会话与工作流：子会话的结论不直接用，进入交付的每一点由保存的脚本复算并打印观察值与期望值；报告附子会话工具调用的范围记录（次数、工具、点名路径以外的调用）。子会话同样受第 3 节约束。[N01]
- 提交检查对执行方自己未交付草稿的拒绝，若只关标注（缺 C 或 N 标签、期望类词或代码断言没标、手写时刻），属工程，不属纪律 A 类第 6 条：补标签或在不改实质与判据的前提下改写，重跑，保留被拒回执，并在报告里列出改过的行；声明核对 NO MATCH 仍然停下。[N01]
- 测试只做第 5 节 A1 至 A7；不加清单以外的测试，不写与这些性质无关的防御代码。验收计划可另列至多三条“未列出的性质”，各写明防的损失，由审查方筛选。新声明的语法细节本件没写死的，自己定并写进 README_v6，不必为此停下。[N01]
- 停下问的情形：要改第 3 节任一条；要改第 4 节某个性质的含义；A2 或 A6 的应失败情形在合理实现下过不了或必须靠特殊豁免才能过；看不懂就停下问，不猜。[N01]

## 8 检查纪律

现行纪律 v4 [C30]，自其中 `---` 一行起到文末的规则适用于本任务。[N01]

## 9 执行方需要的清单

- 输入：第 2 节全部文件，路径与摘要见声明块；没有服务器，没有 SSH。[N01]
- 搜索范围：只在第 2 节点名的文件夹里列与读，以及本任务目录；不在 T5 根目录做递归搜索。[N01]
- 能预见的失败：中文路径与编码（按 UTF-8 显式读写）、语料里混有回车换行、自测脚本的相对路径（复制后从 v6 目录运行）；commit_gate 默认的 T5 根是 ~/mnt/task-5 [C39]，在 PC 上须把环境变量 T5_ROOT 设为 D:\Codex\2026-10-23\task-5。这些属工程，自己处理并记录；第 7 节第 4 条的情形停下。[N01]

```access
READ   | pc | T5\cl801_reviewer_tools_v5
READ   | pc | T5\cl836_reviewer_superseded_check
READ   | pc | T5\cl834_reviewer_dispatch_conflict_check
READ   | pc | T5\cl910_keyan2_known_defect_addendum05_receipt
READ   | pc | T5\cl908_keyan2_womd_addendum05_candidate_r3
READ   | pc | T5\cl909_keyan2_womd_addendum05_freeze
READ   | pc | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md
READ   | pc | T5\cl940_keyan2_heldout_v1_1_candidates_r11
READ   | pc | T5\cl933_keyan2_heldout_v1_1_candidates_r8\ERRATUM_01_DRAFT_r4_WOMD_ADDENDUM_05.md
READ   | pc | T5\cl943_keyan2_heldout_v1_1_freeze\RULINGS_2026-12-05_0119_heldout_v1_1_freeze.md
READ   | pc | T5\cl955_error_architecture_proposal
READ   | pc | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md
CHECK  | pc | T5    # P8：只读顶层文件夹名字用于取号，不打印、不进入、不读内容
READ   | pc | T5\cl958_dispatch_reviewer_tools_v6
READ   | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
WRITE  | pc | T5\cl958_reviewer_tools_v6
RUN    | pc | T5\cl801_reviewer_tools_v5\commit_gate.py
RUN    | pc | T5\cl836_reviewer_superseded_check\superseded_check.py
RUN    | pc | T5\cl834_reviewer_dispatch_conflict_check\access_block_check.py
RUN    | pc | T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
```

```claims
C01 | ruling | T5\cl958_dispatch_reviewer_tools_v6\RULINGS_2026-12-05_1103_error_architecture.md | 11 | contains "M4 与 M1 合成一份派发，范围限于你提案里写的三种文件，不扩到日常把关记录。"
C02 | ruling | T5\cl958_dispatch_reviewer_tools_v6\RULINGS_2026-12-05_1103_error_architecture.md | 11 | contains "新版提交检查交付后做一次终审再启用，启用前现行 v5 不变。"
C03 | exec | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C04 | line | T5\cl955_error_architecture_proposal\PROPOSAL_CL955_ERROR_ARCHITECTURE.md | 39 | contains "**M1 原子从原件生成。**"
C05 | line | T5\cl955_error_architecture_proposal\PROPOSAL_CL955_ERROR_ARCHITECTURE.md | 45 | contains "**M4 统一入口。**"
C06 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4769 | contains "向内取整了，应为 0.110"
C07 | line | T5\cl908_keyan2_womd_addendum05_candidate_r3\WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE_r3.md | 76 | contains "名义 98.75% 日级带 0.111 至 1.781；S-PI-mean 的带含零；第三个系统的点值为零"
C08 | line | T5\cl908_keyan2_womd_addendum05_candidate_r3\WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE_r3.md | 72 | contains "负责人已裁定不为它改读取器"
C09 | sha | T5\cl801_reviewer_tools_v5\README.md | 92b2693054e6823affb0fd824e70008e26af18062da651e3359dce37ae7400c7
C10 | sha | T5\cl801_reviewer_tools_v5\selftest\run_selftest.sh | 8988cd438a71552b04f7c0563e352eebea1e77510f886c3e47910a72d84adfba
C11 | sha | T5\cl836_reviewer_superseded_check\superseded_check.py | b107e9352078368b14716c85c9c39c29202017454b4c89c6394abda1032690ec
C12 | sha | T5\cl834_reviewer_dispatch_conflict_check\access_block_check.py | 1f462762edd5f415b6c3a7467d92210c6da63c08ef5acf6f0aa733f39bd992eb
C13 | sha | T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py | 9fe66067028f862ef74b251e08f81895d5232be570889c91fec8f784235f6100
C14 | sha | T5\cl910_keyan2_known_defect_addendum05_receipt\KNOWN_DEFECT_CL910_ADDENDUM_05_FROZEN_RECEIPT.md | 95cfdafcf96119ef648e80171387d426b7a9faf67088fbec448c65fb5a3d4ef8
C15 | line | T5\cl910_keyan2_known_defect_addendum05_receipt\KNOWN_DEFECT_CL910_ADDENDUM_05_FROZEN_RECEIPT.md | 21 | contains "## 3 以后的会话在第 0 步怎么引用"
C16 | sha | T5\cl908_keyan2_womd_addendum05_candidate_r3\WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE_r3.md | 3087d01e943f7f8071d51feddbc487565277abd29fe58ec5c06114e7d16a8c98
C17 | sha | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 58b619ed131b6f9065bfb51837f5f5dcca6cccf63492c91f3ee317b32100332f
C18 | sha | T5\cl940_keyan2_heldout_v1_1_candidates_r11\CANDIDATE_CL940_HELDOUT_SUPPLEMENT_DISPLACEMENT_r11.md | c9ad8286c4cca5ceaecae1834d441a51336f63b0714001e1f8b3ee1af6bf19ed
C19 | sha | T5\cl940_keyan2_heldout_v1_1_candidates_r11\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r8.md | 92e62f553653274feb14241652cffe4a5e7ab0bc84f86278124519d3969e510e
C20 | sha | T5\cl933_keyan2_heldout_v1_1_candidates_r8\ERRATUM_01_DRAFT_r4_WOMD_ADDENDUM_05.md | 90babd4b9d554a4e720bb55d2432638280a6517e4b82d203fb3d9266748cc727
C21 | sha | T5\cl909_keyan2_womd_addendum05_freeze\RULINGS_2026-12-04_2208_womd_addendum05_freeze.md | 3eb2813e6a7cb38d439e44103289adb68dbda71af165a0535bc662873e4cb422
C22 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\RULINGS_2026-12-05_0119_heldout_v1_1_freeze.md | 5e24e15fb0a25e8a3a2fefbc777279808a1f22bcf48f1390fbeec54c5af9f59f
C23 | sha | T5\cl955_error_architecture_proposal\PROPOSAL_CL955_ERROR_ARCHITECTURE.md | c339e9fc401298f838a95f6da17d400e662e39489de60033621804b8243e5a2d
C24 | sha | T5\cl958_dispatch_reviewer_tools_v6\RULINGS_2026-12-05_1103_error_architecture.md | f8332cefba1d00c277a9067d4d734c51f37f65246a6b60db1533bb08c82d8f55
C25 | line | T5\cl801_reviewer_tools_v5\selftest\run_selftest.sh | 3 | contains "rm -f work_* out_* CLAIMS_work_* *.nowfill results.tmp"
C26 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 88 | contains "open(draft, "w", encoding="utf-8", newline="").write(text)"
C27 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "0.94577998 \| 0.11092149 \| 1.78063847"
C28 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 26 | contains "-0.01878722"
C29 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 60 | contains "replace("\r\n", "\n")"
C30 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C31 | ruling | T5\cl958_dispatch_reviewer_tools_v6\RULINGS_2026-12-05_1135_error_architecture.md | 10 | contains "M2 做。把它并进 CL958，一轮做完：范围限于 Action 为 run、approve、release 的派发。"
C32 | ruling | T5\cl958_dispatch_reviewer_tools_v6\RULINGS_2026-12-05_1135_error_architecture.md | 13 | contains "写明 P8 只读顶层名字用于取号，不打印、不进入、不读内容。"
C33 | ruling | T5\cl958_dispatch_reviewer_tools_v6\RULINGS_2026-12-05_1135_error_architecture.md | 14 | contains "执行会话：新开的 Codex 会话，只在 PC 上做。"
C34 | line | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 41 | contains "等于 CL900 结果文件 [C05] 里的对应值"
C35 | line | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 42 | contains "后者是补充文本在该项下写明的应失败情形"
C36 | sha | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 613dc5a4a7d40fa95926d73d4f548daf2babea305969609a2137344dfd0e7c6f
C37 | line | T5\cl955_error_architecture_proposal\PROPOSAL_CL955_ERROR_ARCHITECTURE.md | 41 | contains "**M2 期望由执行得到。**"
C38 | sha | T5\cl958_dispatch_reviewer_tools_v6\RULINGS_2026-12-05_1135_error_architecture.md | 3e0b3a17fd375bcfda64c8ab936316b48c224f48dafe5ba74ce702772e0a816c
C39 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 16 | contains "os.environ.get("T5_ROOT", os.path.expanduser("~/mnt/task-5"))"
N01 | nocode | 发送条件、范围、交付、授权与清单的说明，不是对现有代码行为的断言
N02 | nocode | 对 v6 待实现性质的要求与验收情形；涉及现有代码的事实另有 C 声明
```
