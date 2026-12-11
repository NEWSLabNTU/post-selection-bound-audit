# CL447：构建结束——0019、0020 PASS，驱动正常结束（2026-11-23）

- 用处：20 批全部写完并逐批通过构建内的核验；按 CL551，完成数只由逐批核过的回执给出。这份报告记录构建结束这一轮按 RUNBOOK v4b 第 6–8 步做的事，以及最终 20 批报告之前要审查方裁定的三件事。
- 时间：未注明的是本机时钟；243 慢约 176 秒。标“243”的是 243 的时钟。
- 上一份：`REPORT_CL447_0019_RELEASE_20261123_0806.md`。本份不取代它，只往后记。

## 0. 结论

1. **v8 以 2（DRIVER_GONE）退出**，退出轮 `20261123T085751`（243：08:54:54）。驱动在 243 的 08:48:38 写下 `driver_end`，剩余列表为空。
2. **0020 PASS（243：08:33:28），0019 PASS（243：08:48:38）。** 进度里 PASS 20/20。按 RUNBOOK v4b 第 6 步的定义（20 批都 PASS 且 driver_end 没有剩余），这是**正常结束**，不是事故。
3. **0019 的 17 项核对全过；其中 R2 一项（WRITE 退出 1 由 write_accept 接受）就是放行的事后确认**（第 7 步）。
4. **0020 的回执只读取回一次**（包装器 #2115，rc 0），17 项核对全过；CL551 指定的三项比较（批次号、尝试号、回执摘要对进度行）全符。
5. **存有 17 项核对的批次：0013–0020，共 8 批。** 0001–0012 的 12 批有 PASS 行、回执与进度行对应，但没有 17 项核对（补核待裁定）。
6. **盘点脚本对 0020 印了 STOP（“no local receipt”）：** 它的输入里没有取回的那份回执。没有改它，没有写新版本，见第 4 节；最终报告之前请审查方裁定（第 7 节）。
7. 按规定不重启监视。**中转从此没有监视。**

## 1. 退出轮

v8 的输出（后台任务输出文件，原样）：

```text
START_GATE OK
DRIVER_GONE D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/raw/watch_v3g_v7/state_20261123T085751
exit 2
exit 0
```

（第二个 `exit 0` 是后台命令外层 `echo "exit $?"` 印的，值是 `start` 步骤的退出码；v8 自己的退出码是上一行的 2。）

最后两批的经过（243，取自 `raw/watch_v3g_v7/state_20261123T085751.txt` 的 events 与 progress）：

| 时间（243） | 事件 |
|---|---|
| 08:10:37 | 0019 EXPECT 结束（0）；0020 开始 XCHECK |
| 08:10:38 | 0019 期望集合判定 PASS，开始 VERIFY |
| 08:25:47 | 0019 VERIFY 结束（0） |
| 08:28:10 | 0020 XCHECK 结束（0，xcheck True）；0019 开始 XCHECK |
| 08:28:12 | 0020 两次快照 True |
| 08:33:28 | **0020 PASS**，回执 `4b6e9859…`，47,575,838,025 B，10,827.4 s |
| 08:43:16 | 0019 XCHECK 结束（0，xcheck True） |
| 08:43:18 | 0019 两次快照 True |
| 08:48:38 | **0019 PASS**，回执 `942ad64e…`，56,241,868,147 B，14,840.0 s；同一秒 `driver_end`，剩余为空 |

退出轮的状态：243 上本账号只剩 `memwatch.sh`（pid 1615651，补充 09 起本任务自己的内存记录脚本），没有驱动与构建进程；负载 3.61；可用内存 49,153,000 kB；swap 剩 9,972 kB；`/mnt/disk1` 空闲 5,476,053,303,296 B，高于 4.00 TB 的线。

## 2. 回执（第 6、7 步）

`receipts 20261123T085751 20261123T075553`：两轮之间新的 PASS 行 2 条。0019 核了 17 项；0020 不在轮询的载荷里（状态脚本只收 `001[0-9]`），所以末行是 `RECEIPTS NOT_IN_PAYLOAD`、rc 3，这是 RUNBOOK v4b 第 8 步事先写明的情形，不是 STOP。

