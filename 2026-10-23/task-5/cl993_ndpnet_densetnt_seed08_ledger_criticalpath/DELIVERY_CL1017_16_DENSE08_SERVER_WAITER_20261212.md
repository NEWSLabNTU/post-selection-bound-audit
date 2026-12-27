# 交付 CL1017-16：08 的等待与开跑链已在 118 和 133 的 tmux 里跑，门槛 4,927 MiB [C01]

Tier 2 - 若写错，08 到时开不起来、开两次，或拿错权重开跑；恢复：开跑前要过锁和五项核对，锁在开跑前建、只建一次；权重和回执在 133 上重算摘要再比；账本还没开跑 [N01]。
Action: run [C02][C03][C04]
Inputs: 补充 16 [C01]。118：交接等待程序（tmux）读完训回执和权重，写到 NAS。133：开跑链（tmux）读 NAS，放进 checkpoints，开跑，读首段进度，写 RATE_1H.json。本机：只读观察 [N01]。下游：08 主账本开跑，MTR 读 RATE_1H.json。

写于 2026-12-12 00:18，「NDPNet 和 DenseTNT 训练准备（2）」执行会话。时间为 UTC+08。

## 0 收件核对

- 补充 16 的 SHA-256 与你给的一致 [C01]。
- 旁边有两份回执：
  - 第一份是 REFUSE，但它记的是更早一稿的摘要 99b259d2… [C07][C08]；
  - `_2` 那份是 PASS，记的摘要正是我收到的这份 [C05][C06]。
- 我按 `_2` 那份执行。

## 1 118 到 133 怎么走：走 NAS

两台互相连不上 22 端口，两个方向都超时 [C10][C11][C12][C13]。

两台都挂着同一个 NAS 目录，路径相同 [C14][C15]。所以：
- 118 把核过的文件写到 NAS 的 `ndpnet_densetnt_evalprep_20261203/dense08_handoff_20261212/`；
- 133 从那里读。

不用新建 SSH 密钥。演练里，NAS 上“先写临时名、再硬链接成正式名”这一步是通的（见 §4 的 A1）。

## 2 两个服务器程序

**118：`dense08_handoff118`**

- 程序 handoff118_08.py [C03]，每 300 秒看一次 [C69]，上限 12-14 12:00 [C70]。
- 回执出现后，逐项核对：
  - 退出码、轮数、最大步、顺序摘要；
  - 回执里的权重摘要和字节数，与它当场算的 last.pt 相同 [C90]。
- 全过：建交接目录（只能建一次）[C88]，写入三样：权重、回执、handoff.json（两者的名字、字节数、摘要）[C71]。
- 不过：连续 3 次不过就退出，什么都不写 [C44]。
- 训练进程都没了、回执也没出现：退出 4 [C89]。

**133：`dense08_chain133`**

- 程序 chain133_08.py [C02]，每 300 秒看一次 [C64]，上限 12-14 12:00 [C65]。
- 交接到了以后，在 133 上：
  - 重算权重和回执的摘要，与 handoff.json 比；
  - 回执各项再核一遍；
  - 回执里的顺序摘要，要与 133 上入口里写的一致 [C83]。
- 过了，就把两个文件放进 checkpoints。
- 空闲显存 ≥ 4,927 MiB 才往下走 [C66][C82]；不够就 5 分钟后再看。
- NAS 读出错只记一行，接着等，不退出 [C84]。
- **锁：** 开跑前先建 `launch08.lock` 目录，用的是 os.mkdir，只有一个能建成 [C67][C80]。目录已在就退出 7，不开跑 [C81]。launch08_05.sh 自己也不接受已存在的运行目录，这是第二道。
- **开跑：** 用 launch08_05.sh。和 04 只差门槛一行，4,927 MiB [C20][C21]。部署后的这份在 133 上 dry 过一遍：全部核对通过；当时空闲 13,360 MiB，门槛读出来是 4,927 [C22][C23]。
- **首段进度：** 读一次，写进日志。
- **测速：** 开跑时卡上有本账号的 MTR 进程才测 [C85]。没有就只交首段进度，链到此结束 [C86]。
  - 有的话，满 3,600 秒再读一次，按补充 12 写 `/var/tmp/thsxw_dense08_root_20261211/RATE_1H.json` [C68][C87]。
  - 写入用的仍是补充 12 交过的那个不覆盖的写入脚本。
- **不做的事：**
  - 不动别人的进程，也不发信号；
  - 不读标签，不做噪声前向；
  - 不碰 133 上的 MTR 文件。
- 两个程序跑在 tmux 里，SSH 断了也照常跑（§4 X3）。日志：
  - 118：`/home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212/handoff118_real.log`
  - 133：`/var/tmp/thsxw_dense08_root_20261211/server_waiter/chain133_real.log`

