# CL1164 独立复审｜AutoBot 多对象 WOMD 起跑脚本第 3 版

Tier 1 - 漏判可能把用掉的一次访问记成未用，或把别次运行的结果写进总日志。本机审查可重做 [C38]。
Action: read-only

**结论为 REVISE。建议暂缓写正式开始行。** 最重要的反例已经在交付的演练中出现。同一开始行的两份副本，一份凭退出报告写 1，另一份凭起跑前的“未启动”报告写 0，后者还接受了下一条开始行。两份副本写入前的摘要相同。此事证明总日志可能错账，未显示发生正式重读 [C33][C40][C43][C69]。

P-3、P-4 和 P-7 存在影响记录可信度的路径，P-2 会误拒。P-6 挡住了旧环境变量，对外层失联后尚未领取的目录仍有条件限制。P-1 和 P-5 在指定调用方式下未找到反例。建议保留先写回执、输出直接落盘和本次演练已验证的会话隔离 [C01][C02][C03][C04][C18][C29][C31]。

写于 2026-12-14 11:57，Codex 独立审查。行号从 1 起。下文以“总日志、采证、公共、调用”分别指 shared_log.py、wmo_evidence.py、wmo_start_common.sh、call_formal.sh。涉及运行的观察均来自本机保存的合成演练。标为推演的情形没有实跑。本件不作批准或放行 [C01][C02][C03][C04][C38][N01]。

## 1　七条性质还能在哪里被破坏

### 1.1　P-3、P-4　起跑前的快照可在访问后证明“未启动”〔已观察，优先修〕

| 环节 | 已核证据 |
|---|---|
| 生成 | chain_s05.sh 43–44 在调用前生成 NOT_STARTED_reh.json。chain.log 57–64 的报告摘要与取回文件相同。五项都真，当时确实尚未起跑 [C10][C29][C40][C69]。 |
| 后续变化 | 演练链 72–82 对同一开始行起跑。服务器日志第 1–2 行有预约与闭合，合成访问记录和 POST_EXIT 的摘要对得上。退出后重新问“未启动”得到未知，见 chain.log 154–178、195–262 [C10][C29][C41][C43][C44][C45][C69]。 |
| 两条分支 | test_shared_log_s05.py 104–131 先保存未闭合日志，再在两份副本分别使用退出报告和早先快照。P123_CLOSE.txt 17–30 写 1、拒绝下一条开始，31–42 写 0、接受下一条开始。两次结束行各自引用的报告摘要、开始摘要、前缀及写入顺序见本审查 records/links.txt 26–45。没有在同一本日志上闭合两次 [C32][C33][C53][C69]。 |

**为什么能通过。** 采证 246–265 用传入的模式、目录和开始摘要描述一次当前观察。它不识别本次提交是否已终止，对各采证目录只检查能否列出以及有无 PID。总日志 195–202、216–224 对这条路径不取放行件，不核放行摘要或本次拒绝的依据。早先快照的身份字段仍然对得上。138–146 随后放过无分歧的整数 0。即使补齐五个字段，旧快照仍能通过 [C03][C04][C40][C41][C51]。

**静态推演。** 取 chain.log 65–75 的早退情形，进程已出现，根还没有建立，退出报告给未知。若 PID 文件单独丢失，进程已退且服务器日志为空，其余条件同原例，即便 PROCESS.txt、EXIT 和 POST_EXIT 都还在，采证 251–259 也能把它说成未启动。公共 143 的写入失败同样没有中止后续记录。这会让原本挡住下一次开始的未知被 0 取代 [C02][C03][C29][C30]。

**处置建议。** 区分放行件生成前就中止、生成后已明确拒绝、提交状态不明。前两类要能说明本次调用已经终止或从未提交，有放行件时绑定其实际摘要。没有放行件时保留相应中止依据。仅凭某一时刻“尚未看见”或无法排除迟到启动，保持未知。既有固定根与放行件的排他创建仍是独立约束 [C02][C03][C04][C05][C18][C34][C62]。

### 1.2　P-3、P-7　补采可能读 B 的目录并以 A 的身份闭合〔错目录分支已有观测，闭合为推演〕

