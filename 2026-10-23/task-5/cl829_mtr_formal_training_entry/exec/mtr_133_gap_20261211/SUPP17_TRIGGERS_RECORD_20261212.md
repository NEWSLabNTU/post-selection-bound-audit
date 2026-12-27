# CL1017-17 交付：133、139 上四个起跑触发已全部在服务器 tmux 里运行

Tier 2 - 若写错，08 训完后 B 段、08 正式账本或噪声段会在错误条件下起跑或不起跑，损失一段卡时；恢复途径：触发只起一次、有锁、有日志，可停在窗口边界后按记录续跑 [N01]。
Action: none

写于 2026-12-12 01:06，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（7）。

## 0 结论

四个触发都已在各自服务器的 tmux 里运行。本机只剩只读观察。

| 触发 | 主机 | tmux | 程序 | 锁 | 间隔 / 上限 | 演练 | 现状 |
|---|---|---|---|---|---|---|---|
| 1 | 133 | cl1017_t133 / trig1 | trig133_noise_r1.sh [C02] | locks/noise_start | 120 s / 14 h | 8 例全过 [C08] | 00:07:38 起，等 06 中段进程退出 [C09] |
| 3 | 139 | cl1017_t139 / trig3r2 | trig139_noise_r2.sh [C03] | locks/noise_start_r2 | 60 s / 8 h | 9 例全过 [C12] | 00:32:51 零幅通过 [C13]，噪声段 seg_0000_0750 在跑 [C15] |
| 4 | 139 | cl1017_t139 / trig4 | trig_s08_r3.sh [C04] | locks/s08_start | 60 s / 36 h | 10 例全过 [C17] | 00:57:12 起，等 08 第 40 轮副本 [C18][C19] |
| 2 | 133 | cl1017_t133 / trig2 | trig_s08_r3.sh [C04] | locks/s08_start、certB_start | 60 s / 36 h | 10 例全过 [C21] | 01:02:35 起，等 08 第 40 轮副本 [C22] |

表中服务器上的时刻都是该机时钟。139 的时钟比本机慢约 3.4 分钟。

## 1 收件核对

- 补充 17 的 SHA-256 与派发一致 [C01]。回执 PASS，flags 0。
- 验收计划 r3 [C05]，在第一次演练前登记了摘要。

## 2 第 0 步：与文件或现场不符之处

1. **139 上已有一个等待器。** 12-11 23:54 起的 setsid 等待器按自己的停新段规则退出，由触发 3 接替；标记文件改名留存，没有删除。
2. **139 写不了 NAS。** 139 以只读方式挂载 NAS，所以不能在 NAS 上原子领段。按补充 17 第 3 节的退路，改用事先写死、互不重叠的范围：
   - 139 领前 4 段，按升序；
   - 133 领后 4 段，按降序；
   - 两台共用同一份段计划 7d99e314 [C14]。
3. **派发的 Action 行写的是 noise_launch_133_r4.sh。** 现用的是按补充 10 改过的 r5，差异记在 DIFF_NOISE_LAUNCH_R4_R5.txt。触发 1 调用的是 r5。
4. **A、B 两段的协调是单向的。** 原因同第 2 条，只有 133 能写 NAS。
   - B 段把事件追加到 NAS 上的事件文件，A 段只读。
   - B 段在第一小时后写出下界，之后每小时按实测速度再平衡；下界只升不降。
   - A 只算到下界以下，所以两段既无重叠也无空洞。B 停下时，以它实际算到的最低窗为界，余下全归 A。

## 3 139 零幅第一次被拒及修正

- **经过：** 触发 3 r1 于 00:09:40 条件满足。零幅进程 11 s 后以退出码 1 结束，报 `Path or digest differs from binding` [C10][C11]。没有起噪声。
- **原因：** 训练入口包的 `bound()` 要求解析后的路径等于原路径。139 噪声目录里的 `shared` 是指向 07 运行目录的符号链接，不满足这一条。
- **修正：**
  - 符号链接改名为 `shared.symlink_retired_20261212` 留存；
  - 07 的 `shared` 整体复制成真目录：1801 个文件，逐个比对 SHA-256，清单相同；
  - 代码字节没有改；
  - 触发 3 r2 换用新锁和新的零幅输出名，r1 的锁和空的 `zero_n2_01` 原样保留。
- **结果：** r2 演练里新增一例"shared 仍是符号链接则不起跑"，也通过 [C12]。零幅 11,603 个动作全部逐位相同，对照项按要求失败 [C13]。
- **对 08 的影响：** 08 的模板改为先解析 `s07` 再用。两台都用 CPU 预检验证过：解析后的路径通过，未解析的被 `bound()` 拒绝（验收计划 P8-1）[C16][C20]。

## 4 触发 2、4 安装时我方工具的两处缺陷（已修，均在改动服务器前被拦下）

1. **预检 r2 没填运行身份。** 两台的预检都报 `run config is not the seed-06 a0016 attempt` [C23][C24]。原因是模板里的 `RUN_IDENTITY` 还是占位符。预检 r3 补上了，按 a0003 填 [C06]。
2. **负载清单的行格式。** 清单是在本机用 Git Bash 生成的，每行写成 `<摘要> *<文件名>`。安装脚本 r1、r2 都只认两个空格的格式，所以在 139 上两次停在负载核对 [C25][C26]。两次都在 `set -e` 下停在第一步，服务器上什么都没改。r3 两种格式都认，先在本机试过两种格式。r3 两个脚本 [C29][C30] 的摘要在发送前登记 [C27][C28]。

## 5 08 训完后会自动发生什么（推断，按脚本）

- 两台的触发 2、4 每分钟看一次 NAS。条件是：恰好一份第 40 轮张量回执，对应的副本存在，并且两次检查之间文件名和大小不变 [C31]。
- 139 能直接读 NAS 上的 08 副本和回执：P8-1 就是用 NAS 上第 28 轮的副本跑通的 [C16]。所以不需要本机中转。
- 条件满足后，两台都先用回执核对检查点身份，不对就什么都不动。核对通过后：
  1. 让本机的噪声停新段，跑着的段停在窗口边界；
  2. 取锁，复制副本并比对摘要；
  3. 填好运行文件，接着起跑：139 先跑 08 正式账本，再跑证书 A 段；133 先核根分区空间（补充 10），再跑证书 B 段。
- 08 a0003 在 00:18:47 处于第 29 轮。第 40 轮副本约在 12-12 中午前后出现（推断，按 12-11 晚的步速）。

## 6 网络

- 00:39 起，10.4.42.133、139、241 的 22 端口都连不上。
- 00:43–00:45 按规则重连了一次：WiFi 断开 60 s 后再连，然后连两个 VPN。
- 00:51:48 恢复。服务器上的触发都在 tmux 里，不依赖本机。

## 7 没做完或没验证的

- 触发 2、4 起跑之后的整条链，只在 CPU 上验证过：T8 演练 [C17][C21]、P8-1 [C16][C20]。真实 GPU 上的 08 正式账本和 A、B 段还没跑过。
- 133 上的 06 中段还在跑：本机观察器最后一次读到是 00:09:27（133 时钟）[C09]。00:39 那次读取因断网失败。
- 本机还有两个只读观察器：08 轮次读数（241）和 06 中段读数（133），各 30 分钟一次。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_17_MTR_SERVER_TRIGGERS.md | 17f6d206564573ed05ff5879421677b01826316e74e6bbf0e3a5065a168e171a
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\trig133_noise_r1.sh | f3553e11835817c3a305ae57038213963b9d4fe23c80d116d38d96a7fba99b75
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\trig139_noise_r2.sh | 7479cc380b73775620de5631b89a848028ef3a3b6318ce2800aa1c3e6aff9fd9
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\trig_s08_r3.sh | 07699035395027d4970019409ffdaff9c586a437b813578ff52d4dbc45479e82
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\ACCEPTANCE_PLAN_SUPP17_r3.md | a9ed0dd69e495eaab8e41bb2594a5b0bcfdd58690c5b7aacdd2c244b8bc49d3e
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\s08_r2\preflight_s08_r3.py | 5423b7ee172f527931c833dba08594c2ae685c123c3094e2637fddb7392a266b
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_21_read_install_stdout.txt | regex ^CASE [A-H] PASS | exactly 8
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\WATCH_133_MIDDLE_LOG.txt | 4 | contains "2026-12-12T00:09:27+08:00"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_13_zero_fail_stdout.txt | 9 | contains "TRIG3_ZERO_EXIT 1"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_13_zero_fail_stdout.txt | 29 | contains "Path or digest differs from binding"
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_14_fix_trig3r2_stdout.txt | regex ^CASE [A-K] PASS | exactly 9
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_16_t3r2_stdout.txt | 8 | contains ""actions": 11603, "all_windows_bitwise_equal": true, "argmax_probs_flips_total": 0, "controls_failed_as_required": true"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_16_t3r2_stdout.txt | 12 | contains "plan 7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_16_t3r2_stdout.txt | 14 | contains "NOISE_SEGMENT_START seg_0000_0750 range 0 750 host 139"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_20_pf3_r3_stdout.txt | 27 | contains "P8-1 resolved PASS"
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_20_pf3_r3_stdout.txt | regex ^T8 [A-S] PASS \(stage job\)$ | exactly 10
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_20_pf3_r3_stdout.txt | 44 | contains "2026-12-12T00:57:12+08:00 TRIG_S08_START host 139"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_20_pf3_r3_stdout.txt | 43 | contains "1: trig4 (1 panes)"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_25_pf3_r3_stdout.txt | 28 | contains "P8-1 unresolved refused as required PASS"
C21 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_25_pf3_r3_stdout.txt | regex ^T8 [A-S] PASS \(stage job\)$ | exactly 10
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_25_pf3_r3_stdout.txt | 44 | contains "2026-12-12T01:02:35+08:00 TRIG_S08_START host 133"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_17_stage8_r2_stdout.txt | 54 | contains "run config is not the seed-06 a0016 attempt"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_24_stage8_r2_stdout.txt | 54 | contains "run config is not the seed-06 a0016 attempt"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_18_pf3_stdout.txt | 11 | contains "trig_s08_r3.sh: FAILED open or read"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_19_pf3_r2_stdout.txt | 11 | contains "trig_s08_r3.sh: FAILED open or read"
C27 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PRE_RUN_SHA_20261211.txt | regex ^2026-12-12 00:59:43 pf3_start_trig8_139_r3\.sh 48f3f898821fc9513eb09774c92e71666798e43a533bcb2f047b65991508fbf7 \(before first send | exactly 1
C28 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PRE_RUN_SHA_20261211.txt | regex ^2026-12-12 00:59:43 pf3_start_trig8_133_r3\.sh deac38f3b6486ceda5b31cbbadffd8e33601e761585b6eba536c5cb2db8c4f01 \(before first send | exactly 1
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\pf3_start_trig8_139_r3.sh | 48f3f898821fc9513eb09774c92e71666798e43a533bcb2f047b65991508fbf7
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\pf3_start_trig8_133_r3.sh | deac38f3b6486ceda5b31cbbadffd8e33601e761585b6eba536c5cb2db8c4f01
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\trig_s08_r3.sh | 5 | contains "its replica present, replica name and size unchanged"
N01 | nocode | 执行方对风险与恢复途径的判断；08 训完后自动流程的推断描述；第 40 轮副本出现时间的估计
```
