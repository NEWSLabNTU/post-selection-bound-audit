# CL722 nuPlan r4 提速候选

Tier 2 - 更快的续传、组装和读回会增加共享 I/O，保留原文件回执、源摘要、完成条件及互斥锁可用于核验和恢复。
Action: none

将后续批次的单路传输、组装和读回上限从 12 提为 32 MiB/s，并移除训练正常结束后的固定批间等待。沿用第三颗 Wayformer 正常完成检查、原始清单、两端锁、空间检查、逐文件 SHA-256、原分块和残留文件。第 0012 批按正在执行的入口完成。后续 8 批共 127,643,457,353 B，按三遍数据 I/O 计算，12 和 32 MiB/s 对应的纯 I/O 下限约为 8.45 和 3.17 小时，实际时间取决于磁盘、网络与校验开销。[C01][C02][C03][C04]

1. 放行后通过原 142 包装器执行阶段脚本，写入独立的 r4 接收器，复查现有恢复清单并保存 `142_stage_r4` 同次回执。[C05]
2. 在 r3 刚产出批次验收回执、仍在原程序的 120 秒批间等待时，按绑定启动记录核对并退出本机 r3 控制器。切换入口只接受最新验收回执 90 秒内的窗口，错过窗口则等待下一批验收。随后只读确认 142 上旧接收器已退出。[C06][C07]
3. 用 r4 启动器接续首个未验收批次。再次核对接收器、恢复清单和训练终态。所有 20 批均以逐文件摘要与实际落地路径交付。[C02][C03][C08]

已在本机检查 Python 和 PowerShell 语法、部署包内嵌源码以及恢复清单、互斥锁和正常结束判定的沿用。两版差异随候选保存。实际提速由接续后的速率和证书回执确认。[C02][C03][C04][C08]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl722_s11\SUPPLEMENT_12_CL722_R3_RELEASE.md | 8be987fec36cc2ad3b4d52a6311a07cfaa810126e4a8aa7c38e0da09c7200994
C02 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\relay_pc_r4.py | 71f63e3605429601e41b11014a8a4bab8c94ff33737e2d505ea7b51882864dd3
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\relay_receipt_142_r4.py | fabce2b24b5bf2fce7158df718a9c36f897c93e4f2b2443b269a382bceae0e93
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\r3_to_r4.diff | 43078eb3b2198769c275fe59d5326e246c67f9f18662a328d991f53fb3c647bc
C05 | exec | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\stage_relay_r4_142.sh | c081e38fda4c7eaae35b2a0bf0d66c1b69f7a4d1dd535060a309d8c343050319
C06 | exec | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\stop_r3_at_batch_boundary.ps1 | 5a33c05f17c4c203954c79140d81d3e6c1cc694e04d2dd86cebdaad11cbdc77e
C07 | exec | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\check_r3_quiet_142.sh | 62e634f4240daecaca5a2dfcdee7df1fb9fd081b0b12003b352d9ef0216fb2b4
C08 | exec | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\launch_relay_r4.ps1 | 820007bc67a56060176c11b1b6b3661c7879cbb25ad63125b134c80f373bb9d5
```
