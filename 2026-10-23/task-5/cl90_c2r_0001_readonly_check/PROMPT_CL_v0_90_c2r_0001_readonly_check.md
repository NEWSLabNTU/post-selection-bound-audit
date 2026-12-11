# 执行任务 CL v0.90：C-2R 第 0001 批失败的一次性只读核查——本地核清（P1）+ 一次只读 SSH（P2）+ 报告（P3）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.90：0001 失败只读核查」。用户批准原文另存为批准附言并绑定；冲突时附言优先。建议新开本地会话执行。

目的：取得判断第 0001 批恢复路线所需的最小证据——（1）在可比条件下，三个祖先 cgroup 的内核 OOM 计数自 CL87 读取以来是否变化；（2）第 0001 批的回执、退出证明、hold / close_held 与残留绑定；（3）第 0001 批残留验收的入口条件与缺项。本任务不重跑、不验收残留、不改资源参数或系统服务，不读 H5 内容。

## 0. 边界（P1–P3 全程有效）

- 沿用 CL v0.87 修订版 v2 提示（`cl87_c2_0003_readonly_check\PROMPT_CL_v0_87_c2_0003_forensics_readonly_v2.md`，63b8d8ce…）§0 的全部边界、§3.1 的工具规则（读取上限与超限标「未完整取得」、白名单、受约束替换的格式与路径校验、只追加的尝试登记、SSH 前确认、一次尝试）与 §3.3 的停止条件，以及 CL87 批准附言（dea298ef…）的四条统一裁定（失败 boot 不确定即跳过依赖 boot 的日志查询；dmesg 只在失败 boot 等于当前 boot 时有界读取；用户日志只交命中单元或固定关键词的行；替换只走参数列表）。下文只写与 CL87 不同或新增之处；冲突时以本提示为准。
- 新文件只建在 `D:\Codex\2026-10-23\task-5\cl90_c2r_0001_readonly_check\`；不改任何既有文件。工具可由 CL87 的 `remote_forensics_0003.py`、`run_forensics_0003.py` 派生，交 diff。
- 不读 H5 内容；不补写任何文件；不执行 EXPECT / VERIFY；不调用 `accept_residual`；不取其他用户作业的环境、文件或完整命令行；不改资源参数、系统服务或任何配置；账本只走 RPC `status`。
- **措辞**：返回码 -9 是被等待的外层进程的退出状态；`killed_by_parent=null` 只说明驱动自己的两条杀进程路径没有执行，不概括为「所有父进程都没有杀」。不写「H5 已写完后被杀」「定位在核对阶段」；产物状态与源码顺序只能写成「可能处于写入后段或后续核对附近」。不给未来失败概率。「同账号当时没有其他作业」是用户陈述，轮询未核，不作推理前提。

## 1. 依据（先核全 SHA，任一不符即停）

**本次失败**
- `cl88_1_c2r_tools\STAGE_C_RUN_REPORT.md` 307af6c5513dad9c82f8e4c2d8a03e3fddeed75a862dc6d566d75db24ef96c3e
- `cl88_1_c2r_tools\STAGE_C_LAUNCH_REPORT.md` 7b76d182acc132ce0aa9edb509effc6be436f9cc1ca11407487397899c0006db
- `cl88_1_c2r_tools\evidence\polls\poll_009.json` 35ce0ce1ebc4f5222a5918eb28560fbd718f6b363a950fc37ce66902292c4592；`poll_010.json` d3387998b3f24426d2f86056edd9a3608f1ac2626d653eb48258ecedf4f7dcc1；`poll_011.json` 1703613d4ed13810054c4efea9cd1bf8a6433bd975a58e0ad26661b35e1d7a7e
- `cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json` 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2（服务器上为 `serial_config_c2r_v4_1.json`，同 SHA）

**第 0001 批身份**（执行方须从上述文件逐项核对后才可使用）
- batch_id `train-s02-batch-0001`；run_tag `run-1793357096154027779`；WRITE 单元全名 `h5-train-s02-batch-0001-202935bb`（poll_011 驱动日志 `shell_start` 行）；token 675f6a5dba724b13a7c382cb01884083；回执 SHA c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1；产物根 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full`；回执路径以 poll_011 中 progress 行的 `receipt_path` 为准。
- 时刻（服务器）：WRITE `shell_start` 23:52:21，`shell_end` 00:01:29（returncode -9），`exit_proof` ok=false 00:01:29，`driver_stop` 00:01:31。

