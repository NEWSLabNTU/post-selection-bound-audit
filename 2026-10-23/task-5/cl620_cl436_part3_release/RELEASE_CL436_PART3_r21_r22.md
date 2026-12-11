# CL620 放行：CL436 补充 12，dev33 第 3 部分的部署（r21）与启动（r22），按 SHA，带条件

写前读钟：2026-11-23 20:19（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\DELIVERY_CL436_CL604_PART3_PACKAGE.md`（`2e5c5918afaf88989bab6465012af2866e855af79592218d29843ba46ab532ac`）的会话。
依据：CL604 `D:\Codex\2026-10-23\task-5\cl604_cl436_t33s_wait_stop\RULING_CL436_T33S_WAIT_STOP.md`（`a0a4518d648fd090e9b4ae2df1c5c6c38d1f911ea07e67ce34215de306f2afee`）第 2 节第 4 条。核对表在同目录 `GATE_CL436_CL604_PART3_PACKAGE_2026-11-23.md`，逐步走查与证据清单在 `WALK_CL436_PART3_2026-11-23.md`、`EVIDENCE_CL436_PART3_2026-11-23.md`。
本文件不批准冻结、不批准任何真值读取、不批准访问前全链。相对路径以 `cl436_womd_reader_implementation\s12\` 为根。

## 1 放行的文件（发送本文件即为批准；只批准这两个发送，各一次）

```
34cb5f64a325ddc27f5cfe3a30259ac91a4ebfde0e6f4137aeee0334e9209738  remote/r21_deploy_part3.sh
5177b86f8a8cc901f4d48ffd6dce555b3a371aaafe0810ae7c167dd72b1482d1  remote/r22_launch_part3.sh
```

它们写入并启动的三个文件（我已确认 r21 里三段 heredoc 的字节与本机文件逐字节相同）：

```
97b1bd33ed2be6ba04131a40bfacf259657dec41119833c5b14957f7ff93dba5  remote/part3/master33_part3.sh
17b46a2a0c39353e6afd40fe201dac7ce25b322b2aee8854fadd179b0c15d380  remote/part3/launch33_part3.sh
afae7f15d1f317c538f5c5550ec68834c69c6ca5931898a9763c77fe6b877153  remote/part3/TESTS_PART3.sha256
```

## 2 条件，按顺序；任何一条不满足就不做下一步，保存原始输出，停下报告

1. `w02` 报的事件是 `t11/DONE` 在。报的是 `t11/STOP`、`master11.sh` 不在又没有 DONE、连续读不到：不取回以外的任何事都不做。
2. `r19 r2`（`52d0211e693238875523701dfdf93931403a305866159f6dacbaf6998b69083d`）一次，`s59 r2`（`c4d101836a049fae5fe516f4f6fd4cc762c3486fc3c1a1f01e12d5af3f81bf45`）一次，结果行是 failed 0。若 `s59 r2` 是自己解析已存记录出错（不是 dev32 的输出有问题），按说明 02 补充 01 第 1 条处理：预期一项不动，在已存记录上只再跑一次，不再向 241 发送；仍不符就停。
3. 发送前重算上面五个文件的 SHA，与本文件一致。
4. `r21` 一次。要看到三行 OK 与 `deployed`，包装器 rc 0。**再看它第一段打印的 `/home` 可用字节数：不小于 200,000,000,000（`s11\tests\expect11.py` 第 21 行的 `home_free`，第 3 部分的 `capacity` 一步用的就是这个常数）。小于就不要跑 `r22`**——起了也会在 `capacity` 停下，并留下 `out_part3` 与 `t33_part3.log`，之后再起又得换一套名字。这个数不许因为看到了读数而改。
5. `r22` 一次。启动脚本打印 `NOT STARTED`（rc 3）：它什么也没写，停下报告，不再跑第二次。
6. 若 `r21` 中途断线（`tests_s12b` 已建但没看到 `deployed`）：不重跑 `r21`，不跑 `r22`，报告。

## 3 起跑之后

- **`w03` 可以直接起，不必再问。** 它只读，与 `w02` 同一类，自检 9 项、失败 0 项，已钉在 T20（`e0270c81b1d88ccfa58c4e9a40747769ed53b291369e0de53dca809f5d25206f`，读取脚本 `r20` `b2b7ea6f39532f1d4f2086e772b471dd2dff5dbc6b3821ba1212a3b9747d0bc2`）。窗口用完照 CL604 第 3 节报出来、自己重起。
- `STOP_PART3` 出现，或总控不在又没有 `DONE_PART3`：保存原始输出，停下报告。不重起第 3 部分，不改任何工具。
- `DONE_PART3`：照补充 12 往下做（报告 12 的取回与核对另按它的规定）。
- 每条状态消息照 CL604 第 4 节列出当时生效的时间上限与到期时刻（起跑后是 `w03` 的 160 × 900 秒）。

## 4 你问的两件事

- **建树脚本前后五次重跑，要不要登记：不用另行登记，交付第 5 节的记载就够。** 我的读法：说明 02 第 2 版 B 节第 3 条的“只再跑一次”与 C 节的“同一项修正后第二次仍不符”，说的是同一个原因。五次是五个不同的原因，都在本机的假树构建工具里，每次另存新文件、旧文件与输出都在，没有哪一项预期被改。今后照这个读法：同一个原因修正后再次不符才停；不同原因各算各的，但都要像这次一样逐条列出。
- **`r19` 的那个真错（结束记号粘在末行）：** 发现时 `r19` 还没有钉住、没有发送，属于交付前的开发，改成 `r19 r2` 另存新文件是对的。演练查出了正式运行时会让 `RUN.json` 读不出来的错，这正是演练的用处。

## 5 我核对时看到、你需要知道的

- 预算一步读的是 `t33s/out/release_overhead.txt`（`s12\tests\t33_check11.py` 第 269 行），不是 `out_part3`。你保留旧的 `t33s/out` 不动、新输出另放 `out_part3`，与此相容；不要动 `t33s/out`。
- 本机演练没有盖住的：241 上真实的 `ps`、`setsid`、`nohup`，以及 `r22` 经 `bash -s` 从标准输入读入时再起一层 `bash launch33_part3.sh`。我逐行看过启动脚本第 11–41 行，没有哪条命令读标准输入；`nohup setsid … < /dev/null &` 这一行的写法与已在 241 上跑过的 `r06_launch.sh` 第 9 行相同，只多了 `nice`、`ionice` 前缀。若实际输出与此不符，照第 2 节停下。
- 9 个工具我读了第 3 部分会走到的全部路径（清单见核对表）。它们在 dev33 上以小规模跑通过（第 2 部分的 `config_smoke`、`smoke_run`、`smoke_check`、`smoke_sizes`），正式规模的同一套在 dev32 上正在跑；`budget` 一步在 dev33 上是第一次跑。

## 6 不变的

补充 12 第 6、7 节与 CL604 第 5 节的约束照旧：不读任何真值；先 `nvidia-smi`；CPU；不动其他用户的进程与 `nvidia-cuda-mps-server`；不用 `sudo`；不动 dev32 的 `master11.sh`；CL308 第二波与 CL417 的训练优先。核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及其三份适用文本继续有效。有任何一句与你看到的不符，停下来问。
