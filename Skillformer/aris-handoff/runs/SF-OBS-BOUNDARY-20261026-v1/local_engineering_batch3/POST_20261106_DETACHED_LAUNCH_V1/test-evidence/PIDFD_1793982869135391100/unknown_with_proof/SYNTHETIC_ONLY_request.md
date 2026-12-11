# 诊断 raw 脱离式单次启动批准文本草案 V3

状态为 DRAFT，待 Claude 复审和用户单独批准。新条目 `a4_raw_diag_task_20261106_v2` ATTEMPT1。launch plan SHA-256 `7f915958aa211e0e6d0dd6daeb61117c87f0b939c476576aad11ca444258c9b6`。

启动须先有 `a4_raw_diag_bundle_20261106_v2` 精确上传 PASS、D0/V0 PASS 及既有 codec-1 产物通过核验。旧诊断条目 `a4_raw_diag_task_20261106_v1` 的远端占用仍为 `LAUNCH_UNKNOWN`。其历史回执缺少未启动证明，须经另行审查和处置后才能启动新任务。

我批准 gate v11 和 runner v11 单次脱离式启动此诊断 raw，`diagnostic_observation=true`，共卡 cap 7168 MiB，启动需 9216 MiB 空闲显存。限额 36000 s、44 MiB 训练产物和 60 MiB 任务结果，握手最长 300 s。诊断结果不参与 U、不解锁 output_only。任何诊断回读另行批准。

`read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1`

在服务器使用已复审的 pidfd 探测。若前置拒绝且验收证实任务根不存在、未 spawn 带 marker 的子进程，登记 `RELEASED_NEVER_STARTED`。缺少或未通过该证明的拒绝继续保留占用。网络、时钟、静默和共存门禁沿用既有规则。签发时只机械改 status、任务授权投影和相关 pin，另存绑定文件。仅执行一次 runner，先 close 再验收及 record-result。无重试、重连或清理，`read2-final-20261105-hold` 保持有效。
