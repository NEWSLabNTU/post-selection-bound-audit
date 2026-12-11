# CL v0.98 T4–T6 等卡脱离执行：启动报告

**结果：作业已启动，启动 SSH 已结束。** 作业此后的情况一概不知：它是否活过断开、走了 A 还是 B、有没有开始运行，都没有读过。这不是任何运行的结果。

证据：`evidence\r4w\attempt_01\`。`stdout.jsonl` SHA-256 `6daf1ca5fb90195655e95a0d969db3d7a98ba1eb2a36678fa6deca3f003defa8`。

## 1. 启动 SSH

| 项 | 值 |
|---|---|
| 次数 | 一次；退出码 0；stderr 0 字节；26 行全部可解析，末行是 `done` |
| 本机时钟 | 2026-11-01 13:20:49 至 13:20:55（约 7 s，上限 900 s） |
| 服务器时钟 | CST 13:16:48 起 |
| 工具判定 | 退出码 0，`started: true` |
| stdin | `a165098de5312a5174722dd8e18c7a8be4233a3f3eee5005cce2d9999a137d97` |
| 交付清单 | `2346691e1521cc81354c1c2d7822492ab25aeb33cea73691a4689f4931b21e75` |
| `run_r4w.py` | `4b6e8fec2fc4295cba87f6d1bffc88bea8e878da157f0d44e69f167afd633c88` |
| `remote_r4w_start.py`（服务器身份行回报相同） | `13934cfbe0ae17b488ded10ea8616ebe180fc319972d1bb77ca6e6d6a7b9c9c4` |

## 2. 检查结果（全部通过）

| 检查 | 读数 |
|---|---|
| 身份 | `thsxw@newslab-server243`，uid 1000090，boot `7658771b-7493-4a22-b3c4-0ed353b1a808` |
| 账本 | `status` 可读，无 ACTIVE，新身份未用；阶段 committed 7,843,840 B，reserved 0，上限 17,179,869,184 B |
| 既有 HELD | `973eb53b…`（`autobot_h5` 阶段）仍在，没有碰 |
| `KillUserProcesses` | running logind 回答 `b false`；文件里没有显式值（`#KillUserProcesses=no` 是注释） |
| 读到的 logind 文件 | `/etc/systemd/logind.conf`（`fb6d0ef8…`）；drop-in 只有 `/usr/lib/systemd/logind.conf.d/unattended-upgrades-logind-maxdelay.conf`（`9da20647…`），不含 Kill 行 |
| 其他行 | `#KillOnlyUsers=`、`#KillExcludeUsers=root`、`#RemoveIPC=yes`，都是注释 |
| linger | `absent` |
| 输入 | `file_list.pkl` `49e20b58…`，38,063 个键，与 T3 相同 |
| 部署 | 15 个文件全部相符 |

**启动时目标卡（一次观测，不是这次运行的判据）：** 索引 0，总线 `00000000:01:00.0`，RTX 5090，UUID `GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb`，compute mode Default，14,480 / 32,607 MiB，没有 MPS。

| PID | uid | 程序 | 显存 |
|---|---|---|---|
| 3709432 | 1000072 | `/mnt/disk1/teacup1117/envs/minddrive/bin/python` | 7,312 MiB |
| 3749539 | 1000072 | `/mnt/disk1/teacup1117/carla/CARLA_0.9.15/CarlaUE4/Binaries/Linux/CarlaUE4-Linux-Shipping` | 6,915 MiB |

CARLA 的 PID 与 11:05 那次（3709701）不同，说明它重启过。

## 3. 作业身份

| 项 | 值 |
|---|---|
| PID | 3751655 |
| start ticks | 698750856 |
| `lstart` | Sun Nov 1 13:16:50 2026 |
| cgroup | `0::/user.slice/user-1000090.slice/session-21541.scope` |
| 启动后约 3 秒 | 仍在运行 |
| argv | `…/bin/python -B -I -S …/job_r4w.py …/job_payload.json 0712bd9e… …/job/job.json 45bc20f9…` |

**等待上限：** 86,400 秒从作业启动算起，约到 CST 11-02 13:16。

**一处小缺陷：** `argv_seen`（从 `/proc/<pid>/cmdline` 读）是空的。读取发生在子进程 exec 之前。argv 是工具传入的值，不是从进程读回的；`start_ticks` 不受影响。这不影响作业运行。

## 4. 第 12 项问题的更新

**新读到的：** 实际 `KillUserProcesses` 为 false，drop-in 也没有设置它，所以缺的第 1 项已补上。作业在 `session-21541.scope`，不在 `user@1000090.service` 下，所以 10-30 读到的 `user@` 上 `systemd-oomd` 设置不直接作用在这个单元上；上层 slice 的情况没有读。

**仍然没有证明：** 作业活过了这次 SSH 断开。这要状态读取才知道。`RemoveIPC` 是注释行，按文档默认值是 yes（这是我的记忆，实际值没有读）。

## 5. 现在的状态

- **作业：** 未知。
- **状态读取：** 未批准，也没有做。
- **没有做的：** 没有第二次 SSH，没有重试，没有发信号，没有清理。这个启动不能再执行：本机已有 attempt，服务器上目录也已存在。
- **不在范围内：** T7、T8、正式训练。
