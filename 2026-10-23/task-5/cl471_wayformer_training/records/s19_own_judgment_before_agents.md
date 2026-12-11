# CL565：派出代理之前封存的我自己的逐条判断

写于 2026-11-23（UTC+08:00），派出代理之前；时刻以 `records\s19_own_judgment_before_agents.time` 为准（同时写下）。
裁定：`cl565_cl471_r4_and_next_watch\RULING_CL471_R4_AND_NEXT_WATCH.md`（7ac604bc…）。

用处：Wayformer 三颗种子是论文第二个模型的复现依据。解除是不能原样重来的一步；告警是九天无人看管里唯一能叫醒人的机制。

## R 解除 r4、起动 r4（我自己做，不交代理）

- R1 解除 r4：`fresh_waiting` 的年龄要求改为 150–720 秒，不在未来；`waiting_v32` 里先做 grep（返回值不是 1 就拒绝），再判最后一行，最后用公共部分的 `quiet "$PID"`；开头打印 `LOOP_ERRORS <行数> last=[<最后一条原文>]`，只打印。
- R2 起动 r4：两条环境核对都改为读到文件尾的计数；`mkdir` 与属主权限失败改为 `START_NOT_STARTED`（rc 5），点名留下的日志与目录；文件头写明 `formal_tmp` 写不进时标准库的回退。
- R3 演练：包演练 v4。凡要在 v3.2 下解除的例，起动后等守护的真实条件行满 155 秒再发（不手写时间行），按序号分 4 份并行跑。出错循环单独一个驱动：替身 nvidia-smi 查询时挂住，守护每轮在条件行后约 60 秒记 loop error；在循环的各个时刻解除都必须被拒，并印出实测延迟（大于 140 秒即停）。
- R4 149/151 秒的边界用 PATH 里的 `date` 替身固定"现在"，保证可重复；其余年龄例用真实钟。
- R5 端到端 v5：起动之后等守护的条件行满 155 秒再解除，其余照 v4。

## W 探测 v5.3、观察 v5.4、告警 v3.1、演练 v4（交代理）

- W1 探测：`log_last_epoch` 取最后一个带时间的行；ECC 一次查两张卡，放在全部 v5.1 读数之后，超时取 min(20, 50 − 已用秒数)，不足 1 秒就记"跳过"；新增 `ecc_gpu1`、`restart_pending`、`third_started`、`alerted`（均从状态文件读）；v5.1 的计数一字不改。
- W2 观察 v5.4：钉住探测 v5.3 的 SHA，不符就拒绝起动；pid 文件与每一轮记下所送探测的摘要。
- W3 告警 v3.1：
  - `restart_overdue`：某 run 处于 restart_pending 超过 D_LAUNCH，每个 run 报一次；
  - `third_seed_overdue`：第一次看到某首批种子 finished 而 `third_started` 仍为否，超过 D_LAUNCH + 600 秒；
  - `no_run_left`（常驻）：守护在、已冻结、没有 running 的 run、没有待重启的 run、三颗没有全部完成，且第三颗已起过或没有完成的首批种子——再也不会有新 run；
  - 重复或较小序号：按日志中的行序报告，一行不丢（`--after` 按行序计；单写者时行序等于 seq）；同时印出该行自己的 seq；
  - 告警起动后第一个好读数没有 `server_epoch` 就报 `old_probe`（常驻）；
  - `state_stale` 的豁免窗口覆盖所有发射活动（首次发射、重启待发、第三颗待发），每个窗口由对应期限兜住；
  - ECC 两张卡任一 uncorrected 增长即报。
- W4 演练 v4：v3 的 163 项原样保留，因上述批准改动而必须改预期的，逐项列出原因；每个新增或改动的事件各一个会响、一个不该响的例，预期事先写定。
- W5 我不认为需要改 D_SUMS、D_FREEZE、D_FIRST_STEP、D_STALL、D_STATE 的值；新期限用已有的 D_LAUNCH 推出。

## T 计数表、步骤表、三条前提定稿（交代理）

- T1 照审读 DRAFTS-2 至 -18 改（DRAFTS-1 已被反驳，不改），并改成 r4 与新观察、新告警的名字与行为。
- T2 步骤表加一栏"哪个告警事件会叫醒人"，至少写这四种：守护进程自己没了（`daemon_gone`）；`/tmp3` 写满时守护无声退出（先 `tmp3_low`，退出后 `daemon_gone`）；相隔 6 小时以上的反复中断被无限重启（每次 `interruption`，第二个版本起 `second_run_version`；没有"次数过多"的专门事件）；受控停止被当作中断而从第 0 步重启（`interruption` 与 `run_started`；没有专门事件）。
- T3 切换之前加一行只读核对 `formal_tmp`、新根、新日志都不存在（脚本 `checks\s19_preswitch_look_142_v1.sh`）。
- T4 起动后第一次只读探测用探测 v5.3；`checks\s11_hold_look_142_v1.sh` 只用于切换之前。
