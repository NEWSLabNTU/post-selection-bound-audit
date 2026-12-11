# CL447 补充 15：两次删除的记录

- 这项工作对论文的用处：清掉用途已经结束的探针与排练目录，给开发集 H5 所在的盘腾出空间；Wayformer 评估输入的身份不变，并在删后重算确认。
- 派发：`cl497_gates_1839/PROMPT_CL447_SUPPLEMENT_15_approved_deletions.md`，`{{sha:../cl497_gates_1839/PROMPT_CL447_SUPPLEMENT_15_approved_deletions.md}}`（18:45:23 收到时核对一致）。
- 审查方记录：`cl497_gates_1839/GATE_1839_CL447S14_CL436S10STOP_CL471RESUME.md`，`{{sha:../cl497_gates_1839/GATE_1839_CL447S14_CL436S10STOP_CL471RESUME.md}}`，第 B 节。
- 时间：2026-11-22 18:45–18:57（UTC+08:00）。

## 0. 结论

**两个目录都已永久删除，并查为不存在。开发集 H5 删后重算 SHA，6／6 相同。**

| 顺序 | 路径（241） | `du -sB1` | 删除时间 | `removal_status` | 删后 |
|--:|---|--:|---|--:|---|
| 1 | `/mnt/evo/thsxw/cl447_s14_rehearsal` | 3,861,540,864 | 18:51:35–18:51:36 | 0 | ABSENT |
| 2 | `/mnt/evo/thsxw/cl447_s13` | 52,591,394,816 | 18:53:47–18:53:49 | 0 | ABSENT |

`/mnt/evo` 可用空间：

| 时点 | 可用（B） |
|---|--:|
| 18:51，第 1 次删除之前 | 179,867,992,064 |
| 18:51，第 1 次删除之后 | 183,729,532,928 |
| 18:51，第 2 次删除之前 | 181,538,926,592 |
| 18:53，第 2 次删除之后 | 234,130,194,432 |
| **18:55，派发要的最后一次 `df`** | **232,881,451,008** |

第 1 次恰好多出该目录的 `du`。第 2 次多出 52,591,267,840 B，比 `du` 少 126,976 B；盘上同时有别的写入（推断是它造成的）。按派发，不追查别人的写入。

## 1. 授权

- 审查方按 SHA 批准两份脚本（派发与把关记录 B3、B4）。
- **用户确认：** 派发写明“用户发出本派发，即确认下面两次永久删除”。用户同一条消息里自己的话是“Yes,I'll send them.”，答的是送审，所以执行前又在对话里问了一次，列明两个路径、大小、不可恢复、探针的 `0.h5` 没有副本。**用户答复“Delete both”。** 之后才发送第一份脚本。
- 裁定已记下：补充 14 接受，A1 改法接受；第 11 条不适用于这次构建。发布记录写“构建脚本由执行方冻结、排练并自比”，不写“经审查方审定”。

## 2. 包装器副本（第 1 步）

| 文件 | SHA-256 |
|---|---|
| 原版 `cl131_post_seed2_tools/phase_b/ssh_log.py`（未改） | `{{sha:../cl131_post_seed2_tools/phase_b/ssh_log.py}}` |
| 副本 `cl131_post_seed2_tools/phase_b/ssh_log_cl447_s15.py` | `{{sha:../cl131_post_seed2_tools/phase_b/ssh_log_cl447_s15.py}}` |

```diff
{{file:records/s15/wrapper_copy_v2.diff}}
```

- 脚本核对了四项，全部通过：只有一行不同；撤销该行即得原版字节；元组恰为原值加两个路径；原版未变（`records/s15/wrapper_copy_v2.txt`）。
- 副本放在原版同一目录，所以日志仍进同一个 `ssh_log/`。
- **一个已知的宽处：** 原包装用前缀匹配。照派发加入的字面路径没有尾斜杠，所以副本也会放行以这两个串开头的其它路径。我只用它发过这两份已审脚本（日志 #1611、#1612）。建议以后不再使用这个副本；我没有删它。

## 3. 发送之前（第 2 步）

`code/s15/preflight_v1.py`（`{{sha:code/s15/preflight_v1.py}}`），共 24 项，全部通过。用户确认之后、发送之前又跑了一次（第二次沿用 18:48 取的只读列目录，只重算本地的 SHA 与包装判定；目录状态另由脚本自身的守卫在删除那一刻重核）：

```text
{{file:records/s15/preflight_before_send.txt}}
```

第 2 份脚本发送前又单独重算了一次 SHA，一致。

## 4. 第 1 次：排练目录（原始输出）

