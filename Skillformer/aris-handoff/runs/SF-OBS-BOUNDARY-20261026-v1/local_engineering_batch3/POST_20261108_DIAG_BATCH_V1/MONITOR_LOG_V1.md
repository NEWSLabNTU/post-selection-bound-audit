# 诊断批次只读监控记录（a4_diagb_task_1109）

用户 2026-11-09 约 22:20（本地）："好的，VPN保持连接，交给你了"。

每小时只读检查一次：先在本机检查 VPN；如果断开，执行一次 `rasdial NEWSLAB442`（使用已保存的凭据）。然后用两次只读 SSH 读取 `batch_state.json` 和运行中 run 的进度。

不发信号，不写入服务器，不删除任何东西。脚本是 Claude 的临时工具 `monitor_batch.py`，存放在会话临时目录。

## 2026-11-09 22:24（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 5, "RUNNING": 1, "PENDING": 12}
- 运行中 bout1003："update":6700 | {"V0_ADE":0.37388337768090624,"kind":"validation","update":5760} | 14:17Z
- 状态变化 bout1001: ? -> CHILD_FAILED (exit 2)
- 状态变化 bout1002: ? -> CHILD_FAILED (exit 2)
- 状态变化 bout1003: ? -> RUNNING
- 状态变化 braw1001: ? -> CHILD_FAILED (exit 2)
- 状态变化 braw1002: ? -> CHILD_FAILED (exit 2)
- 状态变化 braw1003: ? -> CHILD_FAILED (exit 2)
- 状态变化 lout1001: ? -> PENDING
- 状态变化 lout1002: ? -> PENDING
- 状态变化 lout1003: ? -> PENDING
- 状态变化 lraw1001: ? -> PENDING
- 状态变化 lraw1002: ? -> PENDING
- 状态变化 lraw1003: ? -> PENDING
- 状态变化 qout1001: ? -> PENDING
- 状态变化 qout1002: ? -> PENDING
- 状态变化 qout1003: ? -> PENDING
- 状态变化 qraw1001: ? -> PENDING
- 状态变化 qraw1002: ? -> PENDING
- 状态变化 qraw1003: ? -> PENDING
- 距 72 h 窗口结束约 53.8 h

## 2026-11-09 23:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 6, "PENDING": 11, "RUNNING": 1}
- 运行中 lraw1001：
- 状态变化 bout1003: RUNNING -> CHILD_FAILED (exit 2)
- 状态变化 lraw1001: PENDING -> RUNNING
- 距 72 h 窗口结束约 52.5 h

## 2026-11-10 00:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 6, "PENDING": 11, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-09T16:19:45.899419+00:00", "decision": "WAIT", "free_mib": 8410, "required_mib": 10240, "reserved_for_running_mib": 8192, "running": 1}
- 状态变化 lraw1001: RUNNING -> PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING (exit 3)
- 距 72 h 窗口结束约 51.5 h

## 2026-11-10 01:44（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 6, "PENDING": 11, "RUNNING": 1}
- 运行中 lraw1001：
- 状态变化 lraw1001: PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING -> RUNNING (exit 3)
- 距 72 h 窗口结束约 50.4 h

## 2026-11-10 02:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 6, "PENDING": 11, "RUNNING": 1}
- 运行中 lraw1001：18:16Z
- 距 72 h 窗口结束约 49.5 h

## 2026-11-10 03:37（本地）

- VPN Connected（刚用 rasdial 重连）；状态计数 {"CHILD_FAILED": 6, "PENDING": 11, "RUNNING": 1}
- 运行中 lraw1001："update":2300 | {"V0_ADE":1.6094212834911072,"kind":"validation","update":1920} | 19:34Z
- 距 72 h 窗口结束约 48.5 h

## 2026-11-10 04:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 6, "PENDING": 11, "RUNNING": 1}
- 运行中 lraw1001："update":5050 | {"V0_ADE":0.815539416704881,"kind":"validation","update":4800} | 20:30Z
- 距 72 h 窗口结束约 47.5 h

## 2026-11-10 05:46（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 6, "PENDING": 11, "RUNNING": 1}
- 运行中 lraw1001："update":6800 | {"V0_ADE":0.46122943497078583,"kind":"validation","update":6720} | 21:43Z
- 距 72 h 窗口结束约 46.4 h

