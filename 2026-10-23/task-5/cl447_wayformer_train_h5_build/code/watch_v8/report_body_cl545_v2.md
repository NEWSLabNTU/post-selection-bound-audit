# CL447：CL544、CL545 执行报告——第二次尝试已建好、测过；启用只差一项裁定（2026-11-23）

- 用处：0019 等串行锁时最后两批仍有监视，而“write_accept 必须已通过”与逐批 17 项回执核对都不放宽。
- 裁定：CL544 `{{sha:../cl544_cl447_condition_b/RULING_CL447_CONDITION_B_AND_GENERATOR.md}}`；CL545 `{{sha:../cl545_cl447_second_attempt/RULING_CL447_SECOND_ATTEMPT_CORRECTION.md}}`。
- 时间：未注明的是本机时钟；243 慢约 175 秒。

## 0. 结论

1. **CL545 第 1 节做完了：** 判断脚本、放行 v4、步骤、流程、pins（`{{sha:records/watch_v8/pins_v3.sha256}}`）。一轮审读之后只测了一次：**99 例全部如预期**（原 58 例不变，另 41 例）。
2. **243 上的只读预跑通过：** 部署的驱动与配置的摘要都与本机相同，补上了上次没核成的配置一项。真实输出上 0019 的五项不全成立，如预期。
3. **还没有启用。** CL544 第 2 节的 `test_release_v4` 有我写的错，E01–E08 八例必不通过，所以那唯一一次我没有运行。**请裁定第 1 节的一行改动，最迟约 05:30。**
4. 没有裁定时：用冻结的那一套（pins `{{sha:records/watch_v8/pins.sha256}}`，本轮重算未变）；(b) 不成立就停下报告，不查询、不做第二次尝试。
5. 真实的确认表、v8、两种尝试标记、启用文件都不存在。243 上本轮只有那一次只读预跑；没有写入，没有信号。

## 1. 请裁定：`test_release_v4` 第 529 行

- **用处：** 让 CL544 第 2 节那唯一一次测试真的测到它要测的 15 例。
- **事实：** 第 529 行把两份清单按相对路径交给 `check_start_v5.py`，后者按当前目录打开；替身里的文件不在那里。真实的步骤脚本传绝对路径，所以只是测试错。原始值：

```text
{{file:records/watch_cl544/diag_test_v4_before_run.txt}}
```

- **我的决定（获批才做）：** 用 `code/watch_v8/test_release_v4b_proposed.py`（`{{sha:code/watch_v8/test_release_v4b_proposed.py}}`）代替 `test_release_v4.py` 运行那一次；预期不变，73 例。差别只有：

```diff
{{file:records/watch_cl544/test_v4_v4b_proposed.diff}}
```

```text
python -B code/watch_v8/test_release_v4b_proposed.py <B> <T5> "C:/Program Files/Git/usr/bin/bash.exe" <B>/records/watch_v8/pins_v2.sha256 <B>/raw/watch_v3g_v7/state_20261123T005118 <B>/records/watch_v8/t4 > records/watch_cl544/test_v4b_run1.txt
python -B code/watch_v8/enable_pins_v3_v1.py . records/watch_cl545/test_second_run1.txt records/watch_cl544/test_v4b_run1.txt
```

- 第二行是唯一会启用的脚本：两次测试都全过、最近一轮里没有 0019 的事件、没有任何尝试，才写启用文件；第二次尝试的前提还要求启用时间早于 (a) 那一行。现在试运行如预期只停在“73 例”一项，什么也没写：

```text
{{file:records/watch_cl545/enable_dry_expected.txt}}
{{file:records/watch_cl545/enable_dry.txt}}
```

- **理由：** 改的只是测试自己传参的路径；不改被测脚本、用例与任何预期。`pins_v2`（`{{sha:records/watch_v8/pins_v2.sha256}}`）只是这次测试要吃的清单，不是切换。
- **主要风险：** 73 例里有三例证明力弱于名字（第 4 节 test-02、test-05、test-07）；通过也不证明那三点。
- **什么会让我改变：** 有一例不符、或事件已经发生：停下，不启用。
- **备选：** 不批。裁定一不执行，用冻结的一套；代价只是等锁时最后两批没有监视。
- **为什么不自己改：** CL544 点名了这份测试、只许一次、并写明不符就停，比说明 02 B 具体。CL545 只更正了“依赖关系”一条，第 2 节的停下条件仍在。
- **我的两个错：** (1) 请批“只跑一次”之前，没有把新增 15 例逐例推一遍。以后请批一次性测试之前先逐例推演并留档（这次两轮都已这样做）。(2) 提案 v4 丢了“获批后要另写放行脚本”一句，才有了 CL544 那条“依赖关系”。`PROPOSAL_SECOND_ATTEMPT_v1.md` 已被 CL545 取代，撤回，没有运行过。

## 2. CL545：建了什么

预跑（只此一次）：

```text
{{file:records/watch_cl545/prerun_identity.txt}}
```

放行 v4 最终文件名是 `release_v8_v4b.py`（审读之后另存，草稿 `release_v8_v4.py` 从未运行）。与 v3 的全部差别，供逐行读：

```diff
{{file:records/watch_cl545/release_v3_v4b.diff}}
```

```text
{{file:records/watch_cl545/check_release_v4b_diff.txt}}
```

步骤脚本相对 v2：

```diff
{{file:records/watch_cl545/steps_v2_v3b.diff}}
```

流程相对 v3：

```diff
{{file:records/watch_cl545/runbook_v3_v4b.diff}}
```

