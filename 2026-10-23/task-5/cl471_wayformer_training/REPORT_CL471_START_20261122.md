# REPORT_CL471_START_20261122：守护 v3.1 已起动，等数据；尚未开训

写于 2026-11-22 21:02（UTC+08:00，动笔前查时钟为 21:02:38）。依据：`cl508_cl471_s06_gate\GATE_CL471_S06_AND_RULINGS.md`（`b755f6cc…`，核对一致；用户发出即批准）。按报告 06 第 4.2 节执行，按核对纪律 v2 留证。

研究问题：第二个模型的三颗种子须在无人值守时用对数据与设置开训，跑满的种子不能被当成中断重训。

## 结论

1. **起动成功，只发了一次。** 21:01:43 守护 v3.1 在跑（pid 1176095），等 20 批齐（21:01:49 为 13/20）。没有训练进程，没有冻结。
2. **观察脚本 v4.1 在跑**，第一轮 21:02:00：`daemon=1`、`alerts=0`、`last=` 非空。
3. **9.1 的前提成立：** 142 上用的是本地预算后端（第 2 节）。
4. **需要注意：`/home` 下降远快于报警线的推导依据。** 20:37:13–20:54:42 从 346.2 降到 261.1 GB，平均 291.9 GB/h；推导用的最快值是 80.7 GB/h。随后 6.7 分钟为 70.8 GB/h。按前一速率，82 GB 报警后只剩约 16 分钟就写满（推断）。见第 6 节。

## 1 第 0 步两份输出

做了两遍（20:54 与发送前的 21:01），两遍都是 PROCEED（`records\s07_step0_judge.txt`、`records\s07_step0b_judge.txt`，各 18 项）。以下为发送前一遍。

`records\s07_step0b_verify.txt`：

```
CHECKED_AT 2026-11-22T21:01:21+08:00
OK   96416dbbefe5cd920d282b374400b7cb9865c77879733db660b7b18eaf6c347b remote/deploy_start_v3_1.sh
OK   d7f7a42ba83ef127caefa9f3ac8e303d918055a7503a8a70ef8afd27588a5489 remote/watch_launch_v4_1.sh
OK   6582177450b32e594d5060389fce508f3c8d8f7f110e8e184cbc1d28eae7305f remote/formal_daemon_v3_1.py
OK   bc5105365f8ade8e05abdd55576a9b4d905faf7dea6f4d1eb502789193e0d901 remote/launch_preconditions_v1.py
OK   c8e6460a98d3d9dd8c41d1b4416736adb1c232172477209402da3971df2718bb checks/s06_acceptance_compare_142_v2.sh
OK   03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d remote/ssh142.py
BYTES_AS_SUBMITTED
```

`records\s07_step0b_final_state.txt`：

```
0, 1 MiB
1, 1 MiB
compute processes: []
NOW 2026-11-22T21:01:24+08:00
formal_daemons 0
train_or_launch 0
repack_daemon 978136 3743419 
absent /tmp3/thsxw_wf/train
absent /tmp3/thsxw_wf/formal_logs
absent /home/thsxw/wf_train/tools/formal_daemon_v3_1.py
state_sha d1e5a613afe3a6af65b2753d17dfeffebb80b300762db8600cdae3af87ee4e8a
acceptance_sha 6afccd1c62bb0be031c5b5b73ce5f009eb35412d64a87624fb07e27e7070514c
AVAIL /home 253222785024
AVAIL /tmp3 3964264153088
OUR_HOME_ALL 9077313536
markers:
train-s02-batch-0012-wayformer-full.ok
train-s02-batch-0013-wayformer-full.ok
train-s02-batch-0014-wayformer-full.running

[ssh_log] #74 host=10.2.15.142 rc=0
```

另核：裁定表 8 个 SHA 全部相同，参照值从裁定文件读出（`records\s07_step0b_gate_table.txt`）。

## 2 预算后端（9.1 要求；`records\s07_step0b_backend.txt`，均为 142 上的文件）

| 证据 | 位置 | 内容 |
|---|---|---|
| 门控配置（`489c0f5b…`） | `/home/thsxw/wf_train/configs/gate2b_s1_pin.json:210-211` | `ledger_endpoint` 为 null |
| 同上 | `:216-219` | `local_budget`：下限 150 GB、配额 40 GiB |
| 生成器（`85eae8a7…`） | `/home/thsxw/wf_train/tools/make_config.py:52, 80` | 所有种类都写成同样两项 |
| 选择后端的代码（`98c38758…`） | `/home/thsxw/wf_train/entry/entry_budget.py:485-487` | 有 `local_budget` 即 `LocalBudgetBackend` |
| 收尾函数 | 同文件 `:199-201` | 只返回字典，不写文件 |
| 用已部署代码实取 | 只构造，不做 IO | `LocalBudgetBackend` |
| 门控运行的实际结算 | `/home/thsxw/wf_train/logs/gate2b_s1_pin.out:25` | `LOCAL_SETTLED` |

正式配置尚未生成。前提脚本会把这两项与门控配置逐项比较，不同即拒绝（`launch_preconditions_v1.py:229-278`；读码）。

## 3 起动的三项成功依据（`records\s07_step1_evidence.txt`；原始记录 `remote\ssh142_log\0076_10.2.15.142`）

| 项 | 结果 |
|---|---|
| 远端 rc | 0 |
| `STARTED` 行 | `STARTED pid=1176095 2026-11-22T21:01:43+08:00` |
| `request_sha256` | `96416dbbefe5cd920d282b374400b7cb9865c77879733db660b7b18eaf6c347b`，等于审定值 |

