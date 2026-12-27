# 交付 CL1017-11：DenseTNT 08 的同卡开跑条件已改，等待脚本已换 [C01]

Tier 1 - 若写错，08 主账本到时开不起来，或与本研究其他线同卡、或显存不够中途出错；恢复：开跑前的检查不建任何东西，可改后重核；账本还没开跑 [N01]。
Action: run [C02]
Inputs: 答复 11 [C01]。133 上只读：轮询一次 [C10]、开跑脚本 dry 一次 [C11]。下游：08 主账本开跑照补充 02 第 3 节。

写于 2026-12-11 23:28，「NDPNet 和 DenseTNT 训练准备（2）」执行会话。时间为 UTC+08。

## 1 三条条件怎么落实

- **本研究其他线的进程：**
  - 按进程属主判断：卡上的计算进程，属主是本账号 thsxw 就不开跑；读不出属主也不开跑 [C20][C21]。
  - 本研究各条线在 133 上都用 thsxw 这个账号，所以按账号判断 [N02]。
  - 23:25 实测：MTR 06 证书的进程属 thsxw，uid 1000090 [C12][C13]；teacup1117 的进程 uid 是 1000072 [C14]。
- **空闲显存不少于 3,732 MiB** [C22][C30]，推导见第 2 节。
- **不碰别人的进程：** 只读 nvidia-smi 和 /proc/<pid> 的属主，不发任何信号 [C23]。
- 只改了这一项判断，入口、输出目录、其余四项核对都没动，逐行差异见 [C24]。

## 2 门槛推导

- **我们自己的进程按 828 MiB 算 [C31]：**
  - 06、07 主账本进程在 133 上所有读数里最大是 828 MiB [C32][C33]。
  - 07 有 4 次读数 [C34]：开跑后 6 秒是 784 MiB [C52]；之后从约 1 小时到 20 小时 35 分都是 828 MiB [C35][C36]。
  - 06 有两次读数，都是 828 MiB，在开跑后约 10 小时 [C32]（06 全程约 20 小时 25 分 [C37][C51]）。
- **为什么读数能当峰值用：**
  - 入口里没有释放显存缓存的调用 [C38]。PyTorch 的缓存只增不减，所以每个进程的占用不会回落；后面一次读数不低于它之前的任何时刻 [N03]。
  - 所以 07 在开跑后 20 小时 35 分以内的峰值就是 828 MiB，06 在 10 小时以内也是 [N03]。
  - 这两个时刻之后没有读数，没有量过，所以给我们的进程留 2 倍，即 1,656 MiB [N03]。
- **同卡进程的涨幅 S = 2,076 MiB [C39]：**
  - teacup1117 的两个进程在 5 次有名字的读数里，合计最小 14,980 MiB [C39]。
  - 两个进程各自的最大值是 7,632 MiB 和 9,424 MiB [C39]。
  - 两个同时从最小合计涨到各自最大，最多涨 2,076 MiB [C39]。
- **门槛 = 2 × 828 + 2,076 = 3,732 MiB** [C30]。
  - 开跑时空闲不少于这个数，那么即使同卡两个进程随后涨满 S，还剩 1,656 MiB，是我们进程观测值的 2 倍 [N03]。
- **门槛挡不住的情况：**
  - 别人新起的大任务。12-07 19:04 的读数里，卡上已用 32,089 MiB，只剩 23 MiB，而我们看到的计算进程是零个 [C40]。
  - 这种事在开跑后发生，账本会中途出错。照补充 02，出错不重跑，停下报告 [N01]。
- **23:25 的实测：** 空闲 14,410 MiB [C15]，高于门槛。

## 3 改了什么（都是新文件，旧文件不动）

| 新文件 | 取代 | 作用 | SHA-256 |
|---|---|---|---|
| `dense08_ledger/scripts_r2/launch08_03.sh` | launch08_02.sh | 开跑：卡上判断改成上面两条，结果写进 launch.json；dry 模式照旧 | [C02] |
| `dense08_ledger/scripts_r2/poll133_08_r2.sh` | scripts/poll133_08.sh | 133 只读轮询：每个计算进程带属主，另报空闲显存和本账号 uid | [C25] |
| `dense08_ledger/tools/wait08_r2.py` | wait08.py | 等待：退出码含义不变，只是卡的判断改成上面两条 [C26] | [C27] |
| `dense08_ledger/tools/make_s08_scripts_r3.py` | — | 从 launch08_02.sh 派生 launch08_03.sh，替换都断言只出现一次 | [C28] |
| `dense08_ledger/corun/mem133_ledgers.py`、`threshold_corun.py` | — | 第 2 节的数，都从存档读数算出来 | [C29][C41] |