1. 采证 223–236 的 again 用 A 的采证目录和 RUN.json 查进程，却把独立传入的运行目录 B 交给 post。若 A 已结束且 B 使用不同的根和开始摘要，A 的进程筛查不能排除 B 仍在跑。若 A 的 RUN.json 残缺，筛查甚至可能只剩采证目录字符串，调用 19–23 的 Python 参数不含它 [C01][C03]。
2. 采证 110–148 在核对目录前已遍历 B 并复制服务器日志。发现不符后，184–198 仍用 A 的 run、A 的退出码，搭配 B 的终态、阶段和结果摘要，记未知及分歧并返回 0。t_post.py 63–75、94–95 和 chain.log 293–294 确认错目录会产出带分歧的未知报告。测试只判次数及分歧，未继续拿混合报告闭合 [C03][C12][C29]。
3. A 的开始行仍开着、传入 A 的放行件时，总日志 228–251 看到的是 A 的五项身份。未知及分歧可以写入，因此 B 的结果摘要或完成状态也能随之写入 A。后续 start 会挡住，错配仍在。建议在读取 B 之前核实目标就是 A 并确认退出。身份冲突的报告不能给正常结束行提供成果字段，真正缺证可保留未知 [C03][C04][C18]。

### 1.3　P-4　完整性检查还有三处缺口

| 路径与触发条件 | 后果与证据界限 |
|---|---|
| **接收端接受任意非空真值表。** 总日志 219–224、238–249 检查传来的值都为真，未要求相应的五项或八项齐全。test_shared_log_s05.py 207–216 的正例把证明缩到一个 `x=true`。NS.json 与结束行记录的摘要相同 [C03][C04][C51][C53][C69]。 | P123_CASES.txt 104–119 已写 0、读回并再写开始。普通退出路径同理，保留其余字段、把有效的八项证明缩成一项真值，仍可写 0。后者为推演。接收端要核对指定项目和报告自身的退出、终态、访问与分歧是否相容 [C04][C31][C49][C50]。 |
| **事件可解析但顺序不可能。** 以停在 start_line_written 的 t_stop2 为基础，单独把中间的 child 阶段改成 labels_closed，保留首尾、换行、STOP 和两条服务器行。采证 50–71、141–148、165–190 不查阶段先后，只排除 labels_opening。冻结代码由 wmo_label.py 160–180 及 wmo_gate.py 64–85 给出先后次序 [C03][C34][C35][C50][C65]。 | 推演会同时写出 scan_finished 为真、打开数 0、无分歧。整行缺失也不等于 JSON 解析失败。应让扫描结束、后续计算或相互冲突的阶段否决未用证明。正常两次开前停止的 0 仍有支持 [C03][C29][C46][C49][C50]。 |
| **把残缺记录报为确定的 1。** 采证 137–140、184–188 对任意 ACCESS_ 名字的一行对象，只查 attempt 与 1 相等及目录相符。t_post.py 113 专门放入只有 attempt 的一行，chain.log 312 确实给 1 且有分歧。合成原件还有种子、来源、用途和时间 [C03][C12][C29][C45]。 | 这与“完整且属于本次”的证据强度不符。单有 attempt 不能确认扫描标识或来源。残缺时保留未知并继续按已用阻断。这里的 1 与未知都会挡住下一条开始，风险是夸大确定性，低于错写 0 [C04][C28][C35][C38]。 |

冻结程序先写服务器预约，再置开读意向，随后才进入扫描。wmo_label.py 175–180、354–365 的 opened 早于扫描，wmo_common.py 45–55 的落盘也早于读回。不能用退出码、意向或单独一条预约代替访问记录，也不能从证据不全推回未用 [C34][C35][C36][C38]。

### 1.4　P-7　首次标记的返回码判断已修，证据副本仍可能残缺

