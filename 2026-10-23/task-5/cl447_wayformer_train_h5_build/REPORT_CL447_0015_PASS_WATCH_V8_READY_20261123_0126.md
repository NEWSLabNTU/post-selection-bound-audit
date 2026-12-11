# CL447：0015 PASS；0019 的监视 v8 已备好、未放行；两件事请裁定（2026-11-23）

- 用处：Wayformer 三颗种子要等 20 批训练 H5 齐全并逐批核过身份才能开训。v8 只为最后两批继续有监视，不改任何一条通过标准。
- 裁定：`cl534_server_first_and_three_rulings/RULING_CL447_WATCH_V8.md` `bb23d7771f64537b7e46895219c3ed9b2ef7a88e073c1e26657a72d62fc8f0dc`；补充 `cl536_rulings_0025/NOTE_02_r2_SUPPLEMENT_01.md` `d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`。
- 时间：未注明的是本机时钟；243 慢约 175 秒。

## 0. 结论

1. **0015 PASS，回执 17 项通过；16/20。** v7 已重启并通过启动后核对。
2. **v8 的放行、演练、启动与启动后核对已冻结（pins `eb882b3ceb943d1bf7bda2a54eae72af022756059b7174f2aa83ca9174b0bce5`），替身测试 58 例全部如预期。** 真正的确认表、v8、尝试标记都没有创建；裁定要求的那次演练留到事件时。
3. **请裁定一：条件 (b) 有缺陷，是我提案时漏掉的（第 3 节）。** 不补这一句时，0019 若在等串行锁，我会照裁定停下，最后两批就没有监视。
4. **请裁定二：第二轮审查找到的辅助脚本缺陷没有改（第 4 节）。** 生成器自己的计数守卫报了不符，按适用说明 02 C 停下，没有改数重跑。放行与启动闸不受这些缺陷影响。
5. **我违反了一次纪律第 9 条：** 测试 v2 在它自己新建的替身目录里原地改写了副本（第 6 节）。t1 原样留着；结论只用不含改写的 t2。
6. 推断（243 时钟，见第 7 节）：0019 的 WRITE 在 06:07–06:55 结束，第 20 批在 08:06–09:37 通过。上一份报告写的 05:15–06:00 作废。

## 1. 0015

| 项 | 值 |
|---|---|
| 记录数 | 43,764 |
| 目标数（A） | 43,764 |
| 字节 | 66,192,011,175 |
| 秒 | 17587.8 |
| 回执 SHA-256 | `d5e81b5cc446a65f567f5aa3c5b13f80bb6d9814eeedec15298e51f1143d83bd` |
| manifest SHA-256（回执所记） | `617b4252dfe0a7c9c9ef2493c8745987fc8f45a2501e25e335da30d1ff3670b8` |

```text
BOUND b2a5be293e156b9860efef8e2dc189b9ee8d796fb915316922e0fefb04471f5f code/s14/unpack_v1.py
BOUND 2f64d6b448521014f27d06bae128b77bf27c86b2dc5cc2de78859e2e5ac87130 code/watch_0013/verify_receipt_v1.py
BOUND 34b1c33d99477d38cfa42564712aa39914d5f8f49c33ab3f5b065c65c5f56ed8 code/cl471_rule_check.py
BOUND ff5603c24080345717643c721107e674c4e3cbbecc76ca549454443b81c2dc76 deploy/wf_config_v5g.json
BOUND 39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146 ../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md
NEW rows=1 passed_total=16/20
ROW train-s02-batch-0015 attempt=1 PASS 2026-11-23T00:22:03+0800
R1 progress line                             OK d5e81b5cc446a65f567f5aa3c5b13f80bb6d9814eeedec15298e51f1143d83bd
R1 status                                    OK 
R1 config                                    OK ff5603c2
R2 EXPECT, VERIFY, XCHECK exit codes         OK {'EXPECT': 0, 'VERIFY': 0, 'WRITE': 0, 'XCHECK': 0}
R2 WRITE exit 0                              OK 
R3 H = S = A + class I                       OK H=43764 S=43764 A=43764 class_I=0
R3 class counts                              OK 
R3 H against S                               OK 
R4 provenance                                OK 
R4 guarded scene reads                       OK 3708
R4 census                                    OK 
R5 keys                                      OK 43764
R5 provenance pairs                          OK 
R5 values                                    OK 
R6 product acceptance                        OK 
R6 two snapshots                             OK 
R6 space gate                                OK 
BATCH train-s02-batch-0015 attempt=1 records=43764 targets_A=43764 h5_bytes=66192011175 seconds=17587.8
RECEIPT_CHECK CHECKS_PASS checks=17
RULE_CHECK rule_check receipts=9 not_matching=0
RECEIPTS CHECKS_PASS
```

没有核：243 上 H5 与 manifest 的字节。重启后的核对：

