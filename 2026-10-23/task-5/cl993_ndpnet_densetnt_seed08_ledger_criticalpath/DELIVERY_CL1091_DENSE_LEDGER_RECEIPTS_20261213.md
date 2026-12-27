# 交付 CL1091：133 上三颗 DenseTNT 主账本的回执原件、整库摘要和读回记录

Tier 0 - 若写错，主读取的绑定会用错摘要；恢复：133 上没有写任何东西，重跑一遍约三分钟。

Action: read-only

时间：2026-12-13 13:55。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1091 r2 [C01]；133 上三个账本目录（只读）；本线已有的启动、读回记录。没有占卡，没有打开库内容，没有读标签 [N01]。

## 1. 结论

- **三颗的回执和库都对得上。** 今天在 133 上重算的整库摘要，与账本程序写完时记进回执的 `prediction_sha256` 逐颗相同 [C02][C03][C04]。所以库从写完到现在没有变过，回执也没有配错库 [N02]。
- 你列的四条性质全过，我另加的三条也全过 [C05]。
- **06、07 的读回记录比 08 弱，绑定前请知道。** 08 的逐行读回是写完以后做的。06、07 的逐行读回是账本还在跑的时候做的，只查了第一个窗口；写完以后没有再做过一次。细节在第 3 节。
- 08 的前向用的输入根是 `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1`，与 06、07 相同 [C06][C07]。

## 2. 回执与整库摘要

| 种子 | 回执 SHA-256 | 整库 SHA-256 | 库字节数 | 库的修改时间 | 算摘要的时间（12-13） |
|---|---|---|---|---|---|
| 06 [C08] | 431aca2358d1… | c28be9c0ce3b… | 28,961,202,176 | 12-07 11:22:51 | 13:49:50–13:50:37 |
| 07 [C09] | a3034e32c9c2… | a11df3c004a4… | 28,961,202,176 | 12-09 01:36:13 | 13:50:39–13:51:27 |
| 08 [C10] | 7184f55a888f… | bc85b9a33128… | 28,961,202,176 | 12-13 11:51:56 | 13:51:29–13:52:43 |