- **已通过的边界。** 公共 153–161 先等指定进程退出，记录 EXIT、post、check 的失败，还要求检查末行成功。演练链 53–58 和 chain.log 98–115 显示采证中途失败后留下 EVIDENCE_INCOMPLETE，补采另建目录，原文件摘要不变。进程早退且打开数未知也可以完整采到当时状态。不能把未知本身当成采证失败 [C02][C03][C10][C29][C30]。
- **静态反例。** 在正常演练的 post 完成后、check 之前，若 SERVER_LOG_LINES.txt 的第二行中途截断而首行保留，采证 294–300 会跳过没有右花括号的行，首行 PID 正确且文件非空。报告中仍有原日志摘要和两个事件，检查不比较副本与该摘要，其他项不变就能通过并写 COMPLETE。第 2 版采证 131 对以左花括号起头的残行会尝试解码并报错，第 2 版外壳当时仍无条件写标记。这里退化的是检查本身。应区分“如实采到残缺原件”和“采到的副本又少了内容” [C02][C03][C43][C44][C80][C81]。
- **补采标记的含义有限。** 采证 232–243 在 post 没抛异常时写 SUPPLEMENT_COMPLETE，未核新目录里的报告与副本。第 1.2 节的错目录也能获得这个标记。它至多说明补采程序返回，不能替代首次检查或使原标记转为完整。保留新子目录的做法 [C03][C14][C29]。

### 1.5　P-2　别用途行提到本用途时仍会误报〔推演〕

总日志 127–134 按整行字节中是否含用途字符串计数。另一任务追加一条完整 JSON，purpose 为 other，备注恰好引用 `CL1005-WOMD-multi-object-single-read`，就会被计作同用途。即使旧字节未改、自己的行恰好出现一次，脚本仍在写后退出 4。48–61 的状态解析却会按实际 purpose 排除该行，所以之后读回可以成功。建议两处按相同的用途字段判断，保留对真正重复、缺行和前缀变化的拒绝。现有 P123_CASES.txt 35–74 证实那些情形，未覆盖备注引用 [C04][C31][C53]。

### 1.6　P-6　旧变量和已关闭目录受保护，失联前未领取的目录仍可用〔有条件〕

公共 17、87–118 拒绝预置 WMO_EV，检查路径、三个文件、口令摘要和本次参数，再排他领取。chain.log 77–97 的旧目录、错误口令、重复领取和外层关闭都符合要求。没有找到单靠该环境变量进入内层的路径 [C02][C11][C29]。

“刚建”实际依赖外层能完成收尾。若已交出内层命令的外层在 122–130 之间失联，目录还没有 CLAIM，迟到的原命令仍带着正确口令。88–94 不核外层还在或调用是否已宣告终止。t_p6.sh 8–9、18–25 本身就在建目录的子 shell 结束后直接走内层，chain.log 91 显示领取成功。这说明持有未用口令的命令可独立进入，未显示有人靠旧变量绕过。若允许迟到命令继续，失联时必须保留“可能启动”的判断，不能依靠无 PID 快照结账。若要求外层结束即失效，现实现不足 [C02][C03][C11][C29]。

### 1.7　P-1、P-5　指定路径内未找到反例

- P-1 的开始与结束共用总日志 97–126、147–153、250–251。先独占创建记录，写入整行和摘要，刷新、同步、读回后才追加。P123_CASES.txt 1–34 覆盖开始和结束的父目录缺失、写入异常与截断。记录证明拟写内容，是否写成仍看 156–180 的读回。未把文件同步外推为掉电恢复保证 [C04][C19][C20][C31]。
- P-5 的调用 19–24 把输入接到空设备，标准输出和错误各自直写文件。公共 95–98 的 tail 独立读文件，标签进程不等它消费。chain.log 116–130 中第 3 版在终端仍堵塞时已退出，两个文件分别保存 1024000 和 2048000 字节。264–279 的整链在替身终端关闭后正常结束。两者合起来支持所问的终端隔离 [C01][C02][C15][C16][C24][C29][C58]。

## 2　第 2 版到第 3 版的影响

