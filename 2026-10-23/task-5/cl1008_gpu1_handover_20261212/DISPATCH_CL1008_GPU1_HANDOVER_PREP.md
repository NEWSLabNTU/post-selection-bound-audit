# 派发 CL1008：142 GPU1 在 Wayformer WOMD 06 训完后的无缝交接（MTR 吞吐实测 r4 → Wayformer WOMD 08 读验 → 08 正式启动）；本件授权准备与替身演练，不授权挂起等待程序 [C04][C05][C06][C07]

Tier 2 - 判错的代价是 08 的训练在 GPU1 上按错的次序自己起跑、与 MTR 实测相撞，或 06 训完后 GPU1 空等到早上；恢复途径：本件不让任何东西在真实条件下起跑，等待程序挂起之前统筹先核交付并写 WALK 与 EVIDENCE，再由负责人转发放行 [N01]。
Action: run [C04][C05][C06][C07][C08]

写于 2026-12-11 13:47，会话「科研（6）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件两方：甲方是交付 `T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\REPORT_MTR_NUPLAN_CHAIN_ESTIMATE_20261211.md` 的会话「MTR nuPlan 执行会话」[C17]；乙方是交付 `T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\DIFF_WAYFORMER_WOMD_S08_VS_S07_20261211.md` 的会话「Wayformer WOMD 缓存构建执行」[C16]。

- 输入：第 2 节。写入位置：访问块。下游：统筹核两份交付，写 WALK 与 EVIDENCE，负责人放行后两方各自挂起等待程序。可能的花费：142 上的 CPU 与各自目录的少量磁盘；本件不占 GPU [N01]。
- 负责人 12-11 13:41 的原话：吞吐实测“可以，但是必须要先把准备工作做好，让06训完后无缝衔接，避免浪费时间” [C01]；08 在三个条件满足后不再问他直接启动“可以” [C02]；“都算进，我们必须在12/29之前完成所有需要在服务器进行的任务” [C03]。

## 0 第 0 步

核本件旁的 CLAIMS 文件以 `RESULT: PASS` 结尾，且记的是你收到的字节的摘要；否则停。对本件依据的每一条事实，若有文件或现场状态与它矛盾，指出并停下 [N01]。

## 1 为什么做

本件里不加说明的“06”“08”都指 Wayformer WOMD 的种子 20261006、20261008。06 估计在 12-12 凌晨训完（估计，非回执）。那时没有会话醒着：上一次 MTR 实测就是挂在会话内定时上、会话重启后丢掉的 [C17]。GPU1 之后依次是 08 训练和 MTR nuPlan 07 训练，08 每晚开一小时，MTR 07 的训完时刻就晚一小时。所以交接要由 142 上的等待程序完成，不靠会话 [N01]。

## 2 依据（各自用脚本核摘要，不符即停）

