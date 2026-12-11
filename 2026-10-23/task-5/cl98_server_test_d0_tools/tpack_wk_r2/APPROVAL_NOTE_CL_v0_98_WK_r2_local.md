# CL v0.98 WK r2：本地修复的批准原文（2026-11-04）

用户原文，逐字照录：

同意按你列的四步修 job_wk.py 的 meminfo()：读到上限或文件末尾为止，不信任报告的大小；换新的部署目录和写域；生成新的 stdin 和执行申请。另加一条：tpack_wk 和 cl99_formal 中所有读取 /proc 的函数（包括 meminfo、smaps_rollup、status，以及 cl99_formal 的 session_of 所读的 /proc/<pid>/stat），各在 WSL 的真实 /proc 上至少调用一次，作为测试记录在案。cl99_formal 只做这项核对；发现问题就停下报告，不要自行改动。其余规则、选档口径、三项裁定不变。只做本地，不连接服务器；交付后停止，新的启动另批。

关联：第一版 B 的终止报告 `tpack_wk\STATUS_READ_07_REPORT_WK_CL_v0_98.md`。