**CL87 基线与工具**
- `cl87_c2_0003_readonly_check\CL87_REPORT.md` 235272e45c57d3c0ff53baa91b6c54188196186f850f0f004aa094e905e44c0d（§4.9 三级 cgroup 表）
- `cl87_c2_0003_readonly_check\evidence\check\attempt_01\stdout.jsonl` 79c378e37487081e9e47f1769d811ad8502110ca7952ace47db1900c4d930f9d
- `cl87_c2_0003_readonly_check\P1_SOURCE_FINDINGS.md` 08a9d9b7198a8d18c4ac3fb16acdf2e9a50bdf82a287a7e5ed90359d2164d57d（24 行验收条件表）
- `remote_forensics_0003.py` 0e9cfadf111e7fc3d8416e93a9d841254d847b114e2814ac9097835a22c9dcc5；`run_forensics_0003.py` e80c95b9ae7c9eec4abab7eebd142d1b94e90c5b3551e2b77197f106c9e4efea

**驱动与部署代码**：驱动 `cl83_driver_v4_1\serial_driver.py` 4ef75682…；部署代码以 `cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json`（4e340c5c…）的 `code_files` 为准，本地副本在 `cl76_supplement_6_7\deploy\task_CL76_supplement_v1\`。

## 2. P1：本地核清（不 SSH；交 `P1_LOCAL_FINDINGS.md`）

1. **基线逐个绑定**：从 CL87 stdout 原始行取出三级 cgroup（`user-1000090.slice`、`user@1000090.service`、`app.slice`）各自的完整路径、读取的服务器时间、boot_id（7658771b-7493-4a22-b3c4-0ed353b1a808）、`memory.events` 与 `memory.events.local` 的全部字段（含 `oom`、`oom_kill`、`oom_group_kill`、`max`），以及 CL87 是否读过这三者的生命周期标识（如单元 `InvocationID`、`ActiveEnterTimestamp`）。不能只写「10/10/11」；CL87 未读的标识如实写「未读」。
2. **覆盖范围**：由驱动与 `d_parent.py` 源码说明 WRITE 作业的 cgroup 落在哪一级之下（`systemd-run --user --scope` 的去向），从而说明三个祖先各自覆盖的进程范围有何不同（例如 `user-1000090.slice` 还覆盖 `user@` 之外的会话）。
3. **0001 残留验收的入口与缺项**：按 CL87 P1 的条件表格式，对第 0001 批逐条列出：条件 / 源码行 / 正常提交是否要求 / `accept_residual` 是否要求 / 本批现有证据状态（本地可知的填写，须读服务器的标「待 P2」）。写明当前配置的 `acceptance` 只覆盖第 0008 批；`checker_plan.json` 存在只说明满足其中一项前提，不等于可验收，也不据此宣布唯一方案只能重写。不调用验收。
4. **读取清单与远端脚本**：据 §3 写出远端只读脚本与 runner，交 fixture 测试（成功 / 缺失 / 无权限 / 超限）与最终 stdin SHA。

## 3. P2：一次只读 SSH（只在用户给出启动粘贴行、并在执行会话中确认其他会话与闲置终端已处理、VPN 已连接之后）

路径约定：`P = /mnt/disk1/thsxw/unitraj_av2_v1`，`C = P/runtime/task_CL75_h5_serial`，`H5 = P/data/h5`；单元一律写全名。

**3.1 可比性证据**
- 服务器时间、时区、当前 boot_id、`/proc/uptime`、内核版本。
- cgroup2 的挂载选项（`/proc/self/mountinfo` 中 cgroup2 一行的完整选项），特别是是否含 `memory_localevents`。
- 三个祖先 cgroup 的完整路径（与 CL87 相同的取得方式与校验）及其生命周期标识：`user-1000090.slice` 与 `user@1000090.service` 用 `systemctl show -p` 只读取 `InvocationID`、`ActiveEnterTimestamp`、`ActiveEnterTimestampMonotonic`、`ActiveState`；`app.slice` 用 `systemctl --user show -p` 取同样字段。取不到的如实记录。

**3.2 计数**
- 三个祖先的完整 `memory.events`、`memory.events.local`、`memory.swap.events`，保留所有字段。

**3.3 第 0001 批**
- 完整 `BATCH_RECEIPT.json`（按 progress 行的 `receipt_path`，读取后核 SHA = c8a2e2e0…），尤其 `exit_proof` 的底层字段、hold / close_held 记录、残留树绑定。
- 该批控制目录 `C/train-s02-batch-0001/run-1793357096154027779/` 的文件清单（名、大小、mtime）与回执所引用文件的 SHA。
- WRITE 单元 `h5-train-s02-batch-0001-202935bb` 已有的 stdout / stderr 文件（有界读取）；用户日志中命中该单元或固定失败关键词的行（同 CL87 规则）；单元当前状态（`systemctl --user show` 的有限属性）。
- 产物根的 stat 清单（名、大小、mtime，不读内容）；`checker_plan.json` 的 SHA 与内容（小文件，有界读取）；`supervisor_receipt*.json`、`checker.*`、`gate_report.json`、`expected_set.json`、`verification.json` 的存在状态及存在时的 SHA。
- 账本 RPC `status` 中 token 675f6a5d… 的行与 autobot_h5 汇总。

**不读**：H5 内容、`provenance.jsonl` 全文、其他批次的产物、其他用户的任何东西、系统日志全文导出。dmesg 与系统 / 内核日志只按 CL87 附言的条件处理；本账号此前无权读取的，记为无权限即可，不尝试其他途径。

## 4. P3：报告 `cl90_c2r_0001_readonly_check\CL90_REPORT.md`，交付后停

**4.1 计数结论按三类预先写定，只能落入其一：**
- **有增加**：仅当可比性成立时可写「在可比的 cgroup 范围内、两次读取之间发生过内核 OOM 杀进程」。不能直接定位到第 0001 批（两次读取之间还有 0003-r2、0004、0005 及该账号的其他进程），不能推出整机内存耗尽（也可能是某个 cgroup 的额度耗尽），并按三个祖先分别写出各自的增量与覆盖范围。
- **没增加**：只有同时证明同一 boot、三个祖先生命周期自 CL87 读取以来连续、层级计数语义有效（无 `memory_localevents`）、第 0001 批 WRITE 作业确在该范围内，才能写「该范围内两次读取之间没有新增内核 OOM 杀进程」。不得泛化为「排除所有内存问题」，也不得反证为 oomd 所致。
- **可比性不足**：上述任一前提缺失或计数小于基线，写「不能据此排除或归因」，不强行二选一。

**4.2 其余内容**
- 第 0001 批回执与 exit_proof 各字段原文；与旧 0003（CL87）逐项对照，只列异同，不推断原因相同。
- 产物状态：列出存在 / 缺失的文件；结合源码顺序，只写「可能处于哪一段附近」。
- §2 第 3 条的验收条件表（补齐服务器侧的证据状态），以及缺项清单。
- 读取命令清单、最终 stdin SHA、每项是否完整取得、权限不足项。
- 未决与需要用户裁定的事项。

本任务不重跑、不验收、不改资源参数或系统服务、不处理残留；交报告后停。
