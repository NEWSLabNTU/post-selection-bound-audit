# 执行任务 CL v0.88.1：C-2 恢复（R1b + dev-v1 例外改绑方案 B）——全链审查、新记录与新配置、C-2R 工具的本地实现与测试（只本地）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.88.1：C-2R 本地继续执行」。用户批准原文另存为 `cl88_1_c2r_tools\APPROVAL_NOTE_CL_v0_88_1.md` 并绑定。建议新开本地会话执行。

**优先顺序**（冲突时前者为准）：v0.88.1 批准附言 > `RULING_2026-10-30_1519_dev_exception_rebind.md` > 本提示 > v0.88 批准附言 > `RULING_2026-10-30_1451_recovery_scope.md` > v0.88 提示。v0.88 批准附言的三项决定与六条附言继续有效，只有 1519 裁定明确改动的两处例外：`stopped_pending_ruling` 中 dev-v1 的 `ruling_record` / `ruling_sources` 绑定可以改；部署写域从一个文件扩为三个文件。

## 0. 边界

- **只本地**：不 SSH，不连服务器，不运行任何工具的服务器模式。不改任何既有文件，包括驱动、旧配置、旧记录、旧工具、旧证据、提示、附言、报告，以及 `cl88_c2r_tools\` 下 v0.88 的全部产出（受阻底稿，原样保留）。只在 `D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools\` 下新建文件。
- **驱动 v4.1 不改**。审查或测试中若发现还需改驱动、放宽任何验收条件、或改变 1519 裁定范围以外的既有条件，立即停止，报告全部已发现的阻点，不逐处绕开。
- **旧决定不作废**：790968ed… 继续是旧配置 b8515647… 与旧运行 run-1793324090858532204 的授权记录；新记录只替换 C-2R 配置所引用的记录。
- **措辞**：`must_contain` 只证明指定文本存在于来源文件中，不得写成「驱动验证了授权语义」。不写「原因已查明」，不给未来失败概率，不写「失败一定安全」。
- 其余沿用 v0.88 提示 §0（历史不重置、再次异常即停、内存读数只作背景、`python -B`、不装包、不确定就停）。

## 1. 依据（先核全 SHA，任一不符即停）

**本轮**
- `cl88_1_c2r_tools\RULING_2026-10-30_1519_dev_exception_rebind.md` e32b7f16e3bf5bd79170e9076ae9820b694db72f5b83b7fc4400ba5022697ee3。
- `cl88_1_c2r_tools\APPROVAL_NOTE_CL_v0_88_1.md`：SHA 以用户批准后的保存值为准，派发原话中给出。

**v0.88（继续有效）**
- `cl88_c2r_tools\PROMPT_CL_v0_88_c2_recovery_local.md` 4b5b00ed33873153a54c14dd710be8f23609f3b1259c2a78928b36ca6d5d9aa4。
- `cl88_c2r_tools\RULING_2026-10-30_1451_recovery_scope.md` af50be48017feba2e86bcf38c3d9f75a2ef2114a3d5c865d19f334df5e540666。
- `cl88_c2r_tools\APPROVAL_NOTE_CL_v0_88.md` 787106a18777f29c20713c0fbe726bda45b3d1c8479cb7f6c5f2c4cbec47b621。

**v0.88 受阻底稿（只读，不改）**
- `cl88_c2r_tools\REPORT.md` 39ab0053341046abb60eb222e3f37e96efd81a2e1500dc0ac87eb0563ba49792。
- `cl88_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_DRAFT.json` 71ad35172bf79a0ec8cc0ed5c3a8237fff205a0691682a395ba4c0618d43fd0c。
- `cl88_c2r_tools\config\check_c2r_config.py` bd1fb0fa173170117686a64c09973560dc48c928dfe0740ed2e804f08cb77fcd。
- `cl88_c2r_tools\evidence\check_c2r_config.json` c294b30ec5c3bd9bbcdf4a8c58b356e491becb4da392ac1d339cd21adb041f4a。

**dev-v1 旧记录及其来源**（本地副本在 `cl83_driver_v4_1\ruling\`；服务器上在 `code/task_CL83_h5_serial_v4_1/ruling/`，不动）
- `RESUME_EXCEPTION_RULING_dev-v1.json` 790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87。
- `APPROVAL_NOTE_CL_v0_83.md` 6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8。
- `PROMPT_CL_v0_83_driver_v4_1_local.md` de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152。

**其余**：v0.88 提示 §1 的全部条目（驱动、原配置 b8515647…、部署清单、10 个部署代码文件、v0.83.4 工具、运行与取证文件、156 个旧证据文件、progress 基线 c892f9af…、0002 已提交身份、旧 0003 登记），照原样核对。

## 2. P2：全链源码审查（先做；交 `DRIVER_REFERENCE_CHECK.md`）

审查对象是方案 B 下的明确结构：
- 新配置 = 底稿 71ad3517… 的 R1b 改动，加上 `stopped_pending_ruling[0]` 的 `ruling_record` 指向新记录，`ruling_sources` 为三项（原两项 + 第三项新批准附言）；
- 新记录的结构见 §3.1。

需要的假设配置与夹具只放在 `cl88_1_c2r_tools\review_fixtures\`。每个文件名以 `NOT_A_DEPLOY_CANDIDATE_` 开头，文件内也写明这一点。

范围：
- v0.88 提示 §3 的全部条目 (a)–(f)；
- v0.88 附言五：实际消费 task_id / output_root 的 WRITE、EXPECT、VERIFY 及辅助代码，包括 `run_full_autobot_h5.py`、`expected_set.py`、`verify_full_h5.py`、`base_dataset_provenance.py`、`ledger_client.py`、`shared_budget.py`、`d_parent.py`、`supervisor.py`；
- 新增：驱动中所有读取 `stopped_pending_ruling`、`ruling_record`、`ruling_sources` 的位置（含 `load_config` 第 235 行一带的绑定检查、`resume_exception_problems`、`start_problems`、写入证据 `ev` 的地方），确认三项 `ruling_sources`、位于 runtime 目录的记录与来源都被接受，且名字匹配规则（`user_sources[*].name` == 来源路径的文件名）成立。

每项标「源码已证」或「须测试证」，逐处抄行号与原文。发现 §0 所述阻点即停。审查闭合（无阻点）后才进入 §3。

## 3. 候选产物（审查闭合后生成）

### 3.1 新记录 `record\RESUME_EXCEPTION_RULING_dev-v1_c2r.json`

以 790968ed… 为底，JSON 序列化方式与旧记录一致。必须改的字段：
- `execution_list`：`["train-s02-batch-0003", "train-s02-batch-0004", "train-s02-batch-0005", "train-s02-batch-0001"]`；
- `ruling_id`：`CL88-1-C2R-RESUME-EXCEPTION-dev-v1`；
- `user_sources`：原两项逐字节保持（name、sha256、must_contain），追加第三项：name `APPROVAL_NOTE_CL_v0_88_1.md`、其全 SHA、`must_contain`（规则见下）；
- `user_ruling`：保留原两条，追加 1519 裁定（文件名与 SHA）和 v0.88.1 批准附言两条；
- `prepared_by` / `status`：如实写明由 CL v0.88.1 执行方按 1519 裁定制备，用户已在 15:19 采纳方案 B；
- 新增 `supersedes`：旧记录文件名与 SHA 790968ed…；适用范围只限 C-2R 配置；790968ed… 对旧配置 b8515647… 和旧运行 run-1793324090858532204 的历史效力不撤销；前序依据 af50be48…；改绑授权为 1519 裁定 e32b7f16… 与 v0.88.1 批准附言。

不得改的字段：`schema`、`effect`、`acceptance_status`（NOT_ACCEPTED）、`batch_id`、`token`、`task_id`、`output_root`、`ledger_state`、`expected_tree_state_sha256`、`committed_residual_bytes`、`failure_receipt_sha256`、`close_held_receipt_sha256`、`qualification`、`not_touched`、`still_billed`。

**第三项 `must_contain` 的规则**
- 只取批准附言「用户原文（逐字）」段内的原文子串，并在本地核对每一条确实位于该段内（不是只在审查方附注里出现）。
- 至少包含：用户原文中的批准行；完整执行列表（四个全名的原文写法）；dev-v1 仍为 NOT_ACCEPTED 的原文语句；引用 af50be48 的原文。
- 用户原文段里缺完整执行列表或缺 af50be48 的引用 → 停止报告，不得从附注或其他文件补。

交付新旧记录的完整结构化 diff（逐键：新增 / 删除 / 改值 / 不变）。

### 3.2 新配置 `config\SERIAL_CONFIG_C2R_v4_1_B.json`

以 b8515647… 为底，序列化方式与底稿相同。改动 = v0.88 提示 §2 的全部改动（与底稿 71ad3517… 相同），再加：
- `resume.stopped_pending_ruling[0].ruling_record`：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/RESUME_EXCEPTION_RULING_dev-v1_c2r.json` 与新记录的全 SHA；
- `resume.stopped_pending_ruling[0].ruling_sources`：原两项不变，追加 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/APPROVAL_NOTE_CL_v0_88_1.md` 与附言全 SHA；
- `stopped_pending_ruling[0]` 的其余字段逐字节不变；
- `c2r.ruling`：列出 v0.88 提示、1451 裁定、v0.88 附言、v0.88.1 提示、1519 裁定、v0.88.1 附言的文件名与全 SHA，写明「只在本地按名与全 SHA 读取核对，不部署，不在服务器查找」；工具在本地实际读取并核对每一份；
- `c2r.dev_exception_rebind`：旧记录 790968ed… 与新记录的名字和 SHA、适用范围说明；
- `c2r.blocked_draft`：底稿 71ad3517… 与 v0.88 REPORT 39ab0053… 的名字和 SHA。

用驱动原样的 `load_config` 加载。交付两份结构化 diff：对 b8515647…、对 71ad3517…。核对登记一致性：配置中的 `ruling_record` 与 `ruling_sources`、新记录的 `user_sources`（名字与 SHA 一一对应、顺序一致）、`c2r` 中的登记，三者互相一致。

## 4. P3：工具 `remote_c2r_v4_1.py`、`run_c2r_v4_1.py`、`poll_c2r.py`

按 v0.88 提示 §4 与 v0.88 附言二至四、六实现，以下各项按本轮改：

**授权行**（各自另批，本任务一个也不批准）：「批准 CL v0.88.1 阶段 B：deploy」「批准 CL v0.88.1 只读预检：preflight」「批准 CL v0.88.1 阶段 C：launch」。

**历史核对**：在 v0.88 附言三的五类之外，登记 v0.88 为「只本地、P2 受阻、无任何服务器尝试」；`cl88_c2r_tools\` 的现有文件按 §1 的 SHA 核对不变。

**deploy（三文件）**
- 目标（均在 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/` 下）：`APPROVAL_NOTE_CL_v0_88_1.md`、`RESUME_EXCEPTION_RULING_dev-v1_c2r.json`、`serial_config_c2r_v4_1.json`。
- 写前：三者都不存在，且代码目录 14 个文件的 SHA 不变；任一不符就停，什么都不写。
- 写入次序固定：批准附言 → 新记录 → 配置。每个文件排他创建、只读权限、写后核 SHA。
- **部分写入分支**：任一文件写入或核对失败时，报告已写入的文件及其 SHA，随后停止。此时不得按「部署前未写入」的重试规则处理，不得删除，也不得补齐其余文件。
- 只有完整证据证明三文件均未写入（未进入写分支）时，才适用 v0.88 附言三的 deploy 重试规则。
- 代码目录只核不写，旧记录与旧来源不动。

