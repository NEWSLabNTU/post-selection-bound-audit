# CL835 修订 11 独立终审确认

Tier 1 - **REVISE。** F3 已证实修订 11 修复了已发布完成回执的跨代冲突。冻结前还有两项 MUST：父进程在发布前中断时，已取得的退出证据或停止判定可以丢失；B3 的终止条件可以漏掉尚未发布回执的已开访问。两项均由源码和条文推演，F3 中没有发生。此次正式访问消耗 0 次。[C01][C02][C03][C04]

**基准。** 依 CL835 S1 第 10–12 行，以 CANDIDATE_F3.diff 为最终差异，旧 C06 仅作历史记录。新绑定与独立重建相符；18 件最终清单逐件相符。相对修订 10，生产入口只新增 1027–1029 三行，另新增 107 行测试。补充件摘要和回执均已核实。下文“入口”指修订 11 的 cl286_truth.py，引用行号均为原文件行号。[C05][C06]
Action: read-only

## 1　三个中断点的回执和访问处置

**NOTE · 正常执行。** CL827 r2 第 23–26 行。入口 774–775、787–810 行先由子进程写 actual，再经管道交回。父进程只在非零退出时核交付、completed、角色/种子/幅度/冻结与绑定身份及原始字节摘要。新增的写回在这项核对之后，只处理 completed 且退出码非零的回执。性质 1 的当场判定与性质 4 的零退出路径成立；stopped 路径没有修改，符合 CL827 r2 第 44 行和 CL827 S1 第 9–10 行免重跑 F2 的条件。推演以下各例时，A1 已花 1 次。[C05][C07][C08]

| 父进程中断点 | 对账或接续看见什么 | 判定 |
|---|---|---|
| 核对完成、写回之前 | 子进程的 actual 是 completed，缺退出码；父进程手里另有带码回执，此时尚无已发布 journal。进程组消失后，入口 342–371、821–825 行可将原 actual 作为首次载荷发布。之后同一载荷可被确认并重放。 | **MUST A。** 性质 2 的首次发布与重放仍能相同，但性质 3 的非零证据已经丢失。恢复完成可能掩盖缺证；无需磁盘损坏，也没有二开 A1。[C02][C03][C07] |
| 写回已持久完成、首次发布之前 | actual 已是带码的 completed。入口 362–370 行沿用匹配的冻结与绑定，按规范序列化生成首个 envelope。接续读取同一 actual。 | **NOTE。** 身份、结果产物、应答和接续资格正常时，性质 2、3 均成立。核对与重放不另花访问。[C03][C07][C09] |
| 已发布之后 | 入口 357–359 行保留原 envelope；1013–1021、1034–1045 行从 actual 恢复，465–490 行逐字段比较并验证原应答。若尚缺应答须先对账确认。 | **NOTE。** 写回先于发布，故两份载荷相同。F3 在后续 A2 中断，实际覆盖了 A1 的这一行；两代只派生一次 A1。[C01][C09][C10] |

**MUST A 的另一条路径。** 若子进程写完 actual 后、管道交付前退出，原字节可以完好。父进程遇 EOF 时，入口 789–794、807–810 行按性质 1 得到 stopped；1027–1029 行跳过写回。若父进程在 journal 发布前也退出，对账只见 completed，可发布并确认它。入口 318–339 行在缺 failed 终态且其他条件满足时允许接续。已花的 1 次会记错处置。在另一个正常交付且核实的分支，若新增的临时文件写入、replace 或目录同步本身报错，异常还发生在 receipts.append 前；1099–1102、433–445 行可能留下遗漏当前角色的停止报告和 failed 终态，阻断普通接续。这是可达后果，未实测故障率。关闭 A 所需证据是发布前各个可恢复状态能保留已知退出码，并能区分已证实完成与失去父进程裁定的访问；证据不足时，明确记录不确定性和预算处置。[C02][C03][C07][C11]