| 变更 | 判断与实际影响 |
|---|---|
| setsid、进程号和 wait | 公共 122 用清理后的环境启动非交互 bash。调用 24 立即传入后台 PID，公共 141–155 在另存采样进程号后等原 PID。演练 PROCESS、服务器预约、退出报告、按键后 PID 与 SID 同为 1887457，TTY 为问号。未见此次等到旁路程序或额外拉起一次。若现场 setsid 另行派生并提前返回，当前调用没有追踪新 PID，可能提前采证。现有观测不支持把此条件当成已发生的回归 [C01][C02][C29][C44][C47][C48][C69]。 |
| 输出改向与收尾 | 去掉 stderr 的 tee，标签输出已脱离终端。post 移到退出后采卡之前，降低采卡阻塞时丢报告的风险。公共 156–161 仍先等 AFTER 和采样结束再写标记，若卡在这里可能两种标记都没有。无标记不能据以重起。检查回归见第 1.4 节 [C02][C27][C79][C80][C81]。 |
| 外层关闭次序 | 公共 76、94、122–136 对同一 CLAIM 竞争。外层先得则拒绝并封住迟到领取。内层先得，外层不会凭轮询超时把已领取的目录改为未启动。此时若内层还在 139 的采样，外层可先报 4，内层随后才启动。124 直接返回 3 的分支已有该目录内的拒绝记录。抢占失败本身也不能证明已运行，0 仍需当前 PID 及事件条件。没有找到正常双启动路径 [C01][C02][C11][C29]。 |
| 正常路径和误拒 | 正常替身链起跑、退出和闭合成功，另一次显式调用被拒。除 P-2 外还存在空日志边界。公共 49–50 允许已有空服务器日志，若在预约前停止，采证 118–123 会复制零字节，172、182 接受这种未预约状态，而 297 用非空判断副本，导致检查失败。第 2 版采证 135 已如此，第 3 版会把它反映为不完整标记。本轮开前停止样本的日志是缺席，未覆盖这个组合 [C02][C03][C29][C33][C49][C64][C81]。 |
| 参数、放行与数值 | 总日志的结束命令多了记录文件和相应证明，旧命令或旧纯摘要回执不能直接沿用。三件放行工具字节相同，三道门及标签命令参数未变。chain.log 330–337 记录两套合成输出对旧版的六项比较通过，未发现所给数值路径回归 [C04][C05][C06][C07][C27][C29][C52][C57][C67][C76][C82]。 |

**模式的适用范围。** 演练放行件确实写 real，报告和开始行写 standin。生成器 55 和演练差异保留该常量，冻结门 35 要求 real，标签进程 114 在 standin 下跳过该门，演练链 31–33 另行验证。总日志 231–237 比对报告模式和开始行，未比较放行件自身的 mode。不能将这次成功解释为三处模式全相等，也不宜直接加三者无条件相等而误拒该演练。正式入口有独立的 real 校验 [C04][C05][C10][C34][C35][C42][C43][C55][C69]。

## 3　还缺哪些事实

1. 现有材料没有给出第 3 版正式收尾采用什么独立依据，能排除起跑前的旧快照、未领取的迟到命令或仍在启动的内层。旧批准的第 3 节已暂停。若已有额外约束，能降低误用概率，仍不能使现有接收函数拒绝上述输入 [C18][C38][C52][C62]。
2. 演练留下 env.sh 的摘要和实际进程证据。本机核过的部署包中没有该环境脚本成员，未独立取得正式现场加载后的 shell 选项、setsid 实现和分支。本轮也未实测外层失联、真实 tmux 服务崩溃或文件系统故障。以上限制现场外推，不影响前述错账证据 [C29][C52][C59][C73][C76]。
3. 本次能核到合成 ACCESS 的字段和冻结调用顺序。正式提供器内部完整记录的精确字段未在本轮独立核对。无法据此逐字段规定正式记录格式。已能判断只查 attempt 不能证明本次身份 [C12][C17][C35][C38][C45]。

## 核对记录、验收计划与前提

**第 0 步。** 用户转交的请求、填时后摘要和旁附回执末行 PASS 一致。请求背景中的访问边界、旧复审、派发及版本关系与所读材料相容。未见需要因交接矛盾中止的事实。执行方关于正式目录历史的否定陈述，未从服务器独立核实。范围遵循请求第 6–7 节 [C17][C18][C34][C35][C38][C39][C52][C67]。

**验收计划。** 沿用原计划 P-1 至 P-7 的正反例和判据，逐项在第 1 问对照代码和已有输出。PLAN_SHA 的时间早于保存的首个本机用例及服务器链首行，见 records/links.txt 51。执行方汇总 44 项通过，不能覆盖本审查列出的其他分支。本轮不另跑演练或更改验收预期 [C28][C29][C30][C31][C32][C33][C53][C54][C56][C69]。

