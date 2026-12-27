# CL1182 回报一：8 行和零幅新程序都已起来；孪生外推晚于 21:06，08 的等待程序先不挂；241 的实测速度只有每秒 182 行

Tier 1 - 若写错，80 行和孪生的时刻会排错；恢复途径：再读一次日志，没有读标签 [N01]。
Action: none

写于 2026-12-14 13:43，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：CL1182 [C01]。没有读标签、没有打分、没有删文件、没有重算已算的行 [N01]。

## 1 照批准做完的

| 事 | 结果 |
|---|---|
| 139 占 8 行 | 13:19（139 的钟）占住，认领表 40 变 48 [C02] |
| 起跑前看多物体进程 | 没有 [C03] |
| 241 GPU0 起 8 行 | 13:23:53 起，第一行的本卡核对通过 [C04] |
| 新零幅程序装 241（06、08） | 装好，旧文件改名留着 [C05][C06] |
| 新零幅程序装 139、133 | 装好 [C07][C08] |
| 241 续跑 | 13:26 起，领到的仍是第 750 至 1500 段 [C09]；从第 761 号窗口接着算 [C10] |

`HOLD` 没有动 [N01]。

## 2 孪生的速度（续跑满 15 分钟，13:41 读）

| 时段 | 每秒动作 | 外推结束 |
|---|---|---|
| 13:09 至 13:23，8 行和零幅段起跑以前 | 5.52 | 20:00 [C11] |
| 13:27 以后 | 4.42 | 21:34 [C12] |
| 最近 10 分钟 | 4.64 | 21:11 [C13] |

- 两个外推都晚于 21:06，所以 08 的等待程序没有挂 [N01]。
- 都早于 03:00，所以 GPU1 的零幅实例不停 [N01]。

## 3 8 行的实测速度，和 80 行的新时刻

第一行前 100 窗每秒 182 行 [C14]，比我表里的 200 至 350 慢，同卡还有别人的 4 个进程 [C15]。按这个速度重新推算 [N01]：

| 133、139 每秒行数 | 搬 8 行 | 不搬 |
|---|---|---|
| 660、300 | 12-14 22:36 | 23:31 [C16] |
| 600、300 | 12-14 22:36 | 12-15 00:16 [C17] |

- 仍比不搬早，所以照跑。最后一个算完的会是 241 [N01]。
- 若 241 掉到每秒 150 行，会到 00:33，反而比不搬晚 [C18]。我隔 25 分钟读一次；真掉下来，报你，由你定要不要还回没开始的行 [N01]。
- 133、139 的孪生要等 80 行发完，所以你第 1 节里 21:26 这个起点要往后挪 [N01]。

## 4 补量（第 3 节）

程序写好了，PC 上跑通；人为加上的“受旁边一行影响”，它查得出 [N01]。它量 307 窗，每窗三种大小：S0 那批、照登记、128；2 个例外窗口查同批有效车辆总数 [N01]。孪生和 8 行都算完以后才起；启动脚本看到它们或零幅行在跑，就拒绝 [N01]。

## 5 文件

| 文件（`exec\` 下） | SHA-256 |
|---|---|
| `cl1172_pad\pad_s0.py`（补量程序，还没跑） | 76b0b783c59f5df92de4be2aeafe9d78be42f082bf84f2d8cd8dc062762280ed [C61] |
| `cl1182_run\send_s0.sh`（它的启动脚本，还没发） | ece8131fb86052eaa6b34d62703d54ecf538263323ea23aa917ea99b8820b461 [C62] |
| `cl1182_run\records\PLAN_R5_01.txt`（重算的时刻） | cebaafd60770df7a936cd1ee3489317c8058e2faa36fb55ebf12a429fae9c8f4 [C63] |

收货要的归属表、8 份核对回执，等 80 行算完一起交 [N01]。

```claims
C01 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\APPROVAL_CL1182_MTR_WOMD_ZERO_R2_AND_06_ROWS_TO_241.md | b927c38af614c65008a8a89f3c6a226f9786e80aa53d0dfccdf0becdb47ed554
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\RESERVE_139_01.txt | 4 | contains "RESERVED_ALL_EIGHT after: 48 claims"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\START_ROWS_01.txt | 1 | contains "MULTI 0"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\START_ROWS_01.txt | 14 | contains "ZQ_STEP_END hostcheck_06__amp3_3p0m__seg_0000_0750 rc 0 HOST_CHECK PASS"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\INSTALL_241_06.txt | 14 | contains "INSTALL_OK 241_06"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\INSTALL_241_08.txt | 14 | contains "INSTALL_OK 241_08"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\INSTALL_139.txt | 13 | contains "INSTALL_OK 139"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\INSTALL_133.txt | 13 | contains "INSTALL_OK 133"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\RESUME_241.txt | 7 | contains "ZQ_CLAIMED 1 zero 06 750 1500"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\LOOK_241_01.txt | 10 | contains "05:26:43"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\LOOK_241_01.txt | 3 | contains "5.52 per s, end then 12-14 20:00"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\LOOK_241_01.txt | 4 | contains "4.42 per s, end then 12-14 21:34"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\LOOK_241_01.txt | 5 | contains "4.64 per s, end then 12-14 21:11"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\LOOK_POS_01.txt | 3 | contains "05:42:07"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\LOOK_241_01.txt | 18 | contains "2026-12-14T13:41:55+0800"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\PLAN_R5_01.txt | 1 | contains "PLAN_R5 133 660 139 300 241 182 rows/s"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\PLAN_R5_01.txt | 3 | contains "PLAN_R5 133 600 139 300 241 182 rows/s"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\PLAN_R5_01.txt | 4 | contains "PLAN_R5 133 660 139 300 241 150 rows/s"
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\pad_s0.py | 76b0b783c59f5df92de4be2aeafe9d78be42f082bf84f2d8cd8dc062762280ed
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\send_s0.sh | ece8131fb86052eaa6b34d62703d54ecf538263323ea23aa917ea99b8820b461
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\PLAN_R5_01.txt | cebaafd60770df7a936cd1ee3489317c8058e2faa36fb55ebf12a429fae9c8f4
N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数得到的推断
```
