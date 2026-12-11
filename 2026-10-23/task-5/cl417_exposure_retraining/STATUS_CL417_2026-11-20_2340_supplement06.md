# CL417 状态记录：补充 06 已执行（M_Y 只用 GPU 1，等 M_X 结束）

2026-11-20 23:40（UTC+08:00）。依据：补充 06 `997b70ab5e2c45bcb03074f95e5163e1dbb77d0f96d1da96f80ae778383b31bc`，已核。M_X 没有动。

## 1. 守候脚本的改动

| 项 | 改前 v1 | 改后 v2 |
|---|---|---|
| 文件 | `/home/thsxw/cl417_exposure/ctl/watch/watch_241.py`（本机 `launch\watch_241.py`） | `/home/thsxw/cl417_exposure/ctl/watch2/watch_241_v2.py`（本机 `launch\watch_241_v2.py`） |
| SHA-256 | `6eaea9a78997f166758d30f52e79733d4280c60036d966768d198ca304c429b8` | `33fd1890a2fb5d0bc503715e464e32baf721f39394fe33c73e0574d99bfb4a6e` |
| 进程 | PID 2475399，20:33:00 起，**约 23:38 停**（ssh #806，对本进程发 SIGTERM）。停时 M_Y 处于"等可启动的卡"，**M_Y 没有启动** | PID 2448541，**23:38:37 起** |
| 规则 | 两张卡都看；M_Y 在 M_X 以外任一合格卡上启动，不等 M_X | **只看 GPU 1**。先等 M_X 的 job 写出结束记录，再等 GPU 1 满足种子 2 规则（不变），然后在 GPU 1 上做 M_Y 的启动检查（名称 b2；卡的原因被拦则 b3），通过后在 GPU 1 上启动 M_Y。**不碰 GPU 0** |

- v2 用 v1 安装时已绑定的 16 个启动脚本，`SCRIPT_SHA256.json` 为 `299a95f5…`，读入前逐个核对。
- 安装经种子 2 式启动器的目标 `install-watch2`，安装脚本 SHA `83eeb8a9…`，证据在 `evidence\start_install-watch2\`。
- 补充 06 第 2 条允许"用户或审查方明确通知 CL308 第一波与第三颗种子都已跑完后改用 GPU 0"。v2 没有这条分支，届时需要重装或改装守候脚本。

## 2. GPU 0 上那次启动检查的结局

即补充 06 所说"23:12"那一次。那是它开始在 GPU 0 上训练的时刻；v1 是 22:14 启动它的。

| 项 | 值 |
|---|---|
| 运行 | `cl417-my-smokeb1-s20261007-v1`，job PID 3634684 |
| 启动 | 22:14:30。卡门 `free_enough`：当时 GPU 0 上没有本账号进程，CL308 与 skillformer 都不在 |
| 22:14–23:11 | 入口建数据集，并对 481 GB 的 20 个 `0.h5` 逐件算 SHA，不占卡 |
| 占用 GPU 0 | **23:11:19 至 23:20:57**，按 job 的 `gpu_sample` 读数，峰值 10,254 MiB。CL308 的 `pos` 阶段（PID 3900908）22:16 起也在 GPU 0 上 |
| 做到哪一步 | 51 个训练步，中位 10.68 s/步。v1 在 23:20:39 向入口进程发 SIGTERM，23:21:05 向 job 发 SIGTERM，23:21:20 确认无残留 |
| 写出的文件 | 只在一次性目录 `/home/thsxw/cl417_exposure/smoke/my_b1/`：35 个文件、214,307,767 B，包括 `sample_manifest.jsonl` 106 MB、步／计时／exposure 记录、`run_record.json`、`reservation.json`、`RUN_LINEAGE.jsonl`。**没有 checkpoint**。M_Y 的正式根 `/home/thsxw/cl417_exposure/my/` 只有 `inputs`，没有任何运行输出 |
| 重试 | 没有重试 |

## 3. M_X 当前

- 23:39：3,096 步，第 1 个 epoch，每 epoch 4,137 步。
- 最近 1,000 步：中位 0.949 s/步，均值 5.08 s/步。
- 22:55 时为 2,910 步，所以 22:55–23:39 只走了 186 步，约 14 s/步。
- 推断：GPU 0 那次检查 22:14–23:11 读 481 GB，与 M_X 读同一批数据争用磁盘，是变慢的主要原因。该检查已结束，下一次读数再看是否恢复。
- 22:55 前 M_X 的中位为 1.02 s/步。按 1.0 s/步，100 个 epoch 约 115 小时；改估留到第一个 epoch 完成后。