## 2026-11-10 06:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 6, "PENDING": 11, "RUNNING": 1}
- 运行中 lraw1001："update":9300 | {"V0_ADE":0.48147708018670454,"kind":"validation","update":8640} | 22:31Z
- 距 72 h 窗口结束约 45.5 h

## 2026-11-10 07:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 6, "PENDING": 11, "RUNNING": 1}
- 运行中 lraw1001："update":9600 | {"V0_ADE":0.4588364492979538,"kind":"validation","update":9600} | 23:31Z
- 距 72 h 窗口结束约 44.5 h

## 2026-11-10 08:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 10, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-10T00:29:06.853854+00:00", "decision": "WAIT", "free_mib": 9419, "required_mib": 10240, "reserved_for_running_mib": 8192, "running": 1}
- 状态变化 lraw1001: RUNNING -> CHILD_FAILED (exit 2)
- 状态变化 lraw1002: PENDING -> PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING (exit 3)
- 距 72 h 窗口结束约 43.5 h

## 2026-11-10 09:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 10, "RUNNING": 1}
- 运行中 lraw1002：
- 状态变化 lraw1002: PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING -> RUNNING (exit 3)
- 距 72 h 窗口结束约 42.5 h

## 2026-11-10 10:44（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 10, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-10T01:58:20.017926+00:00", "decision": "WAIT", "free_mib": 8431, "required_mib": 10240, "reserved_for_running_mib": 8192, "running": 1}
- 状态变化 lraw1002: RUNNING -> PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING (exit 3)
- 距 72 h 窗口结束约 41.4 h

## 2026-11-10 11:38（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 10, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-10T01:58:20.017926+00:00", "decision": "WAIT", "free_mib": 8431, "required_mib": 10240, "reserved_for_running_mib": 8192, "running": 1}
- 距 72 h 窗口结束约 40.5 h

## 2026-11-10 12:01（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 10, "RUNNING": 1}
- 运行中 lraw1002：
- 状态变化 lraw1002: PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING -> RUNNING (exit 3)
- 距 72 h 窗口结束约 40.1 h

## 2026-11-10 13:08（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 10, "RUNNING": 1}
- 运行中 lraw1002："update":1250 | {"V0_ADE":4.173061946918162,"kind":"validation","update":960} | 04:56Z
- 距 72 h 窗口结束约 39.0 h

## 2026-11-10 13:49（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 9, "RUNNING": 2}
- 运行中 lraw1002："update":2000 | {"V0_ADE":2.3822395434084673,"kind":"validation","update":1920}
- 运行中 lraw1003：
- 状态变化 lraw1003: PENDING -> RUNNING
- 距 72 h 窗口结束约 38.3 h

## 2026-11-10 14:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 9, "RUNNING": 1, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1}
- 运行中 lraw1002："update":2550 | {"V0_ADE":2.3822395434084673,"kind":"validation","update":1920} | 06:27Z
- 状态变化 lraw1003: RUNNING -> PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING (exit 3)
- 距 72 h 窗口结束约 37.5 h

## 2026-11-10 15:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 9, "RUNNING": 1, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1}
- 运行中 lraw1002："update":2850 | {"V0_ADE":2.3822395434084673,"kind":"validation","update":1920} | 07:04Z
- 距 72 h 窗口结束约 36.5 h

## 2026-11-10 16:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 9, "RUNNING": 1, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1}
- 运行中 lraw1002："update":3800 | {"V0_ADE":1.187420364966505,"kind":"validation","update":2880} | 08:22Z
- 距 72 h 窗口结束约 35.5 h

## 2026-11-10 17:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 7, "PENDING": 9, "RUNNING": 1, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1}
- 运行中 lraw1002："update":4150 | {"V0_ADE":0.768013258971384,"kind":"validation","update":3840} | 09:24Z
- 距 72 h 窗口结束约 34.5 h

## 2026-11-10 18:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 8, "PENDING": 9, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-10T09:54:33.057829+00:00", "decision": "WAIT", "free_mib": 10295, "required_mib": 10240, "reserved_for_running_mib": 8192, "running": 1}
- 状态变化 lraw1002: RUNNING -> CHILD_FAILED (exit 2)
- 距 72 h 窗口结束约 33.5 h

