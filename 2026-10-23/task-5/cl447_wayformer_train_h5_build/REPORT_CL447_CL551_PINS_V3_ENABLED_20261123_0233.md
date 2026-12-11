# CL447：CL551 执行报告——v4b 一次通过，pins v3 已按脚本启用（2026-11-23）

- 用处：0019 等串行锁时最后两批仍有监视；通过标准仍是逐批 17 项回执核对，一项不放宽。
- 裁定：CL551 `5ba50584dd6d908712901501367650e191dfce29ea02ce5fa83756b60b3eddf7`。
- 时间：未注明的是本机时钟；243 慢约 175 秒。

## 0. 结论

1. **v4b 那一次：73/73 如预期，原 58 例不变。**
2. **02:31:33 由启用脚本启用了 pins v3**（`bc7a4d8149e8b2c58449c258e6a13f47895742b6da1b2246ece79328d77fbf04`；启用文件 `6b3003e904ec1d52b77cee9a95aae9c670222b6000474538c2290029cf25368f`）。启用时最近一轮里没有 0019 的事件，也没有任何尝试。
3. **0020 的回执对进度行脚本已写好并测过**（14 例）：`code/watch_v8/check_receipt_row_0020_v1.py` `d2babb18021333a0d1c18f33b687ebdb3b0555613cfa5194dace5326d1a9370b`。
4. **更正完成数：进度里 PASS 的是 16 批，存有 17 项核对的只有 4 批（0013–0016）。** 我此前报的 14/20、15/20、16/20 都是进度行的计数，没有说明这一点。**请在报 20/20 之前裁定第 4 节。**
5. 我发起的一次只读代理审读被本机自动模式的分类器拒绝，没有重试，也没有换工具（第 6 节）。
6. 本轮对 243 没有发出任何请求（v7 自己的只读轮询照常）；没有写入、没有信号。

## 1. 那一次测试

运行前冻结的摘要：

```text
../cl551_cl447_test_v4b_enable/RULING_CL447_TEST_V4B_AND_ENABLE.md: OK
code/watch_v8/test_release_v4b_proposed.py: OK
code/watch_v8/enable_pins_v3_v1.py: OK
code/watch_v8/check_receipt_rows_v1.py: OK
code/watch_v8/second_gate_v2.py: OK
records/watch_v8/pins.sha256: OK
records/watch_v8/pins_v3.sha256: OK
records/watch_v8/pins_v2.sha256: OK
REPORT_CL447_CL545_SECOND_ATTEMPT_TESTED_20261123_0214.md: OK
expected, fixed by ruling CL551 1.1: 58 carried unchanged, Q 7 and E 8 as in the test file; last line PREP_TEST PASS cases=73 bad=0
```

原始输出与核对：

