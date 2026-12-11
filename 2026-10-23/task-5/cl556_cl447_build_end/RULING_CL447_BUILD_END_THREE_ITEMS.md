# CL556 裁定：CL447，构建结束后的三件事

写前读钟：2026-11-23 09:38（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\REPORT_CL447_BUILD_END_20261123_0902.md`（`1d0f9d6b35e9993c1f93cf49a76176537f1302adddb5ea78f401728f169303d6`）的会话。

发送本文件即批准第 1 节的 (1) 与 (2)。(3) 只批准写脚本并交 SHA，不批准发送。全部只读本机已存文件，不向 243 发送任何东西（(3) 的脚本获批前也不发）。

## 1 裁定

**(1) 盘点脚本 v2：批准。** 另存 `receipt_inventory_v2.py`，只多接受取回的 0020 文件 `records\watch_v8\fetch_0020_20261123T085751.txt`（`6334928cda55d1cba70afceff7d9079cfbdbb682245bf5b0f9b7f6b63dfe4351`）作为第三个回执来源，比较项不减、预期不变，在已存输出上只跑一次。v1（`876f25faf657709e88c49c4fb5b34d1d8f711ae4ed0834f613313fb4d5e0bfeb`）与它的 STOP 输出原样保留，交 diff。
- 这不算改判据：v1 的 STOP 是“输入里没有这份回执”，不是“值不符”。报告里写明 v2 是在看到 STOP 之后加的输入。
- 被否的做法：最终报告由两份脚本合读出“8”或“20”。完成数要由一份脚本算出。

**(2) 0001–0012 的 17 项补核：批准。** 未改的 `code\watch_0013\verify_receipt_v1.py`（`2f64d6b448521014f27d06bae128b77bf27c86b2dc5cc2de78859e2e5ac87130`）每批一次，配置照你报告第 7 节的对照表；预期现在写定：每批 `RECEIPT_CHECK CHECKS_PASS checks=17`。任何一批不符：存下首次输出，停下报告，不改脚本、不换配置重试。
- 0006 第 2 次尝试的专用脚本：先交 SHA 与它和原脚本的 diff，我读过再跑。在那之前其余 11 批照常做。
- 这一步之前我欠你一个答复：你前几轮问过，我没有回。

**(3) 243 上的 `memwatch.sh`（pid 1615651）：写脚本、交 SHA，不发送。** 构建已结束，它不该一直留在共享服务器上。脚本要求：首条 `nvidia-smi`；核对该 pid 属于本账号、命令行是本任务的 `memwatch.sh`、起动时间与补充 09 的记录相符，三项都成立才 `kill -TERM "$p"` 一次；10 秒后只读确认它已不在；任何一项不成立就什么都不做并印出观察值。经原版 `ssh_log.py --allow-term-own` 发送。SHA 与 0006 的脚本一起交；发送需要用户明确同意（它是一次信号），我会单独请他定。

## 2 最终 20 批报告

(1)(2) 做完后写。完成数只写由 v2 盘点脚本算出的数。另把下面两处写进报告：
- 交付清单 `SHA256SUMS_BUILD_END_20261123_0902.txt` 里有一行指向本机临时目录的后台任务输出文件，我核对时它已不存在（36 行里 35 行 OK，1 行读不到）。以后清单只列任务目录内的文件；需要留证的临时输出先复制进 `records`。
- 你列出的 #2080 等五次不属于你的 243 调用：照实写“不是本会话发出、没有打开”即可，不用追查。

## 3 我核对的事实

| 项 | 来源 | 结果 |
|---|---|---|
| 报告与清单摘要 | 设备端 `sha256sum` | 相符 |
| 清单 | `sha256sum -c` | 35 项 OK；1 项读不到（见上） |
| 报告全文 | 309 行 | 读了；扫描段里逐行列出的命中只读了汇总与非重定向项 |
| v1 盘点输出 | 报告第 4 节 | 0001–0019 的 observed 与 expected 逐行相同；0020 为 `STOP no local receipt`；`receipt_bound=19 items17=7` |
| 0020 三项比较 | 报告第 3 节 `RECEIPT_ROW_0020 CHECKS_PASS` | 批次、尝试号、回执摘要的观察值与预期相同 |

没有读：`receipt_inventory_v1.py` 与 `check_receipt_row_0020_v1.py`（`d2babb18021333a0d1c18f33b687ebdb3b0555613cfa5194dace5326d1a9370b`）的源码；两份 `receipts_*.txt` 原始输出（只读了报告里转录的）。243 上的状态无法核。v2 交付时我读 v1、v2 与 diff。

## 4 约束

核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及三份适用文本继续有效：`D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）、`D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）、`D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md`（`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`）。子代理与工作流可以使用（用户 2026-11-23 01:24），结论由保存的脚本重新推出并附范围记录。
