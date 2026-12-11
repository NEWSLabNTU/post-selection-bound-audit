# CL447：0019 的事件、放行与 v8 启动（2026-11-23）

- 用处：0019 是第一类批次（WRITE 退出 1 是登记过的路径），v7 照设计在这一行停下；放行后 v8 接着监视最后两批，直到 20 批的回执逐批核完。
- 时间：未注明的是本机时钟；243 慢约 176 秒。标“243”的是 243 的时钟。
- 上一份：`REPORT_CL447_0018_PASS_20261123_0556.md`。本份不取代它，只往后记。
- 照做的流程：`code/watch_v8/RUNBOOK_v4b.md`（`7672774a…`），启用文件 `records/watch_v8/pins_v3.enabled`（`6b3003e9…`），pins `bc7a4d81…`（36 个文件）。

## 0. 结论

1. **事件：** v7 在 07:55:53 那一轮以 3（EVENT）退出，唯一的告警是 `2026-11-23T07:31:05+0800 0019 shell_end WRITE   1`（243）。
2. **第一次放行通过：** `release` 末行 `RELEASE READY_TO_START`，rc 0。三项都成立：(a) 未确认的告警只有这一行；(b) 这一行之后 0019 的第一行是 `07:44:39 0019 shell_start EXPECT`（243）；(c) 驱动 v3g（配置 v5g）在。演练 6 例全符（`REHEARSAL PASS cases=6 bad=0`）。**第 2a 步（第二次尝试）不适用，没有运行，没有对 243 做那一次查询。**
3. **回执：** `receipts 20261123T075553 20261123T055426` 为 `CHECKS_PASS`（两轮之间新的 PASS 行 0 条）；`check_receipt_rows_v1.py` 为 `CHECKS_PASS`（11 份回执）。
4. **v8 已启动**（07:57:30 起，进程 36548 直接运行 `remote/watch_v3g_v8.sh`）；`poststart` 在首轮 `20261123T075732` 上两项都通过（`START_CHECK CHECKS_PASS`、`FIRST_POLL COMPLETE`），v7 不在运行（C4：只有 v8）。
5. 完成数不变：进度 PASS 18 批，存有 17 项核对的 6 批（0013–0018）。0001–0012 的补核仍待裁定，没有运行。
6. 本轮没有写或改任何脚本。

## 1. 事件与第一次放行

v7 的输出（后台任务输出文件，原样）：

```text
EVENT D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/raw/watch_v3g_v7/state_20261123T075553
2026-11-23T07:31:05+0800 0019 shell_end WRITE   1 
exit 3
```

经过（243，取自同一轮状态文件 `raw/watch_v3g_v7/state_20261123T075553.txt` 的 events）：0020 先在 07:26:08 结束 WRITE（0）并拿到串行锁进 EXPECT；0019 在 07:31:05 结束 WRITE（1），等到 0020 的 EXPECT 在 07:44:39 结束才开始 EXPECT。v7 上一轮（243 的 07:22:47）两者都还没结束，EVENT 那一轮（243 的 07:52:57）已经看到 0019 的 `shell_start EXPECT`，所以 (b) 在第一次就成立。

`release` 的完整输出（`records/watch_v8/event_20261123T075553.txt`）：

```text
{{file:records/watch_v8/event_20261123T075553.txt}}
```

- 演练原始输出：`records/watch_v8/event_20261123T075553/rehearsal/`（K1–K6 各一个目录，加 `stdout`）；子进程输出：`records/watch_v8/event_20261123T075553/children/`。
- 新写的三个文件（由 `release_v8_v3.py` 写，不是我手写）与它们的 SHA 见上面输出末尾，另存于 `records/watch_v8/event_20261123T075553/release.sha256`。
- 确认表 v4 的内容（原有一行加这一行，CRLF 行尾与 v3 相同）：

```text
{{file:records/watch_0019/watch_ack_v4.txt}}
```

v7 → v8 的 diff（只差确认表路径与注释）：

```text
{{file:records/watch_0019/watch_v8.diff}}
```

第二次尝试没有发生的依据（`records/watch_v8` 里没有 `event2_*`、`second_gate_*`、`query2_*`），以及事件前后包装器日志的编号（只列名字，没有打开）：

```text
{{file:records/watch_v8/event_aftermath_listing_20261123T075553.txt}}
```

对 243 的调用只有 v7 的 #2073、#2075 与 v8 的 #2077，都是只读轮询。#2074、#2076、#2078 是发往 241 的调用，不是本会话发出的，没有打开。

## 2. 回执

```text
{{file:records/watch_v8/receipts_20261123T075553.txt}}
{{file:records/watch_v8/receipt_rows_20261123T075553.txt}}
```

完成数（未改的盘点脚本，加入这一轮的输出）：

```text
{{file:records/watch_v8/receipt_inventory_20261123T075553.txt}}
```

下一次 `receipts` 的比较起点仍按 RUNBOOK v4b 取“上一次做过 receipts 且没有 STOP 的那一轮”，现在是 `20261123T075553`。

## 3. v8 启动之后

```text
{{file:records/watch_v8/step_poststart_20261123T075553.txt}}
{{file:records/watch_v8/poststart_20261123T075732_check.txt}}
{{file:records/watch_v8/poststart_20261123T075732_first_poll.txt}}
```

