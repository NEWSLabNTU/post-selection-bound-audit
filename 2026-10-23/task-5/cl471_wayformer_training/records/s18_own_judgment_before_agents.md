# CL555：派出代理之前封存的我自己的逐条判断

写于 2026-11-23 10:0x（UTC+08:00），派出任何代理之前。CL555 第 3 节：以后派出代理之前先把自己的逐条判断存成文件并给摘要。代理回来后，我逐条写"原判断 / 代理结果 / 现判断 / 理由"。

用处：Wayformer 三颗种子是论文第二个模型的复现依据；观察与告警是无人值守约九天里唯一能叫醒人的机制，计数表与步骤表是审包时判断"放行后会发生什么"的依据。

## A 观察（探测 v5.2、观察 v5.3）

A1 探测只读地多报：`server_epoch`（探测时 142 的钟）；状态文件 mtime；状态里每个 run 的 `timing_rank0.jsonl` 的 mtime 与字节数（在 `/tmp3/thsxw_wf/train/<run>/runs/*/` 一层内找，与守护的 `run_dir` 同法）；`nvidia-smi -L` 的输出行（已在调用，只是留下）；GPU 0 的 ECC 计数（uncorrected、corrected volatile total；查询失败记成字符串，不让整轮失败）；守护日志最后一行的时间；状态里 `finished` 的 run。
A2 v5.1 的全部计数方式（roots、pgrep 模式、字段名）一字不改，只加字段；观察的 CLI 不变（`--log --pid-file --interval --once`，`COMMAND` 可替换）。
A3 ECC 查询的字段名先在 142 上只读确认（说明 02 A），由我做，不由代理做。

## B 告警 v3（在 v2.1 上只加，不删、不放宽任何既有事件）

B1 期限事件（各触发一次）：解除（hold 消失）→ 汇总写出 `sums_overdue`；汇总 → 冻结（prepared）`freeze_overdue`；冻结 → 第一个 launched `launch_overdue`；launched → 该 run 的计时文件出现 `first_step_overdue`。起点取第一次看到前一阶段的那一轮的 `server_epoch`。
B2 训练无进展 `training_stalled`：状态为 running 的 run，计时文件存在且 `server_epoch − mtime` 超过 D_stall。
B3 训练进程数与状态不符 `trainers_mismatch`：running 的 run 数 ≠ trainers（roots），连续两次好读数都不符才报（启动瞬间 launcher 尚未 execve，会短暂不符）。
B4 `seed_finished`：某 run 新变为 finished。
B5 `third_seed_1000_steps`：first1000 里出现 `formal-s20261008-v*`。
B6 `daemon_pid_changed`：前后两次好读数的守护 pid 都非空且不同。
B7 序号：同一 seq 出现两次或不递增 → `duplicate_seq` 事件。
B8 `--after` 越界：大于日志里已有的最大 seq（日志非空时）→ 退出 12 并说明，不静默。
B9 读不到时周期性再报：第 2 次连续失败报 `unreadable_twice`（保留），此后每再连续 6 次（约一小时）报 `unreadable_again`。
B10 守护挂住 `state_stale`：守护在、状态文件 `server_epoch − mtime` > D_state；但冻结之后、还没有 run 的发射窗口里不用 D_state（守护在跑检查器，最长 2×1800 s 不存状态），由 B1 的 `launch_overdue` 管。
B11 GPU 0 ECC uncorrected 计数增加 → `ecc_uncorrected_grew`；卡或 MIG 清单与上一轮不同 → `gpu_list_changed`。

## C 期限的数值（我的判断；代理的推导脚本必须从记录读入，算出后我逐项对）

