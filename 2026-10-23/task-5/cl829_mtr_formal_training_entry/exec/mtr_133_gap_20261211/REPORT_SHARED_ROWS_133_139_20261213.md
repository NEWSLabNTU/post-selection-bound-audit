# MTR WOMD 回报：133 没有空卡，已自动接上共用表，第一段曲线实测 23 分钟；80 行预计 12-14 14:32 到 17:51 算完

Tier 1 - 若写错，两台的排卡时刻会排错；恢复途径：按队列日志重新推算即可，队列和结果不受影响 [N01]。
Action: none

写于 2026-12-13 19:50，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：您 12-13 18:26 经 Leo 转来的四项要求 [N01]。

PC 到 133、139、241 从 18:27 断到 19:46，所以这份晚了。服务器上的队列不受影响，两次读数都只读 [N01]。

## 1 您要的两行原文和空间

- `2026-12-13T17:31:21+08:00 SQ_OWN_COMPUTED` [C01]
- `2026-12-13T17:31:26+08:00 SQ_CLAIMED 1 08 reg_n2_0p01m seg_0000_0750` [C02]
- 自有段算完到领到第一行只隔 5 秒，卡没有空 [C01][C02]。
- **133 的可用空间：** 本机盘 19,811,233,792 字节（约 19.8 GB）[C03]；NAS 18,070,096,642,048 字节（约 18.07 TB）[C04]。共用段直接写 NAS，不再占本机盘的大块空间 [N01]。

## 2 133 现在的进度（19:46）

- 共用表已领 10 行，算完 9 行，没领的还有 70 行 [C05]。领走的 10 行全是 133 领的 [C06]。
- 08 的 N2 0.01 m 八段全部算完，最后一段在 19:12:21 [C07][C29]。
- 现在在算 07 的 0.3 m 曲线第二段 [C08]：
  `2026-12-13T19:36:25+08:00 SQ_SEGMENT_START shared 07 amp1_0p3m seg_0750_1500 call 1 checks_running 1` [C08]
- 曲线开算前，07 的零幅 32 窗核对通过：11,603 个动作逐位相同，两个对照都按要求判出不同 [C09]。

## 3 第一段曲线的实际耗时，和 80 行的新结束时刻

- 第一段是 07 的 0.3 m，窗口 0 到 750。19:13:15 开始 [C10]，19:36:15 算完 [C11]，**共 23 分 0 秒**。循环本身 1,369.2 秒，每秒 625 行 [C12]。
- **80 行预计全部算完：12-14 14:32 到 17:51。** 中间那档是 15:50 到 16:11 [C13][C14][C15]。之前用的是 20:51 至 21:31 [C16]。

| 139 的速度（0.1 m，每秒行数） | 80 行全部算完 | 139 自有段算完 |
|---|---|---|
| 快（624） | 12-14 14:32 至 14:53 [C13] | 12-14 09:32 至 10:13 [C17] |
| 中（513） | 12-14 15:50 至 16:11 [C14] | 12-14 11:18 至 11:59 [C18] |
| 慢（393） | 12-14 17:30 至 17:51 [C15] | 12-14 14:20 至 15:01 [C19] |

- 133 的速度都已实测。范围宽只是因为 139 的速度要等它的证书算完、开算第一段后才测得到 [N01]。三档取自 139 以前四段的实测最快、平均和最慢 [N01]。
- 上界：139 一行都不领，133 独自算完其余曲线也只到 12-14 19:35 [C20]。
- 139 的第一段自有段一算完（约 12-14 02:00），我用实测速度再算一次，马上报 [N01]。

## 4 139 上 08 证书的进度（139 的钟 19:42，比 PC 慢约三分半）

- A 部分已到窗口 3065，累计 1,702,480 个动作，还剩 329,395 个，两部分合计 89.5 % [C21]。
- 每秒约 16.3 个动作，**预计 12-14 01:19 算完** [C22]，比之前估的 02:08 至 03:27 早 [C23]。
- 139 的队列还在等证书，没有领行 [C24]。证书的回读记录还没有，这是正常的 [N01]。

## 5 异常信号

- 133：`SQ_NAS_SLOW`、`SQ_SPACE_LOW`、`SQ_CLAIM_AGAIN` 以及停机、报告、重试类的行，**一行都没有** [C25]。139 同样没有 [C26]。
- 写 NAS 几乎不占卡：第一段曲线等写盘合计约 2 秒，门槛是循环的 5 %，约 68 秒 [C12]。
- 133 上没有我们的 DenseTNT 账本进程 [C27]。

