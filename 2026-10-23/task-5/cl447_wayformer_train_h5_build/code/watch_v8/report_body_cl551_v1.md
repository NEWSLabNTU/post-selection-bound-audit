# CL447：CL551 执行报告——v4b 一次通过，pins v3 已按脚本启用（2026-11-23）

- 用处：0019 等串行锁时最后两批仍有监视；通过标准仍是逐批 17 项回执核对，一项不放宽。
- 裁定：CL551 `{{sha:../cl551_cl447_test_v4b_enable/RULING_CL447_TEST_V4B_AND_ENABLE.md}}`。
- 时间：未注明的是本机时钟；243 慢约 175 秒。

## 0. 结论

1. **v4b 那一次：73/73 如预期，原 58 例不变。**
2. **02:31:33 由启用脚本启用了 pins v3**（`{{sha:records/watch_v8/pins_v3.sha256}}`；启用文件 `{{sha:records/watch_v8/pins_v3.enabled}}`）。启用时最近一轮里没有 0019 的事件，也没有任何尝试。
3. **0020 的回执对进度行脚本已写好并测过**（14 例）：`code/watch_v8/check_receipt_row_0020_v1.py` `{{sha:code/watch_v8/check_receipt_row_0020_v1.py}}`。
4. **更正完成数：进度里 PASS 的是 16 批，存有 17 项核对的只有 4 批（0013–0016）。** 我此前报的 14/20、15/20、16/20 都是进度行的计数，没有说明这一点。**请在报 20/20 之前裁定第 4 节。**
5. 我发起的一次只读代理审读被本机自动模式的分类器拒绝，没有重试，也没有换工具（第 6 节）。
6. 本轮对 243 没有发出任何请求（v7 自己的只读轮询照常）；没有写入、没有信号。

## 1. 那一次测试

运行前冻结的摘要：

```text
{{file:records/watch_cl551/frozen_before_run_check.txt}}
{{file:records/watch_cl551/test_v4b_expected.txt}}
```

原始输出与核对：

```text
{{file:records/watch_cl544/test_v4b_run1.txt}}
{{file:records/watch_cl551/check_test_v4b.txt}}
{{file:records/watch_cl551/no_query_during_test.txt}}
{{file:records/watch_cl551/after_run.txt}}
```

Q05、Q07、C05 不作为它们名字所说那三点的证据：前两例的真实停因印在上面，C05 没有走到 exit 3 那一支。

## 2. 启用（只此一次）

```text
{{file:records/watch_cl551/enable_run1.txt}}
```

启用后走了一次新步骤脚本里只读本地的 `receipts`（预期先写）：

```text
{{file:records/watch_cl551/enabled_path_expected.txt}}
{{file:records/watch_cl551/enabled_path_receipts.txt}}
{{file:records/watch_cl551/enabled_path_receipt_rows.txt}}
```

## 3. 从现在到事件结束只运行这些（不写、不改任何脚本）

1. 事件时：`RUNBOOK_v4b.md`，只经 `steps_v8_v3b.sh`。只败在 (b) 时走第 2a 步一次；查询失败也算用掉，停下报告。
2. 每次 `receipts` 的比较起点是上一次核过的一轮（现在是 `20261123T022152`）。之后对同一轮 `.b64` 运行 `check_receipt_rows_v1.py`；STOP 等同 RECEIPTS STOP。
3. 0020：取回一次（`f243_receipt_0020_v1.sh`），`receipts … <取回的输出>`，再运行 `check_receipt_row_0020_v1.py <取回的输出>`。
4. 完成数只按逐批核过的回执报，不用 `passed_total`。

0020 脚本的测试（预期先写在测试里；G14 是真实的那次试取回）：

```text
{{file:records/watch_cl551/test_receipt_row_0020.txt}}
```

没有测到：一份真实含 0020 的取回（它还不存在）。脚本不核回执内容，也不核取回是否绑定 ssh_log 记录。

## 4. 请裁定：0001–0012 的 17 项核对（报 20/20 之前）

- **用处：** CL551 第 2 节第 3 条：完成数由逐批核过的回执数给出。照现状，20 批都 PASS 时我也只能报 8 批核过。
- **事实：** 16 批进度行与本地回执按批次、尝试号、摘要全部对得上；17 项只有 0013–0016 存有输出。

```text
{{file:records/watch_cl551/receipt_inventory.txt}}
{{file:records/watch_cl551/diag_old_receipts.txt}}
```

- **我的决定（获批才做）：**
  - 0001–0005、0007–0012 共 11 批：未改的 `verify_receipt_v1.py`（`{{sha:code/watch_0013/verify_receipt_v1.py}}`）各运行一次。配置不按回执自报选（那样 R1 就是自己比自己），按已交付的补充 09 表与本地文件定：0001–0005 用 v4，0007–0009 用 v5b，0010 用 v5c，0011（第 3 次尝试）用 v5e，0012 用 v5d。进度与空间台账取最近一轮的载荷。预期每批 17 项全过；任何一项 STOP 就照原样报告，不改、不重跑。
  - 0006：未改的脚本核不了。通过的第 2 次尝试是只补 XCHECK 的续跑，回执里没有 WRITE、EXPECT、VERIFY 的运行，也没有 `product_checks`；这些在第 1 次尝试的回执里。另写一份脚本，同样 17 项，逐项写明取自哪一次尝试，先交 SHA 给你读，批了才运行。
- **理由：** 11 批所需字段都在；只读本地文件；不碰监视与放行。
- **主要风险：** 这份脚本是照 v3g 的批次写的；我只核了字段在不在，没有逐项推演 11 批，所以不保证全过。
- **什么会让我改变：** 任何一项 STOP，或补充 09 的表与本地配置摘要对不上。
- **备选：** 不补核，最终报告写“进度 20 批 PASS，其中 17 项核过 8 批，其余只核了回执与进度行的对应”。不选：达不到你定的通过标准。

## 5. 你问的时间范围

**原因：** 扫描先列主会话的调用，再按文件名顺序列各代理的调用；那一行印的是“列在第一个、最后一个”的时间，不是最早、最晚。列在最后的代理文件止于 17:53:17.746Z。260 次调用都在扫描之内，实际范围是 17:27:00.812Z–18:13:53.795Z：

```text
{{file:records/watch_cl551/diag_scan_range_v2.txt}}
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

{{file:records/watch_cl551/scan_note.md}}

```text
{{file:records/watch_cl551/scan_before_report.txt}}
```