| 角色 | 已读范围与用途 |
|---|---|
| 前提，问题 1–3 | 请求和回执 C38–39、派发 C18、旧复审 C17、旧批准相关段 C62、执行回报 C52、原始交付命令及放行字段 C61。旧件用于判断变更和现行边界 [C17][C18][C38][C39][C52][C61][C62]。 |
| 前提，问题 1–2 | 第 3 版七件 C01–07、演练与例子 C08–16、代码定位 C19–26、差异 C27、冻结三件 C34–36、旧版四件 C79–82，另三件与新版逐字节相同。records/sources.txt 2–82 核过请求的 37 条绑定、七组新旧摘要、四份变更重建、三份未变和 18 份副本差异。83–114 对照计划与阶段清单 [C27][C56][C66][C67]。 |
| 前提，证据 | C28–33 为计划、链及本机原始输出。C40–51 是演练报告、放行件、服务器行、扫描记录、事件与进程材料及单项证明样例，C53–60、C64–65 补足用例、入口和冻结包。records/links.txt 2–50 核报告与两份结束行。records/entry_2.txt 2–25 核部署包、三个代码成员、调用差异和门。未重新计算模型数值 [C30][C53][C54][C59][C60][C68][C69][C75][C76]。 |
| 背景与工具 | 纪律 v4 与环境 C37、C63，研究核心、PowerShell、Python、补丁工具、v6 r3 的 README、gate_all 路径说明、commit_gate、review_rules 以及交付摘要工具。辅助定位还查过 AGENTS 路径、REPORT_CL1158_ABC、交付摘要表、build_deploy_womd.py 与 chain_v4.sh。未把它们用作正式运行证明 [C37][C63][C78]。 |

**工程记录。** 本轮辅助脚本在运行前后核过摘要。入口核对首版将演练调用名推成 call_formal_rehearsal.sh，查找时中断，尚未对该文件作比较。按纪律 E 先打印原值，再记录原因和单行差异，改为显式文件名后另存重跑一次，比较项和判据不变。原稿及输出 C70–71、诊断 C72–73、差异 C74、修正版及输出 C75–76 均保留。另一次编辑命令在解析时未执行，没有产生受审文件改动 [C37][C70][C71][C72][C73][C74][C75][C76][C78]。

