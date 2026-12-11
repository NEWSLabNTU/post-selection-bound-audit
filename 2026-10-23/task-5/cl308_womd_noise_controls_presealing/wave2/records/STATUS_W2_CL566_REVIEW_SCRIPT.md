# CL477 第二波：CL566 第 3 节，分区复核命令存成脚本；12:02 的看门事件

写前读钟：2026-11-23 12:26（+08:00）。本记录不批准、不启动任何东西；241 上的链照旧。

## 1 脚本（CL566 第 3 节：路径与摘要）

- 用的是 `resume01/review_partition_02.sh`（`7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131`）。调用：`bash resume01/review_partition_02.sh METHOD A`（只接受 N1b 1–3、N2 0–1），直接调用、不接管道，超时 600000 ms，读它自己的退出码。
- 它先查：本分区的一次性输出都不在；四份冻结清单 `--strict` 通过且行数对；上一分区的状态记录在；存下的看门读数里有 `rc pos_20261008_<分区> 0` 与该阶段的 `end rc=0`。都满足才发出唯一一次取回，然后核对、状态记录、余量表，各经 `run_check2.sh`，第一处非零即停。核对若没通过，或守卫那一行不是恰好一次 PASS，按 CL557 把 RAW 与核对输出排除在交付之外。不运行暂停那一行；没有跳过或重做取回的模式。
- 冻结清单 `records/REVIEW_PARTITION_02_PRE_RUN.sha256`（`27f0eac8d5de1c179ec9e5f191890eefc3ae92b397e1e4b6c7502545d75040b3`）：

```
7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131 *resume01/review_partition_02.sh
5fd7723dcb54813385fa05ef618d88ac7dcc3d2975a4b005647afd57b51e8389 *resume01/make_partition_status.py
59100fabd10d57798144378363b8422804b70c4c26d079b44a8ea1f5b122743f *resume01/make_partition_status_02.py
55595c271084479e11aec02a2666113633a1cc89e4056b07dea000c7032af0ea *resume01/gpu0_headroom_n1_2.py
67f0542a06a9501645ca94f8359016d336e3f0e4c977bc1f29a331b812ee42ad *resume01/gpu0_headroom_02.py
```

- 第一版 `resume01/review_partition.sh`（`64cadcc027e4184bc2dba067d4c8caed65590aa8f5ce014b3446a423c1fa9241`） 保留不改，没有在真实分区上运行过（只在演练里跑过 `--window`）。被它取代的原因写在第二版文首（a–f）。

## 2 演练（不发送）

| 输出 | 结果 |
|---|---|
| `records/REVIEW_PARTITION_REHEARSAL_OUTPUT.txt`（`3120e3450b87ff70882ff7a840e2be892fcdd4b0b877b0b1cd30a4d19e9fd8dd`） | rehearsal cases different 0 |
| `records/REVIEW_PARTITION_REHEARSAL_02_OUTPUT.txt`（`feaefc1da1041f483d2d0ba18f8d84ccacf203c24832c4d0792806dada107585`） | rehearsal cases different 0 |

五个已复核分区的窗口与各自核对输出里 `values: stage A to B` 一行相同；坏参数一律拒绝；N1b_2 与 N2_1 在第 0 步之后因上一分区没有状态记录停在 93。演练留下的每次尝试日志：

- `records/REVIEW_PARTITION_N1b_2_RUN_LOG_20261123_122408.txt`（`5010e214146102832b63a40a586125096c28222d13f0b751c98425a33613f916`）
- `records/REVIEW_PARTITION_N2_1_RUN_LOG_20261123_122419.txt`（`e8cbe869794fb4e0b02765ca919612d7bbc856faf90fbaf1f19e369ae3d0beff`）

## 3 只读审查工作流（3 个视角，各 1 个反驳者）

