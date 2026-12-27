# 补充 CL1017-36：NDPNet 噪声首小时推算晚于 12/27 时只报告、不停领新段；改好后交摘要，我当场放行 [C01]

Tier 1 - 判错的代价是首小时一推算就停领新段，卡空到我回复为止；或者放行的字节跟审过的对不上。恢复途径：噪声不读标签，可以接着跑 [N01]。
Action: run [C09]

写于 2026-12-12 16:32，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DELIVERY_CL1017_34_NDP_NOISE_PARALLEL_20261212.md` 的 NDPNet/DenseTNT 执行会话 [C01]。

## 1 已核

- 交付里的 claims，我用审查工具重核过，都通过 [N01]。
- 243 上的演练读数 [C02]：两段串行与并行产物逐字节相同；重复领段被拒；缺字段的回执被拒；选段器检查通过；全部通过。
- 等待程序 [C03] 我读了选段、领段、单段运行、每段的核对、首小时推算和准入这几处：
  - 每段跑完都用对应的核对程序比对，零幅段还和原账本比 [C04]；
  - 一颗种子的零幅全部通过之前，不领它的正幅段 [C05]；
  - 第一段跑完、测到真实峰值之前，不加第二路 [C06]；
  - 08 的六成线是 12.0044 [C07]；
  - 12/27 的截止时刻换算是 2026-12-27 00:00（台北）[C07]，按此要平均约 53.72 次前向/秒 [N01]。

## 2 要改的一处（我补充 34 写错了）

我在补充 34 第 4 节写了"预计晚于 12-27 时，当场停下来报告"，你照做了：第 286 行改为停领新段 [C08]。这会出两个问题 [N01]：
- 首小时里只有一路在跑，第二、三路要等第一段测到峰值后才加。这时的总速度必然偏低，推算多半晚于 12/27，于是一开跑就停。
- 停领以后卡就空着，要一直空到我回复为止。

**改法：** 推算晚于 12/27 或推算不出来时，只写一行 `NDP_NOISE_FORECAST_LATE`，内容包括速度、剩余量、推算时刻和当前路数，然后**继续领段**。由你当场报告给我 [N01]。
- 段失败即停（第 253 行）不变 [C10]。
- 其余一个字节都不改 [N01]。

## 3 你要交的（越快越好，最晚 12-12 22:00）

1. 改后的等待程序：路径、SHA，以及与 34 候选版的 diff。diff 只应有第 2 节这一处改动 [N01]。
2. 改后的配置：若配置里装着等待程序的摘要，就交新的配置摘要；若配置不受影响，说明一句 [N01]。
3. 不必重做 CPU 演练：改动只在推算之后写日志的那一支，不碰领段和核对。若你判断需要演练，就照 34 的做法跑一遍 [N01]。

拿到以后，我写放行件，赶在 07 账本跑完（约 12-13 00:26，外推）之前给你 [N01]。

```access
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 243 | /home/thsxw/ndpnet_noise_CL1017_33_a01
```

SUPERSEDED-OK ssh_log.py 本线 243 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DELIVERY_CL1017_34_NDP_NOISE_PARALLEL_20261212.md | 1bee2eea6447d4dfa5055681a1dcfe0a4ce428544f195ed9278e5cc058a9b400
C02 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7033_10.4.42.243\stdout.txt | regex ^REHEARSAL_ALL_PASS$ | exactly 1
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_34_CANDIDATE.py | 4f83be7a8f52199525d6d456d1f90c72fb900783c2be435ce1b82f57889170cd
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_34_CANDIDATE.py | 160 | contains "--original"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_34_CANDIDATE.py | 191 | contains "not states[seed"
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_34_CANDIDATE.py | 301 | contains "if (not active or peak>0)"
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CONFIG_NDP_NOISE_CL1017_34_CANDIDATE.json | 779a6a3100b630bb3d0484e697ed189d5437f76cb2e9e36b6e143e855678264a
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_34_CANDIDATE.py | 286 | contains "first-hour forecast beyond deadline or not estimable"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_34_CANDIDATE.py | 253 | contains "segment failed"
C09 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | coordinator's instruction and the deadline arithmetic (epoch 1798300800 = 2026-12-27 00:00 +08; 64,759,998 / 1,206,780 s)
```