```text
BOUND b2a5be293e156b9860efef8e2dc189b9ee8d796fb915316922e0fefb04471f5f code/s14/unpack_v1.py
BOUND 2f64d6b448521014f27d06bae128b77bf27c86b2dc5cc2de78859e2e5ac87130 code/watch_0013/verify_receipt_v1.py
BOUND 34b1c33d99477d38cfa42564712aa39914d5f8f49c33ab3f5b065c65c5f56ed8 code/cl471_rule_check.py
BOUND ff5603c24080345717643c721107e674c4e3cbbecc76ca549454443b81c2dc76 deploy/wf_config_v5g.json
BOUND 39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146 ../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md
NEW rows=2 passed_total=20/20
ROW train-s02-batch-0020 attempt=1 PASS 2026-11-23T08:33:28+0800
RECEIPT 0020 NOT_IN_PAYLOAD (state script glob 001[0-9])
ROW train-s02-batch-0019 attempt=1 PASS 2026-11-23T08:48:38+0800
R1 progress line                             OK 942ad64e32e06b20c7a07f5293520f9818c66266cedd05814d2dc6ef87eac86c
R1 status                                    OK 
R1 config                                    OK ff5603c2
R2 EXPECT, VERIFY, XCHECK exit codes         OK {'EXPECT': 0, 'VERIFY': 0, 'WRITE': 1, 'XCHECK': 0}
R2 WRITE exit 1 by write_accept              OK 9 checks; listed ['0002', '0003', '0005', '0008', '0013', '0019']
R3 H = S = A + class I                       OK H=37185 S=37185 A=37184 class_I=1
R3 class counts                              OK 
R3 H against S                               OK 
R4 provenance                                OK 
R4 guarded scene reads                       OK 3538
R4 census                                    OK 
R5 keys                                      OK 37185
R5 provenance pairs                          OK 
R5 values                                    OK 
R6 product acceptance                        OK 
R6 two snapshots                             OK 
R6 space gate                                OK 
BATCH train-s02-batch-0019 attempt=1 records=37185 targets_A=37184 h5_bytes=56241868147 seconds=14840.0
RECEIPT_CHECK CHECKS_PASS checks=17
RULE_CHECK rule_check receipts=12 not_matching=0
RECEIPTS NOT_IN_PAYLOAD
train-s02-batch-0010 attempt-1 OK   PASS e02a3aed00a8a782
train-s02-batch-0011 attempt-1 OK   FAILED 969e2a062c1d101d
train-s02-batch-0011 attempt-2 OK   FAILED 8206cfcca1d9c2a5
train-s02-batch-0011 attempt-3 OK   PASS 56ca7227927cd0b0
train-s02-batch-0012 attempt-1 OK   PASS 28b5d5b9b695fabf
train-s02-batch-0013 attempt-1 OK   PASS 6f87dbda7467dcf4
train-s02-batch-0014 attempt-1 OK   PASS 286bc3a14baa76d2
train-s02-batch-0015 attempt-1 OK   PASS d5e81b5cc446a65f
train-s02-batch-0016 attempt-1 OK   PASS 4ee58923e3f61b46
train-s02-batch-0017 attempt-1 OK   PASS c902bacdc70c5a69
train-s02-batch-0018 attempt-1 OK   PASS 9e92b264bfbf0b01
train-s02-batch-0019 attempt-1 OK   PASS 942ad64e32e06b20
RECEIPT_ROWS CHECKS_PASS receipts=12
```

## 3. DRIVER_GONE 的两项判断与 0020 的回执（第 6、8 步）

`exit2`（未改的两份脚本，在轮询之后计算）：

```text
2026-11-22T17:33:33+0800 0013 shell_end WRITE   1 
2026-11-23T07:31:05+0800 0019 shell_end WRITE   1 
OUTSIDE_LOG 0001 passed=2026-11-21T11:25:40+08:00 first_tick=2026-11-21T20:32:59+08:00 done_at_first=4
OUTSIDE_LOG 0002 passed=2026-11-21T13:53:14+08:00 first_tick=2026-11-21T20:32:59+08:00 done_at_first=4
OUTSIDE_LOG 0003 passed=2026-11-21T17:16:33+08:00 first_tick=2026-11-21T20:32:59+08:00 done_at_first=4
OUTSIDE_LOG 0004 passed=2026-11-21T18:39:23+08:00 first_tick=2026-11-21T20:32:59+08:00 done_at_first=4
WAITING 0019 passed=2026-11-23T08:48:38+08:00 age_min=6 started=False
WAITING 0020 passed=2026-11-23T08:33:28+08:00 age_min=21 started=True
SUMMARY now_243=2026-11-23T08:54:54+08:00 passed=20 verified=14 outside_log=4 hits=0
```

