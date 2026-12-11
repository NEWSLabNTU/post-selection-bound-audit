CL286 amendment 04 revision 07：最终候选唯一一组验证 **1/1 通过**。同一 run 完成 a–j，远端没有重新启动，回执和应答各一份，本地成功确认一次。最终报告提交后停止，等待独立最终差异复审；本报告不批准冻结、发行、生产安装或真实访问。

本文件替代先前三份停止报告作为当前验收结论，旧报告原样保留：REPORT_CL286_AMENDMENT_04_REVISION_07.md（600b3bc9…）、REPORT_CL286_AMENDMENT_04_REVISION_07_CL510_STOP.md（4bf89301…）和 REPORT_CL286_AMENDMENT_04_REVISION_07_CL511_FINALIZATION_STOP.md（7e76edec…）。修订 07 已取消原三组 3/3；本次没有另跑 baseline、h 切断、continue 或 24 小时等待演练。CL507 的超时重做分支未触发。

全部时间为 Asia/Taipei（UTC+08:00）。唯一最终 run 为 20261121T222804-1795271284802322700，远端 /home/thsxw/cl131/cl286_rehearsal241_03，本机隔离根 D:\Codex\r242\cl286_noise_controls_execution。PREFLIGHT 是合成演练，不是正式真值预检或研究结果。

{{RUN_SUMMARY}}

每步结果如下。a–h 的最终摘要与恢复前逐项相同，证明未重新执行。i 的耗时包括等待桌面应答，不能解释成计算耗时；j 没有单独计时字段，不填成零。

{{STEPS}}

切断和两次接续的事实如下。

{{TIMELINE}}

第一次切断发生在 a 首次确认心跳之后 586.247865 秒，满足至少五分钟；仅按身份终止当时自己的桌面控制端、SSH 子进程及 wrapper，没有向远端发信号。切断前、切断后、首次 attach 后的 PID 821863、start_ticks 563580019、session、boot、owner token、launch SHA 及 generation 1 一致。CL511 恢复前再次核对同一身份，结束时 launch history 仍只有 generation 1，原 run/group/starter 均已不在。最终退出是完成后的自然退出。

第二次控制端消失是意外事件，与规定的 a 中切断分开记录：原 rev07_attach01/PID 38640 最后成功轮询为 2026-11-21 23:13:44；11-22 20:31–20:32 查不到该进程或其他相关控制端，stdout/stderr 为空，无 exit.json。只能确定最后证据和后来不在，不能确定准确消失时刻或原因；**原因未确定**。不归因于 VPN、桌面关闭或某项系统行为。远端继续完成 a–h，07:08:07 起等应答。

CL511 批准的本机固定查询通过后，以文档 ATTACH 命令启动 rev07_attach02_cl511/PID 32548。它先 reconcile 原回执，完成唯一 ack，再 poll/fetch 原 run；没有 launch 或 continue。回执到期字段由脚本从已保存的 receipt_expires 读取并与远端 envelope.expires_epoch 比对，应答在到期之前完成。控制端返回 0，远端终态 completed/rc=0、无 heartbeat_error。

{{RECEIPT_LEDGER}}

这里“登记一次”指演练的 nonce/id、桌面检查和日志摘要被持久化为 preflight_ack.json 与 ack_confirmed 证据。预演分支不会追加真实访问条目：隔离 access log 的 SHA 始终是启动时记录的值，隔离 pending 无文件；正式日志也没有由 CL286 追加。没有把一次合成回执当作真实访问登记。依据最终候选 cl286_controller.py:480、cl286_controller.py:486、cl286_controller.py:501。

h 的 baseline、A1、B1、C1、CL168 都 completed，没有采用允许的写前停止替代完成。A1/B1/C1 的 opens=closes=1 指合成 stand-in，development_h5_opens 和 development_gets 均为零；并不是三次真实标签打开。A1 的 gets/unique_windows 为 2,455，B1/C1 各 2,915，已按最终 config 的 replaceable/windows 字段比较。标量接续 payload、reference、receipt 的 SHA 相同，三个 payload 都在当前 h_attempts 的 rehearsal 内。

{{H_METRICS}}

正式日志保护按 CL510 修正，未采用“把新整份 SHA 当作基准”的做法。旧前 94,234 字节仍与 PROTECTION_BEFORE.json 中的 f9d58ca5… 一致；新增尾部不含 CL286；结束时整份日志仍以接续开始时的全部字节为相同前缀。审查方解释尾部来自其他批准任务，本执行方只验证裁定的字节/摘要和标记条件，不把任务归属解释伪称为自己重新审查过日志内容。真实 pending 为空。

{{PROTECTION}}

系统调用审计使用保留的 audit_scan.py 原字节，检查 root03/audit 内全部可识别 trace 文件，含候选运行、原生 SSH 命令后代和前置探针。报告没有挑选只通过的文件。所有 tracee 均有退出标记，未解析写入和未结束调用均为零，目录外常规写入为零，真实开发 H5 及其他外部 HDF5 打开为零。

{{AUDIT}}

审计范围有边界：SSH 服务的认证/会话系统记账不属于应用 trace 范围；审计启动器仅在 ROOT/audit 创建自身记录。/dev/null、/dev/tty、GPU 设备接口以及进程自身线程名称接口单独列出，不冒充常规数据文件写入。原子发布的 rename/unlink 等运行时操作保留在原始 trace；“没有手工删除命令”不等于宣称程序没有任何文件系统变更。

候选代码相对最后审过包的改动只有以下七个函数，完整 diff 附在后文。135 个命名/匿名函数中，128 个逐字节相同；包含 9 个 lambda。运行时 cl286_runtime.py 整份字节、正式 config.json、run_role 内数值/访问/关闭逻辑均保持。run_role 只增加可选 synthetic_root 参数、合成 A 的产物说明和持久化调用参数；恢复掉这三处获准 bookkeeping 变化后，与审过函数逐字节相同。所有比较记录保留具体函数名、前后摘要，不以“全部没问题”概括未比范围。

{{CODE_SCOPE}}

工程改动与历史失败记录如下；本次 CL507–CL511 恢复没有再修改任何候选代码。

- controller 的 bounded_evidence、ShortConnections.call、main：限制生成的连接标签/目录长度。生产路径 9 个既有用例最长 240 字符；本次确认 controller 文件摘要未变，复用既有路径证据，没有重跑额外桌面套件。真实 truth 根仍保持原路径。
- persist_role_result、run_role、rehearsal_worker：合成接续 payload 显式限制到当前预演 attempt；正式模式保留原 DATA 默认路径和收据行为。
- module_identity：保存并恢复 sys.path。旧 root02 run 在 h 的 fresh spawn 误导入 CL168 reference_predictors，a–g 已通过但 h 失败。旧 run 在收到修订 07 后首次观察前已自然结束，确认旧进程均不存在后标记 SUPERSEDED_REV07.txt，证据保留；没有谎称在 d 边界主动终止。真实 241 spawn 探针复现旧问题并验证修复，未调用角色或读取真值。
- PrioritySsh.cs 仅将远端 I/O 前缀由 idle 改为 BE7，仍 nice19；真实父/子继承探针通过。audit_exec.py 保持其已有启动修复字节。服务器未用 sudo、未动其他用户/MPS/驱动；nvidia-smi 先于本次远端核对，CL308 优先约束保留。
- 初始 staging 曾因预演 probe 目录而拒绝；保留首次输出，查明仅为无真实 launch 的旧 probe，按当时工程授权收窄 fixture 目录识别，保留原文件。旧控制端清单一度匹配自己的命令文字，修正了进程类型筛选。a 切断助手首次因 UTC DateTime 被再次按本地时间解析而拒绝，原三秒容差不变，修复仅在助手中；这些都是修订 07 早期已记录的工程问题。
- CL507 首次正式日志整份 SHA 不一致，按纪律停下。CL510 授权新文件执行固定 94,234 前缀/尾部保护；旧脚本和首次输出保留。不是偷偷替换基准。
- CL510 本机 .ps1 被执行策略拒绝，按纪律停下。CL511 授权 Python 保存脚本调用固定的 Get-CimInstance 查询；没有 -ExecutionPolicy、Set-ExecutionPolicy、Unblock-File 或系统设置修改，也没有运行 .ps1。保留原来的 python.exe/priority_ssh.exe 加任务命令行条件。查询中系统等进程的空命令行单列；要求本检查进程命令行可读，不把空值伪称为已验证目标。
- CL507 报告准备的脚本集合新增比较、会话边界定位、Python 源码编码、工具字符串语法四处异常在停止报告中保留。CL510 明确不要求补做；扫描按照新裁定使用新脚本完成。CL510 报告脚本保存时另一次工具字符串引用错误也已记在对应停止报告中，未触及运行进程。

