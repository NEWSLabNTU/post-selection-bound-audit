# CL447：CL556 三件事的执行（2026-11-23）

- 用处：完成数要由一份脚本、从逐批核过的回执算出；这是 CL471 三颗种子开始之前“20 批都完成并核过身份”的依据。
- 裁定：`T5\cl556_cl447_build_end\RULING_CL447_BUILD_END_THREE_ITEMS.md`，SHA `1357106ee0890d6c2a77b9897099bab2764914bc87b98f2c5972fadb1d999314`（开工时核对一致，09:42）。
- 时间：本机时钟。本轮没有向 243 发送任何东西。
- 上一份：`REPORT_CL447_BUILD_END_20261123_0902.md`。本份不取代它，只往后记。

## 0. 结论

1. **(2) 0001–0012 中的 11 批（不含 0006）：17 项核对全部 `RECEIPT_CHECK CHECKS_PASS checks=17`，与裁定写定的预期一致。** 运行器在运行前定了 SHA，运行后没有变。
2. **(1) 盘点脚本 v2 已写好（`6f5208342a8c3c5a08911d523406e75e729c93942c04cf7c0359b06a568dc204`），还没有运行。** 我打算在 0006 的输出存下之后只运行这一次，理由见第 2 节。v1 和它的 STOP 输出都原样保留。
3. **0006 的专用脚本送审 v2（`5397eb096efc3a1af28b19c1d140a25488fd76639b9547d67ddcd0b80263cf6b`），没有运行。** v1（`b372318e…`）是独立审阅之前写的，保留未用。
4. **(3) memwatch 的停止脚本已写好（`remote/s_d13_memwatch_stop.sh`，`0e910965735448bae319d1ba55f89a876a0c9730eda35bfcb7656ad58f094e12`），没有发送。** 用包装器自己的模式核过：带 `--allow-term-own` 时接受，不带时拒绝。
5. **新查到的事实：** memwatch v2 会在 2026-11-24 11:13:58 之后的 30 秒内自己结束（按 243 的时钟，是推断，见第 4 节）。
6. 本轮用了一个只读子代理做独立审阅（范围与处理见第 5 节），采纳了它对 0006 脚本的 4 条意见。

## 1. (2) 11 批的 17 项核对

运行器 `code/cl556/run_receipts_0001_0012_v1.py`（`bae0293238248fc519fd65dec2e1eb8db68b0a19ac1e535e86addcfdd74ea365`）只调用未改的 `verify_receipt_v1.py`（`2f64d6b4…`），每批一次。回执来源：0001–0009 取 `code/versions/runtime`（补充 09，ssh_log #1424），0010–0012 取最后一轮轮询载荷的解包目录。进度与台账两份文件对每批都取后者。配置照对照表：0001–0005 v4，0007–0009 v5b，0010 v5c，0011（第 3 次尝试）v5e，0012 v5d。运行器的设计是第一批不符就停，后面的批次不跑；这次没有触发。

```text
{{file:records/cl556/run_receipts_0001_0012_v1.out.txt}}
```

运行后 SHA 不变：`code/cl556/run_receipts_0001_0012_v1.py: OK`（运行前的记录：`records/cl556/run_receipts_0001_0012_v1.before.sha256`）。

照实说明：运行器的文档串说“每个输入的路径与 SHA 在任何检查之前印出”，但实际只有 4 个公共输入在开头印出；每批的回执与配置，是到那一批时才印。这一处由审阅指出，因为已经运行过，没有改。

11 份原始输出（`records/cl556/verify_0001_0012/`）：

```text
{{file:records/cl556/verify_0001_0012/verify_0001.txt}}
{{file:records/cl556/verify_0001_0012/verify_0002.txt}}
{{file:records/cl556/verify_0001_0012/verify_0003.txt}}
{{file:records/cl556/verify_0001_0012/verify_0004.txt}}
{{file:records/cl556/verify_0001_0012/verify_0005.txt}}
{{file:records/cl556/verify_0001_0012/verify_0007.txt}}
{{file:records/cl556/verify_0001_0012/verify_0008.txt}}
{{file:records/cl556/verify_0001_0012/verify_0009.txt}}
{{file:records/cl556/verify_0001_0012/verify_0010.txt}}
{{file:records/cl556/verify_0001_0012/verify_0011.txt}}
{{file:records/cl556/verify_0001_0012/verify_0012.txt}}
```