- 告警只有两行 `WRITE 1`（0013、0019），都在确认表 v4 里；没有别的告警。
- 中转两类情形都是 0。0019、0020 是 `WAITING`：PASS 后 6 分钟、21 分钟，CL471 的日志里还没有 `verified` 行，没有超过 2 小时。之后没有监视看它们；最终报告写作时，我只读一次 CL471 的日志，照实写当时的情况。

0020 的回执，只读取回一次（`code/watch_v8/f243_receipt_0020_v1.sh`，`fef883a4…`，经原版 `ssh_log.py`，首条命令是 `nvidia-smi`，不写文件）。标准错误：

```text
0, 15237 MiB
2026-11-23T08:56:07+08:00
receipts_0020=1
```

标准输出（base64 的 tar）存于 `records/watch_v8/fetch_0020_20261123T085751.txt`，包装器编号 #2115。对同一轮加上这份文件再做 `receipts`，并运行 CL551 指定的 `check_receipt_row_0020_v1.py`（`d2babb18…`）：

```text
BOUND b2a5be293e156b9860efef8e2dc189b9ee8d796fb915316922e0fefb04471f5f code/s14/unpack_v1.py
BOUND 2f64d6b448521014f27d06bae128b77bf27c86b2dc5cc2de78859e2e5ac87130 code/watch_0013/verify_receipt_v1.py
BOUND 34b1c33d99477d38cfa42564712aa39914d5f8f49c33ab3f5b065c65c5f56ed8 code/cl471_rule_check.py
BOUND ff5603c24080345717643c721107e674c4e3cbbecc76ca549454443b81c2dc76 deploy/wf_config_v5g.json
BOUND 39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146 ../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md
NEW rows=2 passed_total=20/20
ROW train-s02-batch-0020 attempt=1 PASS 2026-11-23T08:33:28+0800
R1 progress line                             OK 4b6e9859f2d885d62dc60bf44177ec3b322de2ca210d778013119dc93403c4c3
R1 status                                    OK 
R1 config                                    OK ff5603c2
R2 EXPECT, VERIFY, XCHECK exit codes         OK {'EXPECT': 0, 'VERIFY': 0, 'WRITE': 0, 'XCHECK': 0}
R2 WRITE exit 0                              OK 
R3 H = S = A + class I                       OK H=31456 S=31456 A=31456 class_I=0
R3 class counts                              OK 
R3 H against S                               OK 
R4 provenance                                OK 
R4 guarded scene reads                       OK 2689
R4 census                                    OK 
R5 keys                                      OK 31456
R5 provenance pairs                          OK 
R5 values                                    OK 
R6 product acceptance                        OK 
R6 two snapshots                             OK 
R6 space gate                                OK 
BATCH train-s02-batch-0020 attempt=1 records=31456 targets_A=31456 h5_bytes=47575838025 seconds=10827.4
RECEIPT_CHECK CHECKS_PASS checks=17
ROW train-s02-batch-0019 attempt=1 PASS 2026-11-23T08:48:38+0800
R1 progress line                             OK 942ad64e32e06b20c7a07f5293520f9818c66266cedd05814d2dc6ef87eac86c
R1 status                                    OK 
R1 config                                    OK ff5603c2
R2 EXPECT, VERIFY, XCHECK exit codes         OK {'EXPECT': 0, 'VERIFY': 0, 'WRITE': 1, 'XCHECK': 0}
R2 WRITE exit 1 by write_accept              OK 9 checks; listed ['0002', '0003', '0005', '0008', '0013', '0019']
R3 H = S = A + class I                       OK H=37185 S=37185 A=37184 class_I=1
R3 class counts                              OK 
R3 H against S                               OK 
R4 provenance                                OK 
R4 guarded scene reads                       OK 3538
R4 census                                    OK 
R5 keys                                      OK 37185
R5 provenance pairs                          OK 
R5 values                                    OK 
R6 product acceptance                        OK 
R6 two snapshots                             OK 
R6 space gate                                OK 
BATCH train-s02-batch-0019 attempt=1 records=37185 targets_A=37184 h5_bytes=56241868147 seconds=14840.0
RECEIPT_CHECK CHECKS_PASS checks=17
RULE_CHECK rule_check receipts=12 not_matching=0
RULE_CHECK rule_check_extra receipts=1 not_matching=0
RECEIPTS CHECKS_PASS
one PASS row             OK observed=1 expected=1
receipt at that attempt  OK observed=['runtime/train-s02-batch-0020/attempt-1/BATCH_RECEIPT.json'] expected='runtime/train-s02-batch-0020/attempt-1/BATCH_RECEIPT.json'
1 batch id               OK observed='train-s02-batch-0020' expected='train-s02-batch-0020'
2 attempt                OK observed=1 expected=1
3 receipt SHA-256        OK observed='4b6e9859f2d885d62dc60bf44177ec3b322de2ca210d778013119dc93403c4c3' expected='4b6e9859f2d885d62dc60bf44177ec3b322de2ca210d778013119dc93403c4c3'
receipt status           OK observed='PASS' expected='PASS'
RECEIPT_ROW_0020 CHECKS_PASS
```

