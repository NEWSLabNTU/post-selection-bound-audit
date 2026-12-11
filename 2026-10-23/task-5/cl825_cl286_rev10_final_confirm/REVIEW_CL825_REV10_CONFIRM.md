# CL825 独立终审确认意见 · 修订 10

Tier 1 - REVISE。四项 MUST 涉及已花访问的接续、回执真实性，以及跨线日志何时能安全交还。论文登记计算、角色顺序与开访前字段检查没有形成新的阻断项。[C01][C02][C03][C04][C05]
Action: read-only

**第 0 步。** 派发摘要与用户给值相符，派发回执末行 PASS 且绑定同一文件。逐项核过派发的 26 个摘要和 1 个行锚。按相对路径和原始字节比对两棵树，16 件变为 17 件，未删文件，只改了 `cl286_truth.py` 的 `child_role`，新增 `tests/test_child_exit_revision10.py`。新清单逐件相符。全文行号指原文件，C 编号指文末可复核材料。本次正式访问消耗 0，以下“已花”均指问题在正式运行中触发的后果。[C01][C06][C07]

## 1　父进程在什么时候能相信完成回执

**NOTE · 单次调用中的判定。** CL822 派发 24–34 行，入口 `cl286_truth.py` 25–26、58–59、774–810 行。子进程先原子保存 actual，再经管道交回。非零退出时，父进程须收到 completed，核角色、种子、幅度（键须存在）、冻结摘要和绑定摘要，再把交回回执编码为排序键、UTF-8、两格缩进、禁止 NaN、末尾 LF 的 JSON，与磁盘原始字节比 SHA-256。相同即保持 completed，另记退出码。缺件、正常可处理的读错、状态或身份不合、任一字节变动均判 stopped。EOF 即使磁盘为完整 completed 仍按性质 2 停止，已开访则花 1 次。退出码为零绕过比较和改写。给定可读的预期类型回执，单次判定没有找到把相同的已交回完成回执误停、或把字节不同者误放的路径。[C06][C08]

**MUST 1 · 已确认完成的回执在下一代接续时与自己冲突。** 入口 465–477、774–775、803–810、1013–1042 行。父进程在核对后才加入 `child_exitcode`。远端 journal 对这个扩充后的字典按同一规范算摘要；桌面控制器 `cl286_controller.py` 474–477、492–496、51–58 行先核摘要，再把同一载荷写入编号日志。日志正文用单行 JSON，序列化排版与 actual 不同符合设计。实质差别是载荷多了一个字段。独立用 F1 首份已发布 A1 去掉且只去掉退出码，恢复出的规范字节摘要精确等于故障记录的 actual 摘要，而两个字典不相等（`checks.txt` 3–6 行）。若随后 C1 应答超时，经核实补齐应答并获准接续，入口 318–339 行可放行。正式 FileJournal 分支却从 actual 重载旧字典再交给既有 journal，第 471–472 行拒绝，标量恢复尚未开始。此组合为源码推导，F1 实跑到发布。后果是 A1 等已花访问无法用于走完该轮，拒绝发生前不会二开 A1。关闭条件是同一身份、同一已确认载荷能跨代幂等恢复，退出码保留；在非零成功后另设一个合法断点的合成反例须能走完。[C02][C08][C09][C10]

**MUST 2 · 在父进程判定与 journal 发布之间崩溃，会丢失实际判定。** 入口 342–371、589–596、789–809、821–825、1026–1040 行。以 F2 的单字节尾空白为例，actual 仍可解析为 completed，父进程已因摘要不符判 stopped。若此刻父进程硬退出，尚无该角色的 journal 或 failed 终态，待进程组退出，reconcile 会优先读 actual，对解析值重新规范编码并发布 completed；退出码、已拒绝的字节差异与管道交付情况都不能从这份记录恢复。若随后确认应答且标量摘要正常，接续检查可以通过并开始 A2。A1 已花 1 次，A1 没有二开，但账上把应停的一次记成了完成。F1 同一窗口则可能丢失非零退出证据。另一个性质 2 边界是 EOF 加已存在但损坏的 actual：791、825 行先解析，异常会穿过 finally，795 行以后的 stopped 判定根本到不了；reconcile 也会读同一文件。若已打开，可能漏记 1 次。关闭条件是凭持久证据才能确认 completed，缺失证明或损坏时保住停止或待核记录与原始证据，并验证在 journal 提交前失去父进程的情形。这里都是静态可达路径，S3 实跑已发布 stopped 的一例见下节。[C03][C08][C11][C12]

