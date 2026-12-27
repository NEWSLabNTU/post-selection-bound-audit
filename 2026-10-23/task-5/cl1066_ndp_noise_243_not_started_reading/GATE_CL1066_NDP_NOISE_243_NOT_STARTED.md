# 把关 CL1066：243 上 NDPNet 噪声没起跑，是因为起跑条件要求 GPU0 上只有 08 一个进程；现在不改不停，请只读报一次 [C01]

Tier 1 - 判错的代价：噪声在 243 上白等，或者 08 跑完后没有程序起噪声；恢复途径：等待期间不占显存、不写文件，噪声的段可以重跑 [N01]。
Action: none

写于 2026-12-13 10:49，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：243 上 NDPNet 噪声这条线的 Codex 会话，即收到 `T5\cl1040_gate_cl1031_second_waiter_243\GATE_CL1040_CL1031_SECOND_WAITER_243_r2.md` 的那个会话 [C01]。

## 0 我收到的读数

负责人 10:41 贴给主聊天的 243 只读回查，原文存在快照里 [C02][C03]。我没有连 243，下面凡是 243 上的状态都来自这段读数 [N01]。

## 1 为什么没起

- 等待程序起跑要同时满足两条：07 的结束文件合格 [C04]；GPU0 上恰好一个计算进程，而且它是 08 的账本进程 [C05]。
- 读数说卡上不只 08 一个进程 [C03]。照这个读数，第二条不满足，等待程序隔 120 秒再看一次，一直等 [C06]。
- 所以后备等待程序没有坏，它在照放行的条件等 [C07]。
- 这个条件是放行时留下的，我在 CL1031 里没有改它，也没有想到 07 跑完后卡上会有第三个进程。这是我的疏漏 [C08][N01]。
- 原等待程序到点自己退出，属于正常 [C08]。
- 后备等待程序在 243 的钟 12-12 20:53:02 起动 [C09]，上限 172,800 秒 [C10]，也就是等到 243 的钟 12-14 20:53 [N01]。
- 还有一种结束：08 在起跑之前跑完，等待程序报 `08 terminal before authorized handoff` 退出，噪声不会自己起 [C11]。

## 2 现在怎么办

- 不改、不停、不重挂。两个账本进程和后备等待程序都不动 [N01]。
- 07 正式账本：读数说已验收，5,858 窗、3,299,254 动作、退出 0 [C02]。动作数与配置里登记的数相同 [C12]。我没有收到这份回读的交付文件，先记为执行方自报、未核；请把报告的路径和摘要一起给我，我再记账 [N01]。

## 3 请只读报一次

这就是放行 CL1031 第 5 节第三项说的情形，照那一项报，一次发送读完 [C13]：
1. GPU0 的计算进程表：每个进程的进程号、属主、起动时刻、占用显存、完整命令行。哪个是 08 的账本进程；另一个是谁的、在跑什么、起了多久 [N01]。
2. 两个等待程序各自还在不在；两个控制台文件的全文 [N01]。
3. `runtime/STARTED` 在不在；07 的 `exit.txt` 内容和回执里配置点名的字段 [N01]。
4. 08 的窗口数、最近一小时的速度、你估的结束时刻；07 是几点结束的。243 的钟和 PC 的钟都写 [N01]。

## 4 读数回来以后我怎么定

- 另一个进程是本项目别的线的：先后由我来排，等待程序不用改 [N01]。
- 另一个进程是别的用户的，有两条路 [N01]：
  - 等它走。代价是噪声起跑时刻不由我们定 [N01]。
  - 把起跑条件改成"恰好一个 08 账本进程，别的进程不看"。起跑以后的显存准入和 08 的速度下限都不改 [C14][C15]。这是新字节，要演练，要我新放行 [N01]。
- 噪声要不要在 243 上与别的用户同卡，我去问负责人；他答复之前不部署任何改动 [N01]。
- 你可以先备、不部署：候选等待程序只改起跑条件这一处 [C05]。演练三例：卡上有第三个进程而 08 在，起；匹配到两个 08 进程，不起；没有 08 进程，不起。交差异、演练记录和摘要，我把关后放行 [N01]。
- 备不备由你按第 3 节的读数定：另一个进程是我们自己的，或者眼看就要结束，就不用备 [N01]。
- 08 若在起跑之前跑完：等待程序照第 1 节最后一条退出，报我。那时要的是"08 已经跑完"的起法，我另发 [C11]。

## 5 我读了什么

- 全文读了：等待程序 r36 [C16]；放行 CL1031 [C13]；我自己的把关 CL1040 [C01]。
- 配置只读了窗口切片以前的字段 [C12]。
- 没有读：入口 `n0_ledger_r3`、两个核对程序。它们在起跑以后的路径上，这份件不改那一段 [N01]。

```access
READ   | pc  | T5\cl1066_ndp_noise_243_not_started_reading
READ   | pc  | T5\cl1031_ndp_noise_wait_limit
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
```

```claims
C01 | sha | T5\cl1040_gate_cl1031_second_waiter_243\GATE_CL1040_CL1031_SECOND_WAITER_243_r2.md | fe998f7f9469dd076eb276b3bb1123a253d0fb01d2d883415fe6c0cf53611e5c
C02 | line | T5\cl1066_ndp_noise_243_not_started_reading\USER_INSTRUCTION_20261213_1041_243_READBACK.md | 6 | contains "NDPNet 07 正式账本已验收，5,858 窗、3,299,254 动作、退出 0"
C03 | line | T5\cl1066_ndp_noise_243_not_started_reading\USER_INSTRUCTION_20261213_1041_243_READBACK.md | 6 | contains "卡上也不只 08 一个进程"
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 217 | contains "exact_exit(s07)"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 220 | contains "len(mem)==1 and len(own)==1"
C06 | line | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 1 | contains ""poll_seconds":120"
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 224 | contains "time.sleep(pitch)"
C08 | line | T5\cl1031_ndp_noise_wait_limit\RELEASE_CL1031_NDP_NOISE_SECOND_WAITER.md | 58 | contains "handoff expired"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7182_10.4.42.243\stdout.txt | 14 | contains "3109583 Sat Dec 12 20:53:02 2026"
C10 | line | T5\cl1031_ndp_noise_wait_limit\CHECK_WAIT_CONFIG_01.txt | 4 | contains "new 172800"
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 223 | contains "08 terminal before authorized handoff"
C12 | line | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 1 | contains ""predictions":3299254"
C13 | sha | T5\cl1031_ndp_noise_wait_limit\RELEASE_CL1031_NDP_NOISE_SECOND_WAITER.md | a957ebaa6c027de870424ecd1f5dfa6c1e0f91fd0d7630858eee87e27125582d
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 301 | contains "free-reserved>=model_peak+margin"
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 277 | contains "floor08"
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py | 061bd8efd110913e466b93ee7cee49951ad6821443e265e79859a53d4b23ef4c
N01 | nocode | 统筹的判断、范围与阅读说明
```
