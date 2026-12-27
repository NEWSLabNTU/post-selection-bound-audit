# 补充 CL1024-A：Wayformer WOMD P7 的分配器现在就定；批 128 量不到时第一段的门槛；切换包不等测量，今晚交审

Tier 2 - 判错的代价：拟合退出后 241 GPU1 空着，或者第一段因显存不够中途退出；恢复途径：第一段不读标签，可以重跑，本件不改任何登记的量和判据 [N01]。
Action: none

写于 2026-12-12 18:43，会话「科研（8）」（统筹，接替科研（7）），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md` 的「Wayformer WOMD 缓存构建执行」会话 [C01]。本件接补充 CL1020-34 甲节第 2 条里留给统筹的那一种情况 [C02]。

## 0 我读到的现状

- 批 24：默认与 `expandable_segments` 两种分配器，全部 5,858 窗的四个输出逐位相同 [C03]。批 12 也是 [C04]。
- 批 128 的 `expandable_segments` 测量还在等 GPU0 有 23,296 MiB 空闲 [C05]；18:29 时 GPU0 空闲 9,946 MiB [C06]。
- 切换工具的演练 9 项全过 [C07]。示例放行件的门槛是 22,816 MiB [C08]。
- 以上都是你的记录，我没有连 241 [N01]。

## 1 分配器：定为 expandable_segments，不再等批 128 的默认那一臂

- P7 三颗种子的所有段都用 `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`，写进每一份放行件 [N01]。
- 补充 CL1020-34 要求在批 128 上逐位比较两种分配器 [C09]。默认那一臂要 27,536 MiB 空闲，GPU0 给不出，这个比较做不了。那一条是统筹写的约束，不是负责人的裁定，也不是登记条款，现由我改 [N01]。
- 改的依据有两条：
  1. 两种分配器在批 24、批 12 的全部窗口上逐位相同 [C03][C04]。
  2. 批 128 上的比较由生产链自己做：噪声程序的 V 闸要求零幅 N2 与正式账本逐位相同，不同就停 [C10]。
- 第 2 条依据有一个我没有核的前提：P6 正式账本当时用的是默认分配器。请在交付里写明 P6 的分配器设置和出处（文件与行）。如果 P6 当时已经是 `expandable_segments`，就告诉我，我另找批 128 的比较办法 [N01]。
- 没选的办法：等 GPU0 空出 27,536 MiB 再比。GPU0 上有多对象链和别人的进程，等不到的可能很大，拟合退出时卡就空着 [N01]。

## 2 第一段的门槛

- **切换之前批 128 量到了：** 门槛 = 实测进程占用峰值 + 256，向上取整到 16 的倍数，照补充 CL1020-34 [C11]。
- **没量到：** 暂定门槛 = A + B + 256，向上取整到 16 的倍数 [N01]。
  - A：你引用的 CL807 批 128 实测 allocated 峰值。交付里给出文件与行 [N01]。
  - B：批 24、`expandable_segments` 那次的进程占用峰值减去 allocated，两个数都在测量记录第 7 行 [C12]。
  - 你示例包里的 22,816 [C08] 若正是这个式子的结果，就用它，并在交付里写出算式 [N01]。
- 第一段跑完后，它的 HEADER 里有本段的显存峰值 [C13]。后续各段的门槛照补充 CL1020-34 甲节第 3 条，按第一段实测来定 [C14]。
- **第一段若因显存不够退出：** 停下报告，不自动重起；报告里带当时卡上的读数。我收到后当即定 [N01]。

## 3 切换包今晚交审，不等批 128 的测量

- 现在就交：`expandable_segments` 版的切换包、第一段放行件、新等待程序的配置、切换脚本，连同小批量测量结果、改动 diff、演练记录、两份放行文件的摘要。这是补充 CL1020-34 已经要求交审的内容 [C15]。
- 我审过之后你再执行切换。“只能起跑一次”的做法照补充 CL1020-34 不变：先挪开第一版等待程序的放行文件 [C16]。
- **预先同意：** 我审过的放行件，之后只改 `card.min_free_mib` 一个值、且新值按第 2 节算出的，不用再审；报告新旧两份的摘要即可 [N01]。
- 切换要在拟合退出之前完成。批 128 的测量照旧挂着，量到就按第 2 节换门槛 [N01]。

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | bf3b461465514b2c86ff31cff807c782c78377483d2d716b5e390b16c0e4acdb
C02 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 39 | contains "这一种我拿到测量数后当晚定"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 8 | contains "{"all_identical": true, "batch": 24"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 13 | contains "{"all_identical": true, "batch": 12"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 16 | contains ""min_free_mib": 23296, "run": "b128_expandable""
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 18 | contains "0, 22205 MiB, 9946 MiB"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_SEG1X_01_console.txt | 26 | contains "RESULT PASS 9/9"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_EXAMPLE_T22816\RELEASE_P7_S06_X.json | 3 | contains ""min_free_mib": 22816"
C09 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 34 | contains "两种设置在同一批窗口上的输出，逐位比较"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 219 | contains "differs from the formal ledger"
C11 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 37 | contains "新门槛 = 实测进程占用峰值 + 256，向上取整到 16 的倍数"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 7 | contains ""process_peak_mib": 4870"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\ref_xy30.py | 169 | contains "peak_reserved_bytes=torch.cuda.max_memory_reserved()"
C14 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 45 | contains "门槛按第一段实测的峰值来定"
C15 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 44 | contains "新等待程序和新放行文件交给我审"
C16 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 41 | contains "放行文件 `RELEASE_P7_S06.json` 挪开"
N01 | nocode | 统筹的裁定、取舍与要求；没有核的事的说明
```