核对范围：每批 17 项，即 verify_receipt_v1 的 R1–R6，比较对象是回执、进度行、本地配置、偏差记录与台账。没有核：243 上 H5 的字节本身（回执里的 manifest 没有取回）；0006（见第 3 节）。

## 2. (1) 盘点脚本 v2

v1 → v2 的 diff：

```text
{{file:records/cl556/receipt_inventory_v1_to_v2.diff}}
```

- v2 是看到 v1 印 `0020 a1 STOP no local receipt` 之后，才加了这个输入；文档串里也写明了这一点。比较项、打印与退出规则与 v1 相同。第三个来源只用于 0020，并且只在轮询与本地目录都没有这份回执时才用。取回文件的 SHA 必须等于参数给出的值，否则在判定任何一项之前就 STOP。
- **决定：v2 等 0006 的输出存下之后，只运行一次。** 推理：裁定要求“只跑一次”，并且“完成数只写由 v2 算出的数”。现在就跑，0006 还没有 17 项输出，算出的会是 19；之后要么再跑一次（违反只跑一次），要么最终报告少算 0006。主要风险：如果审查方想先看 v2 现在能不能消掉 0020 的 STOP，这样会晚一轮。备选是现在跑一次、0006 之后再跑一次；不选它，因为那就是两次运行。
- 那一次的命令与预期，现在写定：

```text
python -B code/watch_v8/receipt_inventory_v2.py . raw/watch_v3g_v7/state_20261123T085751.b64 code/versions/runtime records/watch_v8/fetch_0020_20261123T085751.txt 6334928cda55d1cba70afceff7d9079cfbdbb682245bf5b0f9b7f6b63dfe4351 records/watch_0013/verify_receipt.txt records/watch_0013/verify_receipt_0014.txt records/watch_0015/receipts/verify_0015.txt records/watch_0016/verify_receipt_0016.txt records/watch_v8/receipts_20261123T045248.txt records/watch_v8/receipts_20261123T055426.txt records/watch_v8/receipts_20261123T085751.txt records/watch_v8/receipts_20261123T085751_extra.txt records/cl556/verify_0001_0012/verify_0001.txt … verify_0012.txt（11 份） records/cl556/verify_0006.txt > records/cl556/receipt_inventory_v2_final.txt
预期：COUNT progress_PASS=20 receipt_bound=20 items17=20 (of 20)；WITHOUT_ITEMS17 []；INVENTORY CHECKS_PASS；0020 一行 from=fetched
```

## 3. 0006 第 2 次尝试的专用脚本（送审，未运行）

- 为什么要另写：0006 第 2 次尝试只续做了 XCHECK。它的回执里 `runs` 只有 XCHECK；WRITE、EXPECT、VERIFY 和产物检查是在第 1 次尝试里跑的（第 1 次在 XCHECK 超时失败），第 2 次以 `carried_steps` 带过来，并在 `resumed_from` 里写明第 1 次回执的 SHA（`eba929df…`）。原脚本会在取 EXPECT 退出码时出错，而这不是批次本身的问题。
- 设计时为了看清结构，我用内联 Python 读过这两份回执的顶层键、runs、steps 和 resumed_from（只看结构，没有判定任何一项，没有当作核对结果写进报告）。
- **v2 的做法：** 先跑一个不计数的前提块（PRE），任何一条不成立就印 `RESUME_CHAIN STOP` 退出，17 项不跑：
  - 第 2 次尝试指名的是这份第 1 次回执的确切字节；
  - 第 1 次只在 XCHECK 失败，并且符合给它的配置（v4）；
  - carried 的步骤是第 1 次步骤的前缀：含产物检查，不含任何 XCHECK 步骤，也不与第 2 次自己的步骤同名；
  - verification、writer、verify 三块与第 1 次相同；
  - 续跑前提全部为真。

  然后是与原脚本相同的 17 项，只改了两处来源：WRITE、EXPECT、VERIFY 的退出码取第 1 次的（XCHECK 取第 2 次的）；steps 取 carried 加第 2 次自己的。
- 预期（现在写定）：`RESUME_CHAIN OK`，以及 `RECEIPT_CHECK CHECKS_PASS checks=17`。输出格式与原脚本相同（BATCH 行、R1 行、结论行），所以 v2 盘点能把它算进 0006。
- 获批后的命令：