## 3 验收计划先记了摘要

- `dense08_ledger/server_waiter/ACCEPTANCE_PLAN_S16.md` [C30]。
- 摘要 00:09:37 记下 [C31]，第一次部署在 00:09:43 [C32]。
- 计划之前在两台服务器上只跑过两个只读探测，就是 §1 那两个 [C10][C12]。
- 本机先跑了程序里各个判断函数的测试，39 项全过 [C33][C34]。

## 4 演练结果（CPU，替身，不占卡）

- **替身：**
  - 118：64 KiB 随机权重，配一份合格回执。
  - 133：替身开跑脚本只建目录、记一次数；替身读进度 [N02]。
- **真的部分：** NAS 路径、锁、摘要比对、空闲门槛。
- 检查脚本 [C49] 的结果 [C40]，9 行全 PASS [C41]：

| 行 | 情况 | 结果 |
|---|---|---|
| A1 必须过 | 回执齐全 | 118 交接完成 [C42]；133 开跑 1 次，读到首段进度，写了 RATE_1H，正常结束 [C43] |
| A2 必须失败 [C35] | 回执里的权重摘要改一个字符 | 118 连续 3 次不过，NAS 上没有交接目录 [C44]；133 不建锁、不开跑 [C45] |
| A3 必须失败 [C35] | 锁已存在 | 退出 7，没开第二次，A1 的计数仍是 1 [C46] |
| A4 必须失败 [C35] | 空闲 4,926 MiB（门槛减 1） | 只等不开，到上限退出，不建锁 [C47] |
| X1 | 演练不碰真路径 | 133 上真锁、运行目录、账本、RATE_1H、checkpoints 都不存在 [C48] |
| X3 | SSH 断开后照常跑 | 启动用的那次 SSH 结束后，日志还在往下写 [C50] |

**几点说明：**
- 演练里 RATE_1H 的速度来自替身读数，没有意义 [C52]。
- 118 的收集记录退出码是 1：最后一行 `tmux ls` 当时找不到任何会话（演练会话都已结束）。前面内容是完整的 [C51]。
- 我自己工具的两处毛病，都是先修后重跑，没有用坏的输出：
  - check_x3 第一次运行时，把非时间行当成时间读，崩了，没写出任何输出；改成只取带时间的行，再跑 [N02]。
  - eta 脚本第一次运行时，没认出探测记录里被截成 171 个字符的那一行；改成按字段读。
- 我打错过一次命令：把不存在的 `/dev/stdin` 当脚本传给 n0_133.py [C53]。
  - 工具在读脚本这步就失败了，没连服务器 [C54][C55]；
  - 记录里只有开头一行，没有远端输出 [C53]。
- 演练留下的文件都在原处，没删：
  - 118：`dense08_handoff_20261212/reh/`；
  - NAS：`dense08_handoff_rehearsal_20261212/`（64 KiB 替身权重）；
  - 133：`dryrun/chain_rehearsal_01/` 和 `dryrun/rate1h_rehearsal_C1/`。
- 真程序的配置不指向这些路径 [C67][C71]。

**没演练到的：**
- 真的 launch08_05 开跑：它只在真跑时开一次，dry 已过 [C23]；
- 3,600 秒测速等待（演练用 5 秒）；
- 300 秒间隔（演练用 3 秒）；
- 退出码 4（训练进程没了）和脚本摘要不符这两条，只读过代码 [N03]；
- 5.9 MB 真权重过 NAS（演练用的是 64 KiB）。

## 5 现在的状态

- 00:12:18 118 起好，在等回执；训练进程 704273、704281 都在 [C60][C61]。
- 00:12:23 133 起好，在等交接 [C62][C63]。
- 部署时 133 放了 12 个文件，118 放了 4 个，摘要都与本机一致 [C98][C99]。
- **本机：**
  - 原等待任务 bmyxdsy7k（wait08_r3.py）已停，没有残留进程 [N02]；
  - 换成只读观察 observe08.py [C04]：不传文件，不开跑 [C91]；每 600 秒看一次两台的日志和 tmux 会话 [C92]；判断规则的测试 9 项全过 [C93]；
  - 00:13:18 起跑 [C94]，第一次看到两边都在等 [C95]。
- **本机醒来的情况：**
  - 133 出现首段进度；
  - 任一边异常退出；
  - 会话没了、日志里却没有退出行；
  - 连续 3 次连不上。
- **估计（不是测量）：**
  - 118 训练第 15 轮用了 6,570 秒。剩下 15 轮按这个速度算，12-13 约 03:05 训完 [C96][C97][N03]。
  - 训完后，最多约 5 分钟 118 交接，再最多约 5 分钟 133 开跑，另加文件过 NAS 的时间。