**NOTE · 覆盖原文件的影响。** 入口 25–59 行先写同目录临时文件并同步，原子替换后同步目录。在替换已返回的前提下，下游读取完整新文件；进程在替换前中断则读原文件。系统掉电且目录同步尚未完成的持久结果没有在 F3 中测量。结果引用、产品摘要与身份字段都保留，入口 1016–1021、1044–1045 行继续验证；没有找到下游把原 actual 文件的独立 SHA 固定为恢复条件。原文件路径现指向父进程版本，不能再把该路径的文件摘要称作子进程原件摘要。用 F3 载荷仅去掉 child_exitcode，再按原规范编码，重算出的摘要与故障外壳在替换前记录的两个原始摘要精确相同。这能验证本例的原件内容；正式运行能独立证明父进程何时收到管道数据，仍取决于当时保存了什么。[C01][C07][C09][C12]

## 2　F3 和负对照能证明什么

**NOTE · 接受 F3。** BEFORE_RUN.json 第 2–17 行的计划、外壳及见证脚本摘要已逐件核对，时间早于第一代启动；A1 回执中的 driver_sha256 与本次候选字节相同。原始 before 见证记录同一 run_id 的第一代在 002_A2 以 ack_timeout 结束，进程、组及启动器均已消失；见证程序另查第二代尚未启动、A2 尚无应答。after 见证有不同启动请求、同一冻结及绑定身份、第二代 completed，并有原 recover_role_result 成功返回后留下的第二代 A1 标记。cl827_hooks.py 第 23–41 行在调用原 exchange 前计算入参摘要，在其返回后读取已发布摘要和应答。独立重算两代 actual、入参和发布载荷的摘要均为 259817af…，首次调用前 envelope 不存在，第二次已存在，应答相同。15 个角色按次序各派生一次，日志副本 A1 一条，15 个已确认编号为 47–61；6 次 CL168、15 份精简结果与比较输出相符，取回的报告字节与发布摘要相符。全部为合成访问。[C01][C10][C12][C13]

**NOTE · 缩短等待影响时长结论。** ACCEPTANCE.md 第 6、10–14 行预先规定故障。p14_small_native_cl562.py 第 67–76、88–92 行第一代只向桌面应答器展示 A1，第二代恢复正常。cl827_hooks.py 第 12–20 行只为第一代 A2 暂设两秒并在 finally 恢复；实际的原生 exchange、超时、终态、接续资格、A1 结果恢复与应答仍被执行。缩短等待足以验证该超时类别下的恢复语义，不能证明正式等待时长或长时断网行为。正式消耗 0 次。[C01][C13][C14]

**NOTE · 修订 10 在指定位置失败。** 新单测第 15–32、60–88 行使用候选的嵌套 run 和 FileJournal；外壳提供伪 worker、预置应答和新 journal。new_checks.stdout 第 1–5 行记录旧版 rc=1 在第二次 exchange 收到不同载荷而拒绝；新版第 12–17 行通过，移除退出码的证据检查按预期失败。两版的零退出对照通过，继承的 24 个判例返回 0。十行回归矩阵保留 rev07_distinct 的预定负例，逐项观察值等于判据。S1 授权修正的是早期夹具应答编号，最终依据为新夹具。旧版负例发生在本机单元层，F3 原生两代来自新版。没有哪条测试在写回前切断父进程。正式消耗 0 次。[C05][C08][C15]

## 3　B3 r4 的终止与解锁

**MUST B · 终止时只枚举已发布回执，可能漏掉已开角色。** r4 第 62 行已把“目录为空”改成“每条事务已在日志对应偏移完整落盘”，也要求已发布角色各有编号，并明确停下当即上报。对前一角色已确认、其后永久停止的情形，保留历史事务不再阻止裁定。反例是 A1 已完整确认，A2 已有 opened 或 actual，而远端进程与桌面控制端在 A2 首次发布前均中断。此时本地所有事务、远端所有已发布回执都只到 A1，且远端进程确已结束。三项检查均可通过，A2 却未编号；他线可在解锁后写入，晚到的对账仍可能需要追加 A2。若仅有不确定打开痕迹，正式预算仍应计 1 次。控制器 588–590、599–602、622 行在正常 attach 或检测到退出时有对账路径；双端失联后，人工作 terminated 的三项条件没有要求留存该步骤完成的证据。应核到本次实际尝试的角色、尚未发布的打开意图/标记、原生对账结果及预算处置，并确认活动写方已静止。正常回收逻辑 162–185 行可能补写，核验“无需再补”应以只读比较或已完成的对账证据为准。[C03][C04][C16]