## 2　哪些检查会在性质失效时变红

| 性质及严重程度 | 能证伪什么 | 证据边界与访问影响 |
|---|---|---|
| 1 · NOTE；接续缺口见 MUST 1 | 单测 13–18、31–75 行逐一扰动五项身份、同 JSON 的一个空白字节、磁盘/管道状态、缺件、EOF，并设完全相同与恢复原字节的正例。恢复或改变一字节确实翻转结果；本次临时目录复跑 12 个非零判例全符合。F1 合成 A1 退出 1，日志 completed 带 1，15 个角色、6 次交叉，取回报告与发布摘要相同。 | 身份错例即使交回与磁盘一致也会拒绝。单测替换了管道、进程与 interrupted_receipt，非零分支只断言返回回执；F1 补了真实次序与发布，未在 A1 以后再中断。实证均为合成，正式 0 次。[C02][C06][C13][C14] |
| 2 · NOTE；发布前缺口见 MUST 2 | 第一次 F2 在 SSH 前因本地路径过长而停，不能计作远端拒绝。S3 短根 72 字符，F2a 实记 stopped/1、增加 1 条、无发布；F2b 两个启动请求，只有 A1 一次 spawn。F2c 故障记录确认已交回、一个字节变动，变后摘要不同，按报告重建的原始摘要相同。真正把字节写回并断言 completed 的是单测 44–47、67–70 行。 | F2ab_verified.json 18–34 行的原始栈明确为入口 558 → 329 的 failed 终态。该例的 actual 内容仍可解析成 completed 且 journal 已在，321–326 行不会拦它。若无终态或终态允许接续，缺 ack 在 333–334 拒，坏 ack 在 335 拒，有效 ack 仍在 337–339 因已发布 stopped 拒。后者是源码保证，未被这条栈实测。S3 的 check.py 5–11 和 run_s3.py 56、61 行允许数种拒绝文本，故必须看原始栈。重复 spawn 与零字节扰动两个负对照均被拒绝。正式 0 次。[C03][C11][C12][C15] |
| 3 · NOTE | 单测 71–75 行逐例把旧新函数返回的完整二元组规范序列化，12 个 rc=0 对照字节完全相同，本次复跑也相同。核对前 6 个基线配置加 2 个 rev10 配置；rev07 distinct 为预定拒绝，rev09 和 rev10 两种配置各 91 项，新配置各有 144 切片与 840 个约简字段核对。15 个保留载荷及归一化报告比较相同。 | 差异的零退出路径只额外记录局部布尔量。这些比较支持原判据和相应输入上的结果；矩阵中“完成角色接续不重开”不能覆盖非零退出码与后续接续的组合。正式 0 次。[C01][C06][C13][C16] |

## 3　修订 09 全规模演练 N 的适用范围

**NOTE · 沿用 N 的原始归属。** N 的有条件接收裁定 7–11 行。P1 的计划内 C1 断点与未应答、P2 的同一运行跨代完成、P3 的两个拒绝反例、P4 的各切片和各种子输出、P5 的原运行日志前后摘要相同，均保留为修订 09 实测。此次树差异与零退出码对照支持沿用相同输入、正常退出时的计算、角色顺序与标量恢复证据。N 没有运行修订 10 字节，不能用来证明非零退出后的接续、父进程崩溃后的裁定，或正式 H5 的退出表现。P6 仍为 **UNKNOWN**，原生输出的零计数及 F1 的小夹具不能补足 N 的时段和进程覆盖。正式消耗 0 次；上述缺口不要求重开开发集。[C01][C13][C16][C17]

## 4　B3 r3 的排他、结束与排队

**MUST 3 · terminated 所需的“待追加记录目录为空”在一次正常追加后无法自然成立。** r3 62、126 行点名控制器的 access_log_pending。控制器 85–93、113–122、158–186 行每次追加前先落永久事务记录，恢复时逐个核前缀和已写尾部；清理语句只删除临时文件。独立列出 F1 合成副本，发布后 000047 至 000061 共 15 份事务文件仍在。若 A1 已记、此后永久失败且不再接续，终止裁定按字面无法签，其他线可无限期等待。反向也不充分：桌面尚未建事务时，远端可能已有打开标记或待确认回执。关闭条件应能凭证据区分“已核销的历史”和“仍需追加的访问”，核清远端尝试、桌面编号与应答及所有写入者是否已停，并规定无需等待下一次例行把关即可触发人工裁定。此处不宜删除历史或按文件年龄解锁。排队本身 0 次；被遗漏的已开角色可能已花 1 次。[C03][C04][C18][C19]

