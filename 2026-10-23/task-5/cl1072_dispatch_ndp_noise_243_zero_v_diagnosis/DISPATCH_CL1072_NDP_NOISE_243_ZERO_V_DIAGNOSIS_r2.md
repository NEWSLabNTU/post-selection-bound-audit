# 派发 CL1072：243 NDPNet 噪声第一段零幅 V 核对失败的诊断（不重起噪声） [C01]

Tier 1 - 判错的代价是把失败归到错的原因上，随后的重起或改判据白做；恢复途径：诊断不读标签，产物都在新目录，可以重做 [N01]。
Action: run [C02]

写于 2026-12-13 11:24，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：243 的 Codex NDPNet 线，即写出 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\DELIVERY_CL1070_NDP07_FORMAL_LEDGER.md` 的会话 [C03]。
发出本件即为批准第 2 节的两步；噪声本身不重起 [N01]。
本件取代同目录没有后缀的初稿；初稿因一条行号标注错了一行被门拒绝，没有发出 [N01]。

## 0 现状和我的判断

- 你 11:17 的回报经负责人转来，没有文件：候选 11:11:41 起跑，11:11:52 开第一路，11:16:29 种子 06 零幅第 1 段的 V 核对在窗 637f20cafde22ff8、动作 D:1 报错，候选进程已退出，08 进程在，没有重起 [N01]。停下来报是对的 [C04]。
- V 核对比的是三样：首选序号、前 30 帧坐标的字节、分数的字节，一个字节不同就报错，报错里不带差多少 [C05]。所以现在不知道差的是哪一样、差多大、多少动作有差 [N01]。
- 入口每次只送一个样本进模型 [C06]。入口里我没有找到任何确定性开关；准备件自己写明：真实模型上的逐位一致此前没有被跑过，06 的零幅第一段就是第一次 [C07]。
- 登记的判据是逐位一致 [C08]。我不改它，也不在读数回来之前提议改它 [N01]。

三种解释，现有读数分不开 [N01]：
- 甲：NDPNet 在显卡上同一输入跑两次本来就不逐位相同（图算子的累加次序），与卡上有没有别人无关。
- 乙：同一条件下可以复现，但与原账本那一次的条件不同（卡上别的进程、库的算法选择、进程状态）。
- 丙：代码路径不同：零幅的 N2 走了平移副本这一支，或某类动作的构造与原账本入口不同。

## 1 要的性质

| 性质 | 它分开什么 | 这一项查不出问题的情形 |
|---|---|---|
| P1 已落盘的失败段与原账本逐动作的差：按动作类别（S0、D、O、R）各有多少行三样全同、多少行各样不同，坐标和分数的最大绝对差，首选序号不同的行数 | 丙对甲乙：差集中在某一类动作或差很大，指向丙；各类都有、量级在浮点尾数，指向甲或乙 | 只打印是否相同、不打印差值和类别 |
| P2 同一入口、同一命令行、同一批窗，再跑两次到两个新目录，两次之间互比，再各自与失败段、与原账本比 | 甲对乙：两次之间就不同是甲；两次相同而都与原账本不同是乙或丙 | 两次共用一个进程或一个输出目录 |
| P3 原账本当时的条件：06 正式账本是哪个入口文件（摘要）、哪一天、同卡当时有谁，账本元数据里的库版本；这次的库版本 | 乙里面是哪一种 | 只凭记忆写，不给出处 |

验收计划照常由你写：每个性质一行，脚本路径和摘要、通过的例子、一个单字段的反例，摘要在第一次运行之前记下 [N01]。P1、P2 的比较脚本要在本机用合成的两份小库先跑通，反例是改一个分数字节后能数出 1 行不同 [C09]。

## 2 你要做

第 1 步（243，CPU，不占显卡）：对种子 06 零幅第 1 段已落盘的三个库和原账本做 P1。只读方式打开，`CUDA_VISIBLE_DEVICES` 置空，不改、不删失败段的任何文件 [N01]。

第 2 步（243 GPU0，两次，各约五分钟）：
1. 命令行与等待程序起这一段时用的相同：同一解释器、同一入口文件、`--model ndpnet`、种子 20261006、同一检查点、同一 `--inputs`、同一 `--arms`、同一份窗表、`--device cuda:0`，配置里的环境变量照搬；只有 `--output` 换成新目录 [C10][C11]。
2. 新目录放在 `/home/thsxw/ndpnet_noise_CL1017_33_a01/diag_cl1072/run1` 和 `run2`，不得已存在 [N01]。
3. 每次起之前读一次 GPU0：空闲不足 6,380 MiB 就等，不算故障；08 进程不在而又没有合格的退出回执，停下来报 [C12][N01]。
4. 两次串行，不并行；不经过等待程序，不碰 `STARTED`，不碰后备等待程序，不碰 08，不碰别人的进程 [N01]。
5. 跑完在 CPU 上做 P2 的四组比较 [N01]。

第 3 步：P3，只读 [N01]。

不做的事 [N01]：不重起噪声；不改入口、核对程序、配置；不加确定性开关去试；不读标签；不删任何东西。噪声重起要我新的放行 [C13]。

## 3 停下来报的情形

- 第 2 步任一次入口非零退出：报日志尾和当时 GPU0 的进程表，不再跑第二次 [N01]。
- 第 1 步发现失败段的行键集合、元数据或行数与原账本对不上（不是数值差）：先报，第 2 步照做 [N01]。
- 我第 0 节的理由若有文件或读数与它矛盾 [N01]。

## 4 你要报的

1. P1 的分类计数表和最大差；最早 5 行不同的窗、动作、哪一样不同 [N01]。
2. P2 四组比较各自的同样一张表；两次运行的起止时刻、显存峰值、当时 GPU0 的进程表 [N01]。
3. P3 的出处和读数；243 上一共有几张卡 [N01]。
4. 你自己的判断是甲、乙、丙里的哪一个，以及哪一行读数支持 [N01]。
5. 失败时控制台的报错原文（`NDP_NOISE_STOP` 那一行和那一段的日志尾） [N01]。

第 1 步的结果出来就先报，不必等第 2 步 [N01]。报告过门时只因标注被拒，属工程问题：补标注、重过门、留下被拒回执并列出改动行；MISMATCH 仍然停 [N01]。检查纪律 `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C14]。