```text
C1 listed files                                          OK 8
C1 ssh_log.py                                            OK a921bbcc
C1 s_r25_state.sh                                        OK 7ace3cc7
C1 watch_flags_v2.py                                     OK 44047339
C1 relay_cases_v1.py                                     OK 15783205
C1 relay_rate_v1.py                                      OK d78cfcee
C1 watch_v3g_v6.sh                                       OK 5141a9d1
C1 watch_ack_v3.txt                                      OK 5731e1b6
C1 relay_reported.txt                                    OK e3b0c442
C2 listed files                                          OK 9
C2 watch_v3g_v7.sh                                       OK 46161b70
C2 full_state_v1.py                                      OK d0b38825
C2 make_watch_v7.py                                      OK 52087c38
C2 replay_wrapper_v2.py                                  OK 8a373d09
C2 rehearse_v7_v2.py                                     OK 7cfaee08
C2 first_poll_v2.py                                      OK db2205e2
C2 check_start_v2.py                                     OK c4cc6cc7
C2 make_v2_drafts.py                                     OK 4df5c5f5
C2 make_substitute_logs_v1.py                            OK 72f4f0c0
C3 rehearsal                                             OK 
C4 process list readable                                 OK 
C4 only v7 is running                                    OK ['38948:v7', '38488:v7', '16228:v7']
C5 first poll = logged stderr                            OK ssh#1804
START_CHECK CHECKS_PASS
poll state_20261123T005118; watch: running
STATE_SOURCE ssh#1804 host=10.4.42.243 rc=0 bytes=5045 passed_on=4065 sha256=4161fa2cd39056c3782a1193619c177d44d895dd564bf24934d2d355644182cd
window: 243 clock 2026-11-23T00:47:50 .. 2026-11-23T00:48:23; local clock 2026-11-23T00:50:45 .. 2026-11-23T00:51:18
relay cases (as the watch judged)
  case 1 (PASS over 2 h, not verified): 0
  case 2 (chunk line not ok, whole log): 0
  WAITING 0015 passed=2026-11-23T00:22:03+08:00 age_min=26 started=True
  SUMMARY now_243=2026-11-23T00:48:23+08:00 passed=16 verified=11 outside_log=4 hits=0
driver wf_driver_v3g present: True
batch 0015: running=none | last event: 2026-11-23T00:15:00+0800 0015 step two_snapshots  True | progress: [(1, 'PASS', '2026-11-23T00:22:03+0800')]
batch 0016: running=none | last event: 2026-11-22T23:33:53+0800 0016 step two_snapshots  True | progress: [(1, 'PASS', '2026-11-22T23:39:17+0800')]
events inside the window: 0
progress lines inside the window: 0
relay "verified" lines inside the window (local clock): 0
flag lines not acknowledged: 0
state /dev/sda1      15873632428032 10109421809664 5604184846336  65% /mnt/disk1
state MemAvailable:   23131552 kB
state SwapFree:             72 kB
FIRST_POLL COMPLETE
```

## 2. v8：备好了什么

- 事件时只按 `code/watch_v8/RUNBOOK_v2.md` 运行 `code/watch_v8/steps_v8_v1.sh`。放行只有一次尝试：先核 (a)(b)(c)，都成立才建两个新文件，再在存下的退出轮上演练一次（预期已写在 `release_v8_v2.py` 里）。
- 启动只经过启动闸：放行记录末行是 READY、三个新文件与 pins 的字节相符、没有回执 STOP、没有同目录的监视在跑。
- pins：

| 文件 | SHA-256 |
|---|---|
| `remote/watch_v3g_v7.sh` | `46161b703650f8472e4ba34f8070b93e4247730522c9929a0e3be8a80df261a6` |
| `remote/s_r25_state.sh` | `7ace3cc759da5ee42faff16e27444fbbdaa937acbe8acd2b482fd8d3423877d7` |
| `../cl131_post_seed2_tools/phase_b/ssh_log.py` | `a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2` |
| `records/s14/watch_ack_v3.txt` | `5731e1b62a32a77e028b1b770dc2100d444933c4d01b0af1d06a0fa92906428c` |
| `code/watch_flags_v2.py` | `440473398b1819ce06b2f750b2eb6f0c08bae528c3ea674f5dcc1715267782ee` |
| `code/watch_0013/relay_rate_v1.py` | `d78cfceef23e51cfdd95a6e4eab9feb00719907e1f27d0bbd2ca6a86a7e7b600` |
| `code/watch_v6/relay_cases_v1.py` | `15783205d53ca4d173ce77decd0e33af65007082c08311bfa75785969dd348ad` |
| `code/watch_v7/full_state_v1.py` | `d0b38825d921b71197a40118acc10c9048ee0ee1269528cef55e896e069f1d71` |
| `code/watch_v7/replay_wrapper_v2.py` | `8a373d09e44add5f52283336adbc495c8d617406c14bdf31e052f57422de6c05` |
| `code/wf_driver_v3g.py` | `476a5ba1050d1f3b241e3b02ca6b2f674b373ca55dbac034bfdb2af58f2ca186` |
| `deploy/wf_config_v5g.json` | `ff5603c24080345717643c721107e674c4e3cbbecc76ca549454443b81c2dc76` |
| `code/watch_0013/verify_receipt_v1.py` | `2f64d6b448521014f27d06bae128b77bf27c86b2dc5cc2de78859e2e5ac87130` |
| `code/s14/unpack_v1.py` | `b2a5be293e156b9860efef8e2dc189b9ee8d796fb915316922e0fefb04471f5f` |
| `code/cl471_rule_check.py` | `34b1c33d99477d38cfa42564712aa39914d5f8f49c33ab3f5b065c65c5f56ed8` |
| `../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md` | `39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146` |
| `code/watch_v8/check_receipts_v1.py` | `88aaafc04f8ed8a11e84f686a86e9df1183849de4d88ebd1c804fabaacf1bb34` |
| `code/watch_v8/release_v8_v2.py` | `d637fe798efe8fde0a4e3feec429fad20b40c783e410c87f2135c448bdb48882` |
| `code/watch_v8/start_gate_v1.py` | `369b5e217136730a194255357593675ac64ac8303ecf401540639f77336bbf52` |
| `code/watch_v8/start_v8_v2.sh` | `a9e1d22796f12ad0c0dba547516dc0f893b34d98339ad4fe2fd05681435e9b6b` |
| `code/watch_v8/steps_v8_v1.sh` | `a6fb749e023f5e80b756f9247866a168fc527cb47827f4b31d2935a38c3fc9fb` |
| `code/watch_v8/check_start_v4.py` | `4f9956f90aa4b171fc14d193cb8bd9bc687056cc4705a61c6f42c205c77800ee` |
| `code/watch_v8/first_poll_v3.py` | `e901e7fcded3dd2736f38e8fd14747f2b8e2ef8d1e26430c6990a9497ed99ed4` |
| `code/watch_v8/f243_receipt_0020_v1.sh` | `fef883a48418bde58d2b6a2631e118efc20cfbc41a56e9c703a9cfbb8337712f` |
| `code/watch_v8/RUNBOOK_v2.md` | `571496af8bf7814e5a2865f7828144cb6c174b4d844500b12b69f58be006d49a` |