**MUST 4 · 读信号的一方可以过早认定结束。** r3 21 行先要求“有效的 ENDED”，末句却以“每个子目录都有 ENDED”判空闲。即使按前面的有效性定义，completed 仅有 line、attempt、state、reason 四项便可满足，45–49 行的结束时间、访问编号和日志末态可以全缺，61 行的发布证明也无对应核验；terminated 的裁定只要求路径与摘要字段。38 行的 fsync 与原子改名解决半写可见，61 行也确实要求诚实写方持有返回 0、报告哈希相符、15 个编号三份证据。若已有坏结束件或任一消费者按末句或 71 行直接排空队列，其他线仍可能在 CL286 活动时写入。关闭条件是写方与所有读方使用同一有效性规则，逐次检查每个活动尝试，结束证据缺失或指错尝试时保持排队；排队出队前每次打开仍查全局状态。可由既有合成证据验证误放反例。判信号 0 次；并发写会危及已花访问的应答。[C04][C20]

**SHOULD · M5、S5；NOTE · S4。** r3 8–15、57–72 行恰当地允许已先记账的他线随后只读 H5，并让其读后登记排队。若所有写方确实能在判定后 60 秒内关闭，先等 120 秒再间隔 60 秒核两次日志，可让在途写在 CL286 首次碰日志前排尽。但“检查时无信号，打开前信号刚建立”仍能违反 72 行字面规定的“信号在场时打开 0 次”，且两份相同摘要不能证明没有停顿的句柄。应明确接纳窗口，以已验证的写方边界作为启动依据。S5 有责任人却只有“每次把关”的触发，见 MUST 3。S4 在 78–80 行明确禁用优化且留证，接受这项规范；4 行仅要求合并第 1–3 节，定稿时应实际带入跨线性质、S4 和 P6，并把 31、76 行的修订 09 身份示例换成本次发行身份。此处均为规则审查，0 次。[C04][C20][C21]

## 5　表格能否在开访前拦下 A 的数值转换错误

**NOTE · M3 关闭，限这三份绑定窗口表。** `cl286_roles.py` 199、214、227、235 行的 AST 给出 5 处转换、4 个字段：L_w 两处、n_occ 一处取 int，J_S0_mm 与 H_w_mm 各一处取 float。check_tables.py 14–22、27–55 行在同一窗口文件句柄验摘要、回卷、逐行解析，浮点另查有限性；还检查 best_swap 的整数格式和两个表头。将逐项原始输出与候选配置独立对照，三颗种子各 2,915 窗，正 L 各 2,455 窗，不可评分与五项坏值计数均为 0；33 项相符。A 中记录标识与 vehicle_day 没有额外数值转换。actions 只验 o_slot 表头，此检查本身不验证动作正文摘要、取值和跨表对应；实际使用仍以匹配的正式绑定为前提。这不留下上一轮 M3 所指的漏检字段。正式访问 0 次。[C05][C22][C23]

## 6　逐项回复 CL821 对上一轮的处置

