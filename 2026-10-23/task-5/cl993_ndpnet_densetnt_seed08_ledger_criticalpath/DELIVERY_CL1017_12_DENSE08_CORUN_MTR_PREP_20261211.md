# 交付 CL1017-12（准备）：08 开跑不再看 MTR，一小时测速已备好 [C01]

Tier 1 - 若写错，08 到时开不起来，或 RATE_1H.json 写错，MTR 据此做错让出决定；恢复：开跑前的检查不建任何东西；RATE_1H.json 不覆盖，写错可另发说明；账本还没开跑 [N01]。
Action: run [C02]
Inputs: 补充 12 [C01]。133 上：开跑脚本 dry 一次 [C10]；写入脚本在 dryrun 子目录演练两次 [C49]。下游：08 主账本开跑，MTR 读 RATE_1H.json。

写于 2026-12-11 23:48，「NDPNet 和 DenseTNT 训练准备（2）」执行会话。时间为 UTC+08。

## 1 改了什么（新文件，旧文件不动）

- **launch08_04.sh：**
  - 本账号的进程（MTR）和读不出属主的进程不再挡开跑，只记进 launch.json 的 own_or_unknown [C20][C21]。
  - 空闲显存不少于 3,732 MiB 照旧 [C22]。
  - 逐行差异见 [C23]。
- **wait08_r3.py：**
  - 只改了同一项判断 [C24]。
  - 退出码、轮询间隔、上限都不变 [C25]。
- **本机测试 25 项全过 [C26]：**
  - MTR 在卡上、空闲够，放行 [C27]；
  - 空闲比门槛少 1 MiB，不放 [C28]；
  - 用 23:25 在 133 上的真实轮询输出跑判断，结果放行 [C29]。
- **133 上 dry，23:45：**
  - MTR 06 证书的进程列在 own_or_unknown，不挡 [C10]；
  - 空闲 12,718 MiB [C11]；
  - 其余开跑前核对都过了 [C12]。

## 2 等待脚本已换

- 旧的 b50cv2073（wait08_r2.py）已停，本机没有残留进程 [N02]。
- 新的是本机任务 bmyxdsy7k，用 wait08_r3.py [C02]，日志 `dense08_ledger/records/wait08_r3_20261211_01.log`。
  - 23:45:50 起跑，上限 12-14 12:00 [C30]。
  - 第一次轮询：卡上判为可以开跑 [C31]；空闲 12,827 MiB [C32]；MTR 有两个进程在 [C33]。
  - 还在等 118 的完训回执。
- 回执出现前，每 60 分钟查一次 [C25]，所以从回执出现到开跑最多晚约 1 小时。
  - 要缩短，得你同意改间隔：答复 11 限定只改卡上那一项判断 [N02]。

## 3 一小时测速怎么做

- **单独速度取 58.96 行/秒 [C40]：**
  - 这是 07 主账本在 133 上从第一个窗口提交起的 67 分钟，窗口 4 到 394 [C41][C42]。
  - 当时卡上只有我们这一本账本，teacup1117 的两个进程也在 [C43]。
  - 各种子按同一份 windows.jsonl 的顺序逐窗口提交 [C44]，所以 08 第一小时跑的也是这一段窗口 [N03]。
- **08 速度：**
  - 开跑后读首段进度，第一个窗口提交时刻为点 1。
  - 满 60 分钟后再读一次，下一个窗口提交时刻为点 2 [C45]。
  - 速度 = 行数差 ÷ 时间差，算法与 07 那个数相同 [C46]。
- **比值** = 08 速度 ÷ 58.96，对照 12-07 的 0.6 [N01]。
- **写 RATE_1H.json：**
  - 读完后写到 133 上，只有补充 12 给的五个字段 [C47]。
  - 同名文件已存在就不写 [C48]。
  - 先写临时名，同步后硬链接成正式名，MTR 不会读到写了一半的文件 [C50]。
  - gpu_processes 每项写 pid、用户、显存、进程名，以及它是不是 08 的写进程 [C51]。
- **演练：** 在 133 的 dryrun 子目录里，第一次写成，摘要与本机一致；第二次写同一路径被拒 [C49]。
- **什么时候测：**
  - 开跑时卡上有本账号的 MTR 进程（launch.json 的 own_or_unknown 不空），或等待脚本最后一次轮询里本账号的 MTR 进程数大于 0 [C52]，就测。
  - 两样都没有，就只交首段进度 [N01]。
  - 本账号的 MTR 进程看进程名里的 mtr_ [C52]，08 写进程的路径里没有这个词 [N03]。

## 4 一件要你知道的事：同卡进程比推门槛时更大

- 23:45 teacup1117 的 CARLA 占 8,827 MiB [C53]，超过推门槛时见过的最大值 7,632 MiB [C54]。
- 用同一推法、加上新读数，同卡进程的涨幅变成 3,271 MiB，门槛会是 4,927 MiB [C55][C56]。
- 我没改：负责人同意的是 3,732 MiB [N01]。
- 影响：只有开跑时空闲正好在 3,732 到 4,927 之间、同卡进程随后又涨到新的最大值时，我们进程的余量才会少于观测值的 2 倍 [N03]。
  - 眼下空闲 12,000 MiB 以上 [C32]，两个数都过 [N03]。
- 我的建议是改用 4,927 MiB：按近几天的空闲，这不会推迟开跑 [N03]。不改也可以。你说改，我出新版开跑和等待脚本 [N02]。