- **本机测试全部 PASS [C42]：**
  - 门槛在三处一致：开跑脚本、推导文件、等待脚本 [C42]；
  - 判断正好卡在门槛上的结果：比门槛少 1 MiB 就不放 [C43]；
  - 本账号进程在卡上不放 [C44]，读不出属主不放 [C45]。
- **用 133 的真实轮询输出跑等待脚本的判断：** 结果是"本账号在卡上，等" [C46]。
- **bash 和 python 都写明了路径：** 测试用 Git 的 bash 绝对路径 [C47]，本机 python 也用完整路径调，等待脚本本身只调 ssh [C27]。

## 4 133 上的空跑（不占卡）

- **launch08_03.sh dry，23:25** [C11]：
  - teacup1117 的两个进程算作同卡的别人；MTR 06 证书的进程被列为挡住开跑 [C16]；
  - 空闲 14,400 MiB，门槛 3,732 MiB [C16]；
  - 其余开跑前核对都过了 [C17]。
- **另外看到 MTR 在本账号下有两个进程** [C18]：
  - 一个是证书尾段，在卡上 [C13]；
  - 一个是 run_middle.py [C19]。
  - 这只作记录、不进判断，答复给的条件是看卡 [N02]。

## 5 等待脚本已换

- 旧等待脚本（wait08.py [C50]，本机任务 b74h9rja4）已停，它在本机的 4 个进程都已退出 [N02]。
- 新等待脚本是本机任务 b50cv2073，日志 `dense08_ledger/records/wait08_r2_20261211_01.log`。
  - 23:26:04 起跑，上限仍是 12-14 12:00 [C48]。
  - 第一次轮询：118 训练的两个进程都在，回执还没有；卡上判为等待，原因是 MTR 06 证书的进程在卡上 [C49]。
- 它只在本机这个应用开着的时候活着 [N02]。
- **醒来后依次：**
  1. transfer08_root.py 拷权重；
  2. launch08_03.sh 开跑；
  3. read08_root.sh 读首段进度，之后约每 60 分钟读一次；
  4. 跑完后，用 readback08_root.sh 加 check_readback08_root_02.py 回读。