## 4. 盘点脚本对 0020 印 STOP（没有处理，待裁定）

未改的 `code/watch_v8/receipt_inventory_v1.py`（`876f25fa…`），输入加了这一轮的两份 17 项输出：

```text
0001 a2 bound=OK   items17=NONE config=wf_config_v4.json from=code/versions/runtime observed=0001:2:0785c635eb0d142770774833ad7235fd9d45b86c95d56911aaee6c14509c7b34 expected=0001:2:0785c635eb0d142770774833ad7235fd9d45b86c95d56911aaee6c14509c7b34
0002 a1 bound=OK   items17=NONE config=wf_config_v4.json from=code/versions/runtime observed=0002:1:3d2ca88036713b8396dcbdb2d52a1635e820957beb58b4e48f6ba385b6142b6d expected=0002:1:3d2ca88036713b8396dcbdb2d52a1635e820957beb58b4e48f6ba385b6142b6d
0003 a1 bound=OK   items17=NONE config=wf_config_v4.json from=code/versions/runtime observed=0003:1:a5de99d187fd1ae8092a8b33071aee4c81c58915a759ccab6b32d527616dcb2c expected=0003:1:a5de99d187fd1ae8092a8b33071aee4c81c58915a759ccab6b32d527616dcb2c
0004 a1 bound=OK   items17=NONE config=wf_config_v4.json from=code/versions/runtime observed=0004:1:ef9ad3c3ddb01ac6da0eacd2cb64a1618103fbd192b4eb24c09c4b356b06c579 expected=0004:1:ef9ad3c3ddb01ac6da0eacd2cb64a1618103fbd192b4eb24c09c4b356b06c579
0005 a1 bound=OK   items17=NONE config=wf_config_v4.json from=code/versions/runtime observed=0005:1:9db06b44f5935bb67882fe7ca43842b2778571bbd2d9adcc7b2f1da3a26e297f expected=0005:1:9db06b44f5935bb67882fe7ca43842b2778571bbd2d9adcc7b2f1da3a26e297f
0006 a2 bound=OK   items17=NONE config=wf_config_v5b.json from=code/versions/runtime observed=0006:2:f73291c69d87208165520da0048a93cc6fa2ddefc5d50773fe46b84dda781bfb expected=0006:2:f73291c69d87208165520da0048a93cc6fa2ddefc5d50773fe46b84dda781bfb
0007 a1 bound=OK   items17=NONE config=wf_config_v5b.json from=code/versions/runtime observed=0007:1:cf82a6284ca35f7de4c48971139655af5b66dc621d603b2f107ec0ece667ec55 expected=0007:1:cf82a6284ca35f7de4c48971139655af5b66dc621d603b2f107ec0ece667ec55
0008 a1 bound=OK   items17=NONE config=wf_config_v5b.json from=code/versions/runtime observed=0008:1:d291df0164d1234e735a5007916cdef23918e3c6bdee03dcade47b8eed228d4a expected=0008:1:d291df0164d1234e735a5007916cdef23918e3c6bdee03dcade47b8eed228d4a
0009 a1 bound=OK   items17=NONE config=wf_config_v5b.json from=code/versions/runtime observed=0009:1:98babe99a143a3df536133e814471ebc4be94e9e8f5f0f1cff0fd71212b801a2 expected=0009:1:98babe99a143a3df536133e814471ebc4be94e9e8f5f0f1cff0fd71212b801a2
0010 a1 bound=OK   items17=NONE config=wf_config_v5c.json from=poll observed=0010:1:e02a3aed00a8a782368972c57519c5c01c93b96f53fc40b56021f805175e0b19 expected=0010:1:e02a3aed00a8a782368972c57519c5c01c93b96f53fc40b56021f805175e0b19
0011 a3 bound=OK   items17=NONE config=wf_config_v5e.json from=poll observed=0011:3:56ca7227927cd0b0007c678f4d8a49649d8fb4807cd2b6d5181a5223d72bfb29 expected=0011:3:56ca7227927cd0b0007c678f4d8a49649d8fb4807cd2b6d5181a5223d72bfb29
0012 a1 bound=OK   items17=NONE config=wf_config_v5d.json from=poll observed=0012:1:28b5d5b9b695fabf5cae4c2a0f931a7e1539476c0817d4a4efa8b8f1461d792f expected=0012:1:28b5d5b9b695fabf5cae4c2a0f931a7e1539476c0817d4a4efa8b8f1461d792f
0013 a1 bound=OK   items17=YES  config=wf_config_v5g.json from=poll observed=0013:1:6f87dbda7467dcf4655887cc8f785401335216f8e7139d3588bfd8dcacd58667 expected=0013:1:6f87dbda7467dcf4655887cc8f785401335216f8e7139d3588bfd8dcacd58667
0014 a1 bound=OK   items17=YES  config=wf_config_v5g.json from=poll observed=0014:1:286bc3a14baa76d279f6ca7c34b9eb7688dde521bd1429ef9fbfef1c168ddd97 expected=0014:1:286bc3a14baa76d279f6ca7c34b9eb7688dde521bd1429ef9fbfef1c168ddd97
0015 a1 bound=OK   items17=YES  config=wf_config_v5g.json from=poll observed=0015:1:d5e81b5cc446a65f567f5aa3c5b13f80bb6d9814eeedec15298e51f1143d83bd expected=0015:1:d5e81b5cc446a65f567f5aa3c5b13f80bb6d9814eeedec15298e51f1143d83bd
0016 a1 bound=OK   items17=YES  config=wf_config_v5g.json from=poll observed=0016:1:4ee58923e3f61b465a21f083fd9fb44339c6b48164abe9c67833194493c2af47 expected=0016:1:4ee58923e3f61b465a21f083fd9fb44339c6b48164abe9c67833194493c2af47
0017 a1 bound=OK   items17=YES  config=wf_config_v5g.json from=poll observed=0017:1:c902bacdc70c5a69e50f61610b3e5ec1af23f2cb32a8f9f333f86fbee9de00c4 expected=0017:1:c902bacdc70c5a69e50f61610b3e5ec1af23f2cb32a8f9f333f86fbee9de00c4
0018 a1 bound=OK   items17=YES  config=wf_config_v5g.json from=poll observed=0018:1:9e92b264bfbf0b0178f7bb3cdf0e4098049d29633bdb17e5e19cdc95d39329c9 expected=0018:1:9e92b264bfbf0b0178f7bb3cdf0e4098049d29633bdb17e5e19cdc95d39329c9
0019 a1 bound=OK   items17=YES  config=wf_config_v5g.json from=poll observed=0019:1:942ad64e32e06b20c7a07f5293520f9818c66266cedd05814d2dc6ef87eac86c expected=0019:1:942ad64e32e06b20c7a07f5293520f9818c66266cedd05814d2dc6ef87eac86c
0020 a1 STOP no local receipt
COUNT progress_PASS=20 receipt_bound=19 items17=7 (of 20)
WITHOUT_ITEMS17 ['0001', '0002', '0003', '0004', '0005', '0006', '0007', '0008', '0009', '0010', '0011', '0012']
INVENTORY STOP
```

- **原因（读脚本源码查明，没有另跑诊断）：** 它只从两处找回执：最新一轮轮询的载荷（状态脚本只收 `001[0-9]`）和本地目录 `code/versions/runtime`。取回的 0020 文件不是它的输入，所以 0020 印 `STOP no local receipt`，0020 也没有计入 `items17`（它只统计绑定上的批次）。
- 0020 的回执与进度行对应，已由 CL551 指定的另一份脚本核过（第 3 节），17 项也已核过；但**盘点脚本本身给出的数是 receipt_bound=19、items17=7**。
- 按第 1 条停在这一项：没有改脚本，没有写 v2，没有换方法重算。完成数在这里如实写成：**17 项核对存档的批次 8 个（0013–0019 由盘点脚本列出，0020 由 `receipts_20261123T085751_extra.txt` 给出）**。这个“8”是两份脚本输出合起来读出的，不是一份脚本算出的。
- 为什么不按说明 02 的 B 节自己修：这一项给出的是最终报告里的完成数，属于交付物上的数字，不只是判断我自己的工具。拿不准时照规定停下问。

## 5. 时间推断偏差（照实）

上一份报告推断 0020 在 243 的 08:47–09:07 通过、0019 在 09:16–09:53 通过；实际是 08:33:28 和 08:48:38，**两批都早于推断的下限**。v8 三次轮询时 243 的 1 分钟负载是 3.78、3.93、3.61；原因没有查。