- 完整的 64 位摘要、路径和到纳秒的时间在 `receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv`，由脚本写出，可以直接拿去绑定 [C11]。
- 回执原件在 `receipts_cl1091\receipts\`，逐字节与 133 上的相同 [C12][C13][C14]。
- 每颗算摘要前后，字节数和修改时间（到纳秒）都没有变 [C15]。
- 三颗字节数相同不是抄错：行数同为 3,299,254 [C16]，大小各自从 133 上读出。

## 3. 读回记录（派发第 5 项）

| 种子 | 逐行读回 | 做的时候账本处于 | 写完以后还做过什么 |
|---|---|---|---|
| 06 | `dense07_concurrency\records\check_readback06_01.txt` [C17]：第一个窗口 962 行，PASS [C18] | **还在跑**：读回在 12-07 01:13:37 [C19]，写完在 12-07 11:24:17 [C20] | 12-07 19:04 核过 5,858 窗、3,299,254 行 [C21]；95 窗在 133 上重算，与它逐位相同 [C22] |
| 07 | `dense07_concurrency\records\check_readback07_01.txt` [C23]：第一个窗口 962 行，PASS [C24] | **刚开跑**：读回在 12-07 21:15:40 [C25]，写完在 12-09 01:37:31 [C26] | 没有单独的行数核对，行数见回执 |
| 08 | `DELIVERY_DENSE08_LEDGER_FINAL_20261213.md` [C27]，核对输出 `CHECK_READBACK_FINAL_02.txt` [C28]：第一个窗口 962 行，PASS [C29] | 已写完 | 行数、窗数已核，见该交付 |

三颗写完以后都有的证据：

- 账本程序收尾时在库里数一遍行数，与写入的次数不等就退出 [C30]；回执上的行数都是 3,299,254 [C16]。
- 今天 12:02 取原生行时，三颗都按主键走完全部窗口：各 5,858 窗，每窗恰好一行原生行 [C31][C32][C33]。
- 今天的整库摘要与写完时的相同 [C02][C03][C04]。

三颗都没有做过全表逐行核对，08 也没有 [N03]。在 cl1017、cl1076 两个派发文件夹和本线的 `records\` 里，我没有找到统筹单独签发的 06、07 接受件 [N03]。

**建议：** 想让 06、07 与 08 的记录同级，就在写完的库上各补一次同样的第一窗口读回，只读，每颗几秒。这要打开库，本件写明不打开，所以没有做 [N03]。

## 4. 可用空间和到 241 的途径

| 卷 | 可用字节（12-13 13:49:39） | 放着 |
|---|---|---|
| `/mnt/p5plus` [C34] | 76,024,299,520 | 06、07 |
| `/` [C35] | 136,665,288,704 | 08 |

- **有记录的途径是经 NAS 中转。** 133 把文件写到实验室 NAS，241 从同一个挂载路径读。MTR 06 证书就是这样过去的：241 上的拼合程序读了 133 放在 NAS 上的几段，12-12 拼合成功 [C36][C37][C38]。
- **直连：** 没有找到 133 与 241 之间直接 SSH 或 rsync 的记录，也没有去试 [N04]。
- **速度：** 记录里有一次 133 写 NAS 的实测，单线程、每个文件约 14 MB，17.3 MB/s [C39]。按它推，一颗整库约 28 分钟；大文件可能更快，没有量过 [N04]。241 从 NAS 读的速度没有查到 [N04]。

## 5. 08 的输入根（派发第 6 项）

- 启动记录里的启动脚本摘要是 a3ee0ecddba5… [C40]，与本机这份相同；脚本里的 `--inputs` 就是上面的 `native_v1` [C06]。
- 名册是 `native_v1/windows.jsonl`，摘要 7ebad77db0aa…，程序发现不是这一份就拒绝跑 [C41]。历史文件也在 `native_v1` 下，每读一个窗口都按名册里的摘要核一次，不对就停 [C42]。
- 回执里没有记输入根这一项，只记了名册摘要。所以根目录的依据是启动记录和启动脚本，不是回执 [N02]。
- 08 的权重和输出在系统盘的 `/var/tmp/thsxw_dense08_root_20261211`，输入不在那里，两处不要混 [C06]。

## 6. 怎么核的

| 性质 | 结果 | 单处改动、应判不过的例子 |
|---|---|---|
| P1 回执是原件字节 | 三颗过 | 改末尾一个字节：判不过 |
| P2 算摘要时库没有在变 | 三颗过 | 修改时间差 1 纳秒：判不过 |
| P3 回执的库字节数等于实际 | 三颗过 | 回执里的数加 1：判不过 |
| P4 133 上零写入 | 两个脚本的命令里，会写文件或打开库的有 0 行 | 加一行写文件，或加一行 `sqlite3`：都判不过 |
| X1 整库摘要等于回执里的 | 三颗过 | 改一位：判不过 |
| X2 回执的头等于库里存的头 | 三颗过 | 改一位：判不过 |
| X3 行数和目录清单一致 | 三颗过 | 行数减 1：判不过 |

- 反例在真实数据上都只让对应的那一条不过 [C43][C44]。逐项的观察值和预期值在 `CHECK_RECEIPTS_01.txt` [C45]。
- 验收计划、脚本和核对程序的摘要在 13:49:31 记下 [C46][C47]，第一次读 133 在 13:49:37 [C48]。输入根的核对程序是后来写的，只读本机文件，不在那份清单里 [C49]。
- 没有自行修理的工程问题。收到派发时核过：摘要相符，过门回执是 PASS [C01]。

## 7. 一处越界，请知道

查 133 到 241 的途径时，我在 MTR 线的文件夹 `cl829_mtr_formal_training_entry` 里按文件名找过一次，又在它下面的 `exec\mtr_133_gap_20261211` 里搜过内容 [N05]。本件没有点名这个文件夹，按核对纪律 v4 的 D 条，这算越出范围。

- 输出里是脚本、传输和测速记录，没有标签、没有打分 [N05]。没有改动任何文件。
- 另外在派给读取线的 `cl1084_dispatch_reader_stage_e_dense_real_inputs` 里也搜过一次同样的词，没有命中 [N05]。
- 发现后没有再搜。第 4 节用到的三个文件都在那次输出里 [N05]。若你认为不该用，去掉第 4 节的途径和速度两条即可，其余结论不受影响。

## 8. 没有做的

- 没有传库，没有做抽取件，没有动 118 上的零幅 N1 [N01]。交付后停下。

```access
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261006
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007
READ   | 133 | /var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008
READ   | pc  | T5\cl1091_dispatch_dense_ledger_receipts_133_readonly
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
```

```claims
C01 | sha | T5\cl1091_dispatch_dense_ledger_receipts_133_readonly\DISPATCH_CL1091_DENSE_LEDGER_RECEIPTS_133_READONLY_r2.md | 89f7dc59491bd3bc4984dd1e5fc0bb7ff4a48f29a123733c476a06696d73fb23
C02 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex ^PASS 20261006 X1 whole-file digest = prediction_sha256 in the receipt  | exactly 1
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex ^PASS 20261007 X1 whole-file digest = prediction_sha256 in the receipt  | exactly 1
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex ^PASS 20261008 X1 whole-file digest = prediction_sha256 in the receipt  | exactly 1
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex ^RESULT PASS$ | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_INPUT_ROOT_01.txt | regex ^PASS 08 input root .* expected /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1$ | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_INPUT_ROOT_01.txt | regex ^PASS 06 and 07 input root .* expected /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1$ | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv | regex ^20261006\t133\t\S+\t28961202176\t2026-12-07T11:22:51\S+\tc28be9c0ce3b\w+\t2026-12-13T13:49:50\S+\t2026-12-13T13:50:37\S+\t431aca2358d1\w+\t | exactly 1
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv | regex ^20261007\t133\t\S+\t28961202176\t2026-12-09T01:36:13\S+\ta11df3c004a4\w+\t2026-12-13T13:50:39\S+\t2026-12-13T13:51:27\S+\ta3034e32c9c2\w+\t | exactly 1
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv | regex ^20261008\t133\t\S+\t28961202176\t2026-12-13T11:51:56\S+\tbc85b9a33128\w+\t2026-12-13T13:51:29\S+\t2026-12-13T13:52:43\S+\t7184f55a888f\w+\t | exactly 1
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv | 16ab328cec8df519b368c20b6b36f01a37e011c78cbbaab01de2edcf23c3f712
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex ^SAVED 20261006 \S+ 9\d\d \w+ equal to 133 True$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex ^SAVED 20261007 \S+ 9\d\d \w+ equal to 133 True$ | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex ^SAVED 20261008 \S+ 9\d\d \w+ equal to 133 True$ | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex ^PASS \d+ P2 ledger size and time before = after  | exactly 3
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex ^PASS \d+ X3 rows .* expected 3299254$ | exactly 3
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\check_readback06_01.txt | a8d11c473eeba4f2bcb6131a31e840333d7f8d117cc9dccb27b2c3920ab434a9
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\check_readback06_01.txt | regex ^  remote PASS rows for the first window: observed 962 expected 962$ | exactly 1
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_04_readback06.txt | 8 | contains "2026-12-07T01:13:37.215776+08:00"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\duration06_01.txt | 1 | contains "finished 2026-12-07T11:24:17+08:00 exit 0"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\duration06_01.txt | 2 | contains "3,299,254 rows, 5858 windows"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_FIRST_HOUR_20261211.md | 15 | contains "三臂逐行逐位相同，失败 0"
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\check_readback07_01.txt | 2cbb64befebdf8d38493f492a0beca203a576150e75372b6abf58b65c1488fc5
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\check_readback07_01.txt | regex ^  remote PASS rows for the first window: observed 962 expected 962$ | exactly 1
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_11_readback07.txt | 8 | contains "2026-12-07T21:15:40.612590+08:00"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\status_first_hour_01_d.txt | 11 | contains "finished_at.txt 2026-12-09T01:37:31+08:00"
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | 9599d9997bf0fe9a20d03ae884a15962df9cb4656a2d5e6ae125076810154cc8
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | regex ^  remote PASS rows for the first window: observed 962 expected 962$ | exactly 1
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | 113 | contains "fetchone()[0];assert actual==count"
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\s0pre_fetch133_20261006.txt | regex ^ROWS 5858 STREAM_SHA256 \w+ WINDOWS 5858 ZERO_ROW_WINDOWS 0$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\s0pre_fetch133_20261007.txt | regex ^ROWS 5858 STREAM_SHA256 \w+ WINDOWS 5858 ZERO_ROW_WINDOWS 0$ | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\s0pre_fetch133_20261008.txt | regex ^ROWS 5858 STREAM_SHA256 \w+ WINDOWS 5858 ZERO_ROW_WINDOWS 0$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1091_receipts133_01.txt | regex ^/dev/nvme1n1p1 +983349346304 +897306238976 +76024299520 +93% /mnt/p5plus$ | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1091_receipts133_01.txt | regex ^/dev/nvme0n1p2 +1967317549056 +1730642440192 +136665288704 +93% /$ | exactly 1
C36 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\s06_join\run_join_241_r1.sh | 5 | contains "NAS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205;"
C37 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\s06_join\run_join_241_r1.sh | regex ^  \{.host.: .133., .range.: \[\d+, \d+\], .path.: .\$NAS/s06_133_ | exactly 7
C38 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_join_verify.txt | 8 | contains "JOIN_OK windows 5858 actions 3150786"
C39 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_63_share_job.txt | regex ^NAS_WRITE_TEST windows 429 shards 858 bytes 12155075807 write_s 703\.7 MB_per_s 17\.3  | exactly 2
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_INPUT_ROOT_01.txt | regex ^PASS 08 wrapper on the PC = wrapper digest in the launch record .* observed a3ee0ecddba5\w+  | exactly 1
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | 24 | contains "assert sha(args.inputs/'windows.jsonl')=='7ebad77db0aa"
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | 67 | contains "assert hashlib.sha256(raw).hexdigest()==row['payload_sha256']"
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex ^CONTROL .* as required$ | exactly 22
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | regex NOT AS REQUIRED | exactly 0
C45 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt | ef12b94c7e0f33b3bc1c4a92fd10d3c86bd5912f1006c9c9873706e20bb8c669
C46 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\PLAN_DIGESTS_CL1091_01.txt | 4cb0fcfec5d9c72833557d882e9649ba606fc0a2ec0e7972301edd3d112c7be3
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\PLAN_DIGESTS_CL1091_01.txt | regex ^2026-12-13T13:49:31\+08:00$ | exactly 1
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1091_receipts133_01.txt | 1 | contains "PC_START 2026-12-13T13:49:37"
C49 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\tools\check_input_root.py | 00f141ff7abcb369cac0805aad337b47819b6b71ffaf4824be1b44f13085c2af
N01 | nocode | 本会话这次的动作：133 上四次只读调用，其余在本机读已存文件
N02 | nocode | 由核对结果推出的判断，依据写在同一条里
N03 | nocode | 对已有记录范围的说明与建议，找过的位置写在句中
N04 | nocode | 没有查到或没有量过的事，以及按 C39 的速度所作的除法：28,961,202,176 字节除以每秒 17.3 MB，约 1,674 秒
N05 | nocode | 本会话自己的检索动作，如实列出
```
