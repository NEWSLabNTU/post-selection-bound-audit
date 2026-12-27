# 交付 CL1093：133 上模型源码摘要的一次只读重算

Tier 0 - 若写错，主读取绑定里“三颗同一条流程”这一句要重核；恢复：133 上没有写任何东西，重跑一次约一秒。

Action: read-only

时间：2026-12-13 14:34。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 放行 CL1093 [C01]；133 上的模型源码目录（只读一次）；本机的准备清单和 06 启动记录。没有占卡，没有打开库，没有读标签 [N01]。

## 1. 结论

- **S1、S2、S3 全过** [C02]。`sources/` 下清单记的 64 个文件，现在的摘要逐个等于 12-05 的准备清单，不缺 [C03][C04]。
- **06 开跑以后，这些文件没有被改写过。** 最晚的修改时间是 12-05 02:14:16 [C05]，06 开跑是 12-06 14:58:52 [C06]。07 在 12-07 21:15:13 开跑，08 在 12-13 01:42:57 开跑，都在这之后 [C07][C08]。
- 这证明的是磁盘上的文件没有变，不是进程加载了哪些文件的记录 [N02]。

## 2. 逐条结果

| 性质 | 观察到的 | 结果 |
|---|---|---|
| S1 摘要等于清单 | 64 个里不同的 0 个，缺的 0 个 | 过 [C03][C04] |
| S1 没有多出文件 | 清单收录的种类多出 0 个；别的种类 2 个，见下 | 过 [C09][C10] |
| S2 修改时间早于 06 开跑 | 晚于开跑的 0 个 | 过 [C11] |
| S3 零写入 | 脚本里会写文件的命令 0 行 | 过 [C12] |
| 清单里有摘要的环境文件 | 26 个里 26 个相同 | 过 [C13] |

**清单以外的两个文件。** 做清单的脚本只收六种后缀 [C14]，所以 `sources/` 里有两个文件清单没有记：

- `densetnt/formal/native/utils_cython.c` [C15]
- `densetnt/formal/native/build/temp.linux-x86_64-3.10/utils_cython.o` [C16]

它们是 12-05 在 133 上编译扩展时留下的中间文件 [C17]，运行时加载的是编译好的 `.so`，那个在清单里并且相同 [N02]。这两个文件会在，我在运行之前就写进了验收计划，并写明再多任何一个就判不过 [C18]。若你按字面把它们算作“多出”，S1 的这一半由你定 [N02]。

## 3. 另外核的三行（计划里先写明，不作为停下的条件）

| 行 | 为什么核 | 结果 |
|---|---|---|
| X1 inode 改变时间 | 换了内容、却保留旧修改时间，S2 看不出来 | 最晚 12-05 02:14:16，早于 06 开跑 [C19] |
| X2 文件夹修改时间 | 文件加进来又删掉，S1 看不出来 | 最晚 12-05 02:14:16，早于 06 开跑 [C20] |
| X3 账本用的 numpy 文件夹 | 清单没有这一项，只能看时间 | 1,406 个文件，最晚 12-05 16:22:45，早于 06 开跑 [C21] |

## 4. 绑定时可以怎么写

建议的句子：133 上 DenseTNT 的模型源码与 2026-12-05 的准备清单逐文件同摘要；这些文件在 2026-12-05 02:14:16 之后没有被改写过，早于三颗账本开跑 [N02]。

**这句话不覆盖的 [N02]：**

- torch 等库。清单只记了版本号，没有摘要；本件没有核。
- numpy 1.26.4 的文件夹。清单没有这一项；只有上面 X3 的时间。
- 入口文件夹。三颗各自的适配器摘要在回执里，08 那份的差异见 CL1092 的交付。

## 5. 怎么跑的

- 只跑了一次，14:33:23 [C22]，退出码 0。验收计划、脚本和核对程序的摘要在 14:33:15 记下 [C23]。
- 反例共 10 个，都只让对应的那一条不过：摘要改一位、多一个 `.py`、多一个 `.pyc`、少一个文件、时间晚 1 秒、内容换了但保留旧时间，等等 [C24]。
- 06 开跑时间取自 `dense06_terminal_sample\retry_r2\full_launch.txt` 第 1 行 [C06]。
- 没有自行修理的工程问题 [N01]。
- **一处范围说明：** 那 26 个环境文件在 `venv/` 下的 torch_cluster 和 torch_scatter 里。放行正文要求清单记了的环境摘要也比一次，但访问栏没有列 `venv/`。我按正文做了，只读了这两个文件夹里的 `.so` [N01]。它们是 NDPNet 用的，不影响 DenseTNT 的结论 [N02]。

