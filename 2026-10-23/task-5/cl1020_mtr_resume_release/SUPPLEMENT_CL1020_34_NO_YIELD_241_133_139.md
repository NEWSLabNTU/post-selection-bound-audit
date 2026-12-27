# 补充 CL1020-34：241、133、139 不再为其他用户让步；只留显存硬门，任务无缝衔接；241 GPU1 第一段的显存对策现在就定

Tier 2 - 判错的代价：卡在前一项退出时空着，别人的进程占进来，我们的下一项起不来；或者因显存不够在夜里干等。恢复途径：本件只改等待和接续的方式，不改任何科学判据、数值和登记的量 [C01]。
Action: run [C02]
写于 2026-12-12 17:39，科研（7）。本件发给两个会话，各读自己那一节：
- **甲节**：「Wayformer WOMD 缓存构建执行」（最近交付 `DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md`）[C03]；
- **乙节**：「MTR WOMD（241）」（CL829 执行，最近交付 `SUPP35_NOISE_REG_RECORD_20261212.md`）[C04]。
AutoBot WOMD 多对象那条线，改在补充 33 里，不在本件。

## 0 负责人 17:36 的决定（原话存档）

- 241、133、139 三台不再为其他用户让步 [C01]。
- 撤掉"等其他用户进程退出 / 等对方测试结束"之类的等待，只保留防爆显存的硬门 [C05]。
- 每张卡上的任务一项接一项无缝衔接，不留空档 [C06]。
- 显存不够下一项时，要提前定好对策 [C07]。
- 133 上 MTR 给 DenseTNT 08 让卡，是我们自己线之间的排序，照旧 [C08]。

共同规则：
- 门的判定只看空闲显存是否够下一项，加上我们自己的线之间的排序。不再看别人的进程在不在、在做什么。
- 轮询间隔不超过 60 秒。前一项退出后，下一项在两次读数（间隔不超过 60 秒）都满足门时立即起跑。
- 别人的进程照旧不碰，不用 sudo。

## 甲节：Wayformer WOMD（241 GPU1）

1. **不再改回"严格等卡空"。**
   - 负责人 15:54 那条裁定里说，共卡太慢时可以改回等卡空 [C09]。按 17:36 的决定，这一条不再用。
   - 卡规则仍是："我们自己的进程不在卡上，且空闲显存 ≥ 门槛"。
2. **显存对策：现在测，现在定，不等拟合退出。**
   - **问题：** 你 17:11 报告，另一位用户占 8,824 MiB，拟合退出后约剩 23,300 MiB，低于现门槛 27,536 MiB [N01]。
   - **测量。** 在 241 GPU0 上做一次，几分钟即可。它不读标签，结果写在临时目录，不进正式的 sets：
     - 程序：第一段的程序 `ref_xy30.py`，批 128，含最重的若干批；
     - 两种分配器：默认，和 `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`；
     - 每种都记：本进程的 nvidia-smi 占用峰值、`torch.cuda.max_memory_reserved()`；
     - 两种设置在同一批窗口上的输出，逐位比较。
     - GPU0 上多对象那条线若同时要用卡，先做这次测量，它很短。
   - **怎么用测量结果：**
     - **两种输出逐位相同：** 第一段改用 `expandable_segments` 起跑。新门槛 = 实测进程占用峰值 + 256，向上取整到 16 的倍数。
     - **输出不同：** 维持现在的设置和 27,536 的门槛，不用这个办法，报告我。
     - 第三种情况：用了 `expandable_segments` 也装不下 23,300。这一种我拿到测量数后当晚定，不等拟合退出。
   - **只能起跑一次。** 怎么保证由你定，必须满足：
     - 起新的等待程序之前，先把第一版等待程序（PID 260014）的放行文件 `RELEASE_P7_S06.json` 挪开 [C10]。它找不到放行文件就只会等，不会起跑 [C11]。
     - 新等待程序用另一个放行文件名，轮询不超过 15 秒。
     - r2 等待程序照旧闲着。
   - 新等待程序和新放行文件交给我审。测量结果、改动 diff、两份放行文件的摘要一起交回。
3. **后续各段照补充 32。** 那个等待程序在每段之前会重新检查卡规则，门槛按第一段实测的峰值来定。

## 乙节：MTR WOMD（133、139）

1. **把重试间隔缩短到 60 秒。**
   - 新队列遇到空闲显存不够时，每 300 秒才重试一次 [C12][C13]。改成不超过 60 秒。
   - 显存门 12,288 MiB 保留。133 上遇到 DenseTNT 进程就让卡，这一条照旧 [C08]。
   - 若程序里还有其他等别人退出或等别人测速的地方，一并撤掉，列出改了哪些行。
2. **133 跑完前四项后，立即接下一项。**
   - 上一份记录写的是：133 跑完前四项后，MTR 就没有下一项了。原因是本地盘不够，08 的 N2 0.01 m 和全部曲线都移到了 139 [C14]。
   - 请把 139 曲线段里还没开始的部分，在 133 上也接着领：
     - 两台按原子方式从同一张领段表领段，每段只算一次；
     - 133 的输出直接写到 133 上的 NAS 目录，不占本地盘 [C15]；
     - 先在 NAS 上实测一段的写入速度。若慢到拖慢前向，就报告我，不用这个办法。
3. **139 跑完全部段之前，报告预计结束时间。** 139 的下一项由我在那之前安排好。
4. 不删除文件，不动 08 证书，不读标签，不打分，照补充 35 [C04]。

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 241 | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
NOWRITE| 241 | /mnt/evo/thsxw/unitraj_av2_v1
WRITE  | 133 | /var/tmp/thsxw_mtr_womd*
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE  | 139 | /mnt/wd/thsxw
```

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1736_NO_YIELD.md | 4 | contains "241、133、139 三台服务器上不再为其他用户让步"
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 896d36d039faaf7c52d8f45928a47bef6b54905231437937b76ea3fb7cb39930
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | bf3b461465514b2c86ff31cff807c782c78377483d2d716b5e390b16c0e4acdb
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP35_NOISE_REG_RECORD_20261212.md | 6a44d46f957fef25eb02f0ed3fdc309331681e6f4ddd1a43cba45e70aebca898
C05 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1736_NO_YIELD.md | 5 | contains "只保留防爆显存的硬门"
C06 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1736_NO_YIELD.md | 6 | contains "无缝衔接"
C07 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1736_NO_YIELD.md | 7 | contains "请提前定好对策"
C08 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1736_NO_YIELD.md | 8 | contains "133 上 MTR 给 DenseTNT 08 让卡是我们自己线之间的排序"
C09 | line | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1554_241GPU1_SHARE.md | 5 | contains "241 GPU1 允许共卡"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06\WAITER_CONFIG_S06.json | 9 | contains "RELEASE_P7_S06.json"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 72 | contains "return None, 'no release file with sidecar'"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\reg_queue_r1.sh | 22 | contains "RETRY=${RQ_RETRY:-300}"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\reg_queue_r1.sh | 79 | contains "NOISE_DRIVER_GPU_LOW*) sleep"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP35_NOISE_REG_RECORD_20261212.md | 97 | contains "都移到 139"
C15 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_35_MTR_WOMD_NOISE_ARITH_AND_ORDER.md | 76 | contains "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205"
N01 | nocode | the 17:11 reading is the executor's message relayed by the owner; I did not read 241
```