- MTR 实测启动脚本 `T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh` 26faf56347bfd4242d0cb643c0f32ad2d9aac0d4dfe52bad8fd512f7483bc5ff [C04]。它自己要求 GPU1 上没有计算进程 [C11]，GPU 段有 2670 秒的硬上限 [C10]，GPU 段结束后写 `launch_a1/t_release_unix` [C09]，随后还有一段不占 GPU 的回读。
- 06 只读核对脚本 `T5\cl992_wayformer_womd_training_package\DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh` c82ef1ec973cc62a03f2907d4088265d340e8e1a77ab51e13178c7c00ed5cfa5 [C07]。06 未结束时它打印 `WAIT_FINAL_RECEIPT` 并以 0 退出 [C12]；核对通过时打印 `P1_TERMINAL_CKPT_VERIFIED` [C13]。
- 08 读验脚本 `...\seed08_prep_20261211\set\execute_s08_readcheck_142.sh` b5b8dfa0b21eda21d02393f17e2acf43f1f6b9bf7880dbe02acadce6c4a26e64 [C05]；通过时打印 `READCHECK_CONTENT_PASS` [C19]。
- 08 启动脚本 `...\seed08_prep_20261211\set\launch_s08_formal_142.sh` fe639a570b16f61e30105df4fc80583e018f99724b260d7c43ed3ccd410cfc65 [C06]；08 状态脚本 `...\set\read_s08_formal_status_142.sh` 450b3fc01ccf8d35af36347a40cdd355a3d09de90fcebd2b21896b23568ea1b6 [C08]。
- 现场：12:29 的只读预检里 06 还没有结束记录 [C18]。
- 核对纪律 v4：`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd，自 `---` 一行到文末适用 [C15]。

以上五个脚本的字节都不改。等待程序是包在它们外面的一层，各方自己写 [N01]。

## 3 等待程序要满足的性质

每条性质由你方在验收计划里写一行：核对脚本与摘要、一个符合性质的情形、一个单点违反的情形，核对要能把后者判出来 [C21]。计划的摘要在第一次运行前记下 [N01]。

**甲方（MTR）等待程序**

| 编号 | 性质 | 它保护什么 | 单点违反的例子 |
|---|---|---|---|
| M1 | 三个条件同时成立才调用 launch_tp_a1.sh：Wayformer WOMD 06 的 `/tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1/runs/*/run_end_record.json` 存在（不是 MTR 自己的 06）；GPU1 上没有计算进程；乙方的 08 读验配置文件 `/tmp3/thsxw_wf/womd_v1/configs/womd-s20261008-v1-readcheck.json` 不存在 | 不与 06 的收尾或 08 相撞 | 任一条件不成立时仍然调用 [N01] |
| M2 | 轮询间隔不超过 20 秒；条件成立后立即调用 | 乙方只等 180 秒 | 条件成立后超过 60 秒才调用 [N01] |
| M3 | 调用的是原字节（调用前核摘要），不加参数、不改环境 | 实测的范围是已授权的 r4 | 字节不同仍然调用 [N01] |
| M4 | 12-13 00:00 之后不再调用，写一条放弃记录后退出 | 过期的等待程序不在几天后自己起跑 | 过了截止仍然调用 [N01] |
| M5 | 单实例；脱离会话运行；日志写在自己目录，不进 /dev/null | 会话断开不影响；事后可读 | 第二个实例也进入等待 [N01] |
| M6 | 对 launch_tp_a1.sh 至多调用一次；不论它通过、被自己的准入检查拒绝还是出错，等待程序都写一条记录后退出，不再调用 | 甲方不会在乙方开始读验之后才起跑 | 第一次调用非零后又调用一次 [N01] |

**乙方（Wayformer WOMD）等待程序**

| 编号 | 性质 | 它保护什么 | 单点违反的例子 |
|---|---|---|---|
| W1 | 反复运行 06 只读核对脚本，直到输出含 `P1_TERMINAL_CKPT_VERIFIED` [C13]；输出为 `WAIT_FINAL_RECEIPT` 时继续等 [C12]，不以退出码判；脚本非零退出则停链 | 负责人的条件之一是 06 核对通过 | 06 未结束或核对断言失败时进入下一步 [N01] |
| W2 | W1 通过且 GPU1 上没有计算进程之后，等甲方的 `/tmp3/thsxw_mtr_formal/throughput06_20261206/launch_a1` 出现，最多 180 秒；出现了就等到 `launch_a1/t_release_unix` 存在 [C09] 且 GPU1 上没有计算进程；180 秒内没出现就不再等甲方 | 让甲方先用 GPU1，又不被甲方的故障拖住 | 甲方 GPU 段还在跑时进入 W3；或 GPU1 上还有计算进程时进入 W3 [N01] |
| W3 | 运行 08 读验脚本原字节；退出 0 且输出含 `READCHECK_CONTENT_PASS` [C19] 才继续 | 负责人的条件之二 | 读验非零或缺该行时进入 W4 [N01] |
| W4 | 运行 08 启动脚本原字节；manifest 是否相符由它自己的断言判，非零即停 | 负责人的条件之三 | 启动脚本非零后还有后续动作 [N01] |
| W5 | 任一步停链时写停止记录（步名、退出码、时刻），不重试，不删任何东西，不改任何脚本 | 停下的现场可读；不把失败变成别的状态 | 停链后重试或清理 [N01] |
| W6 | W4 之后约 10 分钟运行一次 08 状态脚本，输出写入日志，然后等待程序退出 | 早上能直接读到开训与同种子 manifest 的结果 | — [N01] |
| W7 | 同 M5；另有截止：12-13 00:00 之后不再进入 W3 | 同 M4、M5 | 同 M4、M5 [N01] |

**两方共同**

- 状态用 nvidia-smi 查询与 /proc 读取。不向自己子进程以外的任何进程发信号，不碰 MIG 上的进程，不动别人的进程 [N01]。
- 等待程序与它的日志放在访问块所列的各自目录里 [N01]。
- 乙方不以 `CHAIN_DONE.json` 判断甲方是否让出 GPU1：它在不占 GPU 的回读之后才写 [C20]。

## 4 今天做什么（两方各自）

1. 写等待程序和验收计划。
2. 把等待程序放到 142 上自己的目录，在那里做替身演练：路径指向替身根，被调用的脚本换成按指定码退出并打印指定行的替身，GPU 查询换成读替身文件。演练不占 GPU，不触碰真实的 06、08 与实测目录。
3. 写好挂起命令与早晨回读脚本，不执行挂起。
4. 交回：等待程序与摘要、验收计划与其事前摘要记录、演练的原始输出、挂起命令、回读脚本。交回后停下。

请在今天 17:00 前交回。统筹当天核，写 WALK 与 EVIDENCE；负责人转发放行后再挂起 [N01]。

## 5 要防的做法

- 为了让某个核对通过而改核对或改等待程序的判据：不可以，停下报告 [N01]。
- 演练里把等待时间、轮询间隔写成与真实运行不同的常数而不留记录：不可以；需要缩短时用参数传入并记在演练输出里 [N01]。
- 环境与路径一类的工程问题：在上面的性质之内自己修，事后记一笔，不必回来问 [N01]。
- 看不懂的地方停下问，不猜 [N01]。

```access
READ   | pc  | T5\cl1008_gpu1_handover_20261212
READ   | pc  | T5\cl992_wayformer_womd_training_package
READ   | pc  | T5\cl829_mtr_formal_training_entry
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 142 | /tmp3/thsxw_mtr_formal
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1/launch
WRITE  | 142 | /tmp3/thsxw_mtr_formal/throughput06_20261206
```

```claims
C01 | ruling | T5\cl1008_gpu1_handover_20261212\OWNER_MESSAGE_2026-12-11_1341.txt | 7 | contains "可以，但是必须要先把准备工作做好，让06训完后无缝衔接，避免浪费时间"
C02 | ruling | T5\cl1008_gpu1_handover_20261212\OWNER_MESSAGE_2026-12-11_1341.txt | 5 | contains "可以"
C03 | ruling | T5\cl1008_gpu1_handover_20261212\OWNER_MESSAGE_2026-12-11_1341.txt | 9 | contains "都算进，我们必须在12/29之前完成所有需要在服务器进行的任务"
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 26faf56347bfd4242d0cb643c0f32ad2d9aac0d4dfe52bad8fd512f7483bc5ff
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\execute_s08_readcheck_142.sh | b5b8dfa0b21eda21d02393f17e2acf43f1f6b9bf7880dbe02acadce6c4a26e64
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\launch_s08_formal_142.sh | fe639a570b16f61e30105df4fc80583e018f99724b260d7c43ed3ccd410cfc65
C07 | exec | T5\cl992_wayformer_womd_training_package\DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh | c82ef1ec973cc62a03f2907d4088265d340e8e1a77ab51e13178c7c00ed5cfa5
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\read_s08_formal_status_142.sh | 450b3fc01ccf8d35af36347a40cdd355a3d09de90fcebd2b21896b23568ea1b6
C09 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 138 | contains "t_release_unix"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 117 | contains "HARD=2670"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 28 | contains "test -z "
C12 | line | T5\cl992_wayformer_womd_training_package\DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh | 17 | contains "WAIT_FINAL_RECEIPT"
C13 | line | T5\cl992_wayformer_womd_training_package\DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh | 30 | contains "P1_TERMINAL_CKPT_VERIFIED"
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\DIFF_WAYFORMER_WOMD_S08_VS_S07_20261211.md | 2bdadae90efca2362fcf09c05a08779d6bc0584dc700e6e7831d8242cd452e43
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\REPORT_MTR_NUPLAN_CHAIN_ESTIMATE_20261211.md | 80b1ef6b5f7163324021cd59122f6f0d5e07f9920cbaeda6132b633e8a601662
C18 | line | T5\cl471_wayformer_training\remote\ssh142_log\2586_10.2.15.142\stdout.txt | 22 | contains "S06_RUN_END_RECORD_ABSENT"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\execute_s08_readcheck_142.sh | 66 | contains "READCHECK_CONTENT_PASS"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 146 | contains "CHAIN_DONE.json"
C21 | plan | CL1008.M1-W7
N01 | nocode | dispatch for preparing and rehearsing two wait programs on 142; nothing is armed by this dispatch
```