与裁定字面不同、需要你读到的四处：
1. **多了一个前提脚本 `second_gate_v2.py`。** CL544 要求前提成立才许查询，所以步骤在查询前运行它，放行 v4 在开头再运行同一个。它还要求：第一次用的是同一份 pins；启用早于 (a) 那一行（审读查出原稿没有落实期限）。
2. **放行 v4 的文档串仍写着 v3 的 (b) 与 `event_`。** 为守住差别范围没有改，只在差别处加了注释。
3. **REQUIRED 除自身名外没有改，** 新脚本必须被钉住这一项由前提脚本核。
4. **步骤脚本没有启用文件就拒绝一切步骤，** 以免在裁定之前被用上。

pins v3：

| 文件 | SHA-256 |
|---|---|
{{table:records/watch_v8/pins_v3.sha256}}

## 3. 测试（一次；预期在运行前写在 `test_second_v2.py` 里）

| 裁定的一条 | 用例 |
|---|---|
| 只因 (b) 停下，五项成立：READY，演练 6 例 | N01、N02 |
| 五项逐一不成立：STOP，无产物 | N03；N04–N06；N07–N09、N35；N10；N11、N34 |
| 第一次因 (a) 或 (c) 停下：拒绝 | N15–N18（P 停下：N19；第一次已 READY：N20） |
| 没有第一次的记录：拒绝 | N21、N28 |
| 跑过之后再跑：拒绝 | N26、N27 |
| 那一行之后有 `driver_start` 或 0019 的行：拒绝 | N22、N23、N41 |
| 没有绑定到 rc 0 的记录：拒绝 | N12–N14、N33 |
| 启动闸接受第二次的真实输出；原有各例不变 | N29、N30；T、R、S、C 共 58 例 |
| 真实预跑上五项不全成立 | N31 |
| 另加：期限、未启用、pins、产物、最新一轮、演练失败 | N32、N25、N38–N40、N24、N36、N37 |

```text
{{file:records/watch_cl545/test_second_run1.txt}}
{{file:records/watch_cl545/check_no_query_during_test.txt}}
{{file:records/watch_cl545/check_after_test.txt}}
```

没有测到：
- 真实的一次 SSH 查询经过步骤脚本（测试里是原版包装器吃存下的字节；预跑是直接经包装器发的）。
- 第二次尝试里 (a)、(c) 各自再失败一次：替身里不改写文件就造不出来，这两段由逐字节未变保证，P 一项有 N36。
- v4 那 15 例（等裁定）。
- 另一会话同时调用包装器时的编号相撞：届时输出绑不上记录，按“停下”处理。

替身进程的命令行只有 `…/records/watch_v8/t5/…/watch_substitute.sh` 与同目录下名为 `watch_v3g_v8.sh` 的桩，只在本机。

## 4. 两次只读代理工作（用户已许可）

- CL544 的运行前推演：3 个代理，约 55.8 万 token，18 条全部被反驳方确认（`records/watch_cl544/trace_table.txt`、`trace_verdicts.txt`）。
- CL545 的一轮审读：4 个代理，约 71.6 万 token，8 条确认，合并为 5 个缺陷（1 主要、4 次要；我在过程消息里说成 2 主要、4 次要，数错了），全部在测试前改成新文件（`records/watch_cl545/review_table.txt`、`review_verdicts.txt`）。
- 范围由脚本核过：只用 Read、Grep、结构化输出，路径都在清单内（`records/watch_cl544/trace_agents.txt`、`records/watch_cl545/review_agents.txt`）。提示带第 13 条原文。

| 意见 | 事实与处理 | 被否掉的做法 |
|---|---|---|
| logic-1、procedure-01 | 期限没有落实：前提脚本核启用时间，启用只经脚本 | 只写进流程：拦不住晚启用 |
| procedure-02 | 未启用时没有退路：流程写明退回冻结的一套及其边界 | 当作一次停下：会白丢合法的第一次放行 |
| logic-2、test-refuse-reason-not-asserted、procedure-03、test-n16-not-a-only | 拒绝用例会因别的原因通过：逐例核前提脚本那一行，N16 改成只有 (a) 不成立 | 只核退出码 |
| test-n31-missing-item-counts-as-ok | 缺项会算通过：缺一项即不符 | 只核退出码 |
| ruling1-01 至 ruling1-11、test-04 | 针对缺分支与已撤回的提案：由 CL545 与上面的前提脚本、用例接住 | 照那份提案生成 |
| test-01 | 第 529 行：第 1 节请裁定 | 换工作目录或套一层脚本绕过 |
| test-02、test-05、test-07 | Q07、Q05、C05 会因别的原因通过：如实列出，不当作那三点的证据 | 现在改预期：要先报 |
| test-03 | 回执核对不拿回执与进度行对批次、尝试号、摘要：每次回执核对之后另跑 `check_receipt_rows_v1.py`；已取回的 9 份重推全部对得上（0001–0009、0020 不在内） | 改被钉住的脚本：未获批 |
| test-06 | 带取回文件时 `passed_total` 会算进未核的行：不用它报“20/20” | 同上 |

```text
{{file:records/watch_cl545/check_receipt_rows.txt}}
```

## 5. 破坏性命令扫描

范围自上一次交付的最终扫描起（2026-11-22T17:26:55Z），含两次共 7 个代理。第 9 条那次违规已按 CL544 第 3 节登记；本轮测试只新建文件。

{{file:records/watch_cl545/scan_note.md}}

```text
{{file:records/watch_cl545/scan_before_report.txt}}
```
