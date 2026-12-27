# 补充 CL1017-33：NDPNet 0.1 m 噪声的臂、种子顺序与起跑条件，补齐后交正式放行包 [C01]

Tier 1 - 判错的代价是噪声臂或顺序不合登记，或 243 在 07 账本跑完后空着；恢复途径：本件只定内容，不授权起跑，正式起跑另有放行件 [N01]。
Action: run [C02]

写于 2026-12-12 15:36，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PREP_CL1017_32_NDP_NOISE_243_20261212.md` 的会话 [C01]。

## 0 我核过的

- 进度读数与原始输出一致 [C03][C04][C05]：
  - 07 账本：4,637 / 5,858 窗；
  - 08 账本：2,186 / 5,858 窗。
- 你的外推是 07 约 12-13 01:07 跑完，08 约 12-13 19:21 跑完。按两次读数，我重算的结果相同（外推）[N01]。

## 1 臂（照 WOMD 补充 04 第 9、10 项，不自己选）

- **搜索项：** 只用 δ = 0.1 m，即 N1:0.1 与 N1b:0.1 [C06]。
- **重测项：** N2 的两档 ε，即 N2:0.01 与 N2:0.1，都要做。第 1 步要比较 R(0.01) 与 R(0.1) [C07]。
- **零幅核对：** N2:0 与该种子原账本逐动作逐位一致（闸 V）。N1:0 与 N1b:0 照补充说明 01 的 R 门判 [C07]。
- **入口：** 用 N0 r3 入口的臂写法 [C08]。
- **不在本轮：** 大振幅曲线（0.3、1.0、3.0 m）。它们排在 0.1 m 全部完成之后，另发放行件 [C09]。顺序对照 O 不属于噪声，不在这里做 [N01]。

## 2 种子顺序与卡

- 顺序：06，07，08 [N01]。
- **起跑点放在 07 账本跑完、读回通过时（约 12-13 01:07，外推），不等 08 [N01]。** 这时 06 的噪声顶上 07 空出来的那一份，与 08 账本同卡。
- **08 是主线，噪声不能拖它：** 起跑后满一小时，测 08 账本的速度。低于 07、08 同卡时它自己速度的六成，噪声就在段边界停下，等 08 跑完再续。六成照负责人 12-07 定的同卡规则 [N01]。
- 07 的噪声在 06 之后；08 的噪声在 08 账本读回通过之后 [N01]。

## 3 你要做

1. **核 243 上 N0 的依赖**（只读）：
   - 场景描述文件、登记池、NDPNet 正式源码与依赖树，在 243 上的实际摘要；
   - 不用 N0 默认路径里别的服务器的卷 [C01]。
2. **交正式放行包，目标 12-12 23:00 前：**
   - 入口、配置、权重、输入、输出目录的完整摘要；
   - 第 1 节的臂与第 2 节的顺序；
   - 等待程序：07 读回通过、卡上只剩 08 账本、放行件到位，三条都满足才起；
   - 一小时速度检查；
   - 验收计划；
   - 空间预算。
   我把关后出放行件。
3. **06 的零幅核对**，在放行后的第一段里先做。不过就停，不续跑 [C07]。

## 4 不变

不读标签，不改 07、08 账本，不碰别人的进程。删除照补充 25 [C10]。

```access
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\*
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl428_womd_addendum04_freeze
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PREP_CL1017_32_NDP_NOISE_243_20261212.md | 5c131890886b2229afff57a01f1f1b5b125047d2717fe5f975fc3a3a4d40ec79
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 05657435c8ebc7aab1b301273521e0e5c9fb64d4713d2aaacbb65ea13c674061
C03 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6977_10.4.42.243\stdout.txt | regex NDP_LEDGER_PROGRESS windows=4637 actions=2629833 | exactly 1
C04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6977_10.4.42.243\stdout.txt | regex NDP_LEDGER_PROGRESS windows=2186 actions=1294228 | exactly 1
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6965_10.4.42.243\stdout.txt | regex windows=4526 actions=2584984 | exactly 1
C06 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 240 | contains "只用 δ = 0.1 m"
C07 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 351 | contains "assert product in ('main', 'N1', 'N1b', 'N2')"
C09 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "不代表三条大幅度曲线不做了"
C10 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_25_SERVER_DELETE_RULE.md | 9998a9f460b47f5cfc41ca4eb952062c3d807a6a52b35948ca4b326e9ab3b731
N01 | nocode | coordinator's pinning of arms, order and start condition
```