**扫描与未读。** 本会话工具输入由 scan_review.py 提取，原样附 records/scan.txt。至扫描调用共 39 条，破坏性或远端命令候选为空。名称是文本线索，动态展开补见 sources、links、entry_2。另读演练 ev 下的 PID、EXIT、FILES、EVIDENCE_CHECK、SERVER_LOG_LINES。扫描之后的范围是整理本稿与声明、提交检查、回执及摘要核对。本次未连接服务器、未读取真总日志或受保护目录、未执行受审及演练脚本。除第 3 问所列材料外，无影响本次判断的待补前提 [C38][C67][C69][C76][C77][C78][N01]。

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\call_formal.sh | 63bdc716448101b2a3728ea0140838cf8014508fdeb3b283899eb7cebd5b7734
C02 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 05e4f9b71bce40d26ea7a8108e618440001bab46eaaeccf50c32b25179a8c81d
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 6fb0039ff2ac7ab05c8d647b0ced71f82eee39f96ef22ce691beb1643bb1e357
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833
C05 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\make_release.py | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75
C06 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\fill_ruling_sha.py | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7
C07 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\verify_release.py | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef
C08 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\call_rehearsal.sh | eb2d37fc44ef4113e656d58c996a7c8ec28fb637518a6cff4dfe09764a7c680a
C09 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log_rehearsal.py | 1b07c43912a74d8fc85ffcfecec48cbf69d51f2f0614fece8c82fd21ab476f0c
C10 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\chain_s05.sh | 513a36d0077f4bf93f31f99590faa185a196c00398398aaefb54fc582e869d20
C11 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\t_p6.sh | 0f7ebed46c836a3610a8b82ba27bdd01728f7b502ede60a1e837a2fb7b681aab
C12 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\t_post.py | 1aec8a4ee3e1033cd2f4a1903118e42022dace835839a539e11ed7b1c0815549
C13 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\t_notstarted.sh | 379a88dde401ce68131a8393b39e5d8199d155561a24437ceed044ef6a8a85b1
C14 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\t_evidence.sh | 5a8e6ee9a4521c557346a5329fff1e70b459fa83db1d637f4af593ca56caab80
C15 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\pty_host.py | 80c5e2806c040fb648830b1a307db4e9dd6144ea42debabecebf7b550fa127e1
C16 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\noisy.py | 7e1b384aed6444a71fb3eb5e90ab8750ac0df441924afa1ccf8bb56e9cee6c08
C17 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\REVIEW_CL1158_MULTIOBJ_WOMD_WALK_R2.md | 7c93f44191057efad6d2cb61114baafdc59ba6c225a22446410e794accfe15ee
C18 | sha | T5\cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise\DISPATCH_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3_AFTER_REVIEW.md | b9a87c9cf4254d6fc0d19b588e7950d23c00df45d036d08e326fc7f29162c4b4
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 97 | contains "keep(record, "
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 118 | contains "made_before_the_log_was_touched"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 195 | contains "def same_run("
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 175 | contains "proof = {"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 246 | contains "def notstarted("
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\call_formal.sh | 19 | contains "setsid ionice"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 87 | contains "wmo_inside() {"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 161 | contains "EVIDENCE_INCOMPLETE"
C27 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\DIFF_r2_r3.txt | 9c27966406d6f49b3c04c013767d980787d77764be25dfcb457a890f05d5cea1
C28 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1164_R3.md | 8b865cb8fbb518b3c0a8d6f18bde280b98278a9dd8a896e4efa9339a9c572975
C29 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\chain.log | 1c5916e7155c0d4645e64a8c0d399c3869ac5793fe036465474f75b1405d7ddd
C30 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | d138d54bd23ce7731718923feb660908ef70802fc7f49f57689192e205e8c364
C31 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CASES.txt | 22a862109c2c0428c3fff03f12d39d7f0a70ee16de50127b6f99a946407deb56
C32 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_REHEARSE.txt | a21926afdaa6b9ea9d54127b69348984d731e776d30f19caa3d91445a230ffcd
C33 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CLOSE.txt | 40058b112ea2c2d040c16c4d34c49ac2ffe18c5e6eccc97fe293bc9e2769ad00
C34 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 60711482a0bf1425452b24aecbd4159a756d823b0278e89eb07cd4159e51107a
C35 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | fb723bc728748e01bcca74ce1a91cc16175a455f135cd0292343b363cc42ae4d
C36 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_common.py | a4e51c9da9fdd4d833110d63e40889ddd53db7a01b048e111a1fca3967805f2b
C37 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C38 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REVIEW_REQUEST_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md | 46689935c3a7f3393d11b7574a618da4524ab5be68ac1c0575ef4c7a12cfe618
C39 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\CLAIMS_REVIEW_REQUEST_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.txt | 2ccaa9282458eaa71335c20739cba822a15cf0774d1263f95bbae307e748e47e
C40 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\NOT_STARTED_reh.json | 9e86311b62678b08c02d0b6df482229db2c5e59d77ab4cf54ec9c20f8791d876
C41 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\NOT_STARTED_after.json | 1644f24f5dc8c5fb3e870804f24562f29b74d045296a67305950fc62a872756f
C42 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\RELEASE.json | a4863fe1125e01cdf847c34ad6943d20210d074dea351f8b14bec134b42029ef
C43 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\ev\POST_EXIT.json | 97b019913aced8de3458ab009089b64c53b3ed1ba2a63808d08d7a6145cbf40b
C44 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\ACCESS_LOG_WOMD_MULTI.jsonl | 6766dc879cc58e8e5146cac4616d90e734cf57f4aa3fff2853ac521089d22c02
C45 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\run\ACCESS_20261212.jsonl | 736f7e5088e362913ad56ca1e4ce5a1bd7e5e4548895d1f1e332236b5215d697
C46 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\run\EVENTS.jsonl | 034c2eb3e49fa9dcfc92429d954287528cb7475f683709a5bba171d4a454facb
C47 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\ev\RUN.json | 98a58cef7fef5eeb37d0ec721b3f7afa1a4397e3f89d254acfd6f2f5f59240f0
C48 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\ev\PROCESS.txt | 4b80d41f73eb798844f58d53729086ef3863b595dece2a85f80ce2f016ab5e63
C49 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\t_stop\POST_EXIT.json | 2d4f1629b3e4548b99d54f29049118992e333bd151875ea6d5864fcd18dfa19d
C50 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\t_stop2\POST_EXIT.json | 938be40f7df67e34f1f5290dbdcb4134c2ab41eeeda19e21cd7467be2e1dc90b
C51 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\log_s05\NS.json | 7936a45680b62d728e6097948d40b312c749ae179afaa73139654834785b88ac
C52 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1164_LAUNCHER_R3.md | cb0e740a5b281a69cf89547bb75b17672983f20ab4c0a224b1fd829a03fd2f2e
C53 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\check\test_shared_log_s05.py | 99a6e8f5b8b53fa08246acabaf52cce419df45315c60eb07f176ddd5dadc2949
C54 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\check\check_s05.py | c48642a12be0e63f6b3a185ed9cfe2cfed2af6a2463fea2e48693a1dfbea2031
C55 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\DIFF_make_release.py__make_release_rehearsal.py.txt | bb1c80c11d747b84a113839a46855f9085394b7ae6b2f830102a042dbb7684a0
C56 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\PLAN_SHA.txt | 0fea4a27addd0343dcdef134733ef62c665cd3eadd040d4ffe2375b4a7cc1fdf
C57 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CALLER_TEXT_2_utf8.txt | 87c0ae723c2b004bc212d67d69ed6029f82080d45241a259e606825cb83ff852
C58 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\t_host.sh | 5c68ed1a9ffac3ae3ad293b503ae59a31e0968d3bb1e9edf3e08f7929d4e0664
C59 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\V4_SHA256.txt | 29885077b4927c5952958447738307a713474457f0fdda267a8ef48c5e086b32
C60 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\deploy_womd_v4.tar | c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73
C61 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C62 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.md | 518f1d1a9c1fe352b36f703d0b5f4efb7d235e1e17042e9b187aba1140e9c980
C63 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C64 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\t_gate.sh | 9aa027ea4b5f319e5df6fbbf3371aa1d2006b3dceaff4aa6b20c2bf5e1b67c12
C65 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\config_stop2.json | b351b5177e1d05886c49dd844cf58109f16df53e0796f51c22b0de0d95d81907
C66 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\review_sources.py | dfdf6075ffb2c85629bafe300311e6b10162cd93a3415ee59a7fdc890ecc338b
C67 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\records\sources.txt | 0a4ed47ef3153edd040725b8c77279ad129307e0247b2a058a12affd656c08ff
C68 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\review_links.py | eaf62390e93b3db4920ff6dbe569b11fa118a4caaab8fe4674ed2998bc119527
C69 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\records\links.txt | d7ed873f7322120a4f54f95c9125b220379916a654ec8ed9f92cc3a37f378bec
C70 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\review_entry.py | 0c20434924035ecc7e7b9ee3fd0f85d1b1f25638f11c8990d132be1dcb39d1cf
C71 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\records\entry.txt | a2ec82945b6082ec1e98effe3cbd0d9b24b2601dff482d33eab71d9646b1835f
C72 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\entry_raw.py | 39d67796ee54fd330b3cc36a9dbdf2ff49ab3da8dde560b8203571da2c28166d
C73 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\records\entry_raw.txt | 7f3a51e307fd1d2088f2c279e246c6df7d1fe59b0c914250696ad9fc2f8376c8
C74 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\records\entry_fix.txt | 1d7977cc93fccaf5ca2f5787e1752cf0bff3160d57270224e39ef3466bc4fdac
C75 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\review_entry_2.py | 0a341954747edb463cbe20d24b00e0a34cf21a82d6a67254743610a55326d708
C76 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\records\entry_2.txt | 6834971f175a15f993626ac88e62b6283d94df6eff767ef05d672e612db8c389
C77 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\scan_review.py | 866fe18205ee8f236e33c51c8f880d0d3f12f739e967b24a88a20606a0f1618d
C78 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\records\scan.txt | 4120e45deb020d0d91d34451bbe83df9acc84539079f453a5c1df49906751813
C79 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\call_formal.sh | dd7fbaca919e8f57f6632b1c412bb50dd16d0c95d5e61d40c35a7563dcd03c67
C80 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 23599501d9be50b449db78ad2c14e9b3ed363604736703950cc4f6cdbeee9d81
C81 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_evidence.py | 046ae516491ccd49061139a185771b74afdae410779921d0738bd97ed9d1ae87
C82 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | fa86691a3ead4f47b426c1e4ef6a9a30c35f8c114fce9a1666a2cd59224d701c
N01 | nocode | 本次审查意见、适用范围、资料限制与本机操作说明
```
