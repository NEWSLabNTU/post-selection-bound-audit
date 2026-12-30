# CARD27 142 本机共享读取的处置范围

RESOLVE_CARD27_PC_142_B_20261227 第 7、9 行。首个扫描误报原件在 records/check_pc.txt，原始命令和诊断在 records/diagnosis.txt。第二次原件 records/scan_fixed.txt 末三行记录 syntax142.ps1 第 37 行对本会话仍在写入的记录调用 File.ReadLines 时发生共享冲突。已核四项，未执行逐行核对，未发现场请求。

保留所有原件。先由 prepare_shared.py 按处置单及旁证核 16 个绑定、记录共享错误原文，另存扫描脚本和差异。原读句采用只读 FileStream 配 FileShare.ReadWrite，允许原写入者继续工作，按原行号顺序读至 17832 行即关。仅原 17672–17832 行进入同一语法核对，原 21 次调用的行号、原输入摘要、逐词匹配、禁词及判据全部保持。换用独占输出 records/scan_shared.txt。未执行的原单本机发前核对另名只随新流改一处收据路径，原 PASS 判据不变。其余已过项目不重做。

处置单检查正例为 16 个原摘要全同，反例为任何一项只改一个摘要即停。命令扫描计划承接 PLAN_RESOLVE.md，核单和现场核收承接 PLAN.md。扫描只一次，任一异常保留停报。现场单未发的唯一时段只在逐项通过且无冲突时使用原两件，收件仍用 bind_live.py 的 after，不更改入口和请求。
