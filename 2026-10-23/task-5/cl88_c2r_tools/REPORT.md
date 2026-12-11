# CL v0.88 执行报告：在 P2 停止（驱动启动核对拒绝新配置）

执行日期：2026-10-30（本地时间 UTC+08:00）。全部工作只在本地完成：未连服务器，未部署、未预检、未启动；只在 `cl88_c2r_tools\` 下新建了文件。

## 0. 结论先行

- **P1 已完成。** 新配置 `config\SERIAL_CONFIG_C2R_v4_1_DRAFT.json`（SHA `71ad35172bf79a0ec8cc0ed5c3a8237fff205a0691682a395ba4c0618d43fd0c`，106,845 B）已生成。用驱动 v4.1 原样的 `load_config`（含 `check_resume_config` 与 `unbound()`）加载，结果为**接受**，`unbound` 为空。
- **P2 发现阻点，已停止。** 驱动 v4.1 的启动核对 `start_problems` 会调用 `resume_exception_problems`。该函数要求 dev-v1 裁定记录（`RESUME_EXCEPTION_RULING_dev-v1.json`，790968ed）中的 `execution_list` 等于配置的 `execution_list`。
  - 裁定记录里登记的是 0002→0003→0004→0005→0001。
  - 而 `check_resume_config` 要求新配置必须是 0003→0004→0005→0001。
  - 两者不可能同时成立，所以驱动会拒绝启动：写 `START_REFUSED_<run_tag>.json`，退出码 3。
- 在本次授权内找不到不改驱动的绕法。另两条路都要删改登记内容，或者扩大部署写域，见 §3.3。按附言「加载核验失败即停：c2r 或其他要求与冻结驱动不兼容时报告，不改驱动、不删登记内容绕过」，以及提示 §0、§3「需要改驱动才能成立，就停止并报告」，**在此停止**。
- **以下未做：** P2 其余条目的逐处审查、`DRIVER_REFERENCE_CHECK.md`、P3 三个工具、各模式 stdin、单元测试、回归和 WSL 演练。详见 §5。

## 1. 依据核对（全 SHA，全部相符）

### 1.1 三份约束文件（任务指令要求先核）

| 文件 | 期望 SHA | 实测 |
|---|---|---|
| `cl88_c2r_tools\PROMPT_CL_v0_88_c2_recovery_local.md`（14,467 B） | 4b5b00ed33873153a54c14dd710be8f23609f3b1259c2a78928b36ca6d5d9aa4 | 相符 |
| `cl88_c2r_tools\RULING_2026-10-30_1451_recovery_scope.md`（4,597 B） | af50be48017feba2e86bcf38c3d9f75a2ef2114a3d5c865d19f334df5e540666 | 相符 |
| `cl88_c2r_tools\APPROVAL_NOTE_CL_v0_88.md`（9,908 B） | 787106a18777f29c20713c0fbe726bda45b3d1c8479cb7f6c5f2c4cbec47b621 | 相符 |

注：会话工作目录 `D:\Codex\2026-10-18` 下没有这些文件，它们实际位于 `D:\Codex\2026-10-23\task-5\cl88_c2r_tools\`。另外，`C:\Users\12254\Downloads\` 下有一份同名提示，SHA 同为 4b5b00ed…，未使用。

### 1.2 提示 §1 所列依据

| 项 | SHA（前 8 位；全值已逐字比对） | 结果 |
|---|---|---|
| `cl83_driver_v4_1\serial_driver.py` | 4ef75682 | 相符（102,583 B） |
| `cl83_driver_v4_1\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` | b8515647 | 相符（104,155 B） |
| `cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json` | 4e340c5c | 相符 |
| `cl83_driver_v4_1\ruling\RESUME_EXCEPTION_RULING_dev-v1.json` | 790968ed | 相符 |
| 其余 10 个部署代码文件，位于 `cl76_supplement_6_7\deploy\task_CL76_supplement_v1\` | 按清单 `code_files` 逐个比对 | 10 个全部相符。同目录的 `serial_driver.py` 是 v4（567968a6），不是 v4.1，不在这 10 个之内 |
| `cl83_4_c2_tools\` 下的 remote / runner / poll / REPORT / 附言 | f5b7dc5f / fd62e9ab / 543a7eb7 / 37d7f214 / 3d07b214 | 相符 |
| `cl83_4_preflight\APPROVAL_NOTE_CL_v0_83_4_preflight.md` | 7b684d8c | 相符 |
| `cl83_4_stage_c\APPROVAL_NOTE_CL_v0_83_4_stage_C.md`、`STAGE_C_RUN_REPORT.md` | 3ec50e4d、6e521098 | 相符 |
| `cl87_c2_0003_readonly_check\CL87_REPORT.md` | 235272e4 | 相符 |
| CL87 `evidence\check\attempt_01\stdout.jsonl` | 79c378e3 | 相符 |
| CL87 `evidence\decoded_from_attempt_01\BATCH_RECEIPT.json` | 9af605d4 | 相符（14,197 B） |
| 旧证据清单 `AFTER_SSH.sha256` | 58410379 | 相符。156 行逐文件重算，0 处不符。三个目录的文件数为 32 + 53 + 71 = 156，不多也不少 |
| CL87 `attempt_01` 的 6 个文件 | 5b7537fb / 96bc0d71 / 8e5d39cf / e3b0c442（stderr 空）/ d5d8eabb / 79c378e3 | 除空的 stderr 外，5 个值都能在 `CL87_REPORT.md` 中找到 |

### 1.3 progress 基线（已重算确认）

本地 13 行副本 `cl75_driver_v4\stage_c\evidence\receipt_reads\progress.jsonl.server`（074964ee，15,168 B），加上 CL87 stdout 第 33 行（`item=progress.jsonl`）中的 `line_14`、`line_15`，各补一个 `\n` 后共 17,451 B、15 行，SHA = **c892f9afc9099a1efbe1c1e218d54883a36ecfd09ba6eb677ced3b27a841898c**。这与 CL87 的服务器读数相同（`sha256_retrieved`、`size` 17,451、`total_lines` 15）。

第 15 行的实际字段与附言二的审查方附注一致：有 `batch_id`、`run_tag`、`token`、`status`、`receipt_path`、`receipt_sha256` 等，**没有 `output_root`**。

## 2. P1：新配置

### 2.1 文件

- `config\build_c2r_config.py`：生成脚本。它只读 b8515647，排他创建输出文件。
- `config\SERIAL_CONFIG_C2R_v4_1_DRAFT.json`：新配置，SHA 71ad3517…，106,845 B。
- 序列化方式与原配置相同（`indent=1, sort_keys=True, ensure_ascii=False`，末尾无换行）。已验证原配置经此方式重新序列化后逐字节等于 b8515647，因此**键顺序没有重排**。

### 2.2 结构化 diff（共 7 处；全文见 `evidence\check_c2r_config.json` 的 `structured_diff`）

| 操作 | JSON 路径 | 内容 |
|---|---|---|
| changed | `$.sequence[16](train-s02-batch-0003).task_id` | `cl63-train-s02-batch-0003-autobot-full` → `cl88-train-s02-batch-0003-autobot-full-r2` |
| changed | `$.sequence[16](train-s02-batch-0003).output_root` | `…/h5/train-s02-batch-0003-autobot-full` → `…/h5/train-s02-batch-0003-autobot-full-r2` |
| changed | `$.resume.start` | `train-s02-batch-0002` → `train-s02-batch-0003` |
| changed | `$.execution_list` | [0002, 0003, 0004, 0005, 0001] → [0003, 0004, 0005, 0001]（全名） |
| appended | `$.resume.prior_committed[14]` | 第 0002 批：token 5e3dbde3…、task_id `cl63-train-s02-batch-0002-autobot-full`、output_root、回执路径与 SHA c00634d7…。键集合与既有各项相同 |
| added | `$.c2r` | `derived_from`、`superseded_0003`、`ruling`，见 §2.3 |
| changed | `$.revision` | 改为说明本次 R1b 的改动 |

已核为未变：sequence 中 0003 条目的其余字段；`resume.stopped_pending_ruling` 与 `resume.accepted`（按 JSON 比较相同）；`c2` 块（全等）；`status` 仍为 `DRAFT_NOT_FROZEN`。

### 2.3 `c2r` 块

- `derived_from`：`{path: "SERIAL_CONFIG_C2_v4_1_DRAFT.json", sha256: b8515647…}`，结构与 `c2.derived_from` 相同。
- `superseded_0003`：旧第 0003 批的登记信息：
  - token 611e9a08…、task_id `cl63-…-0003-autobot-full`、旧产物根；
  - 回执绝对路径 + SHA 9af605d4…、run_tag、status、ledger_state；
  - `close_held`：artifact_id 7556a083…、committed_residual_bytes 25,492,054,016；residual 的 tree_state 9631bc5d…、actual_allocated 25,492,054,016、logical 25,492,032,726、7 个文件、8 个条目。这些取自本地已解码的回执（9af605d4）中的 `close_held` 步骤。
- `ruling`：只写 `{name, sha256}`，**不带 `path` 键**，另加一句 `location` 说明。这样做有两个原因：
  - 驱动的 `is_binding` 要求同时有 `path` 和 `sha256`，这几项因此不会被当作文件绑定；
  - 不会再被递归扫描误当成远端文件（对应附言六）。
- 写入了三项：提示 4b5b00ed…、裁定记录 af50be48…、批准附言 787106a1…。**提示只要求前两项，附言一项是本执行方加的**，请审阅时确认是否保留。

### 2.4 加载核验（驱动 v4.1 原样）

`config\check_c2r_config.py` 先核驱动 4ef75682 与 `v4_rules.py` a3b31653 的 SHA，再以 importlib 原样加载驱动，调用 `load_config(path, sha)`：

| 配置 | 结果 | `unbound()` |
|---|---|---|
| 原配置 b8515647（对照） | ACCEPTED | [] |
| 新配置 71ad3517 | **ACCEPTED** | [] |

运行时用了 `python -B` 和 `sys.dont_write_bytecode`。事后检查 `cl83_driver_v4_1\`、`cl76_supplement_6_7\`、`cl88_c2r_tools\`，均无 `__pycache__`。

## 3. P2 阻点：dev-v1 例外的裁定记录绑定了旧执行列表

### 3.1 源码（驱动 v4.1 4ef75682，原文）

`resume_exception_problems`，第 1152–1161 行：

```python
    if rec is not None:
        want = {'schema': EXCEPTION_RULING_SCHEMA, 'effect': EXCEPTION_EFFECT, 'acceptance_status': 'NOT_ACCEPTED',
                'batch_id': s['batch_id'], 'token': token, 'task_id': s['task_id'], 'output_root': s['output_root'],
                'ledger_state': s['ledger_state'], 'expected_tree_state_sha256': s['expected_tree_state_sha256'],
                'committed_residual_bytes': s['committed_residual_bytes'],
                'failure_receipt_sha256': s['failure_receipt']['sha256'],
                'close_held_receipt_sha256': s['close_held_receipt']['sha256'], 'execution_list': cfg['execution_list']}
        bad = {k: rec.get(k) for k, v in want.items() if rec.get(k) != v}
        if bad:
            problems.append('ruling record content differs from the binding: %s' % sorted(bad))