| 旧项 | 本轮意见、触发与代价 |
|---|---|
| M1 | **接受负责人把余险列 NOTE；不同意“实测排除了故障”的理由。** CL821 12–16、77、87–89 行。约 438 MB 是 N 中一次 A 的实测峰值，105,760,269 是 NPZ 文件字节。roles 231–232 行追加引用不复制数组内容，却会延长数组寿命，扩列表、创建 offset 整数也可分配失败。内核直接杀进程和一次可抛出的 Python MemoryError 是不同分支。现有故障矩阵覆盖写出/拼接，未证明逐窗收集永远成功。若此时失败，A 已花 1 次；维持 NOTE 来自风险接受与改动成本。[C16][C24][C25] |
| M2 | **接受修改方向，保持 MUST。** CL821 18–23 行的即时判定已实现；跨代重放和发布前失去父进程仍违背处置目的，见 MUST 1、2。触发后至少 A1 已花。[C02][C03][C08][C24] |
| M3 | **接受，NOTE。** CL821 25–28 行与第 5 节吻合。若正式文件摘要改变须在开访前拒绝，核对 0 次。[C05][C22][C24] |
| M4、O1 | **有条件接受降为 SHOULD。** CL821 30–32 行、入口 1019–1021、1041–1069 行、控制器 631–645 行与 r3 61 行。三项结束条件关闭了仅凭 rc=0 宣告成功的写方路径。远端报告仍在时可以取回；远端报告也缺时，从完整、验明身份的标量和派生产物重新汇总在计算上可行，但 completed 终态会在 329 行拒绝普通接续。材料中缺少一条已验证、可独立执行的无标签补发路径；若输入也丢失，可恢复性未知。不能把再次开访当补救。触发时可已花 15 次，核实、取回或无标签汇总新增 0 次。结束信号的读方另见 MUST 4。[C03][C04][C09][C24] |
| M5、M6 | **M5 部分接受，M6 未关闭。** CL821 34–39 行。已准入的只读 H5、静默期与原子发布分别解决了各自的情形。过早解锁和无法终止仍须处理，见第 4 节。信号读取 0 次；若撞上写日志，已花访问可能无法确认。[C04][C18][C20][C24] |
| S1、S2 | **接受为启动读数及 NOTE。** CL821 41–43、80 行。nice 19 不能单独证明届时进程的实际 I/O 类与级别，按约在启动时读数。预检 i 的超时类型来自不同模块身份时可能误分类，影响无标签预检的解释，可以在获准的预检中复核。两项均 0 次。[C24][C26] |
| S3、S4 | **S3 保留 SHOULD，S4 规范接受。** CL821 45 行、发行草稿 72–83、207–216 行。构建中断可能已有冻结文件，而批准路径和独占输出位置已绑定；仅换新目录不足以证明是获准的同一发行。保留半成品并说明其处置与新批准路径。断言有效性见第 4 节。均 0 次。[C21][C24][C26] |
| S5、S6 | **S5 部分接受；S6 接受 NOTE。** CL821 47–49 行。已明确谁提终止，但永久等待仍见 MUST 3。A 的可选 NPZ 改名后若掉电丢目录项，应按实际存在且摘要可核的种子报告；该角色可已花 1 次，缺可选文件不补开。[C18][C24][C26] |
| 其余 NOTE | **维持。** CL819 第 1–7 节、CL821 51–53 行。预检 module_identity 改动的直接归因未增；单打开与窗口白名单、默认入口和工厂、A1 在同一 FD 做身份核对、合成演练的生产覆盖边界、P8 启动留存与 B2 现读末号均沿用原范围。树差异没有改登记计算、顺序或 D1–D5 定义；D3 仍依赖正式字段，D5 角度须用全体 2,915 窗的原始 w。发行路径的静态核对与将来实际安装、P8 读数分别留证。复核 0 次。[C01][C17][C24][C26] |

## 7　还缺哪些事实

**NOTE。** 没有“已确认非零完成，再因后续角色中断并接续”的实跑，没有 F2 型父进程在 journal 发布前退出的实跑，也无 EOF 与不可解析 actual 组合的实跑。现有 F1、F2 和 N 的成功或拒绝足以定位这些证据边界。没有各线正式写入者对同一结束判据、在途写与队列重放的实施证据，没有失败尝试凭实际事务历史成功终止的记录，也没有远端报告丢失后从认证产物单独补发的验收。正式进程的 I/O 类别、届时内存压力、正式启动读数均属将来事实。缺项不妨碍本次 REVISE，复核中正式访问 0 次。[C02][C03][C04][C13][C15][C17][C24]

**前提、验收与范围记录。** 第 0 步、正反例计划与运行前后摘要在 REVIEW_PLAN.md、records/before.txt、after.txt、step0.txt、evidence_before.txt、unit_evidence_after.txt、extra_before.txt 和 extra_after.txt。前提对应：派发回执、候选清单、两个树与 change.diff 支撑第 0、1、3、6 节；两版入口、控制器、角色和 C06–C19 证据支撑第 1–3 节；r3、发行草稿与合成事务文件名支撑第 4、6 节；C22–C24 支撑第 5 节；CL819、CL821 及 N 条件裁定支撑第 3、6、7 节。此处 C 文件号为派发原编号，编号副本与原文行一一对应。[C01][C06][C26][C27]