## 5 等待脚本醒来后依次做

1. transfer08_root.py：拷权重和回执；
2. launch08_04.sh：开跑；
3. read08_root.sh：读首段进度；
4. 若开跑时有 MTR：后台起 rate1h08.py [C57]。满一小时写 RATE_1H.json，读数交给你。不管比值高低 08 都照常跑；
5. 之后约每 60 分钟读一次，跑完回读。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_12_DENSE08_CORUN_MTR.md | 4bca06108e55a5d69d4ca9d629dfb23808c06df3ba905c36ea3239cf244e0f0f
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08_r3.py | c3a51caddb842b61579113e1def6a9a56ec3d3924b5c972635aa2955d10b7289
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_04_dry_01.txt | regex ^DRY card: .*own_or_unknown.: \[\{.pid.: 2156234 | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_04_dry_01.txt | regex free_mib.: 12718, .threshold_free_mib.: 3732 | exactly 2
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_04_dry_01.txt | 9 | contains "1 MiB written and synced in /var/tmp/thsxw_dense08_root_20261211/runtime"
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_04.sh | regex assert not blocked | exactly 0
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_04.sh | 41 | contains "(own_or_unknown if a_uid is None or a_uid == me else cotenants)"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_04.sh | 48 | contains "assert free_mib >= THRESHOLD_FREE_MIB"
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIFF_S08_R4_20261211.txt | f55b9788ed9fb5992e0a99bdfe0b22d54bee09045ad7a27a0d1edb0e9a3a3b1a
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08_r3.py | 48 | contains "elif m.group(2) in ('UNKNOWN', self_uid.group(1)):"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08_r3.py | 106 | contains "time.sleep(1800 if receipt is not None else 3600)"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_S08_R4_20261211.txt | 25 | contains "RESULT PASS"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_S08_R4_20261211.txt | 11 | contains "PASS decide: this account (MTR) on the card, free 15000 ok=True"
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_S08_R4_20261211.txt | 14 | contains "PASS decide: free one below the threshold, MTR on the card ok=False"
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_S08_R4_20261211.txt | 19 | contains "PASS decide on the real 133 poll of 23:25 (MTR on the card, free 14410) ok=True"
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_r3_20261211_01.log | 1 | contains "WAIT08_R3_START 2026-12-11T23:45:50"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_r3_20261211_01.log | 26 | contains "CARD OK [] receipt absent"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_r3_20261211_01.log | 14 | contains "FREE_MIB 12827"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_r3_20261211_01.log | 20 | contains "OWN_MTR_PROCS 2"
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\rate133_07_bases_01.txt | 7 | contains "first boundary 21:15:27 -> latest boundary 22:22:42: 237,933 rows / 4035 s = 58.96 rows/s"
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_10_both.txt | regex .seen.: .2026-12-07T21:15:27\.548076\+08:00., .last_absent_query_start.: .2026-12-07T21:15:26\.546983\+08:00., .windows.: 4, .rows.: 1097 | exactly 1
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\eta133_07_01.txt | 2 | contains "latest boundary 2026-12-07T22:22:42+08:00 windows 394 rows 239,030"
C43 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\eta133_07_01.txt | 7 | contains "'apps': {3184314: 828, 3222117: 7886, 3222366: 8582}"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\read08_root.sh | 5 | contains "the entry commits whole windows in windows.jsonl order"
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\rate1h08.py | 91 | contains "wake = p1[0] + datetime.timedelta(seconds=3600)"
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_S08_R4_20261211.txt | 20 | contains "PASS 07 solo basis reproduces the stored line"
C47 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\write_rate1h08.sh | 16 | contains "assert sorted(j) == ['gpu_processes', 'ratio', 'rows_per_s', 'solo_rows_per_s', 'time']"
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rate1h08_write_rehearsal_02.txt | 8 | contains "RATE_1H.json exists, not written"
C49 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\REHEARSE_WRITE_RATE1H08_01_20261211.txt | d8c7d88fd7d581530daa4df4df3905bf5a5621f8541c326f3bbe87744aaa36f2
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\write_rate1h08.sh | 25 | contains "os.link(tmp, final)"
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\rate1h08.py | 67 | contains "dense08_writer=writer_pid is not None"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\poll133_08_r2.sh | 16 | contains "OWN_MTR_PROCS"
C53 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\THRESHOLD_CORUN_INFO02.txt | 2 | contains "NEW launch08_04_dry_01.txt carla 8827 python 9424 sum 18251"
C54 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\THRESHOLD_CORUN_01.txt | 7 | contains "S 2076 MiB = 7632 + 9424 - 14980 over 5 readings"
C55 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\THRESHOLD_CORUN_INFO02.txt | 5 | contains "S 3271 MiB = 8827 + 9424 - 14980"
C56 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\threshold_corun_info02.py | fcf93120968248f97d3115ec465d986372f3d6c5c274eb2f4e47554429decbea
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\rate1h08.py | 3a3bd0829090e7107af69417a9f393f306140ec976270dc1dfe36ba93ffa77f6
N01 | nocode | 统筹补充 12、答复 11 与 12-07 规则的安排：不看 MTR 进程、门槛 3,732 MiB、0.6 规则线、没有 MTR 只交首段进度
N02 | nocode | 执行会话自己的工程处理、进程管理与记录，事后记录
N03 | nocode | 执行会话的推导与假设，已在正文标明
```