原始结果 `records/CL566_REVIEW_WORKFLOW_RESULT.json`（`eed7aca22e57ef4ec126cb8f1d6f746e89ea0056a34b7b3bff2b845bc4be8ffe`）；逐代理结果 `records/CL566_REVIEW_WORKFLOW_JOURNAL.jsonl`（`0fcc969bd1a972738047ec93053cbe884f72846582c50b412f744b1ae7d6a277`）。各视角发现数：{"equivalence": 0, "failure-safety": 8, "rule-compliance": 5}。

| 编号 | 类别 | 反驳者 | 第二版的处理 |
|---|---|---|---|
| failure-safety-1 | defect | 成立 | a |
| failure-safety-2 | risk | 成立 | b |
| failure-safety-3 | risk | 成立 | c |
| failure-safety-4 | risk | 驳回 | f |
| failure-safety-5 | risk | 成立 | d |
| failure-safety-6 | risk | 驳回 | f |
| failure-safety-7 | risk | 驳回 | f |
| failure-safety-8 | nit | 驳回 | 不改 |
| rule-compliance-1 | risk | 成立 | a |
| rule-compliance-2 | risk | 成立 | b |
| rule-compliance-3 | nit | 成立 | e |
| rule-compliance-4 | risk | 成立 | d |
| rule-compliance-5 | nit | 驳回 | 不改 |

代理调用扫描：`records/AGENT_SCAN_CL566_wf_30f3d899-ea9_OUTPUT.txt`（`b1ec2df62fbb8b858661f360f854daa26223933cd5f8950559b23050c98980ef`），transcripts 5 calls {"Read": 218, "StructuredOutput": 5} outside 0。
每个代理的提示都原样带上纪律第 13 条，只准用 Read 读点名的 21 个文件。

## 4 12:02 的看门事件

- 读数 `records/watch_w2b/W2B_WATCH_20261123_115741.txt`（`4a0ebbc1476542b89d15065562bd8f90896ff2e5193d0bbd6974e278c54fd707`）；[ssh_log] #2201 host=10.4.42.241 rc=0；`EVENT gpu0_unreadable:3288901`。
- 该进程在这份读数里的两处：首次采样 `3288901:waynecheng191:1872:other`，末次 `3288901:waynecheng191:1814:unreadable`（pid:属主:MiB:类别）。
- 类别 `unreadable` 的意思（看门模板第 72–75 行）：`/proc/<pid>/cmdline` 读出为空，而 `/proc/<pid>` 目录还在。ps 给出的属主不是本账户 thsxw。看门脚本按命令行认 CL417（`cl417.*train_entry`），命令行为空时无从这样认。
- 按复工第 6、7 条（别的用户占 GPU 0：记下，不做任何事），对 241 没有任何动作。重新布置看门，把这一键记为已见：`instance s84_20261123_120417.sh 85500883ebc06a195220b619847dc114f447c4f90873798c27741b20b7d74e2e seen rc:pos_20261008_N1_0:0 rc:pos_20261008_N1_1:0 rc:pos_20261008_N1_2:0 rc:pos_20261008_N1_3:0 rc:pos_20261008_N1b_0:0 gpu0_unreadable:3288901`。
- 之后两份读数里 GPU 0 上已没有 3288901：`records/watch_w2b/W2B_WATCH_20261123_120417.txt`（`dce2754a337f1dd1876ff19086c4443e255f3846945ad58e92931820788d25aa`） 中出现 0 次；`records/watch_w2b/W2B_WATCH_20261123_121357.txt`（`a5ac144400eca333cf9a5f3983b99684199b1d449723fec5f91558611568d2f1`） 中出现 0 次。
- 看门没有覆盖到的时段：事件那一轮结束（`now 2026-11-23T12:02:47,259614880+08:00`）到重新布置后的第一次采样（`occ 2026-11-23T12:04:19,282600642+08:00`）。241 自己的守卫不受影响。

## 5 未核

- 3288901 命令行为空的原因（推断是那个进程正在退出，未核）。
- 第二版在真实分区上的运行：第一次是 N1b_1 结束之后。
- 扫描数的 Read 次数与工具报告的 120 次工具调用不同；扫描逐行计 transcript 里的调用记录，差异原因未查。