```text
python -B code/cl556/verify_receipt_0006_resume_v2.py code/versions/runtime/train-s02-batch-0006/attempt-2/BATCH_RECEIPT.json code/versions/runtime/train-s02-batch-0006/attempt-1/BATCH_RECEIPT.json records/watch_v8/receipts_20261123T085751/fetched/runtime/progress.jsonl deploy/wf_config_v5b.json deploy/wf_config_v4.json ../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md records/watch_v8/receipts_20261123T085751/fetched/runtime/space_ledger.jsonl > records/cl556/verify_0006.txt
```

原脚本 → v2 的 diff：

```text
{{file:records/cl556/verify_receipt_v1_to_0006_resume_v2.diff}}
```

0006 脚本 v1 → v2 的 diff（审阅之后的改动）：

```text
{{file:records/cl556/verify_receipt_0006_resume_v1_to_v2.diff}}
```

## 4. (3) memwatch 的停止脚本（未发送）

```text
{{file:remote/s_d13_memwatch_stop.sh}}
```

- **对照的记录：** 补充 09 报告第 72 行写 `memwatch.sh` v2“11:14 起，48 h 后自停”。起动它的调用是 deploy 12，即 ssh_log #1428：本机 2026-11-22T11:16:52 开始，rc 0，输出里有 `1615651 bash /mnt/disk1/thsxw/cl447_wayformer_h5/code/memwatch.sh`。我只打开了这一条，因为它是本任务自己的调用；它的编号是按时间从名字列表里找出来的。
- **起动时间窗口（243 的时钟）：** 下限 11:10:00，由来：把补充 09 的 11:14 当作本机时间，折成 243 的时钟是 11:11:04（243 慢约 176 秒），再留一分钟取整，向下取到整十分钟。上限 11:17:00，由来：#1428 在本机 11:16:52 开始，几秒内返回，而 243 的时钟比本机慢。轮询里由 etime 推出的起动时间是 11:13:57 和 11:13:58（两次轮询算得一致），在窗口内。
- **包装器核对（`code/cl556/guard_check_v1.py`，`538fc871…`，预期写在脚本头部）：**

```text
{{file:records/cl556/guard_check_s_d13.txt}}
{{file:records/cl556/s_d13_syntax.txt}}
```

- `lint_remote_v1.py` 的原始输出如下。它按设计列出任何信号命令，所以这里出现的就是那一处 `kill -TERM "$p"`（DENY 匹配到 `kill`，MORE 匹配到 ` kill `），没有别的命中。**照实说明：运行它之前我没有先写下预期。**

```text
{{file:records/cl556/lint_s_d13.txt}}
```

- **没有核：** 脚本里各条命令在 243 上的实际输出，因为不准发送，也没有做只读探测。脚本在判定之前会先印出全部观察值，任何一项不符就什么都不做。审阅指出，如果 243 的时钟在 11-22 之后被校正过，起动时间可能落到窗口外；那样只会“什么都不做”，是安全方向。
- **TERM 之后：** memwatch 的循环里只有短命令和 `sleep 30`，所以 bash 结束后最多留下一个 `sleep`，30 秒内会自己结束。脚本最后列的是命令行含 memwatch 的进程，不会列出这个 `sleep`。
- **新事实（推断，不是核对）：**

```text
{{file:records/cl556/memwatch_self_stop_inference.txt}}
```

- **给裁定的参考。** 我的看法是：让它在 11-24 约 11:14（243 的时钟）自己结束，不发信号。推理：剩下约 25 小时；它每 30 秒采样一次，只往本任务目录下的一份日志追加几行，占用很小；而发信号是一次性动作，要用户同意。主要风险：它的日志在这 25 小时里继续增长，这次没有查日志大小（不准发送）。会让我改变看法的情况：CL471 开始之前审查方要求 243 上没有本任务的进程，或者日志大小值得一查。备选是获批后按原样发送 `s_d13` 一次；我不优先选它，只因为收益小，并不是因为它不安全。

## 5. 独立审阅（子代理）

- 用户在本轮中途的消息里准许使用子代理（“You can use sub-agents and multi-agent orchestration to help you work efficiently.”），CL556 第 4 节也准许。我用了一个只读的 general-purpose 子代理。
- 范围记录：`records/cl556/agent_review_scope.md`。它只能用 Read 逐个打开 7 个点名的文件，提示里原样带了第 13 条；没有给它任何回执或 0006 的数据。
- 意见与处理：`records/cl556/agent_review_findings.md`。采纳了对 0006 脚本 v1 的 4 条（同名步骤会被悄悄顶掉、WRITE 交给 R2 判定、空字段时印 STOP 而不是崩、XCHECK 排除不分大小写），另加一行 NOTE 写明 seconds 只是第 2 次尝试的时间。其余意见不改，理由写在表里。
- 结论都由保存的脚本给出：语法用 `code/cl556/syntax_check_v1.py`（只用 ast 解析，不写字节码）：

