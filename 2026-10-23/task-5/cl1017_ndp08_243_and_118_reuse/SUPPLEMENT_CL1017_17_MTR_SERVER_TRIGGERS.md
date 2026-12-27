# 补充 CL1017-17：133、139 上的起跑触发搬到服务器的 tmux，不再靠本机轮询 [C01]

Tier 2 - 判错的代价是本机断网、黑屏或重启时，噪声、08 正式账本或 B 段迟迟起不来，或者同一段起两次；恢复途径：段计划与收据守住重复，不读标签，数值不变 [N01]。
Action: run tools/noise_launch_133_r4.sh [C02]

写于 2026-12-11 23:56，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP13_CORUN_RECORD_20261211.md` 的会话 [C01]（「MTR WOMD（241）」）。

## 1 为什么

- 负责人问：接续任务是否都靠本机轮询唤醒、是否该搬到服务器的 tmux 上 [C03]。
- 133 的噪声起跑，现在靠本机每 30 分钟只读一次 133 的进程表 [C04]；起噪声段用的是 `tools/noise_launch_133_r4.sh` [C02]。
- 139 与 133 之间不能直接 SSH，小文件经本机中转 [C05]。

## 2 搬到服务器上的四个触发

这四个都在各自主机的 tmux 里跑，条件与判法照补充 07、08、10、13、14、15，不变 [N01]：

1. **133：** 06 中段进程退出且两个标记都在 → 起噪声段 [C06]。
2. **133：** 08 终态核过 → 停新噪声段 → 起证书 B 段。判断依据用 133 能读到的 NAS 上 08 第 40 轮副本和张量回执 [C07]。
3. **139：** 07 证书读回验收、零幅测量通过 → 起噪声段 [C08]。
4. **139：** 08 终态核过 → 停新噪声段 → 08 正式账本 → 证书 A 段。08 的 NAS 副本若 139 读不到，这一步保留本机中转，但本机间隔改为 5 分钟 [N01]。

## 3 对 tmux 程序的要求

- 每个触发间隔不超过 5 分钟，有上限时间，有日志；SSH 断开不影响它；不碰别人的进程 [N01]。
- 同一段、同一账本不起两次：起之前原子地建一个只能建一次的锁 [N01]。
- 本机这边改为只读观察 [N01]。
- 段计划要两台共享：133 与 139 之间没有直连，所以放在两边都读得到的 NAS 上，领段用原子操作。做不到就各领固定的不重叠范围，由你事先写死 [N01]。

## 4 交付前演练（CPU，替身，不占卡）

每个触发都要演练两种情形 [N01]：

- 条件满足时，起一次；
- 下列情形不起，各列入你的验收计划 [C09]：
  - 条件缺一项；
  - 锁已存在。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP13_CORUN_RECORD_20261211.md | bdf769b827ac5a37d1f0173adad11549ada4443654760b6ca8001837f88b2121
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\noise_launch_133_r4.sh | 0475cbc651c4ae47c904dc50b22a86ffc502611a8dab7e4bf352a111056bf981
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_2353_SERVER_TMUX.md | 3 | contains "是否考虑换到服务器的tmux上面"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | 53 | contains "每 30 分钟只读一次进程表"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | 31 | contains "139 与 133 之间不能直接 SSH"
C06 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_08_MTR_133_START.md | 8ed097a2a0d0e16e909c3c1ab6a0f1c8c285105ec469dc59f02c2bea55f85fc8
C07 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_04_MTR08_TERMINAL_COPIES.md | 027114fb8768c074a2645c0f30d2bf7c38a5f0ea6cf0a8b6b092bc02471a1b8f
C08 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_14_MTR_139_NOISE.md | 694f0aa63d5cc824e4fb0e8d8d851547df458e31b98256c445fd55e923366f99
C09 | plan | S17.A4-mustfail
N01 | nocode | 统筹对 MTR 133、139 起跑触发搬到服务器的安排
```