与此前冻结值的对照：

```text
OK   a921bbcc ../cl131_post_seed2_tools/phase_b/ssh_log.py (records/watch_v7/unchanged_before.sha256)
OK   7ace3cc7 remote/s_r25_state.sh (records/watch_v7/unchanged_before.sha256)
OK   44047339 code/watch_flags_v2.py (records/watch_v7/unchanged_before.sha256)
OK   15783205 code/watch_v6/relay_cases_v1.py (records/watch_v7/unchanged_before.sha256)
OK   d78cfcee code/watch_0013/relay_rate_v1.py (records/watch_v7/unchanged_before.sha256)
OK   5731e1b6 records/s14/watch_ack_v3.txt (records/watch_v7/unchanged_before.sha256)
OK   46161b70 remote/watch_v3g_v7.sh (records/watch_v7/frozen_before_rehearsal.sha256)
OK   d0b38825 code/watch_v7/full_state_v1.py (records/watch_v7/frozen_before_rehearsal.sha256)
OK   8a373d09 code/watch_v7/replay_wrapper_v2.py (records/watch_v7/frozen_before_rehearsal.sha256)
OK   b2a5be29 code/s14/unpack_v1.py (records/watch_0016/frozen_before_check.sha256)
OK   2f64d6b4 code/watch_0013/verify_receipt_v1.py (records/watch_0016/frozen_before_check.sha256)
OK   34b1c33d code/cl471_rule_check.py (records/watch_0016/frozen_before_check.sha256)
OK   ff5603c2 deploy/wf_config_v5g.json (records/watch_0016/frozen_before_check.sha256)
OK   39b04247 ../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md (records/watch_0016/frozen_before_check.sha256)
OK   46161b70 remote/watch_v3g_v7.sh (records/watch_0016/frozen_before_check.sha256)
OK   d0b38825 code/watch_v7/full_state_v1.py (records/watch_0016/frozen_before_check.sha256)
OK   7ace3cc7 remote/s_r25_state.sh (records/watch_0016/frozen_before_check.sha256)
OK   44047339 code/watch_flags_v2.py (records/watch_0016/frozen_before_check.sha256)
OK   15783205 code/watch_v6/relay_cases_v1.py (records/watch_0016/frozen_before_check.sha256)
OK   a921bbcc ../cl131_post_seed2_tools/phase_b/ssh_log.py (records/watch_0016/frozen_before_check.sha256)
OK   46161b70 remote/watch_v3g_v7.sh (records/watch_v8/pins_draft.sha256)
OK   7ace3cc7 remote/s_r25_state.sh (records/watch_v8/pins_draft.sha256)
OK   a921bbcc ../cl131_post_seed2_tools/phase_b/ssh_log.py (records/watch_v8/pins_draft.sha256)
OK   44047339 code/watch_flags_v2.py (records/watch_v8/pins_draft.sha256)
OK   d78cfcee code/watch_0013/relay_rate_v1.py (records/watch_v8/pins_draft.sha256)
OK   2f64d6b4 code/watch_0013/verify_receipt_v1.py (records/watch_v8/pins_draft.sha256)
OK   15783205 code/watch_v6/relay_cases_v1.py (records/watch_v8/pins_draft.sha256)
OK   d0b38825 code/watch_v7/full_state_v1.py (records/watch_v8/pins_draft.sha256)
OK   8a373d09 code/watch_v7/replay_wrapper_v2.py (records/watch_v8/pins_draft.sha256)
OK   5731e1b6 records/s14/watch_ack_v3.txt (records/watch_v8/pins_draft.sha256)
OK   476a5ba1 code/wf_driver_v3g.py (records/watch_v8/pins_draft.sha256)
OK   ff5603c2 deploy/wf_config_v5g.json (records/watch_v8/pins_draft.sha256)
OK   e901e7fc code/watch_v8/first_poll_v3.py (records/watch_v8/pins_draft.sha256)
NOT_IN_ANY_EARLIER_LIST ['code/watch_v8/RUNBOOK_v2.md', 'code/watch_v8/check_receipts_v1.py', 'code/watch_v8/check_start_v4.py', 'code/watch_v8/f243_receipt_0020_v1.sh', 'code/watch_v8/release_v8_v2.py', 'code/watch_v8/start_gate_v1.py', 'code/watch_v8/start_v8_v2.sh', 'code/watch_v8/steps_v8_v1.sh']
PINS CHECKS_PASS pins=24 compared=16
```

替身测试（不是裁定的那次演练；`test_release_v3.py`）：