**工具与背景。** check_inputs.py、check_evidence.py、check_retained.py、print_log_format.py、audit_scope.py 为复核工具。records 内保留原始输出与本会话调用扫描 scope.txt，覆盖本派发用户记录至扫描边界，嵌套命令按外层调用原文留存；不提供操作系统级追踪。合成目录中的 truth_run、故障注入与远端命令字符串来自既有记录或源代码。独立执行仅含本机核对、临时目录的候选自带单测和交付文档核验。未连接服务器、打开正式日志或开发集，也未启动生产入口或委派子代理。报告的文档回执只核交付绑定。**总判断 REVISE，MUST 1–4 须在冻结前关闭。** [C01][C07][C13][C18][C27]

```claims
C01 | output | cl825_cl286_rev10_final_confirm/records/step0.txt | regex ^changed observed= | exactly 1
C02 | line | cl825_cl286_rev10_final_confirm/records/checks.txt | 6 | contains "observed= False expected= False"
C03 | line | cl825_cl286_rev10_final_confirm/records/entry_lines.txt | 362 | contains "payload = interrupted_receipt"
C04 | line | cl825_cl286_rev10_final_confirm/records/C20.txt | 62 | contains "terminated"
C05 | output | cl825_cl286_rev10_final_confirm/records/checks.txt | regex ^search cast | exactly 5
C06 | line | cl825_cl286_rev10_final_confirm/records/C06.txt | 73 | contains "current['document_bytes'](old) == current['document_bytes'](new)"
C07 | output | cl825_cl286_rev10_final_confirm/records/step0.txt | regex ^RESULT: PASS$ | exactly 1
C08 | line | cl825_cl286_rev10_final_confirm/records/entry_lines.txt | 804 | contains "document_bytes(receipt)"
C09 | line | cl825_cl286_rev10_final_confirm/records/entry_lines.txt | 472 | contains "receipt differs from persisted receipt"
C10 | output | cl825_cl286_rev10_final_confirm/records/log_format.txt | regex json.dumps\(receipt, ensure_ascii=False, sort_keys=True\) | exactly 1
C11 | line | cl825_cl286_rev10_final_confirm/records/C18.txt | 20 | contains "line 329, in continuation_eligible"
C12 | line | cl825_cl286_rev10_final_confirm/records/C19.txt | 8 | contains "changed_bytes"
C13 | output | cl825_cl286_rev10_final_confirm/records/unit_replay.txt | regex rc=0 expected identical observed= True | exactly 12
C14 | line | cl825_cl286_rev10_final_confirm/records/C14.txt | 8 | contains "crosses"
C15 | line | cl825_cl286_rev10_final_confirm/records/C17.txt | 7 | contains "terminal-state guard"
C16 | line | cl825_cl286_rev10_final_confirm/records/C13.txt | 99 | contains "payloads_equal"
C17 | output | cl825_cl286_rev10_final_confirm/records/adjacent_lines.txt | regex ^N conditional 9 .*UNKNOWN | exactly 1
C18 | output | cl825_cl286_rev10_final_confirm/records/retained.txt | regex ^F1 retained transactions observed= | exactly 1
C19 | output | cl825_cl286_rev10_final_confirm/records/adjacent_lines.txt | regex ^controller 116 .*durable_local_record | exactly 1
C20 | line | cl825_cl286_rev10_final_confirm/records/C20.txt | 21 | contains "ENDED.json"
C21 | line | cl825_cl286_rev10_final_confirm/records/C20.txt | 80 | contains "PYTHONOPTIMIZE"
C22 | line | cl825_cl286_rev10_final_confirm/records/C23.txt | 19 | contains "math.isfinite"
C23 | output | cl825_cl286_rev10_final_confirm/records/checks.txt | regex ^table 2026100[678] observed= | exactly 3
C24 | line | cl825_cl286_rev10_final_confirm/records/C02.txt | 8 | contains "M1"
C25 | output | cl825_cl286_rev10_final_confirm/records/adjacent_lines.txt | regex ^roles 231 .*append\(gains\) | exactly 1
C26 | sha | cl819_cl286_rev09_final_review/REVIEW_CL819_REV09_FINAL_DIFF.md | 17dd020b1c79957c283d1d73e9f9e3cb868cfce00a47f182b781a43e85f1a6b7
C27 | sha | cl825_cl286_rev10_final_confirm/REVIEW_PLAN.md | a5a67b4e8099489e40696683a24fa50309280854972949ff4ad8b7a4e6b751f7
```