## 6 接下来

- **开跑后：**
  - 我交首段进度；
  - 卡上有 MTR 时，满一小时交 RATE_1H 读数；
  - 之后约每 60 分钟读一次，跑完回读。这几步仍按补充 02 由我在本机做。
- 133 那条链在首段进度或 RATE_1H 之后就结束了，不再占用什么。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_16_DENSE08_SERVER_WAITER.md | c3acc5d4c45eafa614fe903a85f6ba3c2b70fbd36ddca1ce10c751735642bc36
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\chain133_08.py | d1a883be5e3fdf8945f579ade9f3a6fa45f42cab77594d5d9e9f084eec294d63
C03 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\handoff118_08.py | 8afb413a7c8b904ffa1ed6be21cc7e6619399291e12886e16311f6398ed820cf
C04 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\observe08.py | 7e132286fa0b70b414d6974337122da2f34df28fcc760cb41ee722b9bd73cf67
C05 | line | T5\cl1017_ndp08_243_and_118_reuse\CLAIMS_SUPPLEMENT_CL1017_16_DENSE08_SERVER_WAITER_2.txt | 2 | contains "draft sha256 after fill: c3acc5d4c45eafa614fe903a85f6ba3c2b70fbd36ddca1ce10c751735642bc36"
C06 | line | T5\cl1017_ndp08_243_and_118_reuse\CLAIMS_SUPPLEMENT_CL1017_16_DENSE08_SERVER_WAITER_2.txt | 17 | contains "RESULT: PASS"
C07 | line | T5\cl1017_ndp08_243_and_118_reuse\CLAIMS_SUPPLEMENT_CL1017_16_DENSE08_SERVER_WAITER.txt | 2 | contains "draft sha256 after fill: 99b259d2a798cde775efaebca8bd0732ff004be0e09111d18556587886721d20"
C08 | line | T5\cl1017_ndp08_243_and_118_reuse\CLAIMS_SUPPLEMENT_CL1017_16_DENSE08_SERVER_WAITER.txt | 17 | contains "RESULT: REFUSE"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe118_route_01.txt | 30 | contains "TCP133_FAIL"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe118_route_01.txt | 33 | contains "SSH133_RC 255"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe133_route_01.txt | 31 | contains "TCP118_FAIL"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe133_route_01.txt | 34 | contains "SSH118_RC 255"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe118_route_01.txt | 16 | contains "/home/thsxw/labdrive_home thsxw@140.112.28.100:/home fuse.sshfs"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe133_route_01.txt | 14 | contains "/home/thsxw/labdrive_home thsxw@140.112.28.100:/home fuse.sshfs"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_05.sh | 35 | contains "THRESHOLD_FREE_MIB = 4927"
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIFF_S08_R5_20261212.txt | 64919cb534dba8eed90dbca23b16526d1ed4f4f911f169a77bdd6fe623ff5898
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dry133_l5_01.txt | regex free_mib.: 13360, .threshold_free_mib.: 4927 | exactly 2
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dry133_l5_01.txt | 12 | contains "DRY_RC 0"
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\ACCEPTANCE_PLAN_S16.md | 3ca7c29cb04c133bafa6dc7b384d8d93de307e1929d1192de7e7059dea3d8ab6
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\ACCEPTANCE_PLAN_S16_DIGEST.txt | 2 | contains "2026-12-12T00:09:37+08:00"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\deploy118_s16_01.txt | 1 | contains "PC_START 2026-12-12T00:09:43.950519+08:00"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_S16_20261212.txt | 40 | contains "RESULT PASS"
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\test_s16.py | a49ebb19b5e6be54b7cce24af73205dd49059f30e095483598684668cda16f30
C35 | plan | S16.A4-mustfail
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_REH_S16_01_20261212.txt | ea81ec16cb4dd1fa3b72858e09434f8bccf7a18bb72849b631483f0f9308e9fe
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_REH_S16_01_20261212.txt | 9 | contains "RESULT PASS"
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_REH_S16_01_20261212.txt | 1 | contains "PASS A1 118 H1 handed off"
C43 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_REH_S16_01_20261212.txt | 2 | contains "PASS A1 133 C1 one launch, first progress, RATE_1H written, done"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_REH_S16_01_20261212.txt | 4 | contains "PASS A2 118 H2 refused, nothing on the NAS"
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_REH_S16_01_20261212.txt | 5 | contains "PASS A2 133 C2 refused: no lock, no launch"
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_REH_S16_01_20261212.txt | 6 | contains "PASS A3 133 C3 lock exists: no second launch"
C47 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_REH_S16_01_20261212.txt | 7 | contains "PASS A4 133 C4 free below threshold: no launch"
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_REH_S16_01_20261212.txt | 8 | contains "PASS X1 real paths on 133 untouched"
C49 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\check_reh_s16.py | b9af8bccc14fcf70981f566c46988d96b0ee7af8d0ab168c734fc23be912c4f4
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_X3_S16_01_20261212.txt | 3 | contains "RESULT PASS"
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\collect118_reh_01.txt | 71 | contains "no server running on /tmp/tmux-1000090/default"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\standin_read08.sh | 4 | contains "rows = 1000 x counter, windows = counter."
C53 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\mkdir133_reh_01.txt | regex ^--- remote output ---$ | exactly 0
C54 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 52 | contains "raw = script.read_bytes()"
C55 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 57 | contains "r = subprocess.run(SSH133 + [remote]"
C60 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\start118_real_01.txt | 7 | contains "dense08_handoff118: 1 windows (created Sat Dec 12 00:12:18 2026)"
C61 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\start118_real_01.txt | 10 | contains "WAIT receipt absent training pids alive [704273, 704281]"
C62 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\start133_real_01.txt | 7 | contains "dense08_chain133: 1 windows (created Sat Dec 12 00:12:23 2026)"
C63 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\start133_real_01.txt | 10 | contains "WAIT handoff absent"
C64 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\gen\chain133_real.json | regex ^  .interval_s.: 300,?$ | exactly 1
C65 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\gen\chain133_real.json | regex ^  .cap.: .2026-12-14T12:00:00\+08:00.,?$ | exactly 1
C66 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\gen\chain133_real.json | regex ^  .threshold_free_mib.: 4927,?$ | exactly 1
C67 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\gen\chain133_real.json | regex ^  .lock_dir.: ./var/tmp/thsxw_dense08_root_20261211/launch08\.lock.,?$ | exactly 1
C68 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\gen\chain133_real.json | regex ^  .rate_target_dir.: ./var/tmp/thsxw_dense08_root_20261211.,?$ | exactly 1
C69 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\gen\handoff118_real.json | regex ^  .interval_s.: 300,?$ | exactly 1
C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\gen\handoff118_real.json | regex ^  .cap.: .2026-12-14T12:00:00\+08:00.,?$ | exactly 1
C71 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\gen\handoff118_real.json | regex ^  .handoff_dir.: ./home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/dense08_handoff_20261212.,?$ | exactly 1
C80 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\chain133_08.py | 223 | contains "os.mkdir(lock)"
C81 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\chain133_08.py | 225 | contains "done(7, 'LOCK_EXISTS', str(lock))"
C82 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\chain133_08.py | 216 | contains "if free >= cfg['threshold_free_mib']:"
C83 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\chain133_08.py | 93 | contains "if entry != cfg['expected']['run']['order_sha256']:"
C84 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\chain133_08.py | 203 | contains "put('NAS_READ_ERROR', info)"
C85 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\chain133_08.py | 238 | contains "corun = bool((launch.get('corun') or {}).get('own_or_unknown')) or bool(mtr)"
C86 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\chain133_08.py | 248 | contains "if not corun:"
C87 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\chain133_08.py | 269 | contains "put('RATE_1H_WRITTEN', json.dumps(doc))"
C88 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\handoff118_08.py | 101 | contains "out.mkdir()"
C89 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\handoff118_08.py | 121 | contains "done(4, 'TRAINING_GONE')"
C90 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\handoff118_08.py | 52 | contains "('adam_max_step', r.get('adam_max_step'), exp['adam_max_step']),"
C91 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\observe08.py | 1 | contains "it transfers nothing and launches nothing"
C92 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\observe08.py | 73 | contains "time.sleep(600)"
C93 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_OBSERVE08_20261212.txt | 10 | contains "RESULT PASS"
C94 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\observe08_first_20261212_01.log | 1 | contains "OBSERVE08_START 2026-12-12T00:13:18.404859+08:00 mode first"
C95 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\observe08_first_20261212_01.log | 9 | contains "WAIT handoff absent"
C96 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\ETA118_08_S16_20261212.txt | 3 | contains "ESTIMATE training end 2026-12-13 03:05 +08:00"
C97 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\eta118_08_s16.py | a5e4778cd2464ca5d297e50363738c5dc5d8ae6d593aeac7e1bca56923709ddf
C98 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\deploy133_s16_01.txt | regex ^PLACED | exactly 12
C99 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\deploy118_s16_01.txt | regex ^PLACED | exactly 4
N01 | nocode | 统筹补充 16、12 与答复 11 的安排：门槛 4,927 MiB、服务器端间隔不超过 5 分钟、开跑前建锁、本机改为只读观察、上限 12-14 12:00
N02 | nocode | 执行会话自己的工程处理、进程管理与记录，事后记录
N03 | nocode | 执行会话的推导与估计，已在正文标明
```