```text
{{file:records/cl556/syntax_check.txt}}
```

## 6. 照实说明

- **我在本任务目录里多写了两个 `.pyc` 文件：** 第一次做语法检查时用了 `python -B -m py_compile`。`-B` 挡不住 py_compile 写字节码，于是生成了 `code/cl556/__pycache__/verify_receipt_0006_resume_v1.cpython-39.pyc` 和 `code/watch_v8/__pycache__/receipt_inventory_v2.cpython-39.pyc`（清单：`records/cl556/pycache_listing.txt`）。没有删：派发没有点名授权删除它们。以后的语法检查改用上面那份 ast 脚本。
- 内联 Python 用过 3 次，只为设计时看结构：最后一轮进度与台账里有哪些批次，以及 0006 两份回执的键与步骤。都没有当作核对结果写进报告。
- 三份后台任务输出文件已复制进 `records/cl556/task_outputs/`（`records/cl556/task_outputs.sha256`）。其中 `bbp7bg140.output` 的 SHA `7efffa68…` 与 `SHA256SUMS_BUILD_END_20261123_0902.txt` 里那一行相同。这个文件在本机的临时目录里仍然存在；审查方核对时读不到，应是两边看到的不是同一个临时目录。从这一份起，SHA 列表只列任务目录内的文件。
- 裁定第 2 节的两处（临时文件那一行；#2080 等五次 243 调用写“不是本会话发出、没有打开”）会写进最终 20 批报告。
- 本轮没有向 243 发送任何东西，没有写或改任何已交付文件、已绑定的脚本或冻结的包；`verify_receipt_v1.py` 没有改。

## 7. 等裁定

1. 0006 专用脚本 v2（`5397eb09…`）照第 3 节的命令运行一次。
2. 第 2 节的决定：v2 盘点在 0006 之后只运行一次。
3. memwatch：照第 4 节给的参考，由审查方与用户决定发送 `s_d13`（`0e910965…`），或者让它在 11-24 自己结束。

## 8. 破坏性命令扫描

范围自上一次最终扫描之前起（2026-11-23T01:03:00Z，UTC），留有重叠。子代理的记录（8 次调用）也在扫描范围内。

- **没有运行任何删除、移动或信号。** 每项命中都是文件内容或脚本文本，具体如下：
  - SIGNAL：新写的 `s_d13` 那一行 `kill -TERM "$p"`；`guard_check_v1.py` 的文本与模式；子代理提示里写到 kill 的描述；报告正文的说明文字；旧脚本 `s_d12_memwatch2.sh` 的文本。
  - REMOVE：`guard_check_v1.py` 里印 `REFUSED rm` 的字符串，以及旧脚本 `gen_delete_for_review_v1.py` 的文本。
  - MOVE：旧脚本 `s_d12_memwatch2.sh` 第 6 行的文本。
- COPY 4 项都是 `cp -n` 到新文件名：三份后台输出进 `records/cl556/task_outputs/`、inventory v1→v2、原脚本→0006 v1、0006 v1→v2。
- EDIT_IN_PLACE 10 项针对的都是本轮新建、尚未交付的文件：inventory v2 3 处；0006 v1 3 处（都在记录它的 SHA 之前）；0006 v2 4 项。0006 v2 的 4 项里，调用 47、48 因为没有先 Read 被工具拒绝，没有写入；生效的是调用 50、52。
- APPEND 三项是上一轮会话记忆的追加（范围重叠）。OVERWRITE_FORM 是旧测试脚本的文本。REDIRECT 是脚本注释。NO_RESULT 是正在运行扫描的那次调用。
- v10 内置的已交付清单不含 CL551、0017、0018、0019 放行、构建结束这五份 SHA 列表。这五份另用 `sha256sum -c --quiet` 比对了 403 行，输出 `records/cl556/last_delivery_rehash.txt` 为空，退出码 0。

```text
{{file:records/cl556/scan_before_report.txt}}
```

报告之后的最终扫描：`records/cl556/scan_final.txt`。
