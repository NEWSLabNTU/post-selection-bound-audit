# CL v0.98 T4–T6 等卡脱离执行（r5w）：启动报告

**结果：作业已启动，启动 SSH 已结束。** 作业此后的情况一概不知：是否活过断开、走了 A 还是 B、运行和比对结果，都没有读过。这不是任何运行的结果。

证据：`evidence\r5w\attempt_01\`。`stdout.jsonl` SHA-256 `c94d4da282907fed1edbde2c6df64ec540ba0c608fd045dba33d3304eb7b739b`。

## 1. 启动 SSH

| 项 | 值 |
|---|---|
| 次数 | 一次；退出码 0；stderr 0 字节；26 行全部可解析，末行是 `done` |
| 本机时钟 | 2026-11-01 15:13:07 至 15:13:15（约 7 s，上限 900 s） |
| 服务器时钟 | CST 15:09:08 起 |
| 工具判定 | 退出码 0，`started: true` |
| stdin | `a4868cd95a689f9c79dab16d5961a314127f4456c0e0375e4d0eed65ebd38110` |
| 交付清单 | `2aa8b9b7adfadc4ff3b70d6ab279a66f6ba8b4da6e5be9b3215612101682c63b` |
| `run_r5w.py` | `64cab81f3d2119b3d67ce861210011c32222825cabb5e614ef584d9d9de98522` |
| `remote_r5w_start.py`（服务器身份行回报相同） | `56a08f06dc3d3ac6c83ed3de12fca534d9e9e9f1f0710705e34b5b985e848c1c` |

## 2. 检查结果（全部通过）

| 检查 | 读数 |
|---|---|
| 身份 | `thsxw@newslab-server243`，boot `7658771b-7493-4a22-b3c4-0ed353b1a808` |
| 账本 | `status` 可读，无 ACTIVE，新身份未用；阶段 committed 181,440,512 B（与之前按结算值算的相同），reserved 0，上限 17,179,869,184 B |
| 既有 HELD | `973eb53b…` 仍在，没有碰 |
| `KillUserProcesses` | running logind 回答 false；文件里没有显式值 |
| logind 文件 | `/etc/systemd/logind.conf`（`fb6d0ef8…`）、`unattended-upgrades-logind-maxdelay.conf`（`9da20647…`），与第一次相同 |
| linger | `absent` |
| 输入 | `file_list.pkl` `49e20b58…`，38,063 个键 |
| 部署 | 15 个文件全部相符 |

**启动时目标卡（一次观测，不是运行的判据）：** 索引 0，总线 `00000000:01:00.0`，RTX 5090，compute mode Default，13,969 / 32,607 MiB，没有 MPS。卡上是 uid 1000072 的两个进程：PID 3709432（`minddrive/bin/python`，7,312 MiB）、PID 3749539（CARLA，6,405 MiB）。

## 3. 作业身份

| 项 | 值 |
|---|---|
| PID | 3427725 |
| start ticks | 699424771 |
| `lstart` | Sun Nov 1 15:09:09 2026 |
| cgroup | `0::/user.slice/user-1000090.slice/session-21589.scope` |
| 启动后约 3 秒 | 仍在运行 |
| argv（这次从 `/proc` 读回） | `…/bin/python -B -I -S …/job_r5w.py …/job_payload.json 8d574fef… …/job/job.json 43075625…` |

**等待上限：** 86,400 秒从作业启动算起，约到 CST 11-02 15:09。

**上次的小缺陷：** `argv_seen` 这次读到了。它取决于读取时子进程是否已 exec，是竞态，不是修好了。

## 4. 现在的状态

- **作业：** 未知。
- **状态读取：** 未批准，也没有做。r5w 的状态工具绑定 stdin `02bfc5727c293280d7c5d4d527975ed201dcc7f6785c88753fb63caa91f0e320`，`run_r5w_status.py` `6a82072c21ad608d43eb17c46996a6c0b422c9445893d9d8c654e87ce319d860`。
- **没有动的：** `w-t4-a`、`w-t4-b`、r4w 部署。这次没有读，也没有清理。
- **没有做的：** 没有第二次 SSH，没有重试，没有发信号。这个启动不能再执行。
- **不在范围内：** T7、T8、正式训练。