**preflight / launch 判据**（在 v0.88 提示 §4.3 之上）
- 三个新文件存在，名字、大小、全 SHA 与本地一致，权限为只读；
- 控制目录清单 = CL87 观测的 24 个名字 + 这三个新文件；
- 驱动 v4.1 的启动核对应在服务器上通过：判据中列明 dev-v1 例外核对依赖的全部条件，即账本行、回执、残留树、记录与三份来源；
- 其余同 v0.88 提示 §4.3（四闸按 v0.88 附言四的办法计算）。

**poll**：同 v0.88 提示 §4.4 与 v0.88 附言二。

## 5. 测试（本地）

- **v0.88 提示 §5 全部**，以及 v0.88 附言五的五项演练：四批按序完成；0003-r2 失败后不进入 0004；旧新 token / 根 / 回执混配被拒；新根已存在被拒；旧残留计费不遗漏。真实驱动配模拟账本 / 外壳的结果如实标注，不称真实 H5 全流程验证。
- **启动核对成功用例**：用驱动原样的 `start_problems`（WSL、真实驱动）跑新配置，得到 `problems == []`。v0.88 报告列出的五条「环境噪声」须用有效夹具逐条补齐，并分别列出：dev-v1 token 的账本行、Linux 路径解析、两份回执可读、残留目录存在且 tree_state 相符。不能只证明 `execution_list` 那条错误消失。
- **反例**：
  - 新配置仍引用旧记录 → 被拒；
  - 新记录 `execution_list` 与配置不符 → 被拒；
  - 第三份来源 SHA 不符或缺失 → 被拒；
  - `must_contain` 有一条不在来源文本中 → 被拒；
  - 记录与配置的 `user_sources` / `ruling_sources` 顺序或名字不一致 → 被拒；
  - `must_contain` 只出现在附注段、不在用户原文段 → 本地工具检查拒绝（这一层驱动做不到，如实标注）。
- **deploy**：三文件全成功；写前任一已存在则什么都不写；第 1 个或第 2 个写入后失败 → 报告已写文件及 SHA 后停止，不重试、不删除、不补齐；代码目录零写入。
- **c2r.ruling**：六份本地文件逐一实际读取核对，缺失或 SHA 不符即停。
- **回归**：v0.83.4 原测试原样运行，未过项如实登记。

## 6. 交付（交付后停）

交 `cl88_1_c2r_tools\REPORT.md`，内容：
- 1519 裁定、两份附言、两份提示与实现的逐条对应；
- `DRIVER_REFERENCE_CHECK.md` 的结论；
- 新记录、新配置及各结构化 diff，加载结果，登记一致性核对；
- 三个远端目标的完整路径，以及本地待部署文件的全 SHA；
- 三个工具的 diff、判据对照表、各模式 stdin 的 SHA；
- 测试与演练结果，每条注明是真实驱动还是模拟；
- 测试与证据文件的 SHA；
- 未决事项。

本任务不部署、不预检、不启动、不连服务器。
