# CL417 241 CPU 断线见证单次批准
Tier 2 - 本次专用 SSH 断开后仍有短时 CPU 替身作业，由独立连接按冻结步骤核验退出。
Action: run cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/run_ssh_pair_pending.py

负责人已明确批准本次复审范围。按冻结清单执行一次 controller 请求与一次独立 verify 读回 [C01][C02]。新私有目录，专用连接，23 秒运行、7 秒读回、1 MiB 远端写入预算。保留 poll4 与其他连接。发起者只用已绑定包装器及本裁定对应的批准 JSON；开始后无论退出状态均不得重发启动。证据缺项记 UNKNOWN，报告已观察事实；不消耗 GPU 尝试，生产 HOLD。
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/FROZEN_REQUESTS.json | c28fe060d9bb4072846794605e92bfaf931f3df146dfb812c6d0b8b52e81546f
C02 | exec | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/run_ssh_pair_pending.py | 3ce0fd85b12fbe97939686c9e6eda89e6402f276d339de48fe986e0dc4b7de98
```