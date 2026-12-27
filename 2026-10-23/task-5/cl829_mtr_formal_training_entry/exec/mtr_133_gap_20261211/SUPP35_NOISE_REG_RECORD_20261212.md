# CL1017-35 回报：登记算法版噪声已就绪，核对 T 全量通过，两台已照新次序排队

Tier 1 - 若写错，噪声段会按错的算法、幅度或次序跑；恢复途径：噪声段可重算，不读标签，主线账本没有碰 [N01]。
Action: none

写于 2026-12-12 17:05，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（7）。对应补充 CL1017-35 [C01]。139 的时钟比本机慢约 3.5 分钟，服务器时刻都是该机时钟。

## 1 现状

- **已做：** 两台的 HOLD 已放好；登记算法版程序写好，核对 T 全量通过；07 的 float32 旧段已挪进作废目录；新队列已在两台启动，等 08 证书段结束 [C02][C03][C04][C05]。
- **还没有的结果：** 零幅 32 窗核对要用显卡，08 证书正占着，所以放在新队列每颗种子的第一步。有一窗不同，这颗就不起段，队列停下报告 [C06]。结果出来后我再补报 [N01]。
- **现在没有要您裁定的事** [N01]。

## 2 HOLD 读回

两台的 06、08 共四个 `HOLD_NEW_SEGMENTS` 都已放好并读回：133 在 16:12:49 [C07][C08]，139 在 16:09:26 [C09][C10]。当时没有任何 0.1 m 噪声段在跑，08 证书段照常在跑。

**这四个文件我不移除，和补充第 5 节第 4 条的写法不同。** 旧队列用的是 float32 程序，一移除它就会照旧算法起跑。现在的做法是 [N01]：

1. 旧队列等到显卡空出后，自己停在 HOLD 上并退出。
2. 新队列看到它因 HOLD 退出，才开始跑；旧队列若因别的原因停下，新队列继续等，并写出报告行 [C06]。
3. 新队列另有自己的暂停文件 `HOLD_REG`，现在没有放 [N01]。

## 3 登记算法版的程序

本机目录 `cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35`：

| 文件 | 作用 | SHA-256 前 8 位 |
|---|---|---|
| `noise_reg.py` | 0.1 m 的 N1、N1b、N2，和 0.01 m 的 N2 | 4c395815 [C11] |
| `zero_reg.py` | 零幅 32 窗核对，N2 换成登记算法 | cb7383d3 [C12] |
| `t_full.py` | 核对 T，全量 | fbf7ccc2 [C13] |
| `verify_reg_seg.py` | 每段算完后的核对 | 9cc0595a [C14] |
| `reg_queue_r1.sh` | 新队列 | 1f55d68c [C06] |
| `DIFF_noise_s06__noise_reg.txt` | 与 06 现有 0.1 m 程序的 diff | 9f5bcfa6 [C15] |
| `DIFF_noise_s07_133__noise_reg.txt` | 与 07 现有程序的 diff | a12be6ff [C16] |
| `DIFF_noise_s08__noise_reg.txt` | 与 08 现有程序的 diff | 45ff5f8f [C17] |

- **构造输入的代码没有另写。** N1、N1b 和 N2 都调用曲线程序里的 `registered_batch`（`noise_curve.py` 589912ff [C18]）。N2 把窗口里的对象每 31 个排成一批送进同一个函数 [C19]。
- **没有变的：** 模型、窗口、批、存储格式、断点续跑 [N01]。
- **生产时另有一道复算：** 每窗前向之前，N1、N1b 的前 8 次抽取和 N2 的全部对象再照登记条文算一遍，不同就拒绝 [C20]。

## 4 核对 T

选的是第一种做法：先在 CPU 上全量核完，没有抽样。参照输入由 `t_full.py` 照登记条文另写，不调用生产代码的构造函数 [N01]。

| 输入 | 幅度 | 核对行数 | 不同的行 |
|---|---|---|---|
| N1，全部抽取 | 0.1 m | 2,996,460 [C58] | 0 |
| N1b，全部抽取 | 0.1 m | 2,996,460 [C59] | 0 |
| N2，全部动作 | 0.1 m | 3,150,786 [C60] | 0 |
| N2，全部动作 | 0.01 m | 3,150,786 [C61] | 0 |
| N1、N1b | 0.3、1.0、3.0 m（曲线） | 每项 2,996,460 | 0 |
| N1、N1b、N2 | 0（零幅，须等于 S0） | 2,996,460 / 2,996,460 / 3,150,786 | 0 |

合计 39,416,958 行，5858 个窗口齐全。133 和 139 各自完整核了一遍，结果都是 0 行不同 [C62][C63]。N1、N1b、N2 的输入三颗种子相同，所以核一遍就覆盖三颗 [N01]。

- **对照组（12 个窗口，两台相同）：** 登记算法 0 行不同；换成 float32 位移，0.1 m 的 N1b 在 18166 行里有 11916 行不同 [C21]，N2 在 18550 行里有 14422 行不同 [C22]；换用别的幅度的随机流，全部不同；每窗改 1 个比特，12 处全部查出 [C23]。
- **S0 摘要：** 5858 个窗口的 S0 与 08 正式账本记录的摘要全部相同 [C24]；每窗核对前后，缓存的输入没有被改动 [C25]。

## 5 演练

两台都通过：三颗种子的驱动、段核对、零幅程序 [C26][C27]；队列 9 种情形，包括零幅不同就停、旧队列因别的原因停下时不起跑 [C28][C29]；133 的取回程序 [C30]。演练用的是 CPU 替身模型，新程序还没有在真实显卡上跑过 [N01]。

## 6 时间表（外推，不是实测）

取 07 的 0.1 m 各段实测时间，按行数折算；在另一台跑的段按两台的速度比折算。登记算法多出的 CPU 时间没有计入 [C31]。

**起点：** 08 证书段何时让出显卡，按不同时段的速度外推，在 12-13 05:15 到 07:48 之间 [C32][C64]。下表按最早的 05:11 排 [C65]，另留 15 分钟给旧队列退出；证书若按慢的速度走，全表后移约 2.6 小时 [C64]。

| 次序 | 内容 | 139：每段分钟数 | 139 起止 | 133：每段分钟数 | 133 起止 |
|---|---|---|---|---|---|
| 1 | 06 的 0.1 m | 55/40/32/31 [C33] | 12-13 05:26–08:08 | 40/48/34/31 [C34] | 12-13 05:26–08:02 |
| 2 | 08 的 0.1 m | 同上 | 08:08–10:49 [C35] | 同上 | 08:02–10:39 [C36] |
| 3 | 07 的 0.1 m 重算 | 同上 | 10:49–13:30 [C37] | 同上 | 10:39–13:15 [C38] |
| 4a | 07 的 N2 0.01 m | 19/14/11/11 | 13:30–14:28 [C39] | 14/17/12/11 | 13:15–14:11 [C40] |
| 4b | 06 的 N2 0.01 m | 同上 | 14:28–15:25 [C41] | 同上 | 14:11–15:06 [C42] |
| 4c | 08 的 N2 0.01 m | 八段，共 1.71 小时 | 15:25–17:11 [C43] | 不跑，移到 139 | — |
| 5 | 曲线 07、06、08 | 每条 3.25 小时，共九条 | 12-13 17:11 至 12-14 22:33 [C44][C45] | 不跑，移到 139 | — |

- 139 的段从靠前的窗口开始：0、750、1500、2250 起；133 从靠后的开始：5250、4500、3750、3000 起 [C46]。
- **139 预计 12-14 22:33 到 12-15 01:10 之间全部跑完** [C47][C64]。133 预计 12-13 15:06 到 17:45 之间跑完前四项 [C48][C64]。
- 16:30 以后证书段比之前慢。T 在 16:24–16:44 用了每台 6 个最低优先级的 CPU 进程，可能有影响；原因没有查 [N01]。

## 7 空间账

**133**（16:30 剩 315.7 GB [C49]）：

| 项 | GB |
|---|---|
| 08 证书 B 段还要写 | −24.9 [C49] |
| 06、08、07 的 0.1 m | −202.7 |
| 07、06 的 N2 0.01 m | −46.7 |
| 跑完后剩 | 41.5 [C50] |
| 其中给 DenseTNT 08 留的 | 29.0 |

- 剩下的 12.5 GB 放不下别的项 [C50]：下一项的第一段，空间门槛要求 44.2 GB [C51]。所以 08 的 N2 0.01 m 在 133 的四段，以及三颗种子在 133 的全部 36 段曲线，都移到 139 [C52][C53]。
- 133 的空间门槛照旧，放不下就停下来，每小时再看一次 [C06]。
- **139**：新次序共要约 1186 GB [C47]，`/mnt/wd` 剩 2421.8 GB [C54]，放得下。
- 以后若负责人批准删除 133 的文件，可以改领段表，把还没起跑的段移回 133 [N01]。

## 8 07 的 float32 旧结果

- **133：** 四段已改名挪到 `/var/tmp/thsxw_mtr_womd07_133_20261211/noise_void_float32_20261212`，`INDEX.json` 写明已被登记算法版本取代、不得打分 [C55]。挪之前核对过：四段的校验清单和文件数与 NAS 副本一致 [C56]。
- **NAS：** 八段副本没有动，旁边加了一份内容相同的说明文件 `SUPERSEDED_float32_20261212.json` [C57]。
- **139：** 07 的旧目录不在这次的可写范围内，没有动 [N01]。
- 重算的结果放新目录，本机和 NAS 都不与旧的同名：NAS 在 `s07_noise_reg_20261212` [C53]。

## 9 没有做的事

没有删除服务器上的文件，没有向任何进程发信号，没有动 08 证书，没有读标签，没有打分 [N01]。

```claims
C01 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_35_MTR_WOMD_NOISE_ARITH_AND_ORDER.md | f464992055136a8b60377f4d2791897a31d3928ee0143be594bc9fe1480d1539
C02 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_55_reg_start.txt | 2 | contains "OLD_QUEUE_HELD"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_55_reg_start.txt | 2 | contains "OLD_QUEUE_HELD"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_55_reg_start.txt | 6 | contains "RQ_START host 133"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_55_reg_start.txt | 6 | contains "RQ_START host 139"
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\reg_queue_r1.sh | 1f55d68cf055dce5af6526f40de530263bbcb1f75863a725e59ffeafb45c460a
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_49_hold.txt | regex HOLD_READBACK \S+womd06_133_noise_20261212/noise/HOLD_NEW_SEGMENTS: .*placed 2026\-12\-12T16:12:49\+08:00 | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_49_hold.txt | regex HOLD_READBACK \S+womd08_133_noise_20261212/noise/HOLD_NEW_SEGMENTS: .*placed 2026\-12\-12T16:12:49\+08:00 | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_49_hold.txt | regex HOLD_READBACK \S+womd06_139_noise_20261212/noise/HOLD_NEW_SEGMENTS: .*placed 2026\-12\-12T16:09:26\+08:00 | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_49_hold.txt | regex HOLD_READBACK \S+womd08_139_noise_20261212/noise/HOLD_NEW_SEGMENTS: .*placed 2026\-12\-12T16:09:26\+08:00 | exactly 1
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\noise_reg.py | 4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\zero_reg.py | cb7383d3f3daa3d52230b20687a80fecbb267e1d82c50438ada15879c283301c
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\t_full.py | fbf7ccc275f9253d3a1b62fa2ca2ef0b4698e3766757cd38b957232681491e08
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\verify_reg_seg.py | 9cc0595a4a19178e62f0c149aa48b4d78d65f4702d71325152bd7621d16d44a0
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\DIFF_noise_s06__noise_reg.txt | 9f5bcfa61b3cef6bff17dd3abc3ba5ed1048ed628798ed2088772cbb138b37cb
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\DIFF_noise_s07_133__noise_reg.txt | a12be6ffd807abf7dec7abdf5d8277fe6aaa4f29cc95d21b3e21a31ebad86731
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\DIFF_noise_s08__noise_reg.txt | 45ff5f8fc4a61b547702bbb9f165cc8f6e6b0f24afcf3add24a83176499ce99f
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\noise_curve.py | 589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\noise_reg.py | 53 | contains "c.registered_batch("n1b", page, {"theta": angles}, 0, 1, eps)"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\noise_reg.py | 13 | contains "8 tries of N1 and N1b, every object of N2"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_52_jobs.txt | 95 | contains "T_CONTROL float32_first n1b 0.1 rows 18166 rows_differing 11916"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_52_jobs.txt | 100 | contains "T_CONTROL float32_first n2 0.1 rows 18550 rows_differing 14422"
C23 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_52_jobs.txt | regex ^T_CONTROL one_bit .* rows_differing 12$ | exactly 4
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_52_jobs.txt | 114 | contains "production/formal/w shards 5858 equal 5858"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 131 | contains "windows_hash_unchanged 5858"
C26 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_52_jobs.txt | regex ^REG_DRIVER_REHEARSAL_ALL_PASS 0[678]$ | exactly 3
C27 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_52_jobs.txt | regex ^REG_DRIVER_REHEARSAL_ALL_PASS 0[678]$ | exactly 3
C28 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_52_jobs.txt | regex ^KCASE K[1-9] PASS  | exactly 9
C29 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_52_jobs.txt | regex ^KCASE K[1-9] PASS  | exactly 9
C30 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_52_jobs.txt | 13 | contains "REG_PULL_REHEARSAL_ALL_PASS"
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\project_s35_r1.py | 0cc8b71c0667c6b459f34c98e3f6cdcf517e10b54cd3f89c40bfa027fc9e9d0c
C32 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_RANGE_01.txt | 1 | contains "12.2 h left, card free about 12-13 05:15"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | 3 | contains "PLAN 139 seed 06 0.1 m (N1, N1b, N2): 55.3/39.9/32.3/30.8 min"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | 14 | contains "PLAN 133 seed 06 0.1 m (N1, N1b, N2): 40.3/48.0/33.6/31.3 min"
C35 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | regex ^PLAN 139 seed\ 08\ 0\.1\ m\ \(N1,\ N1b,\ N2\): .*12\-13\ 08:08\ to\ 12\-13\ 10:49$ | exactly 1
C36 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | regex ^PLAN 133 seed\ 08\ 0\.1\ m\ \(N1,\ N1b,\ N2\): .*12\-13\ 08:02\ to\ 12\-13\ 10:39$ | exactly 1
C37 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | regex ^PLAN 139 seed\ 07\ 0\.1\ m\ \(N1,\ N1b,\ N2\): .*12\-13\ 10:49\ to\ 12\-13\ 13:30$ | exactly 1
C38 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | regex ^PLAN 133 seed\ 07\ 0\.1\ m\ \(N1,\ N1b,\ N2\): .*12\-13\ 10:39\ to\ 12\-13\ 13:15$ | exactly 1
C39 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | regex ^PLAN 139 seed\ 07\ N2\ 0\.01\ m: .*12\-13\ 13:30\ to\ 12\-13\ 14:28$ | exactly 1
C40 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | regex ^PLAN 133 seed\ 07\ N2\ 0\.01\ m: .*12\-13\ 13:15\ to\ 12\-13\ 14:11$ | exactly 1
C41 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | regex ^PLAN 139 seed\ 06\ N2\ 0\.01\ m: .*12\-13\ 14:28\ to\ 12\-13\ 15:25$ | exactly 1
C42 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | regex ^PLAN 133 seed\ 06\ N2\ 0\.01\ m: .*12\-13\ 14:11\ to\ 12\-13\ 15:06$ | exactly 1
C43 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | regex ^PLAN 139 seed\ 08\ N2\ 0\.01\ m: .*1\.71\ h,\ 49\.8\ GB,\ 12\-13\ 15:25\ to\ 12\-13\ 17:11$ | exactly 1
C44 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | 10 | contains "PLAN 139 curves seed 07: per amplitude"
C45 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | regex ^PLAN 139 curves seed 0[678]: .* = 3\.25 h;  | exactly 3
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\make_tables_r1.py | 619edb11abeb1242a110caa50eecdf8a35ba83978dee43852d29abd360e1ad36
C47 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | 13 | contains "PLAN 139 all: 41.1 h, 1186 GB, end 12-14 22:33"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | 20 | contains "PLAN 133 items 1-4: 9.7 h, 249 GB, end 12-13 15:06"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | 21 | contains "SPACE 133 free now 315.7 GB, certificate part B still 24.9 GB"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | 42 | contains "SPACE 133 at the end 41.5 GB, above the DenseTNT reserve by 12.5 GB"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | 43 | contains "first segment would need 44.2 GB"
C52 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_55_reg_start.txt | regex ^ALLOT 0[678] curves:  0\.1 m:  | exactly 3
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\tables\PULL_139.txt | c2ab443e423dff8e96bb24a7fd08c799cd7b9613b3f600b566ddbcea786e897f
C54 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_51_reg_install.txt | 33 | contains "2421836775424 /mnt/wd"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_53_void.txt | 43 | contains "62125141eccddee917402809912ebfcf25c7dde9636484405066a488704304c5"
C56 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_53_void.txt | regex ^SEG seg_\d+_\d+ local  | exactly 4
C57 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_53_void.txt | 32 | contains "SUPERSEDED_float32_20261212.json"
C58 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 118 | contains "T_ROWS n1 0.1 expected 2996460 checked 2996460"
C59 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 123 | contains "T_ROWS n1b 0.1 expected 2996460 checked 2996460"
C60 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 129 | contains "T_ROWS n2 0.1 expected 3150786 checked 3150786"
C61 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 128 | contains "T_ROWS n2 0.01 expected 3150786 checked 3150786"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_54_tfull.txt | 131 | contains "T_FULL PASS windows 5858 rows 39416958 rows_differing 0"
C63 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 131 | contains "T_FULL PASS windows 5858 rows 39416958 rows_differing 0"
C64 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_RANGE_01.txt | 2 | contains "14.7 h left, card free about 12-13 07:48, shift against 05:11 +2.6 h"
C65 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S35_PROJECTION_01.txt | 2 | contains "card free about 12-13 05:11"
N01 | nocode | 执行方对风险、恢复途径、时刻与取舍的判断；没有做的事的说明
```