**SHOULD · 原 MUST 4 的文字冲突已消除。** r4 第 21、38、61、68–71 行要求所有读者逐次打开前按全局有效性判定；损坏结束件或其他尝试仍活动都要等待。单个写者原子发布减少了读到半截 JSON 的机会。格式第 46 行列明两种 reason，读方实现应明确拒绝未知值。第 21 行 completed 要求 15 项且分别有角色、正整数编号和摘要，仍可由重复角色或重复编号凑数；terminated 的裁定只写有路径与摘要。应在各线实际工具核对时用重复项、错误裁定和并行活动尝试作反例。若写方严格核第 61 行的发布证据，且读方正确实现规则，本次没有观察到越权写入。判信号 0 次，提前解锁会影响已花访问的记账。[C04][C17]

**SHOULD · 活性依赖。** 第 57–72 行的书面确认、60 秒写方上限及 120 秒静默期能隔开遵守上限的在途写。两次摘要相同不能证明一个暂停的写者已关闭句柄。停下即上报修复了原来的例行等待触发；若执行方掉线无法报告、无人另行把关，或留下确实缺尾字节的事务而一直无人完成获准对账，等待仍可以无期限延长。应能由存活的一方触发人工裁定，并保留已核销事务历史。排队本身 0 次；不能据时间自动认定终止。[C04][C16][C17]

## 4　CL826 对 CL825 意见的处置

| 旧意见 | 判定及后果 |
|---|---|
| MUST 1 | **接受并关闭原缺陷。** CL826 第 12–19 行针对“已发布非零完成回执，后来另一角色中断”。F3 命中这一组合，已花 A1 可在第二代复用。发布前的不同情形保留 MUST A。[C01][C18] |
| MUST 2 | **不同意完全降为 NOTE。** CL826 第 21–27 行对于故意改动一个尾空白再叠加父进程崩溃的低频判断，可以作为特定反例的风险取舍。对完整 actual 加 EOF、或成功收到非零退出码后失去父进程，上述推理不成立：子进程先写文件才发送，原子性无法证明管道交付、父进程判定及退出码持久化。恢复时核标量或产物摘要只能确认结果内容。旧版也有孤立 actual 的恢复路径，并不能证明新引入的退出码证据可恢复。已花角色可能被误记完成或缺少退出证据，见 MUST A。[C02][C03][C07][C18] |
| MUST 3 | **部分接受。** CL826 第 29–33 行的已核销历史与停留信号上报两处均已落实。终止条件仍缺对尚未进入 journal 的已尝试角色的核销，见 MUST B。[C04][C16][C18] |
| MUST 4 | **接受修正后的文字，限定降级理由。** CL826 第 35–39 行。单写者与原子改名只能保证完整文件可见，无法保证生成的内容正确，也无法约束独立读者按哪条规则解锁。降为 SHOULD 的依据是 r4 已统一读方判定、写方另核三项发布条件且启动前须取得跨线工具证明。正式工具的证据仍待交付。信号检查 0 次。[C04][C17][C18] |
| 其余意见 | **维持原处置。** CL826 第 41–46 行。M1 的 N 峰值是一次成功样本，收集时的内存失败保留为已接受余险；M4/O1 的无标签补发仍以产物完整为前提，发行前 WALK 留待办；构建半成品须留存并说明。三份窗口表、登记计算与顺序、D1–D5、正常退出时 N 的沿用范围不受本次三行影响，P6 仍按 B3 第 84–90 行限定披露。启动时 I/O 读数、预检超时分类、断言有效、可选 NPZ 掉电处置及旧 NOTE 沿用 CL825 第 6 节。前述只读检查均 0 次，缺可选文件不补开。[C05][C17][C18][C19] |

## 5　仍缺的事实