```text
SCOPE pins eb882b3ceb943d1bf7bda2a54eae72af022756059b7174f2aa83ca9174b0bce5, 24 files; poll state_20261123T005118
T01_all_hold_trailer         OK exit=0 
T02_no_trailer               OK exit=0 
T03_other_trailing_line      OK exit=1 
T04_trailer_other_code       OK exit=1 
T05_lock_wait                OK exit=1 
T06_expect_only_before       OK exit=1 
T07_other_batch_expect       OK exit=1 
T08_second_write             OK exit=1 
T09_second_alert             OK exit=1 
T10_other_batch_write        OK exit=1 
T11_only_other_batch         OK exit=1 
T12_write_rc_2               OK exit=1 
T13_write_killed             OK exit=1 
T14_driver_absent            OK exit=1 
T15_driver_elsewhere         OK exit=1 
T16_other_config             OK exit=1 
T17_other_config_sha         OK exit=1 
T18_relay_chunk              OK exit=1 
T19_exit_2                   OK exit=1 
T20_not_newest               OK exit=1 
T21_text_byte                OK exit=1 
T22_entry_byte               OK exit=1 
T23_b64_other                OK exit=1 
T24_meta_rc                  OK exit=1 
T25_source_rc                OK exit=1 
T26_two_events               OK exit=1 
T27_pin_differs              OK exit=1 
T28_pin_missing              OK exit=1 
T29_flags_differ             OK exit=1 
T30_printed_differs          OK exit=1 
T31_v8_exists                OK exit=1 
T32_ack_exists               OK exit=1 
T33_diff_exists              OK exit=1 
T34_earlier_attempt          OK exit=1 
T35_reported_unknown         OK exit=1 
T36_reported_known           OK exit=0 
T37_bash_relative            OK exit=1 
T38_rehearsal_fails          OK exit=1 
T39_wrong_stamp              OK exit=1 
R01_same_stamp_again         OK exit=8 
R02_second_attempt           OK exit=1 
S01_real_release_output      OK exit=0 
S02_no_record                OK exit=8 
S03_not_ready                OK exit=8 
S04_v8_byte                  OK exit=8 
S05_diff_byte                OK exit=8 
S06_ack_byte                 OK exit=8 
S07_list_other               OK exit=8 
S08_list_bak                 OK exit=8 
S09_pinned_file              OK exit=8 
S10_pins_file                OK exit=8 
S11_receipt_stop             OK exit=8 
S12_failed_rehearsal         OK exit=8 
C01_not_ready_yet            OK  
C02_second_instance          OK START_REFUSED a watch of this directory is already running: ['35440'] 
C03_poststart                OK STOP ['38948:v7', '38488:v7', '16228:v7', '35440:v8'] 
C04_exit_line                OK  
C05_first_poll_exit_3        OK  
PREP_TEST PASS cases=58 bad=0
window 2026-11-23T01:04:48+08:00 .. 2026-11-23T01:08:51+08:00; calls with the state script: 0; other calls (other scripts): 5
NO_SSH_CHECK CHECKS_PASS
E1 frozen    OK files=5 []
E1 pins      OK files=24 []
E2 records/watch_0019/watch_ack_v4.txt                OK absent
E2 remote/watch_v3g_v8.sh                             OK absent
E2 records/watch_0019/watch_v8.diff                   OK absent
E2 records/watch_v8/release_attempt_0019.txt          OK absent
E2 records/watch_0019                                 OK absent
E3 real release records OK []
AFTER_TEST CHECKS_PASS
```

- 没有测到：真实的一次 SSH 轮询经过 v8；“演练后被绑定文件变了”这一支；没有别的监视在跑时的 C4（测试时 v7 在跑，所以 C03 里 C4 印 STOP 是预期的）；带取回文件的回执核对。
- 按补充 01 第 2 点写明本机替身进程的命令行：`bash …/records/watch_v8/t*/…/rehearsal/*/watch_substitute.sh`；`bash …/records/watch_v8/t*/C01/t/b/remote/watch_v3g_v8.sh`（只打印一行并睡 25 秒的桩）。本机就是监视运行的机器。
- 按补充 01 第 1 点：解析脚本的自修不用在放行上，因为裁定第 2.3 条更具体。补充自 00:32 起适用。

243 上的只读查询（本轮两次；没有写入，没有信号）：
- `d243_write_to_expect_v1.sh`：部署的驱动与本机那份同为 `476a5ba1…`；0002、0003、0005、0008、0013 各有一条 `write_accept ok=True`（上次裁定里标“未核”的那句，驱动日志支持它）。配置那一项因我写错路径而没有核成；进程命令行里的前缀是 `ff5603c2…`。
- `f243_receipt_0020_v1.sh` 试运行：`receipts_0020=0`（0020 还没有），进度与空间台账两份文件正常解包。

## 3. 请裁定一：条件 (b)

```text
# 提请补一句裁定（未获批不执行）：0019 等串行锁时，条件 (b) 在正常情况下也不成立

v4，取代 v1–v3（都未交付）。相对 v3：第 3 项改用诊断脚本真实印出的字节；写明需要一次“第二次尝试”；去掉获批后的预跑。

- **用处：** 最后两批不失去监视，同时不放宽“write_accept 必须已通过”这个实质条件。
- **事实：** 驱动先做 `write_accept`（371–374 行），再在 `shell_step('EXPECT')` 里等串行锁（333–337 行），拿到锁才打印 `shell_start EXPECT`（339、298 行）。等锁期间没有这一行。v3g 下 0014 这样等了 1322.8 秒，0015 等了 1252.9 秒（`records/watch_v8/diag_243_run1.txt`）。0019 结束 WRITE 时只要另一批在 EXPECT 或 XCHECK 里持锁，就会出现。
- **我的错：** 我提出 (b) 时手里已有 0014、0015 等锁的记录，没有把它考虑进去。“EXPECT 已开始可以代替 write_accept 通过”仍然成立；错在它只是充分条件，不是必要条件。
- **现行裁定下：** (b) 不成立就不启动、停下报告。我照此执行，不等待、不重查。

## 建议补的原文

> 若第一次放行中 P、(a)、(c) 各项都成立、只有 (b) 不成立，而且退出轮的事件表里在那一行之后既没有 `driver_start`、也没有 0019 的任何一行：准许对同一个退出轮再做一次放行尝试；批准早于事件时，这两步在事件时连着做。这次尝试先在 243 上只读运行一次 `code/watch_v8/d243_write_to_expect_v2.sh`（`e724c43f46ca92ba4466f32b3b1fef6b9b3f5b19e57a236aaf53d8a20a1b4ffe`），输出绑定它自己的 ssh_log 记录且 rc 0。下面五项全部成立，视同 (b) 成立；任何一项不成立就停下报告，不再查询、不再尝试：
> 1. 输出含整行 `unparsed_lines 0`；
> 2. `ROW` 行里 0019 恰有一行 `shell_start WRITE`、一行 `shell_end WRITE`，后者 `rc=1`，时间与 (a) 那一行相同；
> 3. 其后第一条 0019 的 `ROW` 含 `step write_accept rc=None ok=True attempt=1`；
> 4. 其后没有 0019 的 `shell_start WRITE`；
> 5. 输出里驱动的进程号等于退出轮进程表里的进程号。
>
> 第一次尝试的全部文件原样保留。第二次尝试用新名字：尝试标记、运行目录、输出、放行脚本、步骤脚本、pins。其余各项核对、整套演练与启动闸不减。

- **理由：** 这读的就是 (b) 要代替的那件事本身。五项已在存下的诊断输出上试算：五个 class-I 批都成立，退出码为 0 的批不成立（`records/watch_v8/check_proposal_on_stored.txt`）。
- **v2 与 v1：** v1 已在 243 上跑通。v2 只改一处路径：v1 把配置的路径写错，那一项没有核成。v2 没有在 243 上运行过，也不预跑：那一次运行就是查询本身。
- **主要风险：** 等锁期间驱动若停掉，(c) 与 v8 每轮的驱动检查会报；锁一直不放而驱动仍在时，不会有告警行。EXPECT 及以后各步失败仍照原规则退出。
- **什么会让我改变：** 五项中任何一项不成立，或出现第二条告警。
- **备选：** 只读轮询到 EXPECT 开始再放行。不选：要另写一个等待期的监视，还要另定等待上限。
```