脚本 `remote/s14_REVIEW_remove_rehearsal.sh`，`{{sha:remote/s14_REVIEW_remove_rehearsal.sh}}`。完整原始输出 `records/s15/d1_remove_rehearsal.txt`（`{{sha:records/s15/d1_remove_rehearsal.txt}}`）。下面只省去一行 base64 目录：

```text
{{file:records/s15/d1_remove_rehearsal_for_report.txt}}
```

判定（`code/s15/check_removal_v1.py`，`{{sha:code/s15/check_removal_v1.py}}`）：

```text
{{file:records/s15/d1_check.txt}}
```

## 5. 第 2 次：`cl447_s13`（原始输出）

只在第 1 次判定为 CONFIRMED 之后发送。脚本 `remote/s14_REVIEW_remove_probe.sh`，`{{sha:remote/s14_REVIEW_remove_probe.sh}}`。完整原始输出 `records/s15/d2_remove_probe.txt`（`{{sha:records/s15/d2_remove_probe.txt}}`）：

```text
{{file:records/s15/d2_remove_probe_for_report.txt}}
```

判定：

```text
{{file:records/s15/d2_check.txt}}
```

## 6. 删前与删后的清单

| 目录 | 删前完整清单 | 项数 | SHA-256 | 删后 |
|---|---|--:|---|---|
| 排练 | `records/s15/listing_rehearsal_before.tsv` | 224 | `{{sha:records/s15/listing_rehearsal_before.tsv}}` | 不存在，没有可列的内容 |
| 探针 | `records/s15/listing_probe_before.tsv` | 1,557 | `{{sha:records/s15/listing_probe_before.tsv}}` | 同上 |

两份都等于脚本里绑定、审查方审过的 SHA。删后对本任务名字的父目录列表见上面两份输出：第 1 次之后只剩 `cl447_s13`，第 2 次之后没有任何 `cl447_*`。

删后核对（`records/s15/post_check.txt`，只读）：

```text
{{file:records/s15/post_check.txt}}
```

不可恢复、没有副本的内容：241 探针建的 `0.h5`（`5a96bd4e7109ad13f1c318762097c7553895468526102cc8ca366729f4ebfc31`），以及排练建的三份替身 `0.h5`（SHA 在第 4 节）。比较结果、脚本、日志与小文件已在本机 `evidence/s13/`、`evidence/s14/`。参照与输入的原件在 243，这次没有重读。

## 7. 异常与说明

1. `make_wrapper_copy_v1.py` **没有运行成功，也没有产生任何文件**：保存它的 shell 把双反斜杠并成了一个，成了语法错误。输出原样保留（`records/s15/wrapper_copy.txt`）。另存 v2，写明原因；四项核对一字未改。它不是删除脚本，也不是工具拒绝。
2. 两份已审删除脚本一字未改，各只运行一次，没有 STOP，没有超时。
3. 派发写的时间是 18:46，本机收到并核对时是 18:45:23。只作记录。
4. 没有碰开发集 H5、训练 H5、CL471、243 上的任何东西、留出集、确认集、封存集、WOMD。没有用工作流或子代理。

## 8. 破坏性命令扫描（纪律第 12 条）

范围：补充 14 的回报之后，本会话到扫描时为止的全部工具调用，以及这些调用运行或发送的脚本和 `code/s14`、`code/s15` 全部脚本。之后只剩组装本报告与 SHA 清单，另存收尾扫描 `records/s15/scan_final.txt`。

```text
{{file:records/s15/scan_before_report.txt}}
```

| 命中 | 说明 |
|---|---|
| REMOVE：`s14_REVIEW_remove_rehearsal.sh:28` | **运行过一次**：第 4 节，已获审查方与用户批准。 |
| REMOVE：`s14_REVIEW_remove_probe.sh:28` | **运行过一次**：第 5 节，同上。 |
| REMOVE：`gen_delete_for_review_v1.py:39` | 补充 14 的生成器文本，本次没有运行。 |
| MOVE、SIGNAL | 0 处。 |
| APPEND 2 | 会话记忆文件追加一次；另一处是补充 14 登记脚本的文本，本次没有运行。 |
| WRITE_NEW_FILE 2 | 两份新脚本。 |
| NO_RESULT_RECORDED 1 | 运行扫描的这个调用本身，扫描时还没有结果。 |

已交付文件：重算补充 10–14 与 12A 各 SHA 清单所列的 338 项，没有变化或缺失。

## 9. 本次文件

| 文件 | SHA-256 |
|---|---|
{{table:records/s15/files.sha256}}