## 2026-11-10 19:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 8, "PENDING": 9, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-10T09:54:33.057829+00:00", "decision": "WAIT", "free_mib": 10295, "required_mib": 10240, "reserved_for_running_mib": 8192, "running": 1}
- 距 72 h 窗口结束约 32.5 h

## 2026-11-10 20:57（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 8, "PENDING": 9, "RUNNING": 1}
- 运行中 lraw1003："update":5950 | {"V0_ADE":0.7976107516983554,"kind":"validation","update":5760} | 12:54Z
- 状态变化 lraw1003: PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING -> RUNNING (exit 3)
- 距 72 h 窗口结束约 31.2 h

## 2026-11-10 21:49（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 9, "PENDING": 9}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-10T13:18:58.710674+00:00", "decision": "WAIT", "free_mib": 2570, "required_mib": 10240, "reserved_for_running_mib": 1274, "running": 1}
- 状态变化 lraw1003: RUNNING -> CHILD_FAILED (exit 2)
- 距 72 h 窗口结束约 30.3 h

## 2026-11-10 23:45（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 9, "PENDING": 9}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-10T13:18:58.710674+00:00", "decision": "WAIT", "free_mib": 2570, "required_mib": 10240, "reserved_for_running_mib": 1274, "running": 1}
- 距 72 h 窗口结束约 28.4 h

## 2026-11-11 00:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 9, "PENDING": 9}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-10T13:18:58.710674+00:00", "decision": "WAIT", "free_mib": 2570, "required_mib": 10240, "reserved_for_running_mib": 1274, "running": 1}
- 距 72 h 窗口结束约 27.5 h

## 2026-11-11 10:07（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 10, "RUNNING": 1, "PENDING": 7}
- 运行中 lout1002："update":250 | 01:58Z
- 状态变化 lout1001: PENDING -> CHILD_FAILED (exit 2)
- 状态变化 lout1002: PENDING -> RUNNING
- 距 72 h 窗口结束约 18.0 h

## 2026-11-11 10:31（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 10, "RUNNING": 1, "PENDING": 7}
- 运行中 lout1002："update":450 | 02:21Z
- 距 72 h 窗口结束约 17.6 h

## 2026-11-11 10:41（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 10, "RUNNING": 1, "PENDING": 7}
- 运行中 lout1002："update":550 | 02:31Z
- 距 72 h 窗口结束约 17.5 h

## 2026-11-11 11:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 10, "RUNNING": 1, "PENDING": 7}
- 运行中 lout1002："update":950 | 03:14Z
- 距 72 h 窗口结束约 16.5 h

## 2026-11-11 13:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 10, "RUNNING": 1, "PENDING": 7}
- 运行中 lout1002："update":1900 | {"V0_ADE":1.1467247976605628,"kind":"validation","update":960} | 05:32Z
- 距 72 h 窗口结束约 14.5 h

## 2026-11-11 14:37（本地）

- VPN Connected（刚用 rasdial 重连）；状态计数 {"CHILD_FAILED": 10, "RUNNING": 1, "PENDING": 7}
- 运行中 lout1002："update":2150 | {"V0_ADE":0.6770346725117886,"kind":"validation","update":1920} | 06:26Z
- 距 72 h 窗口结束约 13.5 h

## 2026-11-11 15:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 11, "RUNNING": 1, "PENDING": 6}
- 运行中 lout1003：
- 状态变化 lout1002: RUNNING -> CHILD_FAILED (exit 2)
- 状态变化 lout1003: PENDING -> RUNNING
- 距 72 h 窗口结束约 12.5 h

## 2026-11-11 16:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 11, "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING": 1, "PENDING": 6}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-11T07:39:49.785617+00:00", "decision": "WAIT", "free_mib": 9519, "required_mib": 10240, "reserved_for_running_mib": 8192, "running": 1}
- 状态变化 lout1003: RUNNING -> PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING (exit 3)
- 距 72 h 窗口结束约 11.5 h