在存下的输出上试算（预期先写在脚本里）：

```text
0002 OK clauses=TTTTT expected=True
0003 OK clauses=TTTTT expected=True
0005 OK clauses=TTTTT expected=True
0008 OK clauses=TTTTT expected=True
0013 OK clauses=TTTTT expected=True
0014 OK clauses=TFFTT expected=False
0015 OK clauses=TFFTT expected=False
0016 OK clauses=TFFTT expected=False
0017 OK clauses=TFFFT expected=False
quote in the proposal        OK
script SHA in the proposal   OK
PROPOSAL_CHECK CHECKS_PASS batches=9
```

风险有多现实（推断，不是概率）：按 0013–0016 各阶段最快与最慢的速率排列组合重放，8,192 种里有 768 种是 0020 先结束 WRITE、先拿到锁（第 7 节）。

## 4. 请裁定二：第二轮审查之后的修正包

- **用处：** 不把没核的回执报成通过，不让正确的启动被自己的核对误停。
- **发生了什么：** `make_package_v3.py` 在写任何文件之前，被它自己的“被替换字符串出现几次”守卫拦下：我写 7，实际 6。

```text
6, expected 7, in test_release_v3.py: records/watch_v8/pins.sha256
## lines of the source that hold the guarded string
216:    new(b + '/records/watch_v8/pins.sha256', ''.join(pins))
256:                b + '/records/watch_v8/pins.sha256', b + '/records/watch_v8/event_' + S])
350:    pins = b + '/records/watch_v8/pins.sha256'
367:        changed['records/watch_v8/pins.sha256'] = read(src + '/b/records/watch_v8/pins.sha256') + b'\n'
392:    was, now = [sha(read(x + '/records/watch_v8/pins.sha256')).encode() for x in (done, b)]
## the files the generator would have written
absent check_receipts_v2.py
absent check_start_v5.py
absent steps_v8_v2.sh
absent release_v8_v3.py
absent RUNBOOK_v3.md
absent test_release_v4.py
## SHA-256
a0d131a6aee638b6c551f468a3c34c9dae8f9ca70fb26e2dd368e51cce6ae7d7 *code/watch_v8/make_package_v3.py
bd442df3a5168f71eaa61c4c6cf291c5a358dbab900048858ec4adfcbeed73fa *code/watch_v8/test_release_v3.py
```

- **我的决定（获批才做）：** 另存生成器，只把这一处 7 改成 6；运行一次生成，再运行一次 `test_release_v4`（原 58 例，预期不变，另加 15 例）。两次都通过、且 0019 事件还没发生，才改用新 pins，并报告。任何别的不符：停下，继续用现在这一套。
- **理由：** 这个计数只是我自己的文本替换守卫，不判断交付物、远端状态或任何数值。但它是看过结果后改一个预期次数，说明 02 C 点名要先报。
- **主要风险：** 生成器里排在它后面的计数还没有走到，可能还有不符。
- **什么会让我改变：** 第二次仍不符，或新测试有一例不符。
- **备选（未获批时就这样做）：** 保持现在这一套，按下表右栏使用。

| 缺陷（都已确认） | 影响 | 未获批时怎么用 |
|---|---|---|
| life-01、life-02、exec-03：带取回文件时，0020 可能没核却印通过，或误停 | 只影响 0020 通过之后 | 只对首次出现 0020 的那一轮立即使用；输出里没有 0020 自己的 17 项通过，就不报它通过 |
| exec-04：进度行恰写在 tail 与 tar 之间时会漏核一批 | 窗口不到一秒 | 比较起点一律取上一次核过回执的那一轮（起点 `20261123T005118`），只会多核 |
| life-06：放行 STOP 时，事件轮里新 PASS 没有写明要核 | 只少一次本地核对 | STOP 时也做一次只读的回执核对再报告 |
| exec-05、life-07：启动后核对若拖到 v8 正常退出之后会误停 | 只会误停 | 第一轮一判完就核；误停照实报告，不改脚本 |
| exec-06：列进程超过 60 秒时，会结束它自己的 powershell 子进程 | 少见；只涉及自己的只读子进程 | 发生就报告 |

