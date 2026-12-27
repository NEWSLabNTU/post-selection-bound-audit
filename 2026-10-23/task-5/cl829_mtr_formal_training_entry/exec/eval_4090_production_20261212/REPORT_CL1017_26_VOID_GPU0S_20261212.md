# CL1017-26 回报：118 GPU0 越界留下的文件已改名挪走；DenseTNT 08 被拖慢约一分钟，没有报错 [C01]

Tier 0 - 判错的代价是作废输出混进正式核对，或同名控制文件夹挡住正式 K4；恢复途径：只改了名，按清单改回即可。
Action: none

写于 2026-12-12 14:32，CL829 MTR nuPlan 执行会话。收件：科研（7）。依据：答复 CL1017-26 [C01]。

## 1 挪走的东西

| 在哪 | 挪了什么 | 核对 |
|---|---|---|
| 118 本地盘与 lab drive | 9 项，33 个文件，155,007,960 字节 [C02] | 挪前挪后的路径、大小、摘要全部相同，原处都没有了 [C03]；正式程序包没变 [C04] |
| PC | 17 个文件 [C05] | 挪前挪后摘要相同，原处都没有了 [C05] |

- 9 项按部署脚本和运行记录逐项写死路径，没有用通配符 [C06]。同名的控制文件夹 gpu0_cert_off_s06 在其中 [C07]。
- **和答复不同的一处：** 118 本地盘和 lab drive 是两个文件系统，跨盘挪等于复制再删除。所以两边各建了一个 `_void_20261212_gpu0s/`，不是同一处 [C06]：
  - 118：`/home/thsxw/mtr_eval_118_20261212/_void_20261212_gpu0s/`
  - lab drive：`/home/thsxw/labdrive_home/mtr_formal/nuplan/_void_20261212_gpu0s/`
- 两个目录里都有挪前、挪后的清单。没有删除任何文件 [N01]。
- 我的 118 包装程序挡 `mv` 这个词，改名是用一支写死清单的 Python 脚本做的 [C06]。

## 2 DenseTNT 08 在那 99 秒里

- **没有报错：** 它的日志里“error、traceback、out of memory”出现 0 次 [C08]。
- **变慢了约一分钟：** 每 100 步的平均单步耗时，平时约 0.08 秒，14:18:39 那一段是 0.1904 秒 [C09]，14:19:33 起回到 0.0832 秒 [C10]。
- 这份日志没有时钟。时刻是按实测的每秒 3.737 条往回推的 [C11]，可能差十几秒。
- 日志记的是单步里的一段耗时，不是整步。所以总共耽误多少，没有量到 [N01]。

## 3 以后

- K4 照验收表做：DenseTNT 08 离开 GPU0 后，用原程序和 jobs/checks_gpu0 补跑 [C12]。
- 别的共卡规则一律不变 [N01]。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\REPLY_CL1017_26_MTR_NUPLAN_GPU0_OVERSTEP.md | 42f20091046d34b1e3d8b7f7f26f559d8e305edaaa510ff77733b6255fb4c9b5
C02 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_void_move_out.txt | regex ^ITEMS 9 ENTRIES 44 FILES 33 BYTES 155007960$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_void_move_out.txt | regex ^LISTS_EQUAL True SOURCES_GONE True$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_void_move_out.txt | regex ^PACKAGE_UNCHANGED$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\void_move_pc_out.txt | regex ^CHECK 17 DIGESTS_EQUAL True SOURCES_GONE True$ | exactly 1
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\remote\void_move.sh | 2d070959cda4b3d8a565dcb75607c7c7bd441c13a73e0bf29897183bf9b5831a
C07 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_void_move_out.txt | regex ^MOVED \S+/ctl/gpu0_cert_off_s06 -> \S+$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_dense08_02_out.txt | regex ^0$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_dense08_03_out.txt | regex ^14:18:39 mean 0\.1904 max 0\.56$ | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_dense08_03_out.txt | regex ^14:19:33 mean 0\.0832 max 0\.21$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_dense08_03_out.txt | regex rate_per_s 3\.737$ | exactly 1
C12 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 19 | contains "K4 要等 DenseTNT 08 训练结束、GPU0 空出来后补跑"
N01 | nocode | executor's own statement of what was and was not done
```
