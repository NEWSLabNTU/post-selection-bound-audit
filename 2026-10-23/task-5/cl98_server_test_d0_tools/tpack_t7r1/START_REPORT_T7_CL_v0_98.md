# CL v0.98 T7 等卡脱离执行（t7r1）：启动报告

**结果：作业已启动，启动 SSH 已结束。** 这只说明拿到了启动回执和启动后约 3 秒的存活观察，**不表示 T7 完成。** 作业此后的情况一概没读过：是否活过断开、在不在等卡、有没有开始运行，都不知道。

批准：`APPROVAL_NOTE_CL_v0_98_T7_start.md`（`095a2cb4d16cb4bb00827c6f41cfe592956aa3459074e3dfbb0455b8c2ae3e58`）。确认原文：`确认了，VPN连着，其他会话、闲置终端处理好了`。

证据：`evidence\t7\attempt_01\`。`stdout.jsonl` SHA-256 `fc56a1e35c5ab856af8e7aae5a06e8bdcf46aa2f16f5901a553595ba6988ea3f`。

## 1. 启动 SSH

| 项 | 值 |
|---|---|
| 次数 | 一次；退出码 0；stderr 0 字节；26 行全部可解析，末行是 `done` |
| 本机时钟 | 2026-11-01 19:04:21 至 19:04:28（约 7 s，上限 900 s） |
| 服务器时钟 | CST 19:00:22 起（比本机慢约 4 分钟，与已知情况相符） |
| 工具判定 | 退出码 0，`started: true`，`reached: start` |
| stdin | `fad74c52b2e2c3c4fcb3e06efe17611d8b91a54e9ecf3b93c1a939b7bd12f940` |
| 交付清单 | `8c2234b3a2e22f31ca3c3cfc181b9a40ebbad577703b546155fe9880ea3b53ac` |
| `run_t7.py` | `6bfa643f327e4f8a2ea7efe1a2f2e593d8ec1767b47bd271c65b5b5b8d705d48` |
| `job_t7.py`（部署回读相符） | `d32a1a32b76a87225ceea3a07012ce593d6a8f2d6a1f4fc0e1e04f9bf740e66c` |
| `remote_t7_start.py`（服务器身份行回报相同） | `b0625c6f4626d8ae649243bf667bbab20ac2dfb08b7f978e65b305a312d08c17` |

开工前 8 项 SHA 和 125 项清单都核过，全部相符。

## 2. 检查结果（全部通过）

| 检查 | 读数 |
|---|---|
| 身份 | `thsxw@newslab-server243`，boot `7658771b-7493-4a22-b3c4-0ed353b1a808` |
| 账本 | `status` 可读，无 ACTIVE，5 个身份未用 |
| 阶段 `autobot_training` | committed 833,351,680 B，reserved 0，fixed 0，上限 17,179,869,184 B |
| 预算 | 833,351,680 + HELD 1,073,741,824 + 本次 5,368,709,120 = **7,275,802,624 B**，低于上限 |
| 既有 HELD | 只有 `973eb53b…`（`autobot_h5`，1 GiB），计入预算，没有碰 |
| `KillUserProcesses` | running logind 回答 false；文件里没有显式值 |
| logind 文件 | `/etc/systemd/logind.conf`（`fb6d0ef8…`）、`unattended-upgrades-logind-maxdelay.conf`（`9da20647…`） |
| linger | `absent` |
| 输入 | `file_list.pkl` `49e20b58…`，38,063 个键；清单 `23369a88…`，记录 `777e5f64…` |
| 部署 | 15 个文件全部相符；部署目录和写域都是新建 |

预算公式是本次额外设置的保守限制，不是标准的阶段计费公式。这次的 HELD 是跨阶段加算。

## 3. 启动时目标卡

这是一次观测，不是运行的判据。

索引 0，总线 `00000000:01:00.0`，RTX 5090，compute mode Default，**已用 21,706 / 32,607 MiB**，没有 MPS。卡上有其他人的计算进程：

| PID | uid | 进程 | 显存 |
|---|---|---|---|
| 4135351 | 1000005 | `…/codec-study/envs/magicdrive/.venv/bin/python` | 6,534 MiB |
| 106940 | 1000072 | `…/envs/unidrivevla/bin/python` | 9,516 MiB |
| 107820 | 1000072 | CARLA（C+G） | 5,397 MiB |

**这张卡当时不空闲。** T7 只认路径 A，所以如果情况没变，作业的第一次检查应该进 `occupied_wait`，之后每 1,800 秒复查一次。这是从启动读数推出来的，作业的检查记录没有读过。

## 4. 作业身份

| 项 | 值 |
|---|---|
| PID | 186679 |
| start ticks | 700812159 |
| `lstart` | Sun Nov 1 19:00:23 2026 |
| cgroup | `0::/user.slice/user-1000090.slice/session-21682.scope` |
| 启动后约 3 秒 | 仍在运行 |
| 作业文件 | `75da9ff81cbe5c1aed9e30d420086a36b02e923f167759e792e47a526bc786c0` |
| 作业载荷 | `98ae1c7de8bdde04bb45916ec75af61c3642aa3dc10b2614f2b7715692f73154` |

**总时长检查：** 86,400 秒，从作业启动算起，含等卡，约到 CST 11-02 19:00。到限只是不再启动下一步，不是杀进程的硬墙钟限额：已经运行的子进程仍可能继续运行和写入，不能承诺届时服务器上已无作业。

**存活：** linger 为 `absent`，作业在 session scope 里。没有证据说明长时间等待后会怎样，这条路径在服务器上是第一次跑。

## 5. 现在的状态

- **作业：** 未知。
- **状态读取：** 未批准，也没有做。状态工具 `run_t7_status.py` `a1884ff85fa435a7878c3d4d18fa74d6cb44330d55c1d8021328de1c7b60faf9`，stdin `3e8b79a83e605aae2ef3f02a84577620f168a2efae67afa61587feb7fe4dfc7a`，批准行 `批准 CL v0.98：T7 状态读取`。
- **没有动的：** `x-*`、`w-t4-*`，r4w、r5w 部署，`973eb53b…`，其他人的进程。
- **没有做的：** 没有第二次 SSH，没有重试，没有发信号，没有清理。这个启动不能再执行。
- **不在范围内：** T8、正式训练。