**NOTE。** 缺父进程在 A1 核对后、写回前退出，以及在写回持久后、发布前退出的原生演练；缺完整 actual 加 EOF 后父进程退出、写回 I/O 失败的保留现场。F3 覆盖 A1 已发布后的 A2 超时。缺桌面与远端均中断且留下未发布打开痕迹时的一次完整 terminated 对账，也缺其他线实现 r4、处置错误 ENDED 和无人回报时能实际触发裁定的运行证据。正式 I/O 和长时等待均未在本次本地复审测量。以上不影响对已完成 F3 的接收，正式访问消耗 0 次。[C01][C02][C04][C14][C17]

**验收、前提与范围。** 第 0 步原始输出和完整差异在 records/step0.txt、diff_identity.txt、full_tree.diff。正反例先列于 PLAN.md；补充后使用已保存的 review_evidence_s1.py 从 before/after 见证、最终会话状态、实际报告字节、单元和矩阵输出独立核对，逐项结果在 records/s1_evidence.txt。trace_interruption.py 用该夹具回执在内存中列出三个中断点所见字节，结果为条件推演。脚本摘要见 records 下 before、after、s1_evidence_before、trace_before 与 s1_after 文件。前提按结论对应：入口、最终树和差异支撑第 1 节；外壳、原始见证、回执和验收计划支撑第 2 节；控制器、B3 r3/r4 和发行草稿支撑第 3 节；CL825、CL826 与上述前提支撑第 4、5 节。S1 生效前的旧差异只作背景。工具调用扫描见 records/scope_final.txt，含两次用户消息之间的停点及恢复后的本机嵌套调用。未用子代理；仅分析存档，未联网、重跑生产入口或读取正式日志。提交回执核对报告绑定，科学与发行判断以正文为准。[C05][C06][C12][C15][C19]

**最终判断 REVISE，MUST A、B 在冻结前仍需处置。** [C02][C03][C04]

```claims
C10 | output | cl835_cl286_rev11_final_confirm/records/s1_evidence.txt | regex ^A1 hashes observed= | exactly 1
C11 | line | cl835_cl286_rev11_final_confirm/records/entry.txt | 439 | contains "ack_timeout"
C12 | output | cl835_cl286_rev11_final_confirm/records/s1_evidence.txt | regex ^original reconstructed observed= | exactly 1
C13 | output | cl835_cl286_rev11_final_confirm/records/hooks.txt | regex received_sha256=hashlib | exactly 1
C14 | line | cl835_cl286_rev11_final_confirm/records/C12.txt | 6 | contains "two seconds"
C15 | line | cl835_cl286_rev11_final_confirm/records/C10.txt | 3 | contains "receipt differs from persisted receipt"
C16 | line | cl835_cl286_rev11_final_confirm/records/ctrl.txt | 602 | contains "reconcile"
C17 | line | cl835_cl286_rev11_final_confirm/records/C17.txt | 21 | contains "有效的"
C18 | line | cl835_cl286_rev11_final_confirm/records/C04.txt | 22 | contains "fsync"
C01 | output | cl835_cl286_rev11_final_confirm/records/s1_evidence.txt | regex ^completed recovery observed= | exactly 1
C02 | line | cl835_cl286_rev11_final_confirm/records/trace.txt | 1 | contains "exit evidence None recorded status completed"
C03 | line | cl835_cl286_rev11_final_confirm/records/entry.txt | 362 | contains "payload = interrupted_receipt"
C04 | line | cl835_cl286_rev11_final_confirm/records/C17.txt | 62 | contains "已发布回执的每个角色"
C05 | line | cl835_cl286_rev11_final_confirm/records/diff_identity.txt | 5 | contains "matches independent final full diff: True"
C06 | output | cl835_cl286_rev11_final_confirm/records/s1_evidence.txt | regex ^S1 receipt observed= | exactly 1
C07 | line | cl835_cl286_rev11_final_confirm/records/entry.txt | 1029 | contains "atomic_record(actual, receipt, replace=True)"
C08 | line | cl835_cl286_rev11_final_confirm/records/C08.txt | 16 | contains "序号"
C09 | line | cl835_cl286_rev11_final_confirm/records/entry.txt | 471 | contains "payload"
C19 | sha | cl825_cl286_rev10_final_confirm/REVIEW_CL825_REV10_CONFIRM.md | 7332b47b1d27368d37d0f3f71fc20c3a8444a1e8e0d0c475c464a57c31ec9339
```
