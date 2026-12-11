CL286 修订 07 / CL510：执行策略拒绝，接续前停止。

CL510 裁定 SHA 已由保存的脚本核对：
42da687786e6646da8f9205b90609bb28a70a49c7758deb02edfba80dcb638e9

新日志保护检查通过。固定前 94,234 字节的 SHA 等于 PROTECTION_BEFORE.json 的 formal_log_sha256；之后 3,473 字节不含 CL286（不分大小写）。整份日志当场为 97,707 字节，SHA 为 017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416。没有把新 SHA 当成新基准：旧前缀不变的证据被保留，结束时还必须核对整个接续开始文件是不变前缀。真实 pending 目录当前为空。没有修改正式日志。

随后进程清单脚本被 Windows PowerShell 执行策略拒绝，返回码 1。原始错误为：

File ...\inventory.ps1 cannot be loaded because running scripts is disabled on this system.
CategoryInfo: SecurityError
FullyQualifiedErrorId: UnauthorizedAccess

调用宿主为 C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe，参数为 -NoProfile -File 加保存的 inventory.ps1。脚本没有执行，不能据此声称控制端不存在。拒绝来自 Windows PowerShell 执行策略，不是自动权限审批拒绝。没有修改执行策略、增加 Bypass、切换宿主重试或换枚举方法绕过。

依据 CL507 核对纪律第 8 条，本轮停止于服务器连接之前。nvidia-smi、SSH/SCP、远端身份/截止时间检查、attach、唯一登记应答、i/j 和最终审计均未执行。已通过的 a–h 没有重跑，任务进程没有改变。

请审查方裁定这项执行策略拒绝如何处理。待执行对象已经保存为本目录 inventory.ps1；它只枚举相关本机控制端/adapter，若存在则停止。可供审查的方案是授权使用 Codex 当前 PowerShell 宿主执行同一份保存脚本，脚本及比较范围不改、不修改系统执行策略；本轮没有尝试此方案。

旧 precheck.py、CL507 首次失败和旧报告均保留。CL510 使用新文件 precheck_cl510.py，保留旧 20 项比较的参照值，仅按裁定替换正式日志检查，并新增裁定自身的 SHA 核对。实际范围、值和计数附于后文。原始记录位于本目录 records：precheck_cl510.stdout.txt / stderr.txt / before.json / after.json、inventory.argv.json / stdout.txt / stderr.txt / exit.json，以及 PROTECTION_RESUME_START.json。

运行后保护检查未执行，不能声称裁定的结束时第 3 条已满足。不能判最终候选 1/1 通过。

控制端意外消失原因仍未确定。此前 20:31–20:32 的证据证明 a–h 通过、原进程等待回执；本轮没有重新读远端，不把旧状态当成现在的现场状态。截止时间仍须在恢复时由脚本读取 receipt_expires 并与原回执比对，不能手工延长。

真实模式等待点逐行分析、控制端丢失发现方案、完整回执/保护/系统调用审计及最终差异报告仍未完成。本文件是停止交付。报告提交后停止，不冻结、不部署、不读取真实标签。

保存报告脚本前，一次工具输入因 JavaScript 字符串语法错误被拒，未执行任何文件操作；修正工具输入的引用后原样保存新脚本，没有更改失败的进程清单脚本或绕过其执行策略。