## 6. 照实说明

- 本轮运行的：RUNBOOK v4b 第 6 步（`receipts`、`exit2`）、第 8 步（取回一次与两项核对），CL551 的回执行核对，未改的盘点脚本，两份清单，扫描与摘要比对，只读查看。**没有写或改任何脚本。**
- **本会话对 243 的请求：** v8 的两次只读轮询 #2097、#2113，以及我这一次取回 #2115。编号与时间见 `records/watch_v8/build_end_listing_20261123T085751.txt`（只列名字，没有打开）。其中 #2080、#2088、#2095、#2101、#2107 也是发往 243 的调用，大约每 10 分钟一次，不是 v8 的轮询（v8 每 30 分钟一次），也不是我发出的；没有打开。
- 本机已经没有监视进程：清单里列出的 3 个 bash 进程是那条清单命令自己（它的命令行含有匹配的字样）。
- 243 上没有写入，没有发信号；`memwatch.sh` 没有动。
- **更正上一份报告：** `REPORT_CL447_0019_RELEASE_20261123_0806.md` 第 3 节写“243 首轮：负载 4.58”，这个值取错了轮次，是 EVENT 那一轮（`state_20261123T075553`，243 的 07:52:57）的负载。v8 首轮（`state_20261123T075732`，243 的 07:54:35）的 1 分钟负载是 3.78。同一行的可用内存与 swap 取自首轮，没有错。已交付的文件不改。

## 7. 最终 20 批报告之前要裁定的三件事

**(1) 0020 的完成数从哪一份脚本出。**
- 决定：写 `receipt_inventory_v2.py`，只多接受一个输入（取回的 0020 文件，作为第三个回执来源），比较项一项不减、预期不变；在已存的输出上只跑一次，不再向服务器发送。v1 与它的 STOP 输出原样保留，交付里列 v1→v2 的 diff。
- 推理：CL551 第 2 节第 3 条要求完成数由逐批核过的回执给出；v1 照它的设计看不到 0020。
- 主要风险：这是在看到 STOP 之后才加输入。我认为不算放宽：STOP 是因为输入不全，不是因为值不符；预期值的含义不变。若审查方认为这算改判据，就不写。
- 备选：直接用第 3 节的两份输出报 0020。不选的原因：最终报告里的“8 批”就得由两份脚本合读，不是一份脚本算出的数。