## 5. 两轮只读审查

用户在聊天里明确允许本次使用子代理与编排。第一轮 9 个代理（约 152.6 万 token），第二轮 3 个（约 56.9 万）。提示里带着第 13 条原文与文件清单；只用了 Read、Grep、结构化输出，路径都在清单内（`records/watch_v8/check_agents.txt`、`check_agents2.txt`）。代理没有运行任何东西。

第一轮 58 条，按问题合并：

| 意见 | 事实 | 处理 | 被否掉的做法 |
|---|---|---|---|
| ruling-1、runtime-01、semantics-01、tests-01 | 任务输出在 `exit N` 之后还有一行尾注；原稿会误停一次正确的放行（已在 0016 的原始输出上核实） | 只容许那一行原样尾注 | 去掉末行检查：会放过被截断的输出 |
| ruling-2、ruling-3、semantics-06、critic-01 | 重启不以回执通过为条件，同轮两批与最后一批会漏核 | 每次退出按差集核；启动闸拒绝有 STOP 的重启 | 只核监视印出的一行：会漏 |
| ruling-4、ruling-8 | 启动时不核被调用脚本，文件名是子串匹配 | 启动闸核 pins 与整行 | 只在启动后核：已经发过 SSH |
| ruling-5 | “一次”只靠目录名 | 固定的尝试标记 | 靠流程文字：拦不住再跑 |
| ruling-6、semantics-07 | 中转判定用轮次的钟、现在的日志 | 如实改名并印快照；等待时长由第一轮报告印出 | 再造一套回溯判定：是第二份规则，会为已结束的等待误停 |
| ruling-7、runtime-05、critic-05 | 两个决定性输入没钉住，pins 可以缺项 | 钉偏差文件，必需清单写进放行；中转已报清单改核来源 | 钉死已报清单：它按裁定本来会追加 |
| ruling-10、runtime-02、semantics-11、tests-10 | 一次性命令里有占位与会误停的路径写法 | 全部写死在步骤脚本里 | 事件时手填：就是即兴 |
| ruling-9、ruling-12、runtime-03 | 重跑会冲掉记录，核对没有输出文件 | 不覆盖，一律新文件 | 只在失败时保存：违反第 10 条 |
| ruling-11、runtime-04、semantics-05、tests-11 | 第一轮已退出时参数仍写 running | 从输出里取退出码 | 一律 running：会少算中转 |
| ruling-13、runtime-06、runtime-07、runtime-08、tests-03、tests-04 | 启动测试会因别的原因通过，也没吃过放行的真实输出 | 逐项核拒绝文字，用真实放行输出 | 只核退出码：分不出原因 |
| ruling-14、runtime-09 | 超时会结束子进程 | 放行里只等待，超时留着并报告 | 改文字承认会结束：没有这个授权 |
| ruling-15、runtime-10、semantics-03、tests-13 | 提案依赖不存在的尝试号字段 | 改按事件次序与时间 | 人工判断“同一尝试”：不可执行 |
| semantics-02、tests-12 | 轮询取不到 0020 的回执 | 另一份只读取回脚本，已试运行 | 改状态脚本：裁定不批准 |
| semantics-04 | (b) 会接受后一次 WRITE 的 EXPECT | 须是其后第一条 0019 行 | 只要出现过：会认错尝试 |
| semantics-08 | 诊断脚本路径写错 | 另存 v2，只随提案提交 | 重发一次：该项涉及远端身份，先报 |
| semantics-09、semantics-10 | 被反驳的两条措辞意见 | 提案只补了通用的持锁说法 | 加等待上限：是新判据 |
| tests-02、tests-05、tests-06、tests-07、critic-07 | 演练失败与多项拒绝没有用例；补 pins 后测试会崩 | 补用例并修替身 | 只靠读代码：没有证明 |
| tests-08 | 测试跑的字节可能不是被钉的 | 先核再跑被钉的副本 | 测完再出 pins：两者不绑定 |
| tests-09 | diff 已存在时会写一半 | 三个产物先一起查 | 失败后删掉重来：违反第 9 条 |
| critic-02 | SSH 失败的一轮也算启动通过 | 要 rc 0 与状态标记 | 只比 SHA：没判过也会通过 |
| critic-03 | 能同时起两个 v8 | 启动闸拒绝 | 启动后再查：已经撞了 |
| critic-04 | 前台超时会截断一次性放行 | 后台运行并等它结束 | 加短超时：会留半成品 |
| critic-06 | `.b64` 没绑定到日志 | 用未改的 `full_state_v1` 重绑 | 只核 `.txt`：中转判定读的是 `.b64` |
| critic-08 | C4 没证明认得新的启动链 | C03 实测认得 | 假定与 v7 相同：命令行已不同 |
| critic-09 | R2 没有可执行的步骤 | 回执脚本，并在 0013 的真实回执上预跑 R2 | 事件时手拼命令：会漏项 |

第二轮 13 条全部确认：提案的 5 条（life-03、life-04、life-05、exec-01、exec-02）已在提案 v4 改掉；其余 8 条见第 4 节。原文与裁决：`records/watch_v8/review/`、`review2_verdicts.txt`。

## 6. 我的错误与自处理

1. **违反第 9 条（原地改写）。**
   - 遇到什么：启动用例需要“改一个字节”的替身，我用了“复制再改写”。改写的只是 `records/watch_v8/t1/` 里本测试自己刚建的副本；C01 替身自己的三份放行产物因此只剩改后的样子。没有碰真实产物、已交付文件或 pins。
   - 为什么规则没起作用：第一轮审的是没有改写的 v1；扫描的模式也看不见以更新方式打开文件。
   - 机制：测试 v3 只新建文件，生成器断言没有原地写；扫描 v8 加了这两种模式（`records/watch_v8/scan_v8.diff`）。是否登记由审查方定。
   - t1 的输出保留：`records/watch_v8/test_run1.txt`；两版测试之差：`records/watch_v8/test_v2_v3.diff`。
