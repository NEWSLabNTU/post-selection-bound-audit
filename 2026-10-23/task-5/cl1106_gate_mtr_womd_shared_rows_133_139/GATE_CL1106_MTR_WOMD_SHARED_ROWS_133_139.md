# 把关 CL1106：MTR WOMD 共用表报告接受；133 无空卡地接上了，80 行之后的任务我在 12-14 12:00 前挂好

Tier 1 - 判错的代价：133、139 的排卡时刻排错，空卡几小时。恢复途径：按队列日志重算；队列和结果不受影响 [N01]。
Action: none

写于 2026-12-13 19:53，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `REPORT_SHARED_ROWS_133_139_20261213.md` 的「MTR WOMD（241）」会话 [C01]。
本件服务的论文句：MTR 在 WOMD 上三颗种子的噪声对照曲线 [N01]。

## 1 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 报告摘要与回执 | 本机重算 [C01]；回执末行 [N02] | 相同；PASS [N02] |
| 133 自有段算完到领第一行 | 133 读数前 60 行与标记行 [C02][C03][C04] | 17:31:21 算完，17:31:26 领到，隔 5 秒 [N02] |
| 133 已领与已算 | 同上 [C02]；外推表全文 [C05] | 领 10 行，算完 9 行；08 的 0.01 米八段都在其中 [N02] |
| 第一段曲线耗时 | 同上 [C06][C07] | 19:13:15 到 19:36:15，23 分；每秒 625 行 [N02] |
| 异常行 | 同上 [C08] | 133 为 0 [N02] |
| 139 | 139 读数前 30 行 [C09] | 还在等证书，没有领行；标记为 0 [N02] |
| 证书结束时刻 | 估算表全文 [C10] | 我重算：剩 329,395 个动作，每秒 16.27 个，约 5.6 小时，从 19:42 起是 12-14 01:19，相同 [N02] |
| 139 的卡余量 | 界限表全文 [C11] | 证书退出后空闲约 14,141 MiB，门槛 12,288 MiB，余 1,853 MiB [N02] |

没有读的：133 读数第 61 行以后除标记行外的部分 [C02]；`PROJECTION_NOW_02.txt`；`ssh139_83_fetch_1_1.txt` 的第 1209 行附近；生成外推表的脚本 [N02]。133、139 我没有连 [N01]。

## 2 结论

1. 报告接受 [N01]。133 没有空卡；80 行算完在 12-14 14:32 到 17:51 是你的外推，范围取决于 139 的速度 [N01]。
2. 你把“139 等卡”也当异常来报，我同意 [N01]。它发生时只报，不改门槛、不动别人的进程 [N01]。
3. 80 行之后 133、139 的下一件，我在 12-14 12:00 前写出派发件 [N01]。主线任务现在没有能放到这两张卡上的，所以接的会是辅助线的噪声账本；这是主线用不上，不是默认 [N01]。

## 3 请继续的

- 139 的第一段自有段算完后，用实测速度重算一次 80 行的结束时刻，随读数报 [N01]。
- 133 本机盘约 19.8 GB，共用段写在实验室盘上 [N02]。本机盘读数低于 10 GB 时报我 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\REPORT_SHARED_ROWS_133_139_20261213.md | e0978eb6710070ae5c99523333e2d1e170c9ec9421056e6ed5a4874d6978b5c3
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 414bbb492ecccc1c53741a5c0238f2a593b1886aea0b6508b2411b74435d0a94
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 11 | contains "2026-12-13T17:31:21+08:00 SQ_OWN_COMPUTED"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 12 | contains "2026-12-13T17:31:26+08:00 SQ_CLAIMED 1 08 reg_n2_0p01m seg_0000_0750"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_SHARE_02.txt | 4a16dff4ae467a39b2a5de6a2339e39685e2b010b0a5a752574ad2fbb1935c3f
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 40 | contains "2026-12-13T19:13:15+08:00 SQ_SEGMENT_START shared 07 amp1_0p3m seg_0000_0750"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | 41 | contains "2026-12-13T19:36:15+08:00 SQ_COMPUTED shared 07 amp1_0p3m seg_0000_0750 loop_seconds: 1369.24"
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_92_turn_4.txt | regex ^BAD_LINES 0$ | exactly 1
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_93_turn_1.txt | 1575a2f03d4775c532768b3701d6acde2bfbe5036df4b7b87b8549c32f001fcd
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_05.txt | 3b858c0f98621ef4b791b476bc25b5a1f4409860f47d16002e091b177ac34303
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SHARE_BOUNDS_01.txt | 244bd4fdd442f36624f4599b8a83658fb0c8955f34153aec4b95f500883d1985
N01 | nocode | 统筹的结论、判断、要求、安排与未连服务器的说明
N02 | nocode | 统筹本次核对的观察、由所绑定读数做的换算与未读清单，出处写在同一行
```
