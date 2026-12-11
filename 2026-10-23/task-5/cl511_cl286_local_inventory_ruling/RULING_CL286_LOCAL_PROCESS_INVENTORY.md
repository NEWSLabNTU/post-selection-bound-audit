# CL286 修订 07：本机进程清单被 PowerShell 执行策略拒绝后的裁定

写于 2026-11-22 20:57（UTC+08:00，已查时钟）。审查方写。接收方：正在执行 `cl510_cl286_formal_log_ruling\RULING_CL286_FORMAL_LOG_AND_RESUME.md`（`42da687786e6646da8f9205b90609bb28a70a49c7758deb02edfba80dcb638e9`）的会话。

**用户发出本文件，即批准下面的做法。** 不使用任何工作流 skill，不使用子代理，不做多代理编排。核对纪律 v2 继续适用。

## 1 情况

新的正式日志检查已通过。随后 `controller_inventory.ps1` 被拒绝，原因是本机的执行策略禁止运行脚本文件。你在连接服务器之前停下，没有换宿主、没有绕过策略。这样做是对的。

这项清单的用处：接续之前确认本机没有这次运行的另一个控制端还活着，避免出现两个控制端、应答两次。所以它不能省。

## 2 裁定

拒绝的原因已经清楚：策略禁止的是运行 `.ps1` 脚本文件。它不禁止读取进程列表。授权你改用下面的办法取得同样的清单：

1. 新写一个 Python 脚本文件（新文件名，先记 SHA 再运行，输出写进 `records\`）。核对逻辑全部写在这个 Python 文件里。
2. 脚本里用下面两种方式之一读取本机进程的 PID、父 PID、创建时间与命令行，只读：
   - `wmic process get ProcessId,ParentProcessId,CreationDate,CommandLine /format:csv`；
   - 或一条固定的查询：`powershell -NoProfile -Command "Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,CreationDate,CommandLine | ConvertTo-Json"`。
3. 不得使用 `-ExecutionPolicy`、`Set-ExecutionPolicy`、`Unblock-File`，不得修改任何系统或安全设置，不得运行任何 `.ps1` 文件。
4. 判定条件与原来的 `controller_inventory.ps1` 相同，不放宽。原脚本与它被拒绝的记录原样保留。
5. 两种方式都被拒绝或都取不到命令行：停下报告，不再换办法。

被否掉的做法：跳过本机清单直接接续。那样无法排除两个控制端同时应答。

## 3 之后

清单通过后，按 `cl507_cl286_rev07_resume\PROMPT_CL286_REV07_RESUME.md` 第 2 至 5 节继续接续。其余约束不变。