- 第一次报告组装在 finalize_report.py:107 的全文占位符断言失败，首次输出 final_delivery.* 原样保留。CL512 审查方依据模板、块名及扫描记录推断：TOOL_SCAN 原样嵌入了包含占位符的工具调用，全文检查误把附录字面文本当作未填模板。CL512 批准只修组装：替换前检查模板名称集合和各一次出现，单次回调替换，再确认各块原文存在；全部内容先算后写。旧脚本、旧模板、三份已写记录和停止报告均保留，未连接服务器或重跑演练。

{{ENGINEERING_IDENTITIES}}

真实模式的等待点，以下为只读源码结论，未改代码、未执行真实访问。源码根为 D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04；行号属于本报告列出的最终摘要版本，摘录保存在 REAL_MODE_SOURCE_RANGES.json。

| 问题 | 最终代码行为及文件:行号 |
| --- | --- |
| 哪些回执等待应答 | FileJournal.sequence 排序 A1、A2、A3、B1、C1…B6、C6，共 15 个角色回执。run_truth_stage 在 receipt.opens 非零或 access_uncertain 时调用 journal；因此失败/不确定访问也可能进入等待。cl286_truth.py:461、cl286_truth.py:933、cl286_truth.py:938。 |
| 何时等待 | run_role 先读取/计算，finally 关闭 Access，保存实际回执和标量 payload；父进程接收后 join 子进程，再进入 journal。正常路径下，ACK 等待发生在这个角色已经打开并读过真值、且关闭之后。不是打开前批准点，也没有在 Access.get 内插入网络 ACK。cl286_truth.py:660、cl286_truth.py:678、cl286_truth.py:692、cl286_truth.py:695、cl286_truth.py:708、cl286_truth.py:713；cl286_runtime.py:135、cl286_runtime.py:176、cl286_runtime.py:189。 |
| 是否挡住后续角色 | journal 返回之前当前 run() 不返回，后续 A 或 B/C 不会启动。等待每个已发生访问的应答后才继续。cl286_truth.py:938、cl286_truth.py:947、cl286_truth.py:950。 |
| deadline 和 timeout | envelope 记下 created_at/expires_epoch，phase 标记 waiting for acknowledgement；只接受匹配的 ack。超时抛 AcknowledgementTimeout，RunSession 写 ack_timeout / rc=1，并停止后续角色。cl286_truth.py:474、cl286_truth.py:480、cl286_truth.py:491、cl286_truth.py:432、cl286_truth.py:439。 |
| 已读计数如何处理 | timeout 不撤销已发生的 opens/gets/unique_windows/closes，不退还访问预算。Access.acquire 记录打开，get 先计尝试次数、成功后记唯一窗口；关闭异常保留 stopped/error，不能伪造 closes=1。cl286_runtime.py:135、cl286_runtime.py:176、cl286_runtime.py:189；cl286_truth.py:678、cl286_truth.py:695。 |
| 断线时是否一定已记入桌面日志 | 不一定。可能尚未登记，也可能登记成功但 ack 丢失。远端实际回执及 journal receipt 持久保留；恢复时按身份与 payload 摘要对账，再用幂等 append_receipt 检查已有条目，不能重记或重新读取来替代对账。cl286_truth.py:477；cl286_controller.py:96、cl286_controller.py:103、cl286_controller.py:465、cl286_controller.py:488。 |
| 已读内容和产物如何处理 | 约简标量结果及已生成 scoring/desc 产物、reference 与实际 receipt 保留；timeout 没有清空它们的分支。后续获准恢复需校验摘要，完成角色从持久结果恢复，不再次打开 H5；不把未应答状态当作新的读取机会。cl286_truth.py:79、cl286_truth.py:105、cl286_truth.py:115、cl286_truth.py:918、cl286_truth.py:944。 |
| 不完整/不确定打开 | 没有完整 completed 实际回执时拒绝自动重开；缺少完整打开标记时 opens/gets 等保持未知，不把 null 改成 0 或 1。continuation 还要求全部回执先对账应答、每个尝试角色 completed、没有仍活着的原 run/group。cl286_truth.py:242、cl286_truth.py:318、cl286_truth.py:330、cl286_truth.py:555、cl286_truth.py:728、cl286_truth.py:748。 |

