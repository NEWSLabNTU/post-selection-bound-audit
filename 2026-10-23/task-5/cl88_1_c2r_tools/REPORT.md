# CL v0.88.1 执行报告：全链审查闭合，新记录、新配置、C-2R 工具与本地测试完成

执行日期：2026-10-30（本地 UTC+08:00）。

- **边界**：全部只在本地进行，未连服务器，未部署、未预检、未启动。只在 `cl88_1_c2r_tools\` 下新建文件。
- **未改动的文件**：`cl88_c2r_tools\`、驱动及其他既有文件都没有改。收尾核对显示：批准附言保存之后，本目录以外无任何文件被修改，也没有新增 `__pycache__`（`evidence\final_manifest.json`）。
- **工作位置**：文件在 `D:\Codex\2026-10-23\task-5\`，不在会话工作目录 `D:\Codex\2026-10-18`。

## 0. 结论

| 项 | 结果 |
|---|---|
| 三份约束文件全 SHA | 相符 |
| §1 全部依据（含 156 个旧证据、progress 基线 c892f9af） | 相符 |
| 全链审查 | 闭合，未发现需要改驱动、放宽验收或超出授权的阻点 |
| 新记录 | 8280ade7…，已生成 |
| 新配置 | 0dc9a652…，驱动原样 `load_config` 接受，`unbound` 为空 |
| WSL 真实驱动 `start_problems` | `problems == []`，五条环境噪声已用有效夹具逐条补齐 |
| 工具单元测试 | 14 / 14 组通过（其中判据反例 34 条） |
| 五项演练 | 全部通过（真实驱动 + 模拟外壳与小夹具） |
| v0.83.4 回归 | 实际运行的 7 个文件全部 PASS；另有 3 个文件未运行，见 §6.5 |

**以下都没有验证：** 真实服务器状态、真实 H5 写入、验证和提交全流程。所有结果都来自本地夹具或快照。deploy、preflight、launch 都未获批准，也都没有执行。

## 1. 约束文件与实现的对应

### 1.1 附言 v0.88.1（最高优先）

| 条目 | 落实 |
|---|---|
| 完整执行列表与 0003 身份 | 配置与记录的 `execution_list`；配置 sequence 中 0003 的 task_id 和产物根 |
| dev-v1 仍 NOT_ACCEPTED；只改绑 `ruling_record` / `ruling_sources` | 配置 diff 仅此两项（§3.2）；其余 13 个字段逐项相同 |
| 旧记录 790968ed 不撤销 | 记录 `supersedes`，配置 `c2r.dev_exception_rebind`；服务器上旧记录不动 |
| 三文件部署、固定次序、排他写入 | `deploy()`，WSL 演练 C |
| 部分写入后报告并停止，不重试、不删除、不补齐 | 退出码 4，`deploy_failed` 列出磁盘实况和 SHA；runner 拒绝重试（演练 C） |
| 解释 1：六份材料本地实际读取；只有附言另外部署 | `ruling_file_problems`；配置 `c2r.ruling.use` 按用途区分写明 |
| 解释 2：反例注明拒绝方 | §6.2 表；只出现在附注段的 `must_contain` 由本地工具拒绝，冻结驱动放行，如实登记 |
| 记录状态的措辞 | `status` 写「按本附言授权制备的候选记录」，并写明不批准部署、预检、启动 |

### 1.2 1519 裁定

| 条目 | 落实 |
|---|---|
| 1. 新决定只用于本次 C-2R | 记录 `supersedes.scope` / `not_revoked` |
| 2. 第三份来源用本次批准附言 | `user_sources[2]`；`af50be48` 只作前序依据，`rebind_authorized_by` 不含它 |
| 3. 三文件部署、代码目录不动 | 同 §1.1；演练证实代码目录零写入 |
| 4. 先审完再生成；真实启动核对须补齐五条 | §2；§6.3 |
| 5. `c2r.ruling` 本地读取；71ad3517 与 v0.88 报告保留 | 六份逐一读取；`c2r.blocked_draft` 登记；受阻底稿未改 |

### 1.3 v0.88.1 提示

| 条目 | 落实 |
|---|---|
| §1 依据 | `verify\verify_inputs.py` |
| §2 审查 | `DRIVER_REFERENCE_CHECK.md` |
| §3.1 / §3.2 候选产物 | §3 |
| §4 工具 | §4、§5 |
| §5 测试 | §6 |

### 1.4 v0.88 附言一至六

| 附言 | 落实 |
|---|---|
| 一：旧证据只读；新 run_tag 隔离 | 演练 R1、E：旧目录、残留、回执不变 |
| 二：progress 按实际 schema；前缀基线；其他 run_tag 报告并停 | `poll_c2r.judge` 经回执交叉核对 run_tag、batch_id、token、新身份 |
| 三：历史分阶段；launch 一次性；deploy 重试条件 | `history_problems`，`gate` |
| 四：四闸只换计划不换公式 | `four_gates` 函数不变，新增判据核对 next 和 future |
| 五：审查和演练走到提交 | R1–R5 |
| 六：两条 `derived_from` 本地核验；未知相对路径仍失败 | `provenance_split`；`c2r.ruling` 不带 `path`，不构成绑定 |

## 2. 全链审查结论（`DRIVER_REFERENCE_CHECK.md`，c75f33a6…）

- **三项来源与 runtime 路径**：驱动接受。`is_binding` 不限目录，`ruling_sources` 不限长度。
- **名字规则**：`user_sources[i].name` 须等于第 i 项路径的文件名，SHA 相等，顺序和个数都必须一致。已成立。
- **`must_contain`**：驱动对整份文件做子串匹配，分不清原文段和附注段。
- **(a)–(e)**：源码已证的结论与须测试证的项分列在文档中，须测试证的项已由 §6 覆盖。账本 `task_id` 为 UNIQUE，旧 task_id 不能复用，因此新值是必需的。
- **(f-1) 旧 dev 例外**：由新记录承接并能核对。旧记录不能与新配置共用，它对旧配置的历史效力不受影响。
- **(f-2) accept_residual**：新配置下只覆盖第 8 批，**不覆盖旧 0003 残留，也不覆盖 dev-v1**。未宣布可用。

## 3. 新记录与新配置

### 3.1 新记录 `record\RESUME_EXCEPTION_RULING_dev-v1_c2r.json`

SHA 8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224，6,035 B。序列化方式与旧记录相同（已验证旧记录能逐字节重现）。

| 操作 | 键 |
|---|---|
| 改值 | `execution_list`、`ruling_id`、`prepared_by`、`status` |
| 新增 | `supersedes`；`user_ruling` 的 15:19、15:27 两条 |
| 追加 | `user_sources[2]` |
| 不变 | 其余 15 个键，含提示列出的全部不得改字段；原两项 `user_sources` 逐字节相同 |

完整结构化 diff 在 `evidence\record_check.json`。

`must_contain` 共 8 条：批准行、1519 的 SHA 引用、完整执行列表、0003 身份、dev-v1 NOT_ACCEPTED、改绑授权、旧记录不撤销、af50be48 引用。本地已核对：每条都在用户原文段内的单行上，都不出现在附注段。

`must_contain` 只证明文本存在，不证明驱动理解了授权语义。

### 3.2 新配置 `config\SERIAL_CONFIG_C2R_v4_1_B.json`

SHA 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2，109,118 B。序列化方式与 b8515647 相同。R1b 部分由 v0.88 的 `build()` 原样生成。

**对 b8515647 的 diff（共 10 处）：**
- `sequence[16].task_id`、`sequence[16].output_root`；
- `resume.start`、`execution_list`；
- `resume.prior_committed[14]`（0002）；
- `stopped_pending_ruling[0].ruling_record.path` / `.sha256`；
- `ruling_sources[2]`；
- `c2r`（新增）；
- `revision`。

**对 71ad3517 的 diff：**
- `ruling_record`、`ruling_sources[2]`、`revision`；
- `c2r.ruling` 改为 `items` + `use`；
- 新增 `c2r.dev_exception_rebind`、`c2r.blocked_draft`。

全文在 `evidence\config_b_check.json`。

**核对结果：**
- 驱动 v4.1 原样 `load_config`：ACCEPTED，`unbound` 为空，起点 0003。
- `stopped_pending_ruling[0]` 其余字段与原配置相同，原两项来源不变。
- 登记一致：`ruling_record`、`ruling_sources`、记录 `user_sources`（名、SHA、顺序）、`c2r` 登记互相一致。
- `c2r.ruling` 六份文件已逐一实际读取核对。
- `status` 仍为 `DRAFT_NOT_FROZEN`。

### 3.3 三个远端目标（未部署）

目录均为 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/`，写入次序如下：