**(2) 0001–0012 的 17 项补核**（前几轮问过，没有得到答复）。
- 决定：未改的 `verify_receipt_v1.py` 每批运行一次，共 11 批，配置按补充 09 的对照表（0001–0005 v4，0006–0009 v5b，0010 v5c，0011 第 3 次尝试 v5e，0012 v5d）。0006 第 2 次尝试只续做了 XCHECK，要另写一份脚本，运行前先把它的 SHA 交给你。
- 推理：CL471 三颗种子开始的前提是 20 批都完成并核过身份；现在 12 批只有 PASS 行与对应的回执，没有 17 项核对。
- 主要风险：较早的批次可能因为配置或回执格式不同而报不符；报了就照第 1 条停下，这本身就是有用的信息。
- 备选：最终报告只写 8/20 已核。不选的原因：这样 CL471 开始的前提不够。

**(3) 243 上的 `memwatch.sh`（pid 1615651）。** 它是本任务补充 09 起运行的内存记录脚本，构建结束后仍在运行。CL513 规定“243 上不发任何信号”，所以我没有停它。决定：等审查方在派发里点名后再停；在那之前不动。

最终 20 批报告（逐批表、对 705,832 / 705,826 的合计、代码版本表、包括失败产物的空间账、构建主机与访问路径、不接触评估数据的声明、中转描述与“cause not established”、补充 13 §5 的句子核对、“构建脚本由执行方冻结、排练并自比”）在 (1)(2) 裁定之后写。

## 8. 破坏性命令扫描

范围自上一次最终扫描之前起（2026-11-23T00:02:00Z，UTC），留有重叠。

- 没有删除、移动、信号被运行。REMOVE 1 与脚本里的 OVERWRITE_FORM 是旧脚本的文本，本轮没有运行。
- APPEND：调用 2 的三项是上一轮会话记忆的追加（范围重叠，其中一行列了两次）；调用 16 的两项是往同一条命令里刚新建的清单文件 `build_end_listing_20261123T085751.txt` 追加两段。
- WRITE_NEW_FILE 与两项 EDIT_IN_PLACE 是本报告正文 `records/watch_v8/report_body_build_end_v1.md` 的新建与组装前的两处改动（第 5 节负载的说法、第 6 节加更正），它还没有交付；组装前第三处改动（本段）会出现在最终扫描里。
- 本轮的 Bash 调用都把 `set -C` 放在第一行，调用级的 REDIRECT 0 项；列出的 REDIRECT 都是脚本注释。NO_RESULT 是正在运行扫描的那次调用。
- v10 的已交付清单不含 CL551、0017、0018、0019 放行四份 SHA 列表；这四份另用 `sha256sum -c --quiet` 比对，共 367 行，输出 `records/watch_v8/last_delivery_rehash_20261123T085751.txt` 为空，退出码 0。