C1 D_sums = 2 ×（120 s 轮询 + 20 批 lzf 字节 161,133,680,655 ÷ 实测 1 GiB/9.32 s），向上取到 10 分钟：约 2×(120+1,400)=3,040 → 3,600 s。来源：`remote/repack_daemon.sh:32`、`records/s18_measure_142_1.txt`（LZF_BYTES）、`records/s18_measure_hash_142_2.txt`。
C2 D_freeze = 720 s（`records/s18_condition_intervals_1.txt` 最大 602，上界 720）+ make_frozen 时长的 2 倍；142 上没有 20 批的实测，用替身链条里真实 make_frozen 的本机时长，至少按 600 s 计：约 1,800–2,400 s。必须标"本机替身实测，不是 142 实测"。
C3 D_launch = 闲卡检查 2×60 s + 两颗种子的检查器各 1,800 s 超时（`remote/formal_daemon_v3_2.py:183`）≈ 3,720 → 4,200 s；这是代码上界，不是实测。
C4 D_first_step：取决于入口启动时是否把 20 个 H5 全文算摘要（`entry_samples.check_read_binding`，要代理读源码确认）。若是：两颗同时算，按实测速率减半，约 2×161 GB ÷ 115 MB/s ≈ 2,800 s，再乘 1.5 → 约 4,200–6,000 s。若否：按 142 上一批数据的实测启动时间（`records/s18_measure_142_1.txt` 各 run 的 mtimes）放大。
C5 D_stall = 1,200 s（两轮）。依据：142 上 5 个 run 的计时行间隔最大 8.0 s（批内）与 5.4 s（跨 epoch）（`records/s18_measure_142_1.txt`）；全量数据第一轮可能慢数倍，仍远小于 1,200 s。
C6 D_state = 1,320 s（两轮 600+60）；等待与训练阶段守护每轮都存状态（`remote/formal_daemon_v3_2.py` 主循环 `save_state`）。

## D 本机进程检查 v3

D1 观察按它自己最新一条 `ROUND` 的 `epoch` 判断（≤ 15 分钟），不按日志修改时间（CL548 第 1 节末项）；另用 tasklist 确认 pid 在。告警只按 tasklist。中转循环仍是推断。

## E 计数表

E1 行：包内与探测里每一处按命令行计数——公共部分 `no_daemon`、`no_workers`（5 个模式）、`the_daemon`（roots）、`quiet`（`pgrep -P`）；解除的 `repack_ok`（roots）；试跑停止的 roots；探测的 daemon、repack、trainers（roots 与全部进程数）；`checks\s11_hold_look_142_v1.sh` 的模式。
E2 列：等待（拦截在）；打包任务在跑（`job $p &` 的子 shell 与守护同命令行）；中转（142 侧不匹配任何模式）；冻结中（make_frozen 是守护的子进程，`no_workers` 计到）；发射中（make_config、launch_preconditions、entry_launcher 在 execve 之前）；两颗训练中（每颗 1 个主进程 + 8 个数据进程同命令行，roots=2，全部约 18）；第三颗。
E3 标"推断"的格：辅助进程（数据进程数按 `load_num_workers`、pin_memory 是线程）、两颗与三颗同时训练的进程数——142 上没有实测。

## F 步骤表

F1 行：解除 r3 → 打包守护写汇总 → 守护一轮看到 A → prepare（make_frozen 写 `formal_v3_2/frozen` 24 个文件）→ 闲卡检查 → 每颗：make_config_v2 写配置与申请 → 检查器写 preconditions → spawn 入口（写 `train/<run>/`、`formal_logs/<run>.out/.err`、`formal_tmp` 下 `pymp-*`）→ 第一步 → first1000 → STATUS；一颗完成 → 第三颗在空出的卡上起动。
F2 每行：进程、读、写、占哪块盘、失败时留下什么、能否重来。外加一行：真实切换后第一次只读探测（v5.3 的一轮或 `s11_hold_look`）。
F3 失败留下的东西：汇总写到一半留 `.part`（打包守护 `:29`，见已知缺陷）；make_frozen 失败留已写的 acceptance 并锁存 `blocked`；检查器拒绝留配置、申请、拒绝记录并锁存；入口失败留 run 目录与 `.INTERRUPTED_UNUSED.txt`，同一种子 6 小时内两次则 ALERT 不再重启。

## G 我不交给代理的

G1 一切发往 142 的读取（包括 ECC 字段确认）；G2 r3 两份脚本、包演练 v3 与链条 v3；G3 报告与结论。代理只写新文件、不改已有文件、不删除、不联网、不碰在跑的进程与日志。