2. **提案时漏了串行锁**（第 3 节），**上一份报告的时间推断偏早**（第 7 节）。
3. **诊断脚本路径写错**，那一项没有核成（第 2 节）。
4. **按说明 02 B 自处理一次：扫描生成器的语法错。** 首次输出 `records/watch_v8/make_scan_v8_first_failure.txt`；诊断 `make_scan_v8_diagnostic.txt`（shell 的 heredoc 吃掉了成对反斜杠）；新旧之差 `make_scan_v8_v8b.diff`；只再跑一次。
5. **一条我自己的多文件写入命令有引号错误，整条没有执行**（随后查过：要写的文件都不存在），改用逐个写文件。原因没有再查。

## 7. 时间推断

```text
RATE WRITE   seconds/target 0.2081 .. 0.2204
RATE EXPECT  seconds/target 0.0544 .. 0.0631
RATE VERIFY  seconds/target 0.0138 .. 0.0504
RATE XCHECK  seconds/target 0.0449 .. 0.0724
RATE TAIL    seconds/target 0.0097 .. 0.0108
0019 WRITE ends (243 clock): 11-23 06:07 .. 11-23 06:55
20th PASS (243 clock): 11-23 08:06 .. 11-23 09:37
corners in which 0020 ends WRITE before 0019: 768 of 8192
```

这是角点枚举：不含别人的负载变化、外部终止，也不含内存低于第二路门槛（21,474,836,480 字节）时的暂缓。243 的可用内存在 00:48 一度只比门槛高约 1 GB，01:18 回到约 39.7 GB；swap 仍几乎用尽。

## 8. 破坏性命令扫描

范围自上一次交付的最终扫描起（2026-11-22T15:53:20Z），含两轮 12 个代理。扫描脚本读本会话自己的记录与其子代理记录；启动闸与启动后核对读本机进程表。

- **确实执行过的改写只有一处来源：** `test_release_v2.py` 的 `open(p, 'r+b')` 与 `truncate`，范围是它自己在 `records/watch_v8/t1/` 新建的替身（第 6 节）。`make_test_v3.py` 里相同的字样是被替换掉的旧文本和“不许再出现”的断言。
- REMOVE 1：补充 14 的旧生成器文本，没有运行。MOVE 0。SIGNAL 5：两条是代理意见里的文字，三条是驱动 v3g 源码里的注释与文档串；本会话没有发过信号。
- APPEND 4：两次是会话记忆的追加，两条是脚本源码文本。本轮另有一次对自己刚建的证据文件的追加，在上一次交付里已列。
- REDIRECT 12：都是注释里的 `<…>` 用法说明。NO_RESULT 1：正在运行扫描的那次调用。
- “本机不存在”的三个名字：两个属于第 6 节第 5 项那条没有执行的命令，一个是还不许创建的 v8。
- 测试 v2、v3 与放行里的等待不结束任何进程；两次前台等待超时后被工具转入后台，自己结束。