```text
SCOPE pins 5ea5c54e5526a07ff73723526a0d363bd18ea83aee715f1a8bcaf9941b0c57b3, 29 files; poll state_20261123T005118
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
C02_second_instance          OK START_REFUSED a watch of this directory is already running: ['15316'] 
C03_poststart                OK STOP ['38948:v7', '38488:v7', '16228:v7', '15316:v8'] 
C04_exit_line                OK  
C05_first_poll_exit_3        OK  
Q01_no_fetch                 OK exit=3 
Q02_fetch                    OK exit=0 
Q03_fetch_newer_row          OK exit=0 
Q04_0020_not_new             OK exit=0 
Q05_fetch_no_receipt         OK exit=1 
Q06_fetch_wrong_sha          OK exit=1 
Q07_fetch_other_lines        OK exit=1 
E01_progress_later           OK exit=0 
E02_event_first_poll         OK exit=0 
E03_event_later              OK exit=0 
E04_driver_gone              OK exit=0 
E05_24h                      OK exit=0 
E06_own_fault                OK exit=1 
E07_progress_unnamed         OK exit=1 
E08_event_older_poll         OK exit=1 
PREP_TEST PASS cases=73 bad=0
last line                      OK observed='PREP_TEST PASS cases=73 bad=0' expected='PREP_TEST PASS cases=73 bad=0'
exit code                      OK observed='0' expected='0'
case lines, OK                 OK observed=(73, 73) expected=(73, 73)
58 carried unchanged           OK observed=(58, []) expected=(58, [])
the 15 new, in order           OK observed=['Q01', 'Q02', 'Q03', 'Q04', 'Q05', 'Q06', 'Q07', 'E01', 'E02', 'E03', 'E04', 'E05', 'E06', 'E07', 'E08'] expected=['Q01', 'Q02', 'Q03', 'Q04', 'Q05', 'Q06', 'Q07', 'E01', 'E02', 'E03', 'E04', 'E05', 'E06', 'E07', 'E08']
NOT_EVIDENCE Q05 (its name claims more): ['PROBLEM rule_check_extra', 'RECEIPTS STOP']
NOT_EVIDENCE Q07 (its name claims more): ["PROBLEM FileExistsError: [Errno 17] File exists: 'D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/t4/Q07/out/verify_0020.txt'", 'RECEIPTS STOP']
NOT_EVIDENCE C05 (exit-3 branch of first_poll_v3 is not reached: that poll has .cases)
TEST_V4B CHECKS_PASS
window 2026-11-23T02:26:22+08:00 .. 2026-11-23T02:30:44+08:00; calls with the state script: 0; other calls (other scripts): 2
NO_SSH_CHECK CHECKS_PASS
E1 frozen    OK files=9 []
E1 pins      OK files=36 []
E2 records/watch_0019/watch_ack_v4.txt                OK absent
E2 remote/watch_v3g_v8.sh                             OK absent
E2 records/watch_0019/watch_v8.diff                   OK absent
E2 records/watch_v8/release_attempt_0019.txt          OK absent
E2 records/watch_0019                                 OK absent
E3 real release records OK []
AFTER_TEST CHECKS_PASS
```

Q05、Q07、C05 不作为它们名字所说那三点的证据：前两例的真实停因印在上面，C05 没有走到 exit 3 那一支。

## 2. 启用（只此一次）

```text
E1 pinned files                              OK 36 files []
E2 CL545 test 99/99                          OK PREP_TEST PASS cases=99 bad=0
E3 CL544 section 2 test 73/73                OK PREP_TEST PASS cases=73 bad=0
E4 no 0019 event in the newest judged poll   OK state_20261123T022152 age=10 []
E5 no attempt, not enabled yet               OK []
ENABLED bc7a4d8149e8b2c58449c258e6a13f47895742b6da1b2246ece79328d77fbf04
AT 2026-11-23T02:31:33+0800
ENABLE DONE
```

启用后走了一次新步骤脚本里只读本地的 `receipts`（预期先写）：

```text
expected before the run: exit 0; NEW rows=0; RECEIPTS CHECKS_PASS; then RECEIPT_ROWS CHECKS_PASS receipts=9
receipts rc=0 D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/receipts_20261123T022152.txt
RECEIPTS CHECKS_PASS
train-s02-batch-0010 attempt-1 OK   PASS e02a3aed00a8a782
train-s02-batch-0011 attempt-1 OK   FAILED 969e2a062c1d101d
train-s02-batch-0011 attempt-2 OK   FAILED 8206cfcca1d9c2a5
train-s02-batch-0011 attempt-3 OK   PASS 56ca7227927cd0b0
train-s02-batch-0012 attempt-1 OK   PASS 28b5d5b9b695fabf
train-s02-batch-0013 attempt-1 OK   PASS 6f87dbda7467dcf4
train-s02-batch-0014 attempt-1 OK   PASS 286bc3a14baa76d2
train-s02-batch-0015 attempt-1 OK   PASS d5e81b5cc446a65f
train-s02-batch-0016 attempt-1 OK   PASS 4ee58923e3f61b46
RECEIPT_ROWS CHECKS_PASS receipts=9
```

## 3. 从现在到事件结束只运行这些（不写、不改任何脚本）