## 6. 文件

- 原始输出：`n0_entry\records\cl1093_sources133_01.txt` [C25]
- 逐项核对输出：`sources_cl1093\outputs\CHECK_SOURCES_01.txt` [C26]
- 验收计划 [C18] 和它的摘要记录 [C23]
- 脚本 [C27] 和核对程序 [C28]

交付后停下。

```access
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/dense06_np1264
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages
READ   | pc  | T5\cl1093_gate_cl1092_return_and_sources_digest_133
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
```

```claims
C01 | sha | T5\cl1093_gate_cl1092_return_and_sources_digest_133\GATE_CL1093_CL1092_RETURN_AND_SOURCES_DIGEST_133.md | 7bd2da8dc5da1504fd19f465d8df8b62ced490b8e039d5e2b574b147763fad3b
C02 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^RESULT PASS$ | exactly 1
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS S1 digests equal to the manifest .* observed \[\]  | exactly 1
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS S1 files of the manifest that are missing .* observed \[\]  | exactly 1
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS S2 newest modification time of a file .* observed 2026-12-05T02:14:16\+08:00  | exactly 1
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.txt | 1 | contains "2026-12-06T14:58:52.859401+08:00"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_09_launch.txt | 7 | contains "2026-12-07T21:15:13.546395+08:00"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | 17 | contains "2026-12-13T01:42:57.787313+08:00"
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS S1 extra files of a recorded kind .* observed \[\]  | exactly 1
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS S1 extra files of other kinds, beyond the two build leftovers .* observed \[\]  | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS S2 files not older than the 06 launch .* observed \[\]  | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS S3 lines of the script that could write .* observed \[\]  | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS E1 environment digests in the manifest .* observed 26 .* expected 26$ | exactly 1
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\manifest.sh | 10 | contains "p.suffix in ['.py','.pyx','.yaml','.so','.pb','.sh']"
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^   densetnt/formal/native/utils_cython\.c 1275641 bytes 2026-12-05T02:14:13 | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^   densetnt/formal/native/build/temp\.linux-x86_64-3\.10/utils_cython\.o 2665120 bytes 2026-12-05T02:14:16 | exactly 1
C17 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\setup_compatible.txt | 193 | contains "creating build/temp.linux-x86_64-3.10"
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\ACCEPTANCE_PLAN_CL1093.md | 23a4b291976ba18c875cb75ba2bec44356642617a931967ec54d4137a1e2e434
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS X1 newest inode change time, files and folders .* observed 2026-12-05T02:14:16\+08:00  | exactly 1
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS X2 newest folder modification time .* observed 2026-12-05T02:14:16\+08:00  | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^PASS X3 numpy folder: newest modification and change time .* observed \[1406, .2026-12-05T16:22:45\+08:00., .2026-12-05T16:22:45\+08:00.\]  | exactly 1
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1093_sources133_01.txt | 7 | contains "NOW 2026-12-13T14:33:23+08:00"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\PLAN_DIGESTS_CL1093_01.txt | 5 | contains "2026-12-13T14:33:15+08:00"
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | regex ^CONTROL .* as required$ | exactly 10
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1093_sources133_01.txt | 4061b281727f92b518a5f9f9e5933d1e56e4d7bf382b3f8316dea6383b86f018
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\outputs\CHECK_SOURCES_01.txt | 89e140c7a7da641348db80616fd16fc4670930245574290b20efd8f133ca6d94
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\scripts\sources133_01.sh | 743ca4e67d4c7ac7a11d46ba1190bb729bb2907c5098e4f580448af738151d98
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\sources_cl1093\tools\check_sources.py | 8f524636c7b99601c046ad3d743dd97b7ac708e5967a5469c7cce1a306d81c98
N01 | nocode | 本会话这次的动作：133 上一次只读调用，其余在本机
N02 | nocode | 推断、局限与建议，依据写在同一条或相邻的条里
```