**要留意的一处：139 的卡接续时余量不大。** 139 上还有两个别人的进程（17:18 的快照）[C30]。证书退出后空闲约 14,141 MiB，队列门槛是 12,288 MiB，只多 1,853 MiB [C28]。别人若再多占约 1.8 GB，139 会等卡，也就是留空 [N01]。现在没有发生。队列每 60 秒重试，不会报停，所以我让后台把“等卡”这一行也当异常报 [N01]。

## 6 接下来

- 后台从 20:14 起每 30 分钟读一次 133，每小时读一次 139。见到上面任何一种异常行就停下来报您 [N01]。PC 断网时看不到，网通后补 [N01]。
- 80 行算完后两台的卡就空了，最早约 12-14 14:30。之后排什么请您定 [N01]。
- 这次没有删除、没有发信号、没有改服务器上的任何文件，没有读标签，没有打分 [N01]。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 11 | contains "2026-12-13T17:31:21+08:00 SQ_OWN_COMPUTED"
C02 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 12 | contains "2026-12-13T17:31:26+08:00 SQ_CLAIMED 1 08 reg_n2_0p01m seg_0000_0750"
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | regex ^19811233792 1967317549056 /$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | regex ^18070096642048 113997365571584 /home/thsxw/labdrive_home$ | exactly 1
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_SHARE_02.txt | 15 | contains "CLAIMED by 133: 10, computed 9, rows not claimed 70"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_93_turn_1.txt | 6 | contains "CLAIM_TABLE 10 of 80, by 139 0, by 133 10"
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | regex SQ_COMPUTED shared 08 reg_n2_0p01m seg_ | exactly 8
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 43 | contains "2026-12-13T19:36:25+08:00 SQ_SEGMENT_START shared 07 amp1_0p3m seg_0750_1500 call 1 checks_running 1"
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | regex ^101:ZERO_N2_COMPLETE \{"actions": 11603, "all_windows_bitwise_equal": true, .*"controls_failed_as_required": true, .*"windows": 32, "windows_pass": 32\}$ | exactly 1
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 40 | contains "2026-12-13T19:13:15+08:00 SQ_SEGMENT_START shared 07 amp1_0p3m seg_0000_0750"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 41 | contains "2026-12-13T19:36:15+08:00 SQ_COMPUTED shared 07 amp1_0p3m seg_0000_0750 loop_seconds: 1369.24"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_SHARE_02.txt | 9 | contains "SHARED_ROW 07 amp1_0p3m seg_0000_0750 computed 12-13 19:36 loop_seconds 1369.2 rows 855724 rows_per_s 625.0 write_wait 0.0 write_drain 1.9"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_SHARE_02.txt | 22 | contains "RANGE 139 fast: all 80 rows computed 12-14 14:32 to 12-14 14:53"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_SHARE_02.txt | 23 | contains "RANGE 139 mean: all 80 rows computed 12-14 15:50 to 12-14 16:11"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_SHARE_02.txt | 24 | contains "RANGE 139 slow: all 80 rows computed 12-14 17:30 to 12-14 17:51"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_NOW_02.txt | 11 | contains "RANGE both dense_early registered noise 12-14 12:06 to 12-14 13:25; everything 12-14 20:51 to 12-14 21:31"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_SHARE_02.txt | 16 | contains "own work of 139 ends 12-14 09:32; all 80 rows"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_SHARE_02.txt | 18 | contains "own work of 139 ends 12-14 11:18; all 80 rows"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_SHARE_02.txt | 20 | contains "own work of 139 ends 12-14 14:20; all 80 rows"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SHARE_BOUNDS_01.txt | 1 | contains "ALONE_133 curve segments left 71, rows 53080556, speed 625.0 rows/s, end 12-14 19:35"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_05.txt | 2 | contains "A at 12-13 19:42 window 3065 actions 1702480 left 329395 all 89.5 %"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_05.txt | 4 | contains "rate 16.27 end 12-14 01:19"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_NOW_02.txt | 29 | contains "certificate part A ends 12-14 02:08 to 03:27"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_93_turn_1.txt | 4 | contains "2026-12-13T19:10:42+08:00 SQ_WAIT the seed-08 certificate part (running)"
C25 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | regex ^BAD_LINES 0$ | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_93_turn_1.txt | regex ^FLAGGED 0$ | exactly 1
C27 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | regex ^DENSE_OWN 0$ | exactly 1
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SHARE_BOUNDS_01.txt | 2 | contains "CARD_139 free now 7697 MiB, certificate process 6444 MiB, free without it 14141 MiB, gate 12288 MiB, margin 1853 MiB"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 35 | contains "2026-12-13T19:12:21+08:00 SQ_COMPUTED shared 08 reg_n2_0p01m seg_3000_3750"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_83_fetch_1_1.txt | 1209 | contains "MiB other"
N01 | nocode | 执行方对风险、恢复途径、外推与安排的判断；没有做的事的说明；断网与读取的范围
```