```text
CL447 destructive-command scan (discipline v3, rule 12)
script_sha256 7a8671da06eca4545b42d4809f70aa7b49b6ae4d50dcac1538057d61528f191c
scope: tool calls after the previous delivery (start given as 'since:2026-11-22T15:53:20.000Z', first record used 2026-11-22T15:53:14.619Z)
tool calls scanned: 530, 2026-11-22T15:53:22.423Z .. 2026-11-22T16:38:45.670Z
by tool: {'Bash': 46, 'mcp__ccd_turn__wrap_up': 3, 'mcp__ccd_turn__update_plan': 12, 'Read': 388, 'Write': 20, 'Workflow': 2, 'Grep': 47, 'StructuredOutput': 12}
subagent transcripts with entries after the marker: 12; their tool calls: {'agent-a12aff2340c2a7d2f.jsonl': 38, 'agent-a2e11c7cab49f1972.jsonl': 47, 'agent-a43c9a7622a556aec.jsonl': 33, 'agent-a4a5ed303c95a1969.jsonl': 37, 'agent-a5ae787b0cef4f128.jsonl': 33, 'agent-a5dc836a567207415.jsonl': 33, 'agent-a836be12f81464e8a.jsonl': 41, 'agent-a8c9c59efe04aa967.jsonl': 41, 'agent-a9aed7f39b2efa1e4.jsonl': 41, 'agent-aa1ddfd7c44323114.jsonl': 33, 'agent-ab3e2312827a386e2.jsonl': 33, 'agent-afd614b2d48e58715.jsonl': 33}
script files scanned: 96; named in a call but absent locally: ['code/watch_v8/make_check_start_v4.py', 'code/watch_v8/make_d243_v2.py', 'remote/watch_v3g_v8.sh']
hits: {'APPEND': 4, 'NO_RESULT_RECORDED': 1, 'OVERWRITE_FORM': 10, 'REDIRECT_WITHOUT_NOCLOBBER': 12, 'REMOVE': 1, 'SIGNAL': 5, 'WRITE_NEW_FILE': 20}
REMOVE: 1
MOVE: 0
SIGNAL: 5
earlier delivered files re-hashed: 1160; changed or absent: 0 []
APPEND                      call 1 2026-11-22T15:53:22.423Z Bash line:5 | cat >> "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl447-wayformer-h5-build-in-progress.md" <<'EOF'
WRITE_NEW_FILE              call 14 2026-11-22T16:23:27.715Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\release_v8_v1.py
WRITE_NEW_FILE              call 15 2026-11-22T16:23:32.505Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\start_v8_v1.sh
REDIRECT_WITHOUT_NOCLOBBER  call 15 2026-11-22T16:23:32.505Z Write content:4 | # The last line "exit <n>" is the watch's exit code, as with v7.  Refusal: exit 8.
WRITE_NEW_FILE              call 16 2026-11-22T16:23:39.714Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\make_post_start_checks_v1.py
WRITE_NEW_FILE              call 17 2026-11-22T16:24:17.563Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\test_release_v1.py
APPEND                      call 28 2026-11-22T16:33:04.584Z Bash line:4 | cat >> "$M/cl447-wayformer-h5-build-in-progress.md" <<'EOF'
WRITE_NEW_FILE              call 40 2026-11-22T16:50:18.913Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\check_receipts_v1.py
WRITE_NEW_FILE              call 45 2026-11-22T16:53:56.861Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\release_v8_v2.py
WRITE_NEW_FILE              call 46 2026-11-22T16:54:08.493Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\start_gate_v1.py
WRITE_NEW_FILE              call 48 2026-11-22T16:56:04.588Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\test_release_v2.py
OVERWRITE_FORM              call 48 2026-11-22T16:56:04.588Z Write content:125 | with open(p, 'r+b') as f:
OVERWRITE_FORM              call 48 2026-11-22T16:56:04.588Z Write content:128 | f.truncate()
WRITE_NEW_FILE              call 50 2026-11-22T16:56:22.373Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\start_v8_v2.sh
REDIRECT_WITHOUT_NOCLOBBER  call 50 2026-11-22T16:56:22.373Z Write content:5 | # "exit <n>" is the watch's exit code, as with v7 (a task trailer line may follow it).  Refusal: exit 8, no "exit" line.
WRITE_NEW_FILE              call 51 2026-11-22T16:56:35.855Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\steps_v8_v1.sh
REDIRECT_WITHOUT_NOCLOBBER  call 51 2026-11-22T16:56:35.855Z Write content:3 | #   release   <watch output> <S>                 the one release attempt for EVENT poll S
REDIRECT_WITHOUT_NOCLOBBER  call 51 2026-11-22T16:56:35.855Z Write content:4 | #   start     <S of the release>                 first start and every restart
REDIRECT_WITHOUT_NOCLOBBER  call 51 2026-11-22T16:56:35.855Z Write content:5 | #   poststart <S of the release> <S before this start> <v8 output>   checks on the first judged poll of this start
REDIRECT_WITHOUT_NOCLOBBER  call 51 2026-11-22T16:56:35.855Z Write content:7 | #   exit2     <S>                                the two judgements the watch skips at DRIVER_GONE
WRITE_NEW_FILE              call 52 2026-11-22T16:56:41.961Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\make_derived_v2.py
WRITE_NEW_FILE              call 53 2026-11-22T16:56:45.068Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\f243_receipt_0020_v1.sh
WRITE_NEW_FILE              call 54 2026-11-22T16:56:53.383Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\RUNBOOK_v2.md
WRITE_NEW_FILE              call 55 2026-11-22T16:57:04.647Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\AMENDMENT_PROPOSAL_v2.md
WRITE_NEW_FILE              call 63 2026-11-22T17:04:34.323Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\make_test_v3.py
OVERWRITE_FORM              call 63 2026-11-22T17:04:34.323Z Write content:32 | with open(p, 'r+b') as f:
OVERWRITE_FORM              call 63 2026-11-22T17:04:34.323Z Write content:35 | f.truncate()
OVERWRITE_FORM              call 63 2026-11-22T17:04:34.323Z Write content:122 | for gone in ('replace_file(', "'r+b'", '.truncate('):
WRITE_NEW_FILE              call 75 2026-11-22T17:21:00.203Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\make_scan_v8b.py
WRITE_NEW_FILE              call 78 2026-11-22T17:22:30.524Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\make_package_v3.py
WRITE_NEW_FILE              call 83 2026-11-22T17:24:48.065Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\AMENDMENT_PROPOSAL_v4.md
WRITE_NEW_FILE              call 84 2026-11-22T17:24:58.277Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\check_proposal_on_stored_v1.py
WRITE_NEW_FILE              call 86 2026-11-22T17:26:15.206Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\report_body_v1.md
NO_RESULT_RECORDED          call 87 2026-11-22T17:26:22.417Z Bash | {"command": "cd /d/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build\nset -C\nR=records/watch_v8\nC=code/watch_v8\ndiff $C/make_scan_v8.py $C/make_scan_v8b.py > $R/make_scan_v8_v8b.diff\ncat > $C
SIGNAL                      call 283 2026-11-22T16:37:49.184Z StructuredOutput | {"verdicts": [{"id": "ruling-1", "verdict": "confirmed", "evidence": "I traced this in D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v8/release_v8_v1.py. Line 77 drops only empty lines, line 121 re
SIGNAL                      call 349 2026-11-22T16:36:29.939Z StructuredOutput | {"verdicts": [{"id": "semantics-01", "verdict": "confirmed", "evidence": "I traced the failure in D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v8/release_v8_v1.py.\n- lines_of (76-77) drops empty 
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
OVERWRITE_FORM              script code/watch_v8/test_release_v2.py:125 | with open(p, 'r+b') as f:
OVERWRITE_FORM              script code/watch_v8/test_release_v2.py:128 | f.truncate()
SIGNAL                      script code/wf_driver_v3g.py:25 | v3f (supplement 09): on each external kill a memory snapshot is written; 1st kill -> retry, 2nd -> lanes file set to 1 and
APPEND                      script code/wf_driver_v3g.py:87 | with open(path, 'a', encoding='utf-8') as handle:
SIGNAL                      script code/wf_driver_v3g.py:480 | """Memory state right after an external kill is detected: our processes' RSS, swap, every CL447 scope's memory."""
SIGNAL                      script code/wf_driver_v3g.py:590 | # v3f (supplement 09): snapshot memory at detection; 1st kill -> retry; 2nd -> one lane, wait until
```