SUPERSEDED-OK wait08.py 绑定它只为说明新等待脚本取代的是哪一版；现行的是 wait08_r2.py [C27]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\REPLY_CL1017_11_DENSE08_CORUN.md | 3d6aab2bf5397c835c250b3da2785619aab40c7f5c89d6f10b78a2c5d2ba3fdc
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_03.sh | c67ceed187ad0af3e29c939eaf192fc038ae77c3ece082717d76680c2b9860d1
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\poll133_08_r2_01.txt | 8 | contains "SELF_UID 1000090"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_03_dry_01.txt | 4 | contains "ARGS ['dry']"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\poll133_08_r2_01.txt | 11 | contains "APP pid=2156234 uid=1000090 user=thsxw"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\poll133_08_r2_01.txt | 11 | contains "mtr_womd06_certificate_133_replay_20261210"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\poll133_08_r2_01.txt | 12 | contains "uid=1000072 user=teacup1117"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\poll133_08_r2_01.txt | 9 | contains "FREE_MIB 14410"
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_03_dry_01.txt | regex ^DRY card: .*blocked.: \[\{.pid.: 2156234.*free_mib.: 14400, .threshold_free_mib.: 3732 | exactly 1
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_03_dry_01.txt | 9 | contains "1 MiB written and synced in /var/tmp/thsxw_dense08_root_20261211/runtime"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\poll133_08_r2_01.txt | 15 | contains "OWN_MTR_PROCS 2"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\poll133_08_r2_01.txt | 16 | contains "mtr_womd06_certificate_middle_20261210/run_middle.py"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_03.sh | 46 | contains "assert not blocked"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_03.sh | 36 | contains "a_uid = os.stat(f'/proc/{a_pid}').st_uid"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_03.sh | 47 | contains "assert free_mib >= THRESHOLD_FREE_MIB"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\poll133_08_r2.sh | 2 | contains "No signal, no write."
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIFF_S08_R3_20261211.txt | cf6ede6fba02b152af1feec49013a3d96ae6c53356543ae12143f367a9c79516
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\poll133_08_r2.sh | 41662893d18a8887bf1095c0957762b3d41c15f94a2873342f32f1c7a89c7622
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08_r2.py | 100 | contains "if receipt is not None and ok:"
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08_r2.py | d67d14b12ca7e3aaf86d619525700971021d73610f1bf8fd9f79a826fbc99518
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\make_s08_scripts_r3.py | 1b526cf432d327c7eb293e959b7c3f5d80ab806c5a2907e69f3ba0a958bee8dc
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\mem133_ledgers.py | 920438e46d4c0c4da114663f314e5b5952af1e99e8102da1789e1b93392c89c0
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\THRESHOLD_CORUN_01.txt | 8 | contains "THRESHOLD_FREE_MIB 3732 = 2*828 + 2076"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\THRESHOLD_CORUN_01.txt | 6 | contains "M 828 MiB (06/07 ledger peaks [828, 828])"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\MEM133_LEDGERS_01.txt | 17 | contains "MAX seed 20261006: 828 MiB (pid 631116, server_02_solo.txt, 2026-12-07T01:08:44"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\MEM133_LEDGERS_01.txt | 18 | contains "MAX seed 20261007: 828 MiB"
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\MEM133_LEDGERS_01.txt | regex seed 20261007 ledger_on_gpu \{3184314: | exactly 4
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\MEM133_LEDGERS_01.txt | 10 | contains "2026-12-07T21:15:19.425855+08:00 seed 20261007 ledger_on_gpu {3184314: 784}"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\MEM133_LEDGERS_01.txt | 16 | contains "2026-12-08T17:50:52.162722+08:00 seed 20261007 ledger_on_gpu {3184314: 828}"
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_14_both.txt | 8 | contains "2026-12-07T11:24:17+08:00"
C38 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | regex empty_cache | exactly 0
C39 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\THRESHOLD_CORUN_01.txt | 7 | contains "S 2076 MiB = 7632 + 9424 - 14980 over 5 readings"
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\MEM133_LEDGERS_01.txt | 5 | contains "2026-12-07T19:04:28.418846+08:00 seed 20261006 ledger_on_gpu {} gpu_total_used_free_MiB ['32607', '32089', '23'] others {}"
C41 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\corun\threshold_corun.py | e4551d5d1dde19b1a1dfa3665748b9e3a013aa01da754953e14f532730b79424
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_S08_R3_20261211.txt | 16 | contains "RESULT PASS"
C43 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_S08_R3_20261211.txt | 9 | contains "PASS decide: free one below the threshold ok=False"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_S08_R3_20261211.txt | 10 | contains "PASS decide: this account on the card ok=False"
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_S08_R3_20261211.txt | 11 | contains "PASS decide: owner unreadable ok=False"
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DECIDE_POLL133_08_R2_01_20261211.txt | 1 | contains "DECIDE (False, ['this account on the card: pid 2156234'])"
C47 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\test_s08_r3.py | 484f4169cb6e825e82c0c6506873c4385772f661f577307c45f55b5fe46346b6
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_r2_20261211_01.log | 1 | contains "WAIT08_R2_START 2026-12-11T23:26:04"
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_r2_20261211_01.log | 26 | contains "CARD WAIT ['this account on the card: pid 2156234'] receipt absent"
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08.py | 1de8578ac0166390eca3df50a5569674f88ef74a9cfc5b858889b4420dc15cfe
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_14_both.txt | 8 | contains "2026-12-06T14:58:52"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_14_both.txt | 8 | contains "2026-12-07T21:15:13"
N01 | nocode | 统筹答复 11 与补充 02 的安排：可与其他账号同卡；出错不重跑，停下报告
N02 | nocode | 执行会话自己的工程处理、进程管理与记录，事后记录
N03 | nocode | 执行会话的推导与假设，已在正文标明
```