- 进程链（父进程、创建时间、命令行）：`records/watch_v8/poststart_20261123T075732_processes.txt`。42872、44652 是后台任务的两层外壳，45720 运行 `steps_v8_v3b.sh start`，42496 运行 `start_v8_v2.sh`，**只有 36548 直接运行 v8 脚本**。
- 首轮时 0019 在 EXPECT；0020 的 VERIFY 已在 07:50:00（243）以 0 结束，首轮没有它的进程。**推断**（不是核对）：0020 在等串行锁进 XCHECK。
- 243 首轮：负载 4.58（前两轮 69.70、87.10）；可用内存 44,871,728 kB；swap 剩 68 kB；`/mnt/disk1` 空闲 5,476,099,469,312 B，高于 4.00 TB 的线。

## 4. 时间推断（不是核对）

```text
{{file:records/watch_v8/eta_0019_0020_pass_after_20261123T075732.txt}}
```

- 这是一条 `awk`/`date` 命令的输出，速率由命令从 `records/watch_v8/eta.txt` 读取；不是新脚本。
- **已交付的推断偏早，照实更正：** 0018 报告推断 0019 的 WRITE 在 243 的 06:50–06:58 结束，实际是 07:31:05。0019 的 WRITE 实测 0.2740 秒/目标，高于存下的 0.2081–0.2204；0020 的 0.2157 在范围内。0019 那一段与负载高（69.70、87.10）的时段重合，原因没有查。
- 所以上面 0019 PASS 的 09:16–09:53（243）也可能偏早。0020 PASS 推断为 08:47–09:07（243）。

## 5. 没有核的项

- 243 上 H5 的字节本身；0019 的 EXPECT 结果还没有出来。
- (b) 只在 EVENT 那一轮的已存状态上核过；放行的事后确认是 0019 PASS 之后回执核对的 R2 一项（RUNBOOK v4b 第 7 步），还没有到。
- v8 遇到别的告警会退出，只由演练 K2–K4 表明，没有在真实轮询里出现过。
- 0001–0012 的 17 项核对（待裁定）。
- 0020 的回执要在 PASS 之后另取一次（第 8 步）。

## 6. 照实说明

- 本轮运行的：RUNBOOK v4b 第 1、3、4 步（`release`、`receipts`、`start`、`poststart`），CL551 的回执行核对，未改的盘点脚本，进程记录，第 4 节那一条算术命令，两份清单，扫描与摘要比对，只读查看。**没有写或改任何脚本；本会话没有直接对 243 发请求。**
- **扫描第一次调用错了参数：** 我把输出路径写成了标准输出重定向，少给了脚本要的第 4 个参数，脚本在解参数时报 `ValueError: not enough values to unpack (expected 4, got 3)`，什么也没扫。这次的错误输出留在 `records/watch_v8/scan_before_report_20261123T075553.txt`，没有动；照脚本头部写明的用法补上第 4 个参数，写到新文件 `_r2` 再跑一次。这不是核对报不一致，脚本与范围都没变。
- v10 的已交付清单不含 CL551、0017、0018 三份 SHA 列表；这三份另用 `sha256sum -c --quiet` 比对，共 202 行，输出 `records/watch_v8/last_delivery_rehash_20261123T075553.txt` 是空文件，即全部一致，退出码 0。

## 7. 破坏性命令扫描

范围自上一次最终扫描之前起（2026-11-22T21:56:00Z，UTC），留有重叠。

- 没有删除、移动、信号或原地改写被运行。REMOVE 1 与脚本里的 OVERWRITE_FORM 是旧脚本的文本，本轮没有运行。
- PowerShell 那一项是带 `-NoClobber` 的新建记录文件；Write 一项是上一轮报告正文的新建（范围重叠）；APPEND 中两项是上一轮会话记忆的追加（范围重叠），一项是脚本文本。
- 本轮 6 项 REDIRECT_WITHOUT_NOCLOBBER（调用 12、15、16、21、22、24）：v10 只认行首的 `set -C`，而我把 `set -C` 写在了 `cd … &&` 之后，所以被列出。这几次重定向在 `set -C` 生效时写的都是新文件；调用 15 里匹配到的是 awk 的比较 `$1>"20261123T075553"`，不是重定向。其余 REDIRECT 是脚本注释里的用法说明。NO_RESULT 是正在运行扫描的那次调用。

```text
{{file:records/watch_v8/scan_before_report_20261123T075553_r2.txt}}
```

报告之后的最终扫描：`records/watch_v8/scan_final_20261123T075553.txt`。

## 8. 接下来照 RUNBOOK v4b

- v8 每次退出：先 `receipts <退出轮> 20261123T075553`（起点随每次无 STOP 的 receipts 前移）与回执行核对；0/1 无 STOP 才重启并做 `poststart`；2 做 `exit2`；3/5 报告；4/6/7/8 报告，不重启。
- 0019 PASS：R2 即放行的事后确认；任何一项不过就不重启、不发信号，立即报告。
- 0020 PASS：只读取一次 `f243_receipt_0020_v1.sh` 的输出，再 `receipts <S> <P0> <该输出>` 与 `check_receipt_row_0020_v1.py`。