| 次序 | 远端文件名 | 本地文件 | SHA-256 | 字节 |
|---|---|---|---|---|
| 1 | `APPROVAL_NOTE_CL_v0_88_1.md` | `APPROVAL_NOTE_CL_v0_88_1.md` | 96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a | 4,675 |
| 2 | `RESUME_EXCEPTION_RULING_dev-v1_c2r.json` | `record\` 同名文件 | 8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224 | 6,035 |
| 3 | `serial_config_c2r_v4_1.json` | `config\SERIAL_CONFIG_C2R_v4_1_B.json` | 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2 | 109,118 |

## 4. 工具（均未在服务器模式运行）

| 工具 | SHA-256 | 相对 v0.83.4 |
|---|---|---|
| `remote_c2r_v4_1.py` | fa71d0e8f94a3a72da5b2c0c18b7c55d88df666a6f5aa9b2dffa97718b3cfb74 | +278 / −113 |
| `run_c2r_v4_1.py` | 0dd4117f1130f480c888708815e8a53befb30c189639dca0664da386cd263d0f | +342 / −194 |
| `poll_c2r.py` | a794e692dd000a71aed98db1ceaa767d92074ce15b2c0aeec1962edf2b3f869a | +185 / −70 |

- **diff**：`DIFF_tools_v0834_to_v0881.diff`，1f8f79ba…。
- **函数不变**：进程扫描全部函数、`bindings`、`four_gates`、`put`、`launch`，以及 runner 的旧历史判定函数，经 AST 比对与 v0.83.4 逐字相同。

**各模式 stdin SHA：**

| 模式 | stdin SHA-256 | 授权行（各自另批，本任务一个也不批准） |
|---|---|---|
| deploy | e3de8e32fe37fcdb8777d2cab2cf307daf9957e3f593702255205d886424215a | 批准 CL v0.88.1 阶段 B：deploy |
| preflight | 19fb7173f0a07e44d62fa74621acb3397a35d5c30c3e630a7d9543ccbd2e78c1 | 批准 CL v0.88.1 只读预检：preflight |
| launch | 3309611c1e3b65bfe7e2e5918cfe71727e016622c3a9530277dd8bf675d1b61b | 批准 CL v0.88.1 阶段 C：launch |

## 5. 判据对照（旧 35 项 → 新 50 项）

**逐项改写（4 项）：**

| 旧判据 | 新判据 |
|---|---|
| `config_resume_start_is_batch2` | `config_resume_start_is_batch3` |
| `plan_execution_list_is_c2` | `plan_execution_list_is_c2r` |
| `launch_args_fixed_0002_0001` | `launch_args_fixed_0003_0001` |
| `batches_6_7_9_20_committed_as_billed`（14 批） | `batches_6_7_9_20_2_committed_as_billed`（15 批） |

**名字不变、内容按新计划或新结构改的（5 项）：**
- `commit_tokens_all_ok`、`product_dirs_absent`、`no_committed_receipt_for_plan`：从 5 批改为 4 批。
- `control_dir_expected_state`：见下方「控制目录」。
- `bound_files_present_and_equal`：171 个服务器绑定；两条 provenance 移除。

**其余 26 项不变。**

**新增 15 项：**

| 新判据 | 内容 |
|---|---|
| `batch3_new_identity_in_config` | 配置中 0003 为新 task_id 与新根 |
| `dev_exception_rebound_as_registered` | 配置的改绑等于登记值 |
| `three_new_files_present_readonly` | 名、大小、全 SHA、0444 |
| `control_dir_top_names_24_plus_3` | CL87 的 24 个名字 + 3 个新文件 |
| `control_record_only_entries_listed` | 无基线项只记录（恒为通过，见 §8.1） |
| `progress_baseline_15_lines` | c892f9af…，17,451 B，15 行 |
| `old_0003_closed_residual_as_billed` | 611e9a08 CLOSED_RESIDUAL，actual 25,492,054,016 |
| `autobot_h5_committed_equals_baseline` | 等于 poll_004 的 490,551,922,688（见 §8.2） |
| `old_0003_receipt_sha` | 9af605d4… |
| `old_0003_residual_names_sizes` | CL87 stat 表 |
| `old_0003_residual_tree_state_measured` | 9631bc5d…（stat 遍历，只作隔离与计费核对，不是内容验收） |
| `old_0003_residual_no_process_reference` | 无进程引用 |
| `batch2_receipt_sha` | c00634d7… |
| `driver_read_record_and_three_sources` | 驱动证据中记录与三份来源的全 SHA |
| `four_gates_plan_next_and_future` | next 0003-r2；future 0004、0005、0001 |

**控制目录判据：**
- 第一层：v0.83.4 launch 载荷绑定的 155 项；
- 第二层：已知的 stage C 新增项（驱动日志、0003 run 目录、0002 回执）；
- `progress.jsonl` 改绑 15 行基线。

**deploy 写前判据（7 项）：** 三目标不存在、代码目录 14 文件不变、控制目录状态、顶层 24 名、载荷等于登记值、进程扫描、nvidia-smi。

**四闸快照（只是用 v0.83.4 预检账本加 poll_004 拼出的快照，不是当前读数）：**

| 项 | 值 |
|---|---|
| next | 32,348,696,576 |
| future（A 口径） | 73,421,365,248 |
| future（B 口径） | 105,770,061,824 |
| A / B 均通过 | 是（实时余量 7,368,141,823,999；完成余量 A 7,327,069,155,327，B 7,294,720,458,751；下限 4 TB） |

## 6. 测试与演练（每条注明真实或模拟）

### 6.1 单元测试 `tests\test_c2r_tools.py`：14 / 14 组

全部是本地工具，SSH 为注入的假调用。覆盖：
- 判据正例 1 组、反例 34 条（每条断言失败判据的精确集合）；
- 无基线项只记录；
- 内存读数不作判据，读取失败只记录，源码中没有信号或删除类调用；
- 历史篡改（改、增、缺；未知 attempt；launch 出现；v0.88 目录多文件）均在 SSH 前拒绝；
- launch 在退出 0、3、255、超时后都拒绝再启动；
- deploy 重试的 8 种拒绝情形（部分写入、已部署、255、超时、写分支事件、verdict 不符、输出截断、载荷变化）；
- 轮询隔离（前缀改动、重复、乱序、其他 run_tag、回执不符、旧 token、旧根或旧 task 混入）；
- 轮询 SSH 失败不重试，间隔小于 1800 秒拒绝。

### 6.2 反例及拒绝方

| 反例 | 拒绝方 | 依据 |
|---|---|---|
| 新配置仍引用旧记录 | 冻结驱动 | WSL 演练 B |
| 新记录 `execution_list` 与配置不符 | 冻结驱动 | B |
| 第三份来源 SHA 不符 | 冻结驱动 | B |
| 第三份来源缺失（配置中缺；文件不存在） | 冻结驱动 | B |
| `must_contain` 有一条不在来源文本中 | 冻结驱动 | B |
| `user_sources` / `ruling_sources` 顺序或名字不一致 | 冻结驱动 | B |
| `must_contain` 只在附注段 | **本地工具**；冻结驱动 `problems == []`，放行 | 单元测试 + B |
| 配置内 `dev_exception_rebind` 登记不符 | 本地工具 | 单元测试 |
| 执行列表形状不对或起点不对 | 冻结驱动 `load_config` | B |

### 6.3 WSL 真实驱动启动核对（真实驱动 + 模拟账本守护 / 小夹具）

`start_problems` 对新配置结果为 `problems == []`。v0.88 报告的五条逐条用有效夹具补齐：

| 条目 | 成功状态 | 单独破坏后驱动报的问题 |
|---|---|---|
| dev-v1 token 的账本行 | CLOSED_RESIDUAL | `the ledger has no reservation` |
| Linux 路径解析 | 绑定路径等于解析路径 | `is not the resolved path`（符号链接） |
| 失败回执可读 | 全 SHA 相符 | `failure_receipt unreadable` |
| close_held 回执可读 | 全 SHA 相符 | `close_held_receipt unreadable` |
| 残留目录存在且 tree_state 相符 | 实测 = 记录 = 绑定 | `residual dir missing`；`measured residual tree_state … differs` |

恢复后再跑一次，结果仍为 `[]`。这些证明的是夹具上的结果，不代表服务器上的状态。夹具只替换了记录的 6 个键和配置的夹具值（清单在证据内）。

### 6.4 五项演练

**`tests\rehearse_flow_c2r.py`（真实驱动 + 真实账本代码在进程内临时 SQLite + 模拟外壳；不是真实 H5 全流程验证）：**

| 演练 | 结果 |
|---|---|
| R1 四批按序完成 | 0003 → 0004 → 0005 → 0001 全部 COMMITTED；第 16–19 行同一新 run_tag；前缀不变；旧残留、回执、run 目录、账本行不变；真实轮询判定无问题 |
| R2 0003-r2 失败 | 退出 1，未进入 0004；新残留 CLOSED_RESIDUAL，两份残留都计费 |
| R3 混配 | 旧 task_id + 新根：真实账本 UNIQUE 拒绝。新 task_id + 旧根：驱动拒绝。0002 配旧 token：驱动拒绝。0002 配旧回执：驱动拒绝。progress 行配旧回执：轮询判定拒绝 |
| R4 新根已存在 | 驱动 START_REFUSED |
| R5 旧残留计费 | 闸门时 committed 含旧残留；future 恰为三批，不含当前批 |

**`tests\rehearse_c2r_wsl.py`（真实驱动 + 真实远端脚本 + 模拟账本守护与外壳；Ubuntu 22.04）：**

| 用例 | 结果 |
|---|---|
| C 目标已存在 | 三个目标逐一测试：退出 3，什么都不写 |
| C 第 1 / 第 2 个写入后失败 | 退出 4，报告已写文件及 SHA，不删除、不补齐；重试门拒绝 |
| C 三文件全成功 | 退出 0，次序正确，0444，代码目录零写入，无账本调用，不跑启动核对 |
| C 成功后再 deploy | 退出 3 |
| D preflight | 50 项中 47 项成立；不成立的只有 3 项夹具固有项：绑定文件（138 项，全部是夹具中不存在的文件）和两项因 WSL 磁盘小而不过的闸门 |
| D 内存与只读 | 内存快照 2 行，不进判据；账本只有 `status` |
| E launch | 只豁免上述 3 项；驱动分离启动，新 run_tag 目录，第 16 行，前缀和旧残留不变，新根未创建；因 WSL 磁盘小，在 reserve 前被闸门拦下（STOPPED_BEFORE_RESERVE） |
| E 轮询脚本 | 真实轮询脚本实际运行，判定「非 COMMITTED」后停止 |
| F 新根已存在 | 真实 `run` 退出 3 |

WSL 树已清除。

### 6.5 回归：v0.83.4 原测试原样运行（文件 SHA 前后不变）

| 文件 | 结果 |
|---|---|
| `test_proc_scan` | PASS，105 例 |
| `test_decide_c2_v4_1` | PASS，9 例 |
| `test_runner_retry` | PASS，8 例 |
| `test_cross_version` | PASS，65 例 |
| `test_unchanged_vs_v0833` | PASS |
| `wsl_dk_real_kernel` | PASS |
| `rehearse_c2_tools_wsl` | PASS |

**未运行项，不得视为通过：**
- `run_regression.py`、`run_v0833_regression.py`：它们会写入 `cl83_4_c2_tools\evidence\`，而本任务不得改动既有文件。
- `check_untouched.py`：它对照的是 v0.83.4 任务开始时的状态，已不适用。

**替代覆盖：**
- 这些测试跑的是 v0.83.4 工具本身。新版 `remote` 的进程扫描没有单独重跑 105 例，依据是 AST 逐字相同，以及 WSL 真实 `/proc` 上新版实际跑了扫描。
- (sd-pam) 通过路径仍只有假 `/proc` 单元测试覆盖（WSL 没有 systemd --user，真实 (sd-pam) 进程在服务器上观测过），与旧版相同。
- 本次未在 WSL 上用新版 remote 重跑「其他作业、不可读进程、fd 引用」三个扫描拒绝用例；扫描函数与 v0.83.4 逐字相同，判据层的拒绝已由单元测试覆盖。

## 7. 证据 SHA

| 文件 | SHA-256 |
|---|---|
| `evidence\final_manifest.json`（本目录 47 个文件的全 SHA，不含它自己和本报告） | 1a3863f00b0359668eac9641f13d95048f2d36d9d03215120dcf71438d8af035 |
| `DRIVER_REFERENCE_CHECK.md` | c75f33a65c940cb03a0d009effb80d2e6d3d3f10f5f726770fd9d9b73c6b18e6 |
| `evidence\inputs_check.json` | 0bd9ac681b30cc72ce3a0b2adbfd21c37b1a941d8e7a352f08143ac6faa925b0 |
| `evidence\review_check.json` | 766912069967a2c17beeb0fddf01c5daa512b63b36c3f227aed575e43f9e2cf3 |
| `evidence\record_check.json` | bdca6910088139196b2d0084f8405a6f85c4d1f9cebea76dcf25c9ffd9bedc44 |
| `evidence\config_b_check.json` | 2e9c8fdff97ac3285f7b6e4a88f3b850ff8c04a2b586511f75031147a6ccedde |
| `evidence\local\test_c2r_tools.out.json` | 3a6e87abee6df5688d2dfe353fbfd11b9f4deb8a9b25e309bd42cd6fb0a15d7e |
| `evidence\local\rehearse_flow_c2r.out.json` | 65436cc8106bd43dc716c0069b40d79c7aabfc982bdbe775f01281edb5515836 |
| `evidence\wsl\rehearse_c2r_wsl.out.json` | 9f8b25788fecf40318ee2f99df742e9f1b3bce2a0079f094694ae8f76d34d7cb |
| `evidence\regression_v0834\SUMMARY.json` | 9231dd3b81002ff26d4df4f1152b9cb49c36d5645214596f339b72f92677c7c5 |

## 8. 未决事项（请审阅；都不是阻点）

**本执行方自行决定、提示未逐字规定的实现选择：**
1. **0002 run 目录的无基线文件**：`train-s02-batch-0002/run-…/` 下除回执外的文件没有本地基线，新判据只记录、不判。这部分仍受提示要求的「顶层 24 名」约束。如要更严，可先取一次只读清单，但那需要另批。
2. **`autobot_h5_committed_equals_baseline` 要求精确相等**：提示未要求，是本执行方为「旧残留计费不遗漏」加的。如果其他任务合法地向 `autobot_h5` 提交了内容，预检会因此停下，须报告后由你判断。
3. **deploy 不再在同一次调用里跑启动核对**：v0.83.3 那次是跑的。这里改为分开，因为预检另批。代价是部署后要再连一次才知道结果。
4. **`must_contain` 共 8 条**，多于要求的 4 类。多出的 4 条是 1519 引用、0003 身份、改绑授权、旧记录不撤销，全部取自原文段。
5. **`c2r.ruling` 每项多一个 `local_dir` 字段**，用于本地定位，不含 `path` 键，不构成绑定。
6. **轮询**沿用 v0.83.4 的做法：出现新的 COMMITTED 行就结束本次调用，下一轮要用新基线重新调用。

**尚不能由本地证实的：**
7. 服务器常驻账本进程实际加载的代码，只能由文件 SHA 间接推定。
8. 启动前的状态（四闸、内存读数）要等另批的预检才有当次值。此前第 0003 批失败的原因未查明，本任务也未涉及；这里没有给出未来失败概率。
9. launch 的真实路径要到服务器上才走得到；本地 E 用例在 reserve 前就被闸门拦下，R1 走到提交但外壳是模拟的。

本任务到此停止：不部署、不预检、不启动、不连服务器。下一步（deploy、preflight、launch）各需你另给批准行。