## 2026-11-11 17:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 11, "RUNNING": 1, "PENDING": 6}
- 运行中 lout1003：09:34Z
- 状态变化 lout1003: PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING -> RUNNING (exit 3)
- 距 72 h 窗口结束约 10.5 h

## 2026-11-11 18:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 11, "RUNNING": 2, "PENDING": 5}
- 运行中 lout1003："update":6700 | {"V0_ADE":0.4541241862033231,"kind":"validation","update":5760} | "update":6100 | {"V0_ADE":0.4874316866759542,"kind":"validation","update":5760} | 10:34Z
- 运行中 qraw1001：
- 状态变化 qraw1001: PENDING -> RUNNING
- 距 72 h 窗口结束约 9.5 h

## 2026-11-11 19:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 11, "RUNNING": 2, "PENDING": 5}
- 运行中 lout1003："update":13400 | {"V0_ADE":3.2411098231948547,"kind":"validation","update":12480} | "update":14400 | {"V0_ADE":0.32600507839613885,"kind":"validation","update":13440} | 11:31Z
- 运行中 qraw1001：
- 距 72 h 窗口结束约 8.5 h

## 2026-11-11 21:04（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "PENDING": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":4800 | {"V0_ADE":0.6623565036796978,"kind":"validation","update":3840} | "update":3050 | {"V0_ADE":0.6675225349706498,"kind":"validation","update":2880} | 13:01Z
- 运行中 qraw1003：
- 状态变化 lout1003: RUNNING -> CHILD_FAILED (exit 2)
- 状态变化 qraw1001: RUNNING -> CHILD_EXIT0 (exit 0)
- 状态变化 qraw1002: PENDING -> RUNNING
- 状态变化 qraw1003: PENDING -> RUNNING
- 距 72 h 窗口结束约 7.1 h

## 2026-11-11 21:04（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "PENDING": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":4800 | {"V0_ADE":0.6623565036796978,"kind":"validation","update":3840} | "update":3100 | {"V0_ADE":0.6675225349706498,"kind":"validation","update":2880} | 13:02Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 7.1 h

## 2026-11-11 21:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "PENDING": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":8600 | {"V0_ADE":0.515122286208355,"kind":"validation","update":7680} | "update":7100 | {"V0_ADE":0.578175127092108,"kind":"validation","update":6720} | 13:34Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 6.5 h

## 2026-11-11 22:05（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "PENDING": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":10450 | {"V0_ADE":0.4354189866154845,"kind":"validation","update":9600} | "update":8650 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 14:01Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 6.1 h

## 2026-11-11 22:15（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":10550 | {"V0_ADE":0.4354189866154845,"kind":"validation","update":9600} | "update":8750 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 14:06Z
- 运行中 qraw1003：
- 状态变化 qout1001: PENDING -> NOT_STARTED_DEADLINE
- 状态变化 qout1002: PENDING -> NOT_STARTED_DEADLINE
- 状态变化 qout1003: PENDING -> NOT_STARTED_DEADLINE
- 距 72 h 窗口结束约 5.9 h

## 2026-11-11 22:25（本地）

- VPN 已连接，但只读 SSH 失败（exit 255）；不重试。

## 2026-11-11 22:27（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":10550 | {"V0_ADE":0.4354189866154845,"kind":"validation","update":9600} | "update":8850 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 14:16Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 5.7 h

## 2026-11-11 22:35（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":10550 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":8950 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 14:26Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 5.6 h

## 2026-11-11 22:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":10600 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":8950 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 14:26Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 5.5 h

## 2026-11-11 22:45（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":10700 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9050 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 14:35Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 5.4 h

## 2026-11-11 22:55（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":10750 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9150 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 14:45Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 5.2 h

## 2026-11-11 23:05（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":10850 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9250 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 14:56Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 5.1 h

## 2026-11-11 23:15（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":10950 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9300 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 15:08Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 4.9 h

## 2026-11-11 23:26（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11050 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9400 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 15:19Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 4.7 h

## 2026-11-11 23:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11150 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9500 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 15:29Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 4.5 h

## 2026-11-11 23:40（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11150 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9550 | {"V0_ADE":0.4173029404330801,"kind":"validation","update":8640} | 15:29Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 4.5 h

## 2026-11-12 00:10（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11400 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9600 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 16:03Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 4.0 h