```

`check_resume_config`，第 259–263 行：`execution_list` 必须**恰为** `ORDER[ORDER.index(start):]`。start 为 0003 时，它只能是 [0003, 0004, 0005, 0001]。

`start_problems`，第 1214–1216 行：对 `stopped_pending_ruling` 里的每一项先调用上述函数，返回的问题前缀为 `dev-v1: resume exception:`。

`run`，第 1435–1442 行：只要 `problems` 非空，就写 `control/START_REFUSED_<run_tag>.json` 并返回 3，不进入任何批次。

裁定记录 790968ed 中的 `"execution_list"` 是 [0002, 0003, 0004, 0005, 0001]。它是部署时写进 `code/task_CL83_h5_serial_v4_1/ruling/` 的文件，也是 `stopped_pending_ruling[0].ruling_record` 绑定的文件。

### 3.2 本地复现（真实函数，未改动）

同一个 `resume_exception_problems` 分别以原配置和新配置调用。为能在本地读到文件，只把 `ruling_record` 与两条 `ruling_sources` 指向本地副本，这三份副本的全 SHA 与绑定值相同。其余绑定保留服务器路径，因此会产生 5 条环境噪声：无账本行、Windows 路径解析差异、两个回执不可读、残留目录不存在。这 5 条只列出，不作判断。

| 配置 | 与裁定记录有关的问题 | 其余问题（环境噪声） |
|---|---|---|
| 原配置 b8515647 | 无 | 5 条，两边相同 |
| 新配置 71ad3517 | `ruling record content differs from the binding: ['execution_list']` | 5 条，两边相同 |

证据文件：`evidence\check_c2r_config.json`（c294b30e…），键 `resume_exception_ruling_record`。

**结论：源码已证 + 本地复现。** 按新配置启动，驱动 v4.1 一定在 `start_problems` 拒绝。这对应提示 §3 的 (a)「启动核对能通过」与 (f)「dev-v1 例外……不受影响」，两项都**不成立**。

### 3.3 为什么本次不能自行解决

| 可能的做法 | 违反的约束 |
|---|---|
| 修改驱动，例如让 `execution_list` 只须是裁定记录列表的后缀，或换一种绑定方式 | 提示 §0「驱动保持不变」；附言「不改驱动」 |
| 另起一份 dev-v1 裁定记录，把 `execution_list` 改成新列表，并在 `stopped_pending_ruling[0]` 中改绑 `ruling_record` | 提示 §2 第 3 条要求 `stopped_pending_ruling` 字节不变；裁定记录本身需要用户采纳；新文件要上服务器，而附言规定 deploy「写域仅那个新配置文件，代码目录只核不写」 |
| 把 dev-v1 从 `stopped_pending_ruling` 中删去 | 附言「不删登记内容绕过」。而且删了以后，`start_problems` 第 1278–1280 行会因 dev-v1 无人覆盖而拒绝 |
| 把 start 保持为 0002 | 与 R1b 的执行顺序冲突；0002 已经 COMMITTED，其产物根存在，第 1282 行也会拒绝 |

这几条都超出本次授权，所以没有尝试任何一条。

## 4. 与提示、裁定记录、附言的逐条对应

| 来源条目 | 状态 |
|---|---|
| 附言：命名决定（task_id `cl88-train-s02-batch-0003-autobot-full-r2`，产物根 `…-r2`，逻辑 batch_id 不变） | 已落实到新配置（§2.2） |
| 附言：deploy 是实现授权，写域仅新配置 | 未实现。P3 在停止点之后 |
| 附言：加载核验失败即停，不改驱动，不删登记内容 | 加载本身通过；启动核对不兼容 → 已停止（§3） |
| 附言一（旧证据只读，新 run_tag 隔离） | 本次只读了旧证据，没有修改：156 个文件与 attempt_01 的 6 个文件均已复核。隔离审查（P2 (b)–(d)）未做 |
| 附言二（progress 实际 schema；15 行前缀基线；第 16 行以后的其他 run_tag 报告即停） | 已核：实际字段中无 `output_root`；15 行基线 c892f9af 已重算确认。轮询实现未做 |
| 附言三（历史分五类判定；launch 一次性；deploy 重试） | 未实现（P3） |
| 附言四（四闸只换执行计划，不换公式） | 未实现。只核了 CL87 第 15 行：`future_autobot_h5_bytes` = 73,421,365,248，与附言所记旧值相同 |
| 附言五（全链源码范围扩大；五项演练；「真实驱动 + 模拟」须如实标注） | 未做（P2 其余部分及 §5） |
| 附言六（两条 derived_from 本地核验；`c2r.ruling` 不带本地路径） | `c2r.ruling` 只写 name + sha，不构成文件绑定（§2.3）。provenance 拆分属于 P3，未做 |
| 裁定记录第 1 条（R1b：新身份，旧 0003 残留保留并计费，顺序 0003-r2→0004→0005→0001，0002 绑定保持） | 已体现在配置中。但第 2 条要求的「以不改驱动为目标」经全链检查不成立（§3） |
| 裁定记录第 2 条（发现必须改驱动就报告，不擅自扩大范围） | 本报告即是 |
| 裁定记录第 3–5 条（启动前状态、轮询内存读数、异常即停） | 未实现（P3） |
| 提示 §1 依据核对 | 完成，全部相符（§1） |
| 提示 §2 P1 | 完成（§2） |
| 提示 §3 P2 | 在阻点处停止。`DRIVER_REFERENCE_CHECK.md` 未生成 |
| 提示 §4 P3、§5 测试 | 未做 |
| 提示 §6 交付 | 本报告。工具 diff、判据对照表、stdin SHA、测试 SHA 均不存在 |

## 5. 未做的部分（停止点之后）

- **P2 其余条目：** (b)–(e) 的逐行引用表，以及 WRITE / EXPECT / VERIFY 与辅助代码的审查（附言五）。到目前为止只读过 `start_problems`、`run_entry`、`run`、`commit_tokens`。读的过程中没有看到第二处阻点，但**这不等于全链审查已经完成**。
- **P3：** `remote_c2r_v4_1.py`、`run_c2r_v4_1.py`、`poll_c2r.py`，以及判据对照表和各模式 stdin SHA。
- **测试：** 单元测试、v0.83.4 回归、WSL 真实驱动演练。
- **§3(f) 的两项分报告**（旧 dev 例外仍能核对；accept_residual 在新配置下的覆盖程度）：
  - 第一项按 §3 的结果，在新配置下**不能**通过；
  - 第二项未审查，不宣布可用。

## 6. 需要用户裁定的事项

1. **如何处理 §3 的阻点。** 这是选择，不是建议，任选一条都需要新的批准：
   - (A) 准许修改驱动，形成新版本，改变它与 dev-v1 裁定记录 `execution_list` 的绑定关系。这需要新的驱动版本号、新的部署清单，并在服务器代码目录部署新驱动；
   - (B) 准许为 dev-v1 例外另立一份裁定记录，绑定新执行列表 [0003, 0004, 0005, 0001]。这需要用户采纳该记录、放宽提示 §2 第 3 条中 `stopped_pending_ruling` 字节不变的要求，并把 deploy 写域扩大到这份新记录及其存放位置；
   - (C) 其他做法。
2. **命名：** 用户已在附言中决定，本次照用，无需再裁。
3. **`c2r.ruling` 中加了批准附言的 SHA**（提示只要求提示与裁定记录两项），请确认是否保留。
4. **本报告所附新配置 71ad3517 的去留。** 无论选 A 还是 B，`c2r.ruling` 都要改绑新的批准文件；选 B 时 `stopped_pending_ruling` 也要变。所以它很可能需要重新生成。它目前只作为 P1 的实测底稿，状态仍是 `DRAFT_NOT_FROZEN`。

## 7. 本次新建的文件

| 文件 | SHA-256 | 字节 |
|---|---|---|
| `config\build_c2r_config.py` | 310fdc5d810ccbc77066e82fcfe0b43159b8c6a69fc56dfd9625c226e06c89a5 | 6,163 |
| `config\check_c2r_config.py` | bd1fb0fa173170117686a64c09973560dc48c928dfe0740ed2e804f08cb77fcd | 6,803 |
| `config\SERIAL_CONFIG_C2R_v4_1_DRAFT.json` | 71ad35172bf79a0ec8cc0ed5c3a8237fff205a0691682a395ba4c0618d43fd0c | 106,845 |
| `evidence\check_c2r_config.json` | c294b30ec5c3bd9bbcdf4a8c58b356e491becb4da392ac1d339cd21adb041f4a | 10,181 |
| `REPORT.md` | 本文件，不自含 SHA | — |

`cl88_c2r_tools\` 之外没有新建或修改任何文件。停止前复核了驱动 4ef75682、原配置 b8515647、dev-v1 裁定记录 790968ed、`v4_rules.py` a3b31653，以及 156 个旧证据文件，均未变。

本任务到此停止：不部署、不预检、不启动、不连服务器。
