# 142 GPU0 要不要让出：MTR nuPlan 08 现在停和晚两小时停的差别

Tier 1 - 判错的代价是 08 白丢今天的训练，或暂停太久误了 12/29；恢复途径：本件只读，没有停任何东西。
Action: none

写于 2026-12-13 19:27，CL829 MTR nuPlan 执行会话。收件：负责人、科研（8）[N01]。

## 1 结论

- **建议：等第一轮跑完再停。** 08 现在没有任何检查点 [C01]，现在停要从头来。第一轮约 21:10 到 21:50 跑完 [N01]，跑完会自己存检查点；那时停，一批都不丢 [N01]。
- **入口程序自带“跑完这一轮就停”的做法** [C02]，不用发信号。需要负责人同意，最晚约 21:00 前放好请求文件 [N01]。
- **先问实验室同学一句：17 GB 够不够用。** 08 占 22.9 GB，这张卡共 40.4 GB [C03]。够用就不必停，只是两边都会慢 [N01]。

## 2 现在的进度（19:24:55）

- 第 1 轮，已跑 6543 批 [C04]，一轮 11029 批。从 15:59 算起跑了约 3.4 小时 [N01]。
- 检查点：0 个 [C01]。只在每轮结束时存，轮内不存 [C02]。
- 下一个检查点：约 21:10 到 21:50 [N01]。存好并抄到实验室盘约 1 分钟 [N01]。

## 3 三种做法

| 做法 | 丢多少训练 | GPU0 什么时候空 |
|---|---|---|
| 现在停 | 全部：6543 批，约 3.4 小时 [C04][N01] | 几分钟内 [N01] |
| **第一轮跑完再停（建议）** | 0 批 [N01] | 约 21:15 到 22:00 [N01] |
| 不停，和同学共用 | 0 批，但会变慢 [N01] | 有 17 GB 空着 [C03] |

## 4 能不能逐位一致地接着训

- 能，条件是从整轮检查点接，并且还在同一张卡、同样的 MIG 设置上 [N01]。
- 检查点里有模型、优化器、学习率、随机数状态（Python、NumPy、Torch、CUDA、取数）[C05]。数据顺序是固定文件，不靠随机数 [N01]。
- 今天 08 的 MIG 验收做过“中断后接着训”的对比：检查点没有任何字段不同 [C06]。那是短程测试，不是整轮 [N01]。
- **请同学不要改 GPU0 的 MIG 设置。** 08 绑定的就是现在这个 MIG 设备 [C03]；改了就要重新验收 [N01]。

## 5 具体怎么停、怎么恢复

**第一轮后停（已备好，没有放到 142）：**
1. 运行 `pause08\place_stop_after_epoch.sh` 一次 [C07]，它在 08 的控制目录里放一个请求文件 [N01]。
2. 第一轮结束、检查点存好后，训练自己退出，显存随进程释放 [C02]。轮末前反悔，把文件改名挪开就行 [N01]。
3. 请求文件在本机用入口自己的代码验过：对这次训练有效，换成别的编号会被拒绝 [C08]。

**现在就停：** 给 08 的训练进程 2694963 发一次普通结束信号 [N01]。冻结进程（SIGSTOP）不释放显存，不算让出 [N01]。

**停了以后不会有程序抢回 GPU0：** 08 的自动续跑只管两种显卡故障，遇到这种停法只记录、不重启 [N01]。07 等的是 GPU1，不受影响 [N01]。

**恢复：** 从第一轮检查点开一个新的续训编号 [N01]。生成续训配置的工具已有，但只为显卡故障演练过 [N01]。这次要改一处停因、在 CPU 上预演、由科研（8）放行，约 1 到 2 小时，可以在暂停期间做完 [N01]。所以现在没有可以直接照抄的恢复命令 [N01]。启动后还有约 30 分钟数据检查才开始训 [N01]。

“给实验室让卡”算不算登记里允许的“有证据的基础设施中断”，要科研（8）先定 [C09]。

## 6 对 12/20 和 12/29 的影响

- **12/20：** 不停也赶不上。按最近的速度，08 约 12-21 早上训完 [N01]。
- **12/29：** 停多久，08 就晚多久 [N01]。按旧的链路估计平移，08 训完到出结果要 3.4 到 7.6 天 [N01]。所以能停的时间，保守算只有约 1 天，乐观算约 5 天 [N01]。这是粗算，没有重跑估计 [N01]。
- 暂停时 Wayformer WOMD 08 少一个抢盘的 [N01]。

## 7 另外

第 12 个文件 08 是 06 的 1.93 倍 [C10]，CL1102 的预读启动条件已经成立 [N01]。没有启动：负责人还没答复，而且要不要停 08 还没定 [N01]。

```claims
C01 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_train08_20261213_192447.txt | regex ^\{"attempt": "cl829-mtr-nuplan-s20261008-a0001", "checkpoints": 0, .+"t": "2026-12-13T18:59:17\+08:00".+$ | exactly 1
C02 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_stop.py | 6 | contains "at the end of an epoch, after that epoch's checkpoint is saved"
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_gpu0_08_20261213_192553.txt | regex ^.+ 22942MiB / 40443MiB .+$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_ratio08_20261213_192454.txt | regex ^08 batches done 6543 epoch 1 06 rows read 11229 epoch of row 11029 2$ | exactly 1
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 34 | contains "'optimizer_states', 'lr_schedulers', 'epoch', 'global_step', 'cl89_rng'"
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_train08_20261213_192447.txt | f142d4e00f176a5a063b01d6804b998979c98f92cf39ca5c253f35a2c019f70a
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\place_stop_after_epoch.sh | 84eab03b63395bceeab906b3074f18cb3a54a1895a8158572e0aeca297941b06
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\test_stop_request_192634.txt | regex ^request read 207 bytes; problems for the running attempt: \[\]$ | exactly 1
C09 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\registration_s08.json | 3 | contains "有证据的基础设施中断"
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_ratio08_20261213_192454.txt | regex ^epoch 1 file 12 batches  5894- 6441: 08 1\.846 06 0\.957 ratio 1\.93  >= 1\.8$ | exactly 1
N01 | nocode | executor's own reading, arithmetic, estimate or proposal from the bound readings and code on the same page
```