## 5 我读了什么

- 全文：零幅核对程序、准备件、配置的前段（种子、路径、环境变量、摘要表） [C05][C07][C10]。
- 部分：入口的 NDPNet 类和主流程的开关行；等待程序起段的那一节 [C02][C11]。
- 没有读：你的 SSH 原始记录、失败段的日志；243 我没有连 [N01]。

```access
READ   | pc  | T5\cl1072_dispatch_ndp_noise_243_zero_v_diagnosis
READ   | pc  | T5\cl1070_release_ndp_noise_243_cl1068_waiter
READ   | pc  | T5\cl1031_ndp_noise_wait_limit
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ   | 243 | /home/thsxw/ndpnet_noise_CL1017_33_a01
WRITE  | 243 | /home/thsxw/ndpnet_noise_CL1017_33_a01/diag_cl1072
```

SUPERSEDED-OK ssh_log.py 本线 243 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | sha | T5\cl1070_release_ndp_noise_243_cl1068_waiter\RELEASE_CL1070_NDP_NOISE_START_ON_FREE_MEMORY.md | 1800e7c8b64e00936f9c16a4fa0c2c2c783fe46e13c21393d1cd417585118043
C02 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\n0_ledger_r3_cl1017_33_candidate.py | 2104c2ad220ba3a43d172c8810939c160b9cb9f7125742f9b56b46f4b1ae15c1
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\DELIVERY_CL1070_NDP07_FORMAL_LEDGER.md | bd5c74cde32e85c2d94a90530fce3e422427c1a7ebb58a67c5d2274bf3c8d4b5
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PREP_CL1017_33_NDP_NOISE_243_20261212.md | 48 | contains "If zero fails, stop, retain the evidence and do not continue"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\CHECK_NDP_NOISE_ZERO_CL1017_33_CANDIDATE.py | 67 | contains "assert (top,xy,score)==(e_top,e_xy.tobytes(),e_score)"
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\n0_ledger_r3_cl1017_33_candidate.py | 409 | contains "one item per model call"
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PREP_CL1017_33_NDP_NOISE_243_20261212.md | 48 | contains "synthetics do not prove real bitwise parity"
C08 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致"
C09 | plan | CL1072.P1-one-score-byte
C10 | sha | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 156 | contains "--arms"
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 302 | contains "free-reserved>=model_peak+margin"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 230 | contains "start_token"
C14 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的判断、要求、停止条件与阅读说明
```
