# 会消失的证据清单：MTR nuPlan 06 生产账本

写于 2026-12-12 16:04（台北），会话「科研（7）」。

| 谁要用 | 证据 | 由谁写 | 只在什么时候拿得到 | 用什么核 | 状态 |
|---|---|---|---|---|---|
| 设计 r10_r7 第 298 行：正式对证书的坐标线比较 | 两份完整账本 | `ledger_4090_r2.py supervise` 写到 lab drive，`out=.../ledgers_4090_20261212/prod_{formal,certificate}_s06` | 账本在，就随时可比 | `tools\compare_ledgers.py` | 运行会留下 |
| 同上：超线原因 | 06 双精度判别的输出，四组各五条判据全过 | 已存在 PC：`eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt`、`prod_diag64_read_11_out.txt` | 已存档 | `judge_float64_r2.py` | 已在 |
| 每份账本与哪一次放行、哪份作业对应 | `release/<job>.json`，含作业摘要与放行件摘要 | `make_prod_start_r2.py` 第 38 行写进启动脚本，再落到 118 的 `prod_r1/release/` | 启动时 | 启动脚本里的 `sha256sum -c` | 启动时一并写下 |
| 附录要披露的评估环境 | 卡型号与 UUID、批、严格开关、worker 数 | 作业 JSON：`gpu_uuid`、`batch`、`strict`、`workers` | 已在 | 无 | 已在 |
| 07、08 进生产前的 K5–K8 | 07、08 各自的核对 | 验收表第 20 行规定 | 训完以后 | `judge_checks.py` | 07、08 的事，不在本次 |

没有"拿不到"的一行。