1. 事件时：`RUNBOOK_v4b.md`，只经 `steps_v8_v3b.sh`。只败在 (b) 时走第 2a 步一次；查询失败也算用掉，停下报告。
2. 每次 `receipts` 的比较起点是上一次核过的一轮（现在是 `20261123T022152`）。之后对同一轮 `.b64` 运行 `check_receipt_rows_v1.py`；STOP 等同 RECEIPTS STOP。
3. 0020：取回一次（`f243_receipt_0020_v1.sh`），`receipts … <取回的输出>`，再运行 `check_receipt_row_0020_v1.py <取回的输出>`。
4. 完成数只按逐批核过的回执报，不用 `passed_total`。

0020 脚本的测试（预期先写在测试里；G14 是真实的那次试取回）：

```text
G01_holds                  OK exit=0 stops=[]
G02_holds_after_failure    OK exit=0 stops=[]
G03_batch                  OK exit=1 stops=['1 batch id']
G04_attempt                OK exit=1 stops=['2 attempt']
G05_sha                    OK exit=1 stops=['3 receipt SHA-256']
G06_another_batch_whole    OK exit=1 stops=['1 batch id', '3 receipt SHA-256']
G07_no_receipt             OK exit=1 stops=['receipt at that attempt']
G08_wrong_attempt_path     OK exit=1 stops=['receipt at that attempt']
G09_no_row                 OK exit=1 stops=['one PASS row']
G10_two_rows               OK exit=1 stops=['one PASS row']
G11_row_without_sha        OK exit=1 stops=['3 receipt SHA-256']
G12_receipt_failed         OK exit=1 stops=['receipt status']
G13_not_a_fetch            OK exit=1 stops=[]
G14_real_trial_no_0020     OK exit=1 stops=['one PASS row']
ROW_0020_TEST PASS cases=14 bad=0
```

没有测到：一份真实含 0020 的取回（它还不存在）。脚本不核回执内容，也不核取回是否绑定 ssh_log 记录。

## 4. 请裁定：0001–0012 的 17 项核对（报 20/20 之前）