“只开一次”的准确范围是每个授权角色，不是三阶段合起来每颗种子总共只打开一次：当前代码是 3 个 A，加每颗种子两个 epsilon 的 B/C，共 15 个角色；每颗种子对应 1 个 A、2 个 B、2 个 C。这个说明不是新的授权，也没有改变 15 次预算。若审查方所说“一颗种子只读一次”要求整套流程每颗种子总计一次，应在真实访问前澄清其与现有角色计划的差别，不能用本次合成通过掩盖。依据 cl286_truth.py:461、cl286_truth.py:947 和 cl286_runtime.py:136。

不确定访问的人工预算处理仍按 RELEASE_PROCEDURE_AMENDMENT_04.md:483：每条不确定访问占用 15 次预算中的一项，物理打开数仍为 unknown，不退回预算、不补开。这是一条操作员规则，不能描述为代码会自动把未知物理次数改成 1。

控制端丢失的发现方案如下，仅供最终差异复审决定是否实现，本轮没有实现或启动监控/自动化。

- 用独立于控制端、SSH wrapper 和当前聊天生命周期的监督者，每 60 秒核对记录的本机 PID、创建时间、命令行和 run ID。两次连续缺席或非零退出即报警，目标在 2–3 分钟内发现；不能只检查 PID 是否存在。
- 另一个独立只读检查每 60 秒取远端心跳、原进程身份和 receipt/ack 元数据。心跳持续更新但同一 waiting-for-ack stem 超过 3 分钟仍无 ack 时报警；不能把“心跳新鲜”误认为控制端还在。心跳超过 3 分钟不更新也报警，并区分 SSH/VPN 不可达和进程已死。
- 监督者不能与被监控控制端同处会一起销毁的进程组/JobObject；桌面不可用时仍需远端侧或另一已批准渠道通知操作者。通知渠道和实现待复审批准，不在本轮擅自发消息。
- 告警携带 run ID、原身份、最后成功轮询、等待 stem、创建/到期时间；每个事件只报一次并更新恢复状态。不自动重跑、continue、重开 H5、伪造 ack 或修改 24 小时上限。仅在核对同一身份且无重复控制端后按批准流程处理。

最终审计和核对脚本均先保存、运行前后记 SHA，原始输出位于 amendment04_revision07_checks/resume_20261122_2053/records。CL511 恢复前本地 26 项、远端 43 项比较；清单只是本机进程状态，不能冒充远端权限或包核对。以下列出本轮每份脚本运行记录和证据摘要。

证据表新增旧扫描 FINAL_TOOL_CALL_SCAN_CL511.json、FINAL_TOOL_CALLS_RAW_CL511.jsonl、final_delivery.before.json、final_delivery.after.json、final_delivery.stdout.txt、final_delivery.stderr.txt、v1 脚本和 v1 模板的 SHA，以及 v1/v2 模板差异文件的 SHA。

{{CHECK_RECORDS}}

相对最后审过包的完整候选代码 diff：

{{CODE_DIFF}}

CL512 新扫描为 records/FINAL_TOOL_CALL_SCAN_CL512.json 和 records/FINAL_TOOL_CALLS_RAW_CL512.jsonl：起点沿用 CL510 的同一判定依据，终点为本次组装运行读取到的会话完整行边界；具体时间、字节范围及摘要见下文。原 CL511 两份扫描原样保留。以下附新扫描范围和所有词面命中的原始工具调用：

{{TOOL_SCAN}}

原始 trace 中运行时文件变更另见 FULL_SYSCALL_AUDIT.json；工具输入中的代码片段/模式定义不等于该分支被执行。以上保留精确范围和原始命中，不用“0 处”掩盖新核对脚本写入。没有对已交付报告原地修改；本报告另存新文件。报告交付后停止，下一步是独立最终 diff 复审。