## 2026-11-12 00:13（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11450 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9650 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 16:03Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 3.9 h

## 2026-11-12 00:23（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11500 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9700 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 16:16Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 3.8 h

## 2026-11-12 00:28（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11500 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9750 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 16:16Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 3.7 h

## 2026-11-12 00:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11500 | {"V0_ADE":0.33923724830315505,"kind":"validation","update":10560} | "update":9800 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 16:29Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 3.5 h

## 2026-11-12 00:43（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11500 | {"V0_ADE":0.3312325982298402,"kind":"validation","update":11520} | "update":9850 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 16:29Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 3.4 h

## 2026-11-12 00:58（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11650 | {"V0_ADE":0.3312325982298402,"kind":"validation","update":11520} | "update":10000 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 16:52Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 3.2 h

## 2026-11-12 01:13（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":11850 | {"V0_ADE":0.3312325982298402,"kind":"validation","update":11520} | "update":10250 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 17:07Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 2.9 h

## 2026-11-12 01:29（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":12050 | {"V0_ADE":0.3312325982298402,"kind":"validation","update":11520} | "update":10450 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 17:17Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 2.7 h

## 2026-11-12 01:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":12100 | {"V0_ADE":0.3312325982298402,"kind":"validation","update":11520} | "update":10500 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 17:31Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 2.5 h

## 2026-11-12 01:43（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":12200 | {"V0_ADE":0.3312325982298402,"kind":"validation","update":11520} | "update":10550 | {"V0_ADE":0.5525366442261,"kind":"validation","update":9600} | 17:31Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 2.4 h

## 2026-11-12 02:03（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 12, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 2}
- 运行中 qraw1002："update":12400 | {"V0_ADE":0.3312325982298402,"kind":"validation","update":11520} | "update":10550 | {"V0_ADE":0.3203989391380888,"kind":"validation","update":10560} | 17:58Z
- 运行中 qraw1003：
- 距 72 h 窗口结束约 2.1 h

## 2026-11-12 02:13（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 13, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 1}
- 运行中 qraw1003："update":10650 | {"V0_ADE":0.3203989391380888,"kind":"validation","update":10560} | 18:03Z
- 状态变化 qraw1002: RUNNING -> CHILD_FAILED (exit 2)
- 距 72 h 窗口结束约 1.9 h

## 2026-11-12 02:23（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 13, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 1}
- 运行中 qraw1003："update":10750 | {"V0_ADE":0.3203989391380888,"kind":"validation","update":10560} | 18:12Z
- 距 72 h 窗口结束约 1.8 h

## 2026-11-12 02:23（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 13, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 1}
- 运行中 qraw1003："update":10750 | {"V0_ADE":0.3203989391380888,"kind":"validation","update":10560} | 18:12Z
- 距 72 h 窗口结束约 1.8 h

## 2026-11-12 02:33（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 13, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1, "RUNNING": 1}
- 运行中 qraw1003："update":10850 | {"V0_ADE":0.3203989391380888,"kind":"validation","update":10560} | 18:22Z
- 距 72 h 窗口结束约 1.6 h

## 2026-11-12 02:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 14, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-11T14:07:44.364630+00:00", "decision": "WAIT", "free_mib": 7632, "required_mib": 10240, "reserved_for_running_mib": 1680, "running": 2}
- 状态变化 qraw1003: RUNNING -> CHILD_FAILED (exit 2)
- 批次已终止（没有 PENDING/RUNNING）。readback 前需要用户单独批准停止 D0 预热进程。
- 距 72 h 窗口结束约 1.5 h

## 2026-11-12 03:37（本地）

- VPN Connected；状态计数 {"CHILD_FAILED": 14, "NOT_STARTED_DEADLINE": 3, "CHILD_EXIT0": 1}
- 没有运行中的 run；最近一次准入判断：{"at_utc": "2026-11-11T14:07:44.364630+00:00", "decision": "WAIT", "free_mib": 7632, "required_mib": 10240, "reserved_for_running_mib": 1680, "running": 2}
- 批次已终止（没有 PENDING/RUNNING）。readback 前需要用户单独批准停止 D0 预热进程。
- 距 72 h 窗口结束约 0.5 h