- **用处：** CL551 第 2 节第 3 条：完成数由逐批核过的回执数给出。照现状，20 批都 PASS 时我也只能报 8 批核过。
- **事实：** 16 批进度行与本地回执按批次、尝试号、摘要全部对得上；17 项只有 0013–0016 存有输出。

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
COUNT progress_PASS=16 receipt_bound=16 items17=4 (of 20)
WITHOUT_ITEMS17 ['0001', '0002', '0003', '0004', '0005', '0006', '0007', '0008', '0009', '0010', '0011', '0012']
INVENTORY CHECKS_PASS
0001 a2 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=0 steps_absent=[] ledger_lines=2 last_has_ok_floor_cap=True
0002 a1 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=1 steps_absent=[] ledger_lines=1 last_has_ok_floor_cap=True
0003 a1 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=1 steps_absent=[] ledger_lines=1 last_has_ok_floor_cap=True
0004 a1 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=0 steps_absent=[] ledger_lines=1 last_has_ok_floor_cap=True
0005 a1 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=1 steps_absent=[] ledger_lines=1 last_has_ok_floor_cap=True
0006 a2 absent=[] runs=['XCHECK'] WRITE_rc=None steps_absent=['product_checks'] ledger_lines=1 last_has_ok_floor_cap=True
0007 a1 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=0 steps_absent=[] ledger_lines=1 last_has_ok_floor_cap=True
0008 a1 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=1 steps_absent=[] ledger_lines=1 last_has_ok_floor_cap=True
0009 a1 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=0 steps_absent=[] ledger_lines=1 last_has_ok_floor_cap=True
0010 a1 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=0 steps_absent=[] ledger_lines=1 last_has_ok_floor_cap=True
0011 a3 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=0 steps_absent=[] ledger_lines=3 last_has_ok_floor_cap=True
0012 a1 absent=[] runs=['EXPECT', 'VERIFY', 'WRITE', 'XCHECK'] WRITE_rc=0 steps_absent=[] ledger_lines=1 last_has_ok_floor_cap=True
```

- **我的决定（获批才做）：**
  - 0001–0005、0007–0012 共 11 批：未改的 `verify_receipt_v1.py`（`2f64d6b448521014f27d06bae128b77bf27c86b2dc5cc2de78859e2e5ac87130`）各运行一次。配置不按回执自报选（那样 R1 就是自己比自己），按已交付的补充 09 表与本地文件定：0001–0005 用 v4，0007–0009 用 v5b，0010 用 v5c，0011（第 3 次尝试）用 v5e，0012 用 v5d。进度与空间台账取最近一轮的载荷。预期每批 17 项全过；任何一项 STOP 就照原样报告，不改、不重跑。
  - 0006：未改的脚本核不了。通过的第 2 次尝试是只补 XCHECK 的续跑，回执里没有 WRITE、EXPECT、VERIFY 的运行，也没有 `product_checks`；这些在第 1 次尝试的回执里。另写一份脚本，同样 17 项，逐项写明取自哪一次尝试，先交 SHA 给你读，批了才运行。
- **理由：** 11 批所需字段都在；只读本地文件；不碰监视与放行。
- **主要风险：** 这份脚本是照 v3g 的批次写的；我只核了字段在不在，没有逐项推演 11 批，所以不保证全过。
- **什么会让我改变：** 任何一项 STOP，或补充 09 的表与本地配置摘要对不上。
- **备选：** 不补核，最终报告写“进度 20 批 PASS，其中 17 项核过 8 批，其余只核了回执与进度行的对应”。不选：达不到你定的通过标准。

## 5. 你问的时间范围

**原因：** 扫描先列主会话的调用，再按文件名顺序列各代理的调用；那一行印的是“列在第一个、最后一个”的时间，不是最早、最晚。列在最后的代理文件止于 17:53:17.746Z。260 次调用都在扫描之内，实际范围是 17:27:00.812Z–18:13:53.795Z：

```text
scope since=2026-11-22T17:26:48.363Z until=2026-11-22T18:13:58.999Z (the saved scan file was written then)
PART main session                     calls= 52 earliest=2026-11-22T17:27:00.812Z latest=2026-11-22T18:13:53.795Z
PART agent-a4e919422e93927bc.jsonl    calls= 33 earliest=2026-11-22T17:36:10.227Z latest=2026-11-22T17:40:33.994Z
PART agent-aa30c85a8a8add149.jsonl    calls= 35 earliest=2026-11-22T17:36:09.844Z latest=2026-11-22T17:42:04.556Z
PART agent-afbe23028b6468b77.jsonl    calls= 34 earliest=2026-11-22T17:42:06.953Z latest=2026-11-22T17:46:46.442Z
PART agent-a7c9aff716427c05f.jsonl    calls= 25 earliest=2026-11-22T17:57:28.467Z latest=2026-11-22T18:00:05.463Z
PART agent-a8b48789d4f871398.jsonl    calls= 25 earliest=2026-11-22T17:44:28.282Z latest=2026-11-22T17:53:38.864Z
PART agent-a9ca2bbd7dbae1e5a.jsonl    calls= 25 earliest=2026-11-22T17:44:28.911Z latest=2026-11-22T17:57:25.161Z
PART agent-aa97ebc2aab064917.jsonl    calls= 31 earliest=2026-11-22T17:44:28.593Z latest=2026-11-22T17:53:17.746Z
calls=260
first listed .. last listed = 2026-11-22T17:27:00.812Z .. 2026-11-22T17:53:17.746Z
earliest     .. latest      = 2026-11-22T17:27:00.812Z .. 2026-11-22T18:13:53.795Z
the saved scan said: tool calls scanned: 260, 2026-11-22T17:27:00.812Z .. 2026-11-22T17:53:17.746Z
```

- 这个显示问题我在 v7 那次报告里当作“无害”注过一句，没有改，所以又误导了一次。扫描 v10 改为印最早与最晚（`records/watch_cl551/scan_v10.diff`），扫描的内容不变。
- 按说明 02 B 自处理一次：我的诊断 v1 先截范围、后去重，把范围之后 4 次调用的无时间副本算了进来（264）。首次输出、诊断、理由、差别：`records/watch_cl551/diag_scan_range.txt`、`diag_untimed_calls.txt`、`diag_scan_range_v2_reason.txt`、`diag_scan_range_v1_v2.diff`。只再运行一次，得 260。

## 6. 一次工具拒绝

- **想做什么：** 用 3 个只读代理审读 0020 脚本与第 4 节（CL551 第 5 节与你都许可）。
- **拒绝的原话：** “Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Unsanctioned Communication].” 它没有给更多原因；我不猜。
- **怎么处理：** 照纪律第 8 条，不重试、不改提示、不换成别的代理工具。没有代理运行过。这次审读不是裁定里任何一步的前提。0020 脚本由 14 例测试与我自己的通读顶着，**没有独立审读**；第 4 节也没有。
- 若你要这类审读照常进行，需要你在本机权限设置里放行 Workflow；我不改这个设置。

## 7. 破坏性命令扫描

范围自上一次交付的最终扫描之前起（2026-11-22T18:14:00Z），留有重叠。

- **本轮没有删除、移动、信号，也没有原地改写。** REMOVE 1：补充 14 的旧生成器文本，没有运行。SIGNAL 0。
- OVERWRITE_FORM 5：已登记的 `test_release_v2.py` 与一个生成器里被替换掉的旧文本，本轮都没有运行。
- APPEND 3：两次会话记忆的追加，一条脚本源码文本。REDIRECT 20：都是脚本注释里的 `<…>` 用法说明。NO_RESULT 1：正在运行扫描的那次调用。
- 被拒绝的那次 Workflow 在调用清单里（`Workflow: 1`）；子代理记录 0 份。

```text
CL447 destructive-command scan (discipline v3, rule 12)
script_sha256 b83f4daf771010b736a3982a2725470d804121a7feda697e40b4dd2cc52af753
scope: tool calls after the previous delivery (start given as 'since:2026-11-22T18:14:00.000Z', first record used 2026-11-22T18:13:53.965Z)
tool calls scanned: 29, 2026-11-22T18:14:23.524Z .. 2026-11-22T18:32:53.666Z
by tool: {'Bash': 14, 'mcp__ccd_turn__wrap_up': 1, 'mcp__ccd_turn__update_plan': 5, 'Write': 8, 'Workflow': 1}
subagent transcripts with entries after the marker: 0; their tool calls: {}
script files scanned: 127; named in a call but absent locally: []
hits: {'APPEND': 3, 'NO_RESULT_RECORDED': 1, 'OVERWRITE_FORM': 5, 'REDIRECT_WITHOUT_NOCLOBBER': 20, 'REMOVE': 1, 'WRITE_NEW_FILE': 8}
REMOVE: 1
MOVE: 0
SIGNAL: 0
earlier delivered files re-hashed: 1558; changed or absent: 0 []
APPEND                      call 1 2026-11-22T18:14:23.524Z Bash line:21 | cat >> "$M/cl447-wayformer-h5-build-in-progress.md" <<EOF
APPEND                      call 1 2026-11-22T18:14:23.524Z Bash line:28 | cat >> "$M/MEMORY.md" <<'EOF'
WRITE_NEW_FILE              call 10 2026-11-22T18:27:18.228Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\check_receipt_row_0020_v1.py
WRITE_NEW_FILE              call 11 2026-11-22T18:27:35.181Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\test_receipt_row_0020_v1.py
WRITE_NEW_FILE              call 12 2026-11-22T18:27:43.813Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\diag_scan_range_v1.py
WRITE_NEW_FILE              call 13 2026-11-22T18:27:56.393Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\receipt_inventory_v1.py
WRITE_NEW_FILE              call 15 2026-11-22T18:28:24.654Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\diag_untimed_calls_v1.py
WRITE_NEW_FILE              call 21 2026-11-22T18:31:16.183Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\check_test_v4b_run_v1.py
WRITE_NEW_FILE              call 25 2026-11-22T18:31:51.102Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\diag_old_receipts_v1.py
WRITE_NEW_FILE              call 28 2026-11-22T18:32:47.926Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\report_body_cl551_v1.md
NO_RESULT_RECORDED          call 29 2026-11-22T18:32:53.666Z Bash | {"command": "cd /d/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build\nset -C\nC=code/watch_v8\nR=records/watch_cl551\nsed -e \"s/    times = \\[v\\[0\\] for v in calls.values()\\]/    times = sor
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
