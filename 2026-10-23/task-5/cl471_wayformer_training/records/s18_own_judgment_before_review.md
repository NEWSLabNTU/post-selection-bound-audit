# CL555：派出审读工作流之前封存的我自己的逐条判断

写于 2026-11-23（UTC+08:00），工作流派出之前；时刻以 `records\s18_own_judgment_before_review.sha256` 旁的读钟为准。CL555 第 3 节：派出代理之前先存自己的逐条判断。

用处：Wayformer 三颗种子是论文第二个模型的复现依据；放行是一次无人值守、不能原样重来的启动。审读专找"发往 142 的脚本会在哪里做错事"与"告警在哪里该叫没叫"。

## R1 `remote\start_v3_2_r3.sh`（d132593b…）
- R1.1 公共部分与 r2 及另三份 r2 脚本逐字节相同（`records\s18_make_package_r3_1.txt`）。
- R1.2 拒绝（rc 3）之前什么也不写；`formal_tmp` 在日志建成之后才建，建不成或属主/权限不对按 UNCONFIRMED（rc 4）。
- R1.3 `TMPDIR` 只进守护的环境，不进命令行；`the_daemon` 的命令行核对不变。
- R1.4 已知性质：只能用一次（日志或 `formal_tmp` 已在就拒绝）；`formal_tmp` 由守护与三颗种子共用。
- R1.5 我没看出缺陷。

## R2 `remote\release_hold_r3.sh`（60d5e676…）
- R2.1 最后一行必须严格是条件行，时间在 0–720 s 之内；ENOSPC 不再算等待。
- R2.2 拒绝不写任何东西；改名用 `mv -T -n`，不覆盖。
- R2.3 先查日志里冻结/发射/告警，后判最后一行：两者都要过，次序只决定打印哪个理由。
- R2.4 风险：`date -d` 依赖 142 的 coreutils 8.32（已只读确认）；守护日志的时区与 `date` 一致（同一台机器）。
- R2.5 我没看出缺陷。

## R3 `remote\watch_probe_v5_2.py`（8de9295a…）
- R3.1 只读：不写文件、不发信号；只看本账号进程；新增字段失败不致整轮失败（ECC）。
- R3.2 v5.1 的计数字段与模式不变（`records\s18_rederive_agents_1.txt` C 项）。
- R3.3 风险：多了一次 nvidia-smi（20 s 超时）；最坏时一轮超过观察端 60 s 而记为读失败；`timing` 用一层 glob，与守护找 run 目录同法。

## R4 `checks\s18_watch_alarm_v3.py`（7db45ff2…）与 `remote\watch_v5_3.py`、`checks\s18_local_processes_v3.py`
- R4.1 v2.1 的每个事件、退出码、选项保留；v3 事件只在带 `server_epoch` 的轮次上判断。
- R4.2 期限值由记录推导并经我重算一致（`records\s18_rederive_agents_1.txt` E 项，`STALE` 一项见该文件的诊断）。
- R4.3 我认为可能的盲区：守护整个消失时 `state_stale` 不判（`d['daemon']` 为空），由 `daemon_gone` 管；第三颗不起动（两颗都 ALERT）只有 `alert` 事件，没有专门的事件；训练全部结束后守护退出前的状态。
- R4.4 风险：误报（`state_stale` 在检查器长时间运行时）。

## R5 计数表、步骤表草稿（`records\s18_count_table_draft.md`、`records\s18_step_table_draft.md`）
- R5.1 引文 410 处与片段 424 处由其脚本核过；图例两处不同不涉事实。
- R5.2 我没有逐格复核语义；审读应抽查"失败时留下什么""能否重来"两列。

## R6 三条前提草稿（`records\s18_prereqs_draft.md`）
- R6.1 P1 在已判的范围内成立；P2 部分成立、HOME 缓存未知；P3 只能部分防范，改名后重建的目录不会被守护发现，只能靠探测的目录身份与告警。