```text
CL447 destructive-command scan (discipline v3, rule 12)
script_sha256 b83f4daf771010b736a3982a2725470d804121a7feda697e40b4dd2cc52af753
scope: tool calls after the previous delivery (start given as 'since:2026-11-23T00:02:00.000Z', first record used 2026-11-23T00:01:51.739Z)
tool calls scanned: 24, 2026-11-23T00:02:09.264Z .. 2026-11-23T01:02:18.700Z
by tool: {'Bash': 19, 'mcp__ccd_turn__wrap_up': 1, 'mcp__ccd_turn__update_plan': 1, 'Write': 1, 'Edit': 2}
subagent transcripts with entries after the marker: 0; their tool calls: {}
script files scanned: 128; named in a call but absent locally: []
hits: {'APPEND': 5, 'EDIT_IN_PLACE': 2, 'NO_RESULT_RECORDED': 1, 'OVERWRITE_FORM': 5, 'REDIRECT_WITHOUT_NOCLOBBER': 20, 'REMOVE': 1, 'WRITE_NEW_FILE': 1}
REMOVE: 1
MOVE: 0
SIGNAL: 0
earlier delivered files re-hashed: 1558; changed or absent: 0 []
APPEND                      call 2 2026-11-23T00:02:27.071Z Bash line:3 | cat >> "$M/cl447-wayformer-h5-build-in-progress.md" <<'EOF'
APPEND                      call 2 2026-11-23T00:02:27.071Z Bash line:14 | cat >> "$M/MEMORY.md" <<'EOF'
APPEND                      call 16 2026-11-23T01:00:15.653Z Bash line:5 | powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='bash.exe'\" | Where-Object { \$_.CommandLine -match 'watch_v3g_v|steps_v8_v3b|start_v8_v2' } | Select-Object ProcessId, CommandLine | Form
APPEND                      call 16 2026-11-23T01:00:15.653Z Bash line:6 | echo "(end; nothing listed above = none)" >> records/watch_v8/build_end_listing_20261123T085751.txt
WRITE_NEW_FILE              call 20 2026-11-23T01:01:48.753Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\records\watch_v8\report_body_build_end_v1.md
EDIT_IN_PLACE               call 22 2026-11-23T01:02:08.350Z Edit | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\records\watch_v8\report_body_build_end_v1.md
EDIT_IN_PLACE               call 23 2026-11-23T01:02:10.997Z Edit | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\records\watch_v8\report_body_build_end_v1.md
NO_RESULT_RECORDED          call 24 2026-11-23T01:02:18.700Z Bash | {"command": "set -C\ncd /d/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build || exit 1\nsha256sum -c --quiet SHA256SUMS_CL551_PINS_V3_ENABLED_20261123_0233.txt SHA256SUMS_0017_PASS_20261123_0457.
APPEND                      script code/s14/append_access_log_v1.py:26 | with open(log, 'ab') as f:
REMOVE                      script code/s14/gen_delete_for_review_v1.py:39 | rm -rf --one-file-system @PATH@
OVERWRITE_FORM              script code/watch_v8/make_test_v3.py:32 | with open(p, 'r+b') as f:
OVERWRITE_FORM              script code/watch_v8/make_test_v3.py:35 | f.truncate()
OVERWRITE_FORM              script code/watch_v8/make_test_v3.py:122 | for gone in ('replace_file(', "'r+b'", '.truncate('):
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/start_v8_v1.sh:4 | # The last line "exit <n>" is the watch's exit code, as with v7.  Refusal: exit 8.
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/start_v8_v2.sh:5 | # "exit <n>" is the watch's exit code, as with v7 (a task trailer line may follow it).  Refusal: exit 8, no "exit" line.
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v1.sh:3 | #   release   <watch output> <S>                 the one release attempt for EVENT poll S
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v1.sh:4 | #   start     <S of the release>                 first start and every restart
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v1.sh:5 | #   poststart <S of the release> <S before this start> <v8 output>   checks on the first judged poll of this start
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v1.sh:7 | #   exit2     <S>                                the two judgements the watch skips at DRIVER_GONE
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v2.sh:3 | #   release   <watch output> <S>                 the one release attempt for EVENT poll S
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v2.sh:4 | #   start     <S of the release>                 first start and every restart
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v2.sh:5 | #   poststart <S of the release> <S before this start> <v8 output>   checks on the first judged poll of this start
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v2.sh:7 | #   exit2     <S>                                the two judgements the watch skips at DRIVER_GONE
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3.sh:3 | #   release   <watch output> <S>                 the one release attempt for EVENT poll S
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3.sh:4 | #   second    <watch output> <S>                 CL545: the one query, then the one second attempt
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3.sh:5 | #   start     <S of the release | second:S>      first start and every restart
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3.sh:6 | #   poststart <S of the release | second:S> <S before this start> <v8 output>   checks on the first judged poll of this start
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3.sh:8 | #   exit2     <S>                                the two judgements the watch skips at DRIVER_GONE
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3b.sh:3 | #   release   <watch output> <S>                 the one release attempt for EVENT poll S
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3b.sh:4 | #   second    <watch output> <S>                 CL545: the one query, then the one second attempt
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3b.sh:5 | #   start     <S of the release | second:S>      first start and every restart
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3b.sh:6 | #   poststart <S of the release | second:S> <S before this start> <v8 output>   checks on the first judged poll of this start
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3b.sh:8 | #   exit2     <S>                                the two judgements the watch skips at DRIVER_GONE
OVERWRITE_FORM              script code/watch_v8/test_release_v2.py:125 | with open(p, 'r+b') as f:
OVERWRITE_FORM              script code/watch_v8/test_release_v2.py:128 | f.truncate()
```

报告之后的最终扫描：`records/watch_v8/scan_final_20261123T085751.txt`。