起动后只读核过（21:01:49，`records\s07_after_start_1.txt`）：

- 守护恰 1 个；命令行、cwd、fd 1 与 fd 2 都对。
- 放置的 3 个文件 SHA 与审定值相同。
- 0001 验收文件的事前 SHA 与原文已存进 `/tmp3/thsxw_wf/formal_logs`，都是 `6afccd1c…`。
- 守护首轮日志：`conditions A(lzf sums)=False B(gate1)=True`，没有错误行。

## 4 观察脚本第一轮（`records\s07_watcher_first_round.txt`）

```
2026-11-22T21:02:00+08:00 [launch] first1000=0 alerts=0 daemon=1 ok=13 sums=no home_avail=252625956864 tmp3_avail=3964264136704 last=2026-11-22T21:01:35+0800 conditions A(lzf sums)=False B(gate1)=True | lines home=82000000000 tmp3=789849018880 acked=,,
```

日志 `raw\watch_launch_v4_1.log`。退出会叫醒本会话，届时先运行 8.2 的比较脚本，再按第 4.2 节的表处理。

## 5 本机进程核对（第 3 节第 1 项；`records\s07_local_processes_after.txt`，21:02:04）

| 进程 | 结果 | 依据 |
|---|---|---|
| 观察脚本 v4.1 | **在跑** | 启动时记下的 Windows pid 31016 在 `tasklist` 中是 bash.exe；日志 0.1 分钟前刚写 |
| 中转循环 | **推断在跑，进程未能指认** | 有 bash.exe；它的日志 2.6 分钟前刚写（每轮间隔 10 分钟） |

`tasklist` 不列命令行，所以认不出哪个 bash.exe 是中转循环（21:02 时共 24 个）。观察脚本能认出，是因为这次启动时记了 pid。中转循环若静默死掉，这个核对最迟在日志超过 15 分钟未更新后的下一次状态回报时报 `NOT_CONFIRMED`；两次回报之间没有程序看它。

- **决定：** 照此每次状态回报都带上；中转循环下次因故重启时同样记 pid。不为记 pid 而重启它。
- **理由：** 已授权的只有 `tasklist`；日志心跳已能发现停止。
- **风险与改变决定的证据：** 两次回报之间是盲区；长时间的清单核对也可能被误报。若要自动发现，把它并入观察脚本 v5。
- **备选：** 用 WMI 读命令行。不选：不在授权内。

## 6 `/home` 报警线的依据已被新读数推翻（请审查方知悉）

读数与速率：`records\s07_home_rate_3.txt`。

- **决定：** 今晚不改线、不动守护。一旦报警（退出码 7）立即报告，请用户**立刻**联系在写的人，不要按"还有一小时"安排。
- **理由：** 按 291.9 GB/h 留 1 小时需要约 294 GB，高于现值，改线会马上报警而没有新信息；9.4 已裁定沿用 82 GB。
- **风险与改变决定的证据：** 若在数据到齐前写满，冻结会失败并锁住（报告 06 第 7 节第 10 行），不会开训，恢复要另行授权。若再出现一段 10 分钟以上、快于 170 GB/h 的下降，建议用户不等报警就联系：按 21:02 的 252.6 GB，这个速率会在约 1 小时内穿过 82 GB 线。
- **备选：** 现在就联系。不选：与 9.4 相反，且今晚已见过一次 67 GB 的回升。

## 7 多代理与本次意外

- 用户再次许可（`records\s07_orchestration_permission.txt`）。只用了 1 个只读代理，在发送前独立复核第 0 步：结论 GO，条件是发送前重做第 0 步，已照做。约 13.4 万子代理 token。它没有连服务器、没有文件写入工具调用。
- 该代理指出：第 0 步判定脚本按子串比 SHA，不按路径配对。它按路径人工核了 4 个，均相同。它自己的一次本地 grep 因 locale 报错，换 UTF-8 locale 后重跑，不涉及守卫。
- 20:53 有三次写脚本的调用被用户中断。随后核过三个文件都不存在，再新建。

## 8 破坏性命令扫描（纪律第 12 条）

范围：自 20:40:24（上次交付之后）至 21:02:38，主会话与全部代理记录共 12 份（`records\s07_scan_all.txt` 与各 `.detail.tsv`）。主会话 30 次调用、36 处命中：

- **删除、移动、停进程、覆盖已交付文件、改已有脚本：0。**
- 文件工具写入 11 次调用：3 次被中断、没有落盘，8 个新脚本。重定向 25 处，都带 noclobber。
- 代理的 4 处命中是只读搜索模式里的字样。
- 脚本内部的写入扫描看不到：起动脚本按审定内容新建 2 个目录与文件并启动守护；守护按设计更新自己的状态与日志；观察脚本追加自己的新日志。
- 补充 06 的 119 项清单与本次已记 SHA 的 8 个脚本重算均未变（`records\s07_delivered_unchanged.txt`、`records\s07_scripts_unchanged.txt`）。
- 21:02:38 之后只有本报告、报告核对、SHA 清单与会话记忆的追加。

## 9 接下来

- 142 上已完成 13/20 批，0014 在打包；0015–0020 待 CL447 产出。到齐时间沿用 18:05 的推断：11-23 08:00–13:00。
- 数据到齐且两卡空闲时，守护自动冻结、核前提、开训。两颗各过 1,000 步后交开训报告。
- 守护死亡、142 重启、任何 ALERT：不重启，只读取证后报告（9.3）。停训方法仍只是草案，不执行。
