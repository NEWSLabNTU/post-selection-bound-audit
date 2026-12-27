# 验收计划附页 01（补充 01 新表）：起跑这一半的第二版，首跑之前写定

计划本文 `ACCEPTANCE_PLAN_CL1142_P1_P9.md` 不改。

**为什么出第二版：** 第一遍演练里标签进程正常起来了，起跑脚本却报“未确认”、退出 4。原因：登记的环境检查把标签进程设为不可转储，此后别的进程读不到 `/proc/<进程号>/exe`，而我的读回拿它判断是不是 python。命令行与 `comm` 仍可读（`s01/records/R_DIAG_EXE.txt`）。

**改了什么：** 判断改为命令行逐字相等，并且 `comm` 以 python 开头；`exe` 能读就记，读不到记 unreadable。采证检查跟着改同一处。差别全文在 `s01/records/DIFF_r1_r2.txt`。脚本目录换成 241 的 `womd/cl1135/s02`，全部摘要在 `s01/records/STAGE_R2_SHA256.txt`（69fd3a2344ff08bbfab3bad072ac6ca42be0ea00f2b343e03c23d303aca21281）。

**判据不变，检查项不减。** P-4 到 P-9 以第二版为准，在新目录整套重跑；本机的静态核对与日志用例也重跑。P-1 到 P-3、Q-1 的脚本没有动，用第一遍的结果。

主要文件：`call_formal.sh` dd7fbaca，`call_rehearsal.sh` 6264d87d，`wmo_start_common.sh` 23599501，`wmo_evidence.py` 046ae516；`make_release.py`、`verify_release.py`、`fill_ruling_sha.py`、`shared_log.py` 与第一版相同。
