# CL v0.88.1 只读预检报告（preflight attempt_01）

执行日期：2026-10-30。本地时间 UTC+08:00；服务器时间 CST +0800，文中单独标注。依据：`APPROVAL_NOTE_CL_v0_88_1_preflight_v2.md`（5a16cc7c…）。

## 0. 结果

**一次 preflight、一次只读 SSH，远端退出码 0。** `all_pass=true`，`stop_reasons=[]`，没有启动驱动。

| 项 | 结果 |
|---|---|
| 50 项判据 | 成立 49、不成立 0、只记录 1 |
| 其中服务器实测 | 41 项（另有 7 项由配置决定，1 项只比较载荷；§2） |
| 171 个服务器绑定文件 | 171 项全部存在、普通文件、读取前后稳定、全 SHA 相等（§3） |
| `start_problems` | `[]`，耗时 1910.2 秒（§4） |
| 四闸 | A、B 两种口径都通过，但读数比判定早约 33 分钟（§5） |
| 内存读数 | 两次都读到，不是判据；**swap 两次都几乎用满**（§8） |
| launch | 未批准、未执行 |

**这份结果不说明：**

- launch 一定成功，或第 0003 批不会再失败。第 0003 批此前失败的原因仍未查明。
- 真实 H5 写入、验证、提交的路径可用。这些都没有运行。
- 判据通过后服务器状态不变。launch 必须重新观测。

## 1. SSH 前核验与运行

| 项 | 结果 |
|---|---|
| v2 附言 5a16cc7c、`REPORT.md` 03ade3eb、`STAGE_B_DEPLOY_REPORT.md` cb402d00 | 全 SHA 相符 |
| 被取代的 887e3725… | 只核 SHA，未使用 |
| 工具 remote fa71d0e8、runner 0dd4117f、poll a794e692 | 全 SHA 相符 |
| `provenance_problems`、`c2r_local_problems`、`history_problems`（六组） | 均为空 |
| deploy attempt_01 与新增附言 | 没有让任何核验失败：runner 和 remote 都不提及它们，也不遍历工具目录；对照 `final_manifest.json` 只多出 4 份文档和 `evidence\deploy\` 的 13 个文件，无缺失、无改动 |
| preflight stdin | 19fb7173f0a07e44d62fa74621acb3397a35d5c30c3e630a7d9543ccbd2e78c1，116,851 B，相符；`attempt.json` 记录的也是此值 |
| 用户确认 | 原话「已确认，执行 preflight」。其他会话和闲置终端的处理情况由用户声明，本工具未另行检查 |
| VPN | 用户确认已连接；包装脚本 SSH 前读到 `Connected`，到服务器的路由经 `NEWSLAB442` |
| 调用次数 | `preflight_once.py` 只调用 runner 一次，`evidence\preflight\` 下只有 `attempt_01` 一个尝试 |

**运行：**

| 项 | 值 |
|---|---|
| 退出码 / 超时 | 0 / 无（`note=null`） |
| stdout / stderr | 1,519,605 B，25 行，全部可解析 / 0 B |
| 本地起止（UTC） | 09:19:47 → 09:52:44 |
| 服务器起止（CST） | 17:15:49 → 17:48:36，共 1967.7 秒 |
| 服务器身份 | thsxw，uid 1000090，主机 newslab-server243，Python 3.10.22 |
| 时钟 | 本地比服务器快约 238–248 秒（由起止两端夹出），只记录，未改动 |
| 事件 | nvidia_smi、identity、server_clock、memory_snapshot(start)、loginctl_before、process_scan(early)、config_and_dirs、load_config、ledger_status、process_scan(isolation)、isolation_ledgers、free_bytes、product_dirs、bound_files、provenance_item、unitraj_root、dev_v1、old_0003、new_files、start_problems、commit_tokens、process_scan(final)、memory_snapshot(end)、preflight_verdict、done |

**不写服务器文件的依据（没有写后复核）：** 这一次运行没有在 `start_problems` 之后重新列目录，所以「未写入」不是观测结果，依据只有源码：

- `preflight` 分支在 `done` 处结束，事件链中没有写分支事件，也没有 `launch_command` / `driver_started`。
- 账本只调用 RPC `status`；隔离账本以 `mode=ro&immutable=1` 打开，66 个文件前后 stat 不变。
- 本地 v4.1 驱动中，`start_problems`（第 1203–1286 行）、`resume_exception_problems`（第 1083–1202 行）及它们调用的本文件函数都没有写操作；`C._tree_state`、`D.sha256_manifest` 也是只读。

**附言注记与实况不一致（不影响结论）：** v2 审查方附注称驱动中「唯一的 mkdir」在第 1294 行。本地驱动实际还有第 386、858、969、1485、1487 行的 `mkdir`，分属 `make_launcher`、`run_train_batch`、`run_dev_batch`、`accept_residual`。它们都不在 `start_problems` 的调用路径上，所以「`start_problems` 不写文件」这一结论仍成立。

## 2. 50 项判据

**证据性质：**

- **服务器实测（41）**：拿服务器当次读到的值与本地绑定值比较。其中不少项共用同一次读数（如 3 次进程扫描、一次 `status`），不是 41 份互相独立的证据。
- **由配置决定（7）**：只读配置内容；`config_sha` 成立后，这些结果已被配置字节决定，不提供额外的服务器证据。
- **载荷自比较（1）**：不读服务器。
- **只记录（1）**：代码写死为通过，不算验证证据。

### 2.1 成立（49 项）

| # | 判据 | 性质 | 实际取值 | 注 |
|---|---|---|---|---|
| 1 | `acceptance_record_sha` | 服务器实测 | `ACCEPTANCE_b7e7505a….json` e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d |  |
| 2 | `autobot_h5_committed_equals_baseline` | 服务器实测 | got 490,551,922,688 = baseline 490,551,922,688 |  |
| 3 | `batch1_full_root_differs_from_old_held_root` | 由配置决定 | train-s02-batch-0001-autobot-full ≠ train-s02-batch-0001-autobot-sample-gate |  |
| 4 | `batch2_receipt_sha` | 服务器实测 | c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2 |  |
| 5 | `batch3_new_identity_in_config` | 由配置决定 | task_id=cl88-train-s02-batch-0003-autobot-full-r2；output_root=/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2 |  |
| 6 | `batch8_closed_residual` | 服务器实测 | CLOSED_RESIDUAL，actual 23,024,943,104 |  |
| 7 | `batches_6_7_9_20_2_committed_as_billed` | 服务器实测 | 15 批全部 COMMITTED，actual 等于登记值（逐批见 §6）；bad=[] |  |
| 8 | `bound_files_present_and_equal` | 服务器实测 | count=171，bad=[]，non_absolute=[]；provenance 2 条未在服务器查找（见 §3） |  |
| 9 | `code_dir_v4_1_exact` | 服务器实测 | 15 项（14 文件 + ruling 目录）；extra=[]，missing=[]，bad=[] |  |
| 10 | `commit_tokens_all_ok` | 服务器实测 | 4 批 ok=True；not_ok=[]；0001 count=1，0003 count=22，0004 count=27，0005 count=26 |  |
| 11 | `config_code_sha256_as_payload` | 由配置决定 | differ=[] |  |
| 12 | `config_resume_start_is_batch3` | 由配置决定 | start=train-s02-batch-0003 |  |
| 13 | `config_sha` | 服务器实测 | 服务器 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2 = 登记值 |  |
| 14 | `control_dir_expected_state` | 服务器实测 | problem_count=0；实测 175 项 = 登记 169 项（含 3 个新文件）+ 无基线 6 项 |  |
| 15 | `control_dir_top_names_24_plus_3` | 服务器实测 | 27 个顶层名，problems=[] |  |
| 16 | `dev_exception_rebound_as_registered` | 由配置决定 | ruling_record=8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224；三份来源 6e37ea53…、de68bee7…、96b4d6fa… |  |
| 17 | `dev_failure_receipt_sha` | 服务器实测 | 49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6 |  |
| 18 | `dev_no_acceptance_record` | 服务器实测 | `ACCEPTANCE_9e73a61c….json` 不存在 |  |
| 19 | `dev_residual_no_process_reference` | 服务器实测 | references=[]（可读范围内，见 §7） | 与 `processes_…` 同一组扫描 |
| 20 | `dev_residual_tree_state_measured` | 服务器实测 | 实测 = 回执 = 绑定 = c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46（stat 遍历，不是内容核对） |  |
| 21 | `dev_v1_closed_residual_as_billed` | 服务器实测 | CLOSED_RESIDUAL，actual 22,548,795,392，cl63-dev-v1-autobot-full |  |
| 22 | `driver_read_record_and_three_sources` | 服务器实测 | ruling_id=CL88-1-C2R-RESUME-EXCEPTION-dev-v1；记录与三份来源的 sha256_read 均等于绑定值（must_contain 只说明文本存在） | 来自同一次 `start_problems` |
| 23 | `four_gates_A_driver` | 服务器实测 | passed=True（输入与算式见 §5） | 读数早于判定约 33 分钟 |
| 24 | `four_gates_B_including_next` | 服务器实测 | passed=True（输入与算式见 §5） | 读数早于判定约 33 分钟 |
| 25 | `four_gates_plan_next_and_future` | 由配置决定 | next=0003；future=0004、0005、0001 | 由配置、起点常量和驱动计算决定 |
| 26 | `interpreter_present` | 服务器实测 | /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python，可执行，realpath python3.10 |  |
| 27 | `isolation_fresh_not_above_configured` | 服务器实测 | fresh 40,333,881,345 ≤ configured 42,422,243,329 |  |
| 28 | `isolation_no_reference_all_opened_unchanged` | 服务器实测 | 66 个文件，opened=66，proc_refs=[]，changed=[]，errors=[] |  |
| 29 | `launch_args_fixed_0003_0001` | 载荷自比较 | start=train-s02-batch-0003，through=train-s02-batch-0001 | 只比较载荷与脚本常量，两者都由 stdin SHA 固定，本次必然成立，不算独立证据 |
| 30 | `ledger_status_rpc` | 服务器实测 | status ok=True，error=None，2,029 行 reservations |  |
| 31 | `load_config` | 服务器实测 | 驱动 `load_config` 返回 `ok`；驱动 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70，版本 cl75-serial-v4.1 |  |
| 32 | `no_committed_receipt_for_plan` | 服务器实测 | 0003 只有旧运行回执，status=FAILED_HELD_CLOSED；0004、0005、0001 无回执 |  |
| 33 | `non_terminal_only_old_held` | 服务器实测 | 唯一非终态：973eb53b… HELD，reserved 1,073,741,824，actual 0 |  |
| 34 | `nvidia_smi_rc0` | 服务器实测 | returncode=0（只判返回码；GPU 占用见 §7） | 只说明命令可用 |
| 35 | `old_0003_closed_residual_as_billed` | 服务器实测 | CLOSED_RESIDUAL，actual 25,492,054,016，reserved 32,348,696,576，cl63-train-s02-batch-0003-autobot-full |  |
| 36 | `old_0003_receipt_sha` | 服务器实测 | 9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f |  |
| 37 | `old_0003_residual_names_sizes` | 服务器实测 | 0.h5 25,450,915,281；file_list.pkl 18,037,402；full_sample.json 1,931,715；identities.json 191,300；native.log 3,763,824；provenance.jsonl 17,192,931；writer_identity.json 273 |  |
| 38 | `old_0003_residual_no_process_reference` | 服务器实测 | references=[]（可读范围内，见 §7） | 与 `processes_…` 同一组扫描 |
| 39 | `old_0003_residual_tree_state_measured` | 服务器实测 | 实测 = 回执 = 绑定 = 9631bc5d3c3a90d87fea1ad34752fee4708d6cc6d5987c1c94a3979df3164ae7；7 文件，allocated 25,492,054,016（stat 遍历，不是内容核对） |  |
| 40 | `plan_execution_list_is_c2r` | 由配置决定 | execution_list=train-s02-batch-0003, train-s02-batch-0004, train-s02-batch-0005, train-s02-batch-0001 |  |
| 41 | `processes_no_other_job_reference_or_unreadable` | 服务器实测 | 3 次扫描 stop_reasons 均为 []（见 §7） |  |
| 42 | `product_dirs_absent` | 服务器实测 | 4 个产物根都不存在；existing=[] |  |
| 43 | `progress_baseline_15_lines` | 服务器实测 | c892f9afc9099a1efbe1c1e218d54883a36ecfd09ba6eb677ced3b27a841898c，17,451 B，15 行 |  |
| 44 | `resume_start_problems_empty` | 服务器实测 | problems=[]（见 §4） | 服务器上实跑 |
| 45 | `supplement_code_dir_known_unreferenced` | 服务器实测 | 18 项，references=[]（范围限制见 §7） | 引用部分与 `processes_…` 同一组扫描 |
| 46 | `three_new_files_present_readonly` | 服务器实测 | bad=[]；APPROVAL_NOTE_CL_v0_88_1.md 4,675 B 96b4d6fa… 0o100444；RESUME_EXCEPTION_RULING_dev-v1_c2r.json 6,035 B 8280ade7… 0o100444；serial_config_c2r_v4_1.json 109,118 B 0dc9a652… 0o100444 |  |
| 47 | `unitraj_root_bound_three` | 服务器实测 | bad=[]；autobot_dataset.py 620f04d3…；base_dataset.py c190bd89…；common_utils.py f26f3866… |  |
| 48 | `user_manager_running` | 服务器实测 | user_manager=running |  |
| 49 | `v4_code_dir_exact` | 服务器实测 | 16 项；extra=[]，missing=[]，bad=[] |  |

### 2.2 不成立（0 项）

无。

### 2.3 只记录（1 项）

| 判据 | 实际取值 | 注 |
|---|---|---|
| `control_record_only_entries_listed` | `check(…, True)`，恒通过；列出 7 项，其中 6 项无基线（见 §3） | 不算验证证据 |

下表是这一项列出的全部条目，都在 `train-s02-batch-0002/run-1793324090858532204/` 下：

| 文件 | 字节 | SHA-256 | 基线 |
|---|---|---|---|
| `BATCH_RECEIPT.json` | 69,370 | c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2 | 有（`batch2_receipt_sha` 判定） |
| `plan_expect.json` | 3,595 | f89f399e060f6a02acee478e1f55a1e3f8ed93ada47c1e9fc2da10067706522b | **无，未判定** |
| `plan_verify.json` | 1,883 | ec32b22bf154f1e980715819ee1076a3a4cc1b2e7446c296aa6a4887208057db | **无，未判定** |
| `plan_write.json` | 4,212 | 37fa6f374ae9738134993016a674a728869961770682d36d42b2bd36bfcf592a | **无，未判定** |
| `shell_expect.stderr` | 62 | 76e1d0f1259ded21a7a0d90b75da493cb0f0c7b3acbab301cae3207e79961133 | **无，未判定** |
| `shell_verify.stderr` | 62 | 7df376546a683119629ca8f2daad2da2ef98949e1a44bc3e5980ffebade4ce65 | **无，未判定** |
| `shell_write.stderr` | 62 | fac034f9d60ff841aa101fd2ebf9a882bd079d3b54742d347f7b6c6274142cd2 | **无，未判定** |

这 6 个无基线文件的值只是这一次的读数，谁也没有与之比较。

## 3. 171 个服务器绑定文件

本地从 `stdout.jsonl` 的 `bound_files` 行逐项复算，与远端判定一致：
**171 项全部 `is_file=true`、`is_symlink=false`、`stable=true`，实测全 SHA 等于期望值，无读取错误；每个路径只有一个期望值。** 服务器扫描耗时 52.0 秒，总大小 11,870,913,291 B。

`stable` 指计算 SHA 前后 inode、大小、mtime 不变。这一层核对的是文件内容的全 SHA，但不说明它们的用途或语义。WSL 演练中因夹具不存在而不成立的 138 项，这次都在真实服务器上读到了。

**按目录汇总：**

| 目录（相对 `/mnt/disk1/thsxw/unitraj_av2_v1`） | 项数 | 相符 |
|---|---:|---:|
| `code/task_CL75_h5_serial_v4` | 5 | 5 |
| `code/task_CL83_h5_serial_v4_1` | 2 | 2 |
| `code/task_C_cross_stage_ledger_v1_2` | 1 | 1 |
| `code/task_D_batch6_recovery_v0_5` | 9 | 9 |
| `data/scenarionet` | 2 | 2 |
| `isolation/task_E_read_acceptance_v0_10` | 2 | 2 |
| `runtime/task_CL65_h5_batch0006_r2` | 1 | 1 |
| `runtime/task_CL72_h5_serial` | 2 | 2 |
| `runtime/task_CL75_h5_serial` | 17 | 17 |
| `runtime/task_D_batch6_recovery_v0_5_attempt1` | 100 | 100 |
| `runtime/task_D_dev_conversion_2026-10-23_v1` | 1 | 1 |
| `runtime/task_D_train_s02_batch_0001_v0_7_attempt2` | 1 | 1 |
| `runtime/task_D_train_s02_continuation_v0_27` | 28 | 28 |
| 合计 | 171 | 171 |

**两条 provenance 不在 171 项内，未在服务器查找：**

| 位置 | 文件名 | SHA-256 | 核对方式 |
|---|---|---|---|
| `c2.derived_from` | `SERIAL_CONFIG_C2_DRAFT.json` | 3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02 | SSH 前在本地按位置、文件名、全 SHA 核对 |
| `c2r.derived_from` | `SERIAL_CONFIG_C2_v4_1_DRAFT.json` | b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f | SSH 前在本地按位置、文件名、全 SHA 核对 |

**逐项结果（路径相对 `/mnt/disk1/thsxw/unitraj_av2_v1`；SHA 一列是实测值，已逐项确认等于期望值）：**

| # | 路径 | 字节 | SHA-256（实测 = 期望） | 普通文件 | 符号链接 | 稳定 | 结果 |
|---:|---|---:|---|---|---|---|---|
| 1 | `code/task_CL75_h5_serial_v4/base_dataset_provenance.py` | 55,011 | 8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6 | 是 | 否 | 是 | 相符 |
| 2 | `code/task_CL75_h5_serial_v4/inputs/a_ego_exclusions.json` | 3,492,871 | 069876ae391810d09f870e395c4d6a3ddc20057494f9c11a6162c590e464d979 | 是 | 否 | 是 | 相符 |
| 3 | `code/task_CL75_h5_serial_v4/inputs/batch1_scene_manifest.json` | 586,625 | cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d | 是 | 否 | 是 | 相符 |
| 4 | `code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json` | 1,242,201 | 31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75 | 是 | 否 | 是 | 相符 |
| 5 | `code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz` | 206,310 | b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28 | 是 | 否 | 是 | 相符 |
| 6 | `code/task_CL83_h5_serial_v4_1/ruling/APPROVAL_NOTE_CL_v0_83.md` | 2,031 | 6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8 | 是 | 否 | 是 | 相符 |
| 7 | `code/task_CL83_h5_serial_v4_1/ruling/PROMPT_CL_v0_83_driver_v4_1_local.md` | 4,981 | de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152 | 是 | 否 | 是 | 相符 |
| 8 | `code/task_C_cross_stage_ledger_v1_2/cross_stage_ledger.py` | 31,938 | 81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f | 是 | 否 | 是 | 相符 |
| 9 | `code/task_D_batch6_recovery_v0_5/E/corrected_target_gate.py` | 10,681 | dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f | 是 | 否 | 是 | 相符 |
| 10 | `code/task_D_batch6_recovery_v0_5/E/external_approval_contract.py` | 21,851 | 4ba83f7c4e6b146341bf859b9abd091f9f2117121d51959b45336f95c3832f59 | 是 | 否 | 是 | 相符 |
| 11 | `code/task_D_batch6_recovery_v0_5/E/frozen_sample_expectations.py` | 3,130 | 1181c0ed416a12be5e8247a323c5a5b2120e5f341fa69e30371b2bba32741aa7 | 是 | 否 | 是 | 相符 |
| 12 | `code/task_D_batch6_recovery_v0_5/E/ledger_client.py` | 2,311 | b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805 | 是 | 否 | 是 | 相符 |
| 13 | `code/task_D_batch6_recovery_v0_5/E/native_h5_ledger_adapter.py` | 3,380 | c70d0df0879d7b7d90347f4d670fb773a33d8f13e884fe31b1f772f0233a0031 | 是 | 否 | 是 | 相符 |
| 14 | `code/task_D_batch6_recovery_v0_5/E/reservation_semantics_v1.py` | 3,871 | 7c6935403f60cc34eec04b7536b8b7b90cb5a7f7b0ff918a6945e56d29c12cfe | 是 | 否 | 是 | 相符 |
| 15 | `code/task_D_batch6_recovery_v0_5/E/run_dynamic_autobot_sample.py` | 34,930 | 74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c | 是 | 否 | 是 | 相符 |
| 16 | `code/task_D_batch6_recovery_v0_5/inputs/by_sha/355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3/train_anchors_stride_02s_cap500.csv.gz` | 12,751,778 | 355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3 | 是 | 否 | 是 | 相符 |
| 17 | `code/task_D_batch6_recovery_v0_5/inputs/by_sha/c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103/autobot_read_config.json` | 847 | c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103 | 是 | 否 | 是 | 相符 |
| 18 | `data/scenarionet/task_D_dev_anchors_2026-10-23_v1/dataset_mapping.pkl` | 116,639 | 6cb6175cb24f4915912c255d8145cd7099cceaf1d0428f419c8856dd696a1048 | 是 | 否 | 是 | 相符 |
| 19 | `data/scenarionet/train-s02-batch-0001/dataset_mapping.pkl` | 56,668 | ddd3190c8f4d74f481e69cc07fd2ebbc8397edb70cf0384b26448f4a48cac30d | 是 | 否 | 是 | 相符 |
| 20 | `isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/autobot_dataset.py` | 182 | 620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41 | 是 | 否 | 是 | 相符 |
| 21 | `isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py` | 52,269 | c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3 | 是 | 否 | 是 | 相符 |
| 22 | `runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json` | 132,420 | a4e760c57cc72e6af5a6453a2051ac8078cb50e94ee48b09f82d646d2dbf9172 | 是 | 否 | 是 | 相符 |
| 23 | `runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json` | 67,718 | 2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899 | 是 | 否 | 是 | 相符 |
| 24 | `runtime/task_CL72_h5_serial/train-s02-batch-0008/run-1793119436212479036/BATCH_RECEIPT.json` | 12,507 | 85ae617f5fc08098ceea7118c44923979ae2da186fb90111655111fdd4a98d90 | 是 | 否 | 是 | 相符 |
| 25 | `runtime/task_CL75_h5_serial/APPROVAL_NOTE_CL_v0_88_1.md` | 4,675 | 96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a | 是 | 否 | 是 | 相符 |
| 26 | `runtime/task_CL75_h5_serial/RESUME_EXCEPTION_RULING_dev-v1_c2r.json` | 6,035 | 8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224 | 是 | 否 | 是 | 相符 |
| 27 | `runtime/task_CL75_h5_serial/dev-v1/run-1793170699599229445/BATCH_RECEIPT.json` | 710,956 | 49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6 | 是 | 否 | 是 | 相符 |
| 28 | `runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json` | 69,370 | c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2 | 是 | 否 | 是 | 相符 |
| 29 | `runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793324090858532204/BATCH_RECEIPT.json` | 14,197 | 9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f | 是 | 否 | 是 | 相符 |
| 30 | `runtime/task_CL75_h5_serial/train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json` | 67,268 | d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba | 是 | 否 | 是 | 相符 |
| 31 | `runtime/task_CL75_h5_serial/train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json` | 68,413 | acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4 | 是 | 否 | 是 | 相符 |
| 32 | `runtime/task_CL75_h5_serial/train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json` | 66,996 | c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b | 是 | 否 | 是 | 相符 |
| 33 | `runtime/task_CL75_h5_serial/train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json` | 62,286 | 2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7 | 是 | 否 | 是 | 相符 |
| 34 | `runtime/task_CL75_h5_serial/train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json` | 61,746 | f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5 | 是 | 否 | 是 | 相符 |
| 35 | `runtime/task_CL75_h5_serial/train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json` | 66,460 | 970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db | 是 | 否 | 是 | 相符 |
| 36 | `runtime/task_CL75_h5_serial/train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json` | 79,837 | c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280 | 是 | 否 | 是 | 相符 |
| 37 | `runtime/task_CL75_h5_serial/train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json` | 60,185 | c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f | 是 | 否 | 是 | 相符 |
| 38 | `runtime/task_CL75_h5_serial/train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json` | 79,808 | 122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064 | 是 | 否 | 是 | 相符 |
| 39 | `runtime/task_CL75_h5_serial/train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json` | 63,754 | 06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6 | 是 | 否 | 是 | 相符 |
| 40 | `runtime/task_CL75_h5_serial/train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json` | 63,339 | 15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78 | 是 | 否 | 是 | 相符 |
| 41 | `runtime/task_CL75_h5_serial/train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json` | 60,069 | f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7 | 是 | 否 | 是 | 相符 |
| 42 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/autobot_sample/0.h5` | 587,773,202 | 98aca37d6712c67d78e04cbe40d8e35174652e7a2c00f58aa67bd5c9fbe994c3 | 是 | 否 | 是 | 相符 |
| 43 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/autobot_sample/file_list.pkl` | 924,179 | 0efa6ca1495165660564ebe756c265c16c8568f27cc5196ec9d0af6e3a9838a2 | 是 | 否 | 是 | 相符 |
| 44 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/autobot.result.json` | 167,436 | efcd7840421b4da528f358b5983c5c5998a58509c6cadf493295fcce3bdfa56d | 是 | 否 | 是 | 相符 |
| 45 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/autobot_sample/0.h5` | 484,459,121 | 402ec9a12d0705a22ddfc53d31ca9130c46c2a87202b678b2eea79251bef9a21 | 是 | 否 | 是 | 相符 |
| 46 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/autobot_sample/file_list.pkl` | 690,658 | a28bb120bca321dfe411d8e8b77d75ec5e9a7dd57fe1bcb2ce64cb7891e58249 | 是 | 否 | 是 | 相符 |
| 47 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/dispatch.result.json` | 2,455,288 | fbebd914cc4ed6ce72a577c5bd379c3c849f8eb2c585cfb7b4b883bc0b72fbd2 | 是 | 否 | 是 | 相符 |
| 48 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index/conversion_binding.json` | 5,970,118 | 7a2c182a164436c6109472e06773db22412e4fd7e353134aacd0548f7ee6c260 | 是 | 否 | 是 | 相符 |
| 49 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index/dataset_mapping.pkl` | 256,004 | c72bd2c7f6a87dd2cf468679ef21c19f56878c3c5094894e6ce4c378e7d62a06 | 是 | 否 | 是 | 相符 |
| 50 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index/scene_manifest.json` | 1,762,904 | 770be1e55f566bbfe72d86898448ce03f2239f0141f5b72fdf333d89e394e823 | 是 | 否 | 是 | 相符 |
| 51 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/autobot.result.json` | 162,188 | 98a346120308cf77fe29a42e254b0a8f65f4d95c5519485b3d3dfb2a92f1543a | 是 | 否 | 是 | 相符 |
| 52 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/autobot_sample/0.h5` | 470,773,215 | d6f18c2c76fc24fe91cbe4b6094fd62f26a318846aceb1da735822347113e4c7 | 是 | 否 | 是 | 相符 |
| 53 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/autobot_sample/file_list.pkl` | 670,828 | d43b3433b7b10c157400a477495e4445e508d31671c723a3f60fdc72ab6fffa0 | 是 | 否 | 是 | 相符 |
| 54 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/dispatch.result.json` | 2,427,754 | d1514d8389eea26974717ef0324fdd523deedf4991b14fefbf0e92d241b21ccd | 是 | 否 | 是 | 相符 |
| 55 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index/conversion_binding.json` | 5,893,318 | 8210ade23c5d018e32ec98461d1d22ad57d4f552db6f0a179b6e34447bd14e8f | 是 | 否 | 是 | 相符 |
| 56 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index/dataset_mapping.pkl` | 256,856 | a668c94ddbc512230d39a450f5f040e196c783ac76c728ce2e53e246cf27d5c7 | 是 | 否 | 是 | 相符 |
| 57 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index/scene_manifest.json` | 1,768,772 | 9f7c9ac3b841b36eaf4a6ab271ef5c6ab008cf169e31672e0f9b0d9792203493 | 是 | 否 | 是 | 相符 |
| 58 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/autobot.result.json` | 237,659 | 2c732404565d7b24bfa4aad4475df0f3f8868c2c04f7fbcf939eaaf530712a4d | 是 | 否 | 是 | 相符 |
| 59 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/autobot_sample/0.h5` | 693,821,166 | dd495150481d53a44e11b4b9b2af636dc42407239cbe8277d90253556b2a73db | 是 | 否 | 是 | 相符 |
| 60 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/autobot_sample/file_list.pkl` | 920,470 | c4e1b73ffffe4a347c24d62b732ced882b846b4b6a10fa6cf26216db65314104 | 是 | 否 | 是 | 相符 |
| 61 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/dispatch.result.json` | 2,669,337 | c83a021f605ef4bf27825eab3407c288f2136f10c433ed1fc879349a58d6e35d | 是 | 否 | 是 | 相符 |
| 62 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index/conversion_binding.json` | 5,918,710 | 1785f4e2a99456711d2cfbaf707538740313d58bf0a5e5bdd25b0c161957c8f9 | 是 | 否 | 是 | 相符 |
| 63 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index/dataset_mapping.pkl` | 257,069 | 5f62545aa8d2ad7aea1ea4148fd0668b0bcb4d2741d6433e52111205d938e222 | 是 | 否 | 是 | 相符 |
| 64 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index/scene_manifest.json` | 1,770,239 | eff5cda38a10bbed1c5cf33951dc659b1bb8b92edfebae41f40e4fd59e530b07 | 是 | 否 | 是 | 相符 |
| 65 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/autobot.result.json` | 222,584 | f1943de8555e662bb38267c380f82cb2f5915064bb595a349ea8a17af95b73cb | 是 | 否 | 是 | 相符 |
| 66 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/autobot_sample/0.h5` | 651,402,804 | f97afdbe50f276a2cc3c609cee061ab1e4eb3672d9d2fefd8345e40abdf52d9f | 是 | 否 | 是 | 相符 |
| 67 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/autobot_sample/file_list.pkl` | 896,662 | de1a670344952c7e2ead8c2295972a1e2f998347117b7ac835825b419476fc71 | 是 | 否 | 是 | 相符 |
| 68 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/dispatch.result.json` | 2,554,183 | 624cf77b016b1381b0145080ce08c4f3dc4ad646ed052b80013e8fa3a0d5ec4b | 是 | 否 | 是 | 相符 |
| 69 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index/conversion_binding.json` | 5,791,529 | 0ed78bc2b11b67383fe25a8997269aad3802fde7959a9bf9b6bbfd8519785063 | 是 | 否 | 是 | 相符 |
| 70 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index/dataset_mapping.pkl` | 251,247 | 7684dde6ca56fcbf6cb2120f190344970280b853d3d0cdeb2a2ce0ec31c8bea7 | 是 | 否 | 是 | 相符 |
| 71 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index/scene_manifest.json` | 1,730,141 | 4bff4b2861785f266cbbe03dd4f65914b9d424be50ee8293966e0b60d7451300 | 是 | 否 | 是 | 相符 |
| 72 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/autobot.result.json` | 190,854 | 9ec22ccf5c7d0058b3469034d7426114a1fb50a3c54072eb9dc593a28a8ceabb | 是 | 否 | 是 | 相符 |
| 73 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/autobot_sample/0.h5` | 554,244,781 | 8caca87c765276dba066d97766679cb0e31d17f85aa3d2da98a27ed1f1b7b27a | 是 | 否 | 是 | 相符 |
| 74 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/autobot_sample/file_list.pkl` | 763,009 | 11065216525fa521a25f59401cf677edbe74a3e440e1d34654187ab0baba7fd0 | 是 | 否 | 是 | 相符 |
| 75 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/dispatch.result.json` | 2,595,381 | ef0a6cab06f6fbdcea85dba0d69de66c5e55194c517d76ae45c086d11e49de11 | 是 | 否 | 是 | 相符 |
| 76 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index/conversion_binding.json` | 6,063,099 | c11ef966dcb63a5182dddfb6edacc7f02ab0a4bc6f7ed87c5c5a32dca8997205 | 是 | 否 | 是 | 相符 |
| 77 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index/dataset_mapping.pkl` | 264,959 | 48c1b75acb840ab71d6172136fbf98827282f7dc42c5ede647c7929a28f36eb2 | 是 | 否 | 是 | 相符 |
| 78 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index/scene_manifest.json` | 1,824,518 | 344294978c84d8ec9092014055edf87aa6b13ec1ffd7973a7d71af9f3ee14dd6 | 是 | 否 | 是 | 相符 |
| 79 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/autobot.result.json` | 214,942 | b3ea4be9885a56c96d93294ace876850075e8be2a48b8abb007f78efa25d020d | 是 | 否 | 是 | 相符 |
| 80 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/autobot_sample/0.h5` | 628,140,837 | ef980fd2da4fb2c07a666b75264137a5f0726740212bd79a48b24c86d540730c | 是 | 否 | 是 | 相符 |
| 81 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/autobot_sample/file_list.pkl` | 917,332 | 31f0f32531657f130cd4538c0c92b2a54aa47bea0de97994ccdea6b8d1580206 | 是 | 否 | 是 | 相符 |
| 82 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/dispatch.result.json` | 2,551,405 | b67577dcd6c96be5ad8fc83e32d17671d394a71fe8d7fbdce3219170889ea644 | 是 | 否 | 是 | 相符 |
| 83 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index/conversion_binding.json` | 5,833,057 | b837401dee355eae5aa67014e4129a295b0d76795d4a2bd65776fd34524981e7 | 是 | 否 | 是 | 相符 |
| 84 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index/dataset_mapping.pkl` | 253,022 | 5c7c26763b30774bfd2729839bf34b31964bc344ef6ac29b30c0143e38594f93 | 是 | 否 | 是 | 相符 |
| 85 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index/scene_manifest.json` | 1,742,366 | b9a71bf6aae9c64d3b1645945be1bfea38ade9860143ddbb79bf2f74626d91ef | 是 | 否 | 是 | 相符 |
| 86 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/autobot.result.json` | 229,257 | 9bf3814043fbfcce478a2470edd62cdbb80ce8e2e1dc3390c87c00770980acbc | 是 | 否 | 是 | 相符 |
| 87 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/autobot_sample/0.h5` | 664,400,134 | 76210833eee4d99f52cbd7b31cda915c3b68c2c9450d13b4193f6f0f5b7651b8 | 是 | 否 | 是 | 相符 |
| 88 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/autobot_sample/file_list.pkl` | 870,848 | 40109be9875bc0a17a0b155ad5be14e361f34c06976108452f93df29d885c32e | 是 | 否 | 是 | 相符 |
| 89 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/dispatch.result.json` | 2,623,141 | 5e0c8dd9f83109b01b7f9bf31fdf787b542d76c87a23c2253c619518efe6c08e | 是 | 否 | 是 | 相符 |
| 90 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index/conversion_binding.json` | 5,737,267 | e3e2edac9aaf3826082462ac7d12beccad61d1bdabd3c4bd9092d60b74658a94 | 是 | 否 | 是 | 相符 |
| 91 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index/dataset_mapping.pkl` | 249,188 | fcd45098ca1a2a56e9bf222d946fedb66460c21a5157a9fcb23e599a4ac0b352 | 是 | 否 | 是 | 相符 |
| 92 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index/scene_manifest.json` | 1,715,960 | a81da436d0663274e121b4bfadcb7caded3e600a1c138b55d5460e4179c4bd6b | 是 | 否 | 是 | 相符 |
| 93 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/autobot.result.json` | 276,136 | 0b29121f1d869ad48b389fc68abe3d391709a52458eed029bc5d6db22265609d | 是 | 否 | 是 | 相符 |
| 94 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/autobot_sample/0.h5` | 806,075,367 | ab61dc3f153880a880f18d73c71b8116c7169248463385d04b7cbd828d406ff1 | 是 | 否 | 是 | 相符 |
| 95 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/autobot_sample/file_list.pkl` | 1,093,120 | ad4004c9691633e4661ee7e5b9bc39904c42da18b39dee50ad7c8dbf7c81818d | 是 | 否 | 是 | 相符 |
| 96 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/dispatch.result.json` | 2,876,905 | 3a71a41cd61b06606ef3c50bb28a2196d1112f37bba297fd9598413fedd57539 | 是 | 否 | 是 | 相符 |
| 97 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index/conversion_binding.json` | 6,105,663 | 0bf41437a0132ce1d1a20aed54982098f004aa1c53e6848e154e76e8b20f8adb | 是 | 否 | 是 | 相符 |
| 98 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index/dataset_mapping.pkl` | 265,882 | a729a42b391bcb7b42009727b1850fafc817a49117f2c8668d929dc080ae8045 | 是 | 否 | 是 | 相符 |
| 99 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index/scene_manifest.json` | 1,830,875 | 99acf5edc6e391f764d1d6f1fee80026dba91d1312b52a86b779ba3c53f27ba6 | 是 | 否 | 是 | 相符 |
| 100 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/autobot.result.json` | 265,121 | a827114e46d71c56257ff733fe5191011fc3a0ea1d648dc178ab5d2f56d66772 | 是 | 否 | 是 | 相符 |
| 101 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/autobot_sample/0.h5` | 789,656,679 | 9abf39471411e354bdce3aa91f56bf17d721e1def490024fdc824ac18c781b69 | 是 | 否 | 是 | 相符 |
| 102 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/autobot_sample/file_list.pkl` | 1,246,519 | 282f0e0f3dee1a579a2878f141bb5535149257cb2de45bf8a2d9f8da21a0e98f | 是 | 否 | 是 | 相符 |
| 103 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/dispatch.result.json` | 2,667,992 | 3126f3f6bed488ac1df3286a91b8cbd260c424cb8d113e0154a7c90fb78f2e7c | 是 | 否 | 是 | 相符 |
| 104 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index/conversion_binding.json` | 6,239,391 | 06f221e12a8e93bc3f0c8ab1353c16cb175798b7e0782624f582959b55830e4e | 是 | 否 | 是 | 相符 |
| 105 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index/dataset_mapping.pkl` | 263,326 | 3e4edb85a90085aaf4fee483b79a05d2b745b88ca3d399564c8a7211aba0d25b | 是 | 否 | 是 | 相符 |
| 106 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index/scene_manifest.json` | 1,813,271 | b776a1f4b22e165d46fe39c0391512bf129d46fd64f1038f2068acdfd6a3d033 | 是 | 否 | 是 | 相符 |
| 107 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/autobot.result.json` | 233,900 | 2d2391eba4c72eb6eeb5ba3d21f09b00555a3cb148fc1db4bc29407a5d1764ec | 是 | 否 | 是 | 相符 |
| 108 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/autobot_sample/0.h5` | 681,505,839 | 1f7c12375423a1ca80638f0c559652a76e756d489a4703eaae8a102630a04c7a | 是 | 否 | 是 | 相符 |
| 109 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/autobot_sample/file_list.pkl` | 875,250 | c2374e205fcb015a34427783fc93072bf73a9f0c7f3cfdf9cc8717166d58773d | 是 | 否 | 是 | 相符 |
| 110 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/dispatch.result.json` | 2,660,811 | 522d3e6638eb6877ada2b76101fd8a2a162120f8bbe9cacedd7d18d784d90bd4 | 是 | 否 | 是 | 相符 |
| 111 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index/conversion_binding.json` | 5,818,846 | 207959ac114a3b0e62101060629aac1dfc5fd6a37df643cf1e8faacdc551177b | 是 | 否 | 是 | 相符 |
| 112 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index/dataset_mapping.pkl` | 256,004 | ca73f7dfef76016c5a06649ccc206d41a54b2d53a1f014e5aded2fe20991f081 | 是 | 否 | 是 | 相符 |
| 113 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index/scene_manifest.json` | 1,762,904 | 337fdbd72c2e97236e3c1f565943f7fc08646be7cee0ba2cb32d0fc01804d7ab | 是 | 否 | 是 | 相符 |
| 114 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/autobot.result.json` | 222,799 | 9acd12141e804a9d0de0678e51cde2c44e0a52826c8abd68df03e390ec2bdd54 | 是 | 否 | 是 | 相符 |
| 115 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/autobot_sample/0.h5` | 657,560,994 | a3abd1f07f8b88b60d77a7300bef2a11ee9f88ff9c4507e911a558a6a85fb3d9 | 是 | 否 | 是 | 相符 |
| 116 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/autobot_sample/file_list.pkl` | 1,038,002 | b569441da8da9f4aded472c393fd99e841c6a9b2c886c39276092c788db59a36 | 是 | 否 | 是 | 相符 |
| 117 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/dispatch.result.json` | 2,641,587 | f0b3a58276ac5f3d057b1161f91f9120919b329eb309b5f9ee7609470c726454 | 是 | 否 | 是 | 相符 |
| 118 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index/conversion_binding.json` | 6,311,098 | da0a3da12bfe712283f2eb3ef9d5e92313285ce1ed1f3e86d16e0470c35d58b7 | 是 | 否 | 是 | 相符 |
| 119 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index/dataset_mapping.pkl` | 268,580 | 494eb19b80ec88f49233b9a6124dd5f836d2c8cbb03684cf8e1f85dde5de4cfc | 是 | 否 | 是 | 相符 |
| 120 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index/scene_manifest.json` | 1,849,457 | 962ec189d7a3246597f7706b862a377adec006734dc60e103780e83318246f20 | 是 | 否 | 是 | 相符 |
| 121 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/autobot.result.json` | 194,227 | d8b2790231fd80076636241541cdb7124eea5df02ea4723fdda8a5be3eadd21c | 是 | 否 | 是 | 相符 |
| 122 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/autobot_sample/0.h5` | 570,666,073 | 523c50737eced7baf3c9c1f3b5fd5b7d8888c1950f0e7425a29df4bbaeb907dc | 是 | 否 | 是 | 相符 |
| 123 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/autobot_sample/file_list.pkl` | 861,883 | 6ecf1d2b28a43d81d766a467ec4fc8b95470d3938e4fad083d1a8c87108bc6ae | 是 | 否 | 是 | 相符 |
| 124 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/dispatch.result.json` | 2,413,906 | 9427567cf7c71cc984566dfc0ea00c5e2423549c1d9fcdc4593340664519d827 | 是 | 否 | 是 | 相符 |
| 125 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index/conversion_binding.json` | 5,813,018 | 236ea1118064e6388e73881b7bb53a47ca917ae2a20c8dd9620546d4b823f3a4 | 是 | 否 | 是 | 相符 |
| 126 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index/dataset_mapping.pkl` | 248,691 | 44d9b1174de62419ac9a79235b1d1e6fa0dcc94e3e31d2c2c8898db412f5d7c4 | 是 | 否 | 是 | 相符 |
| 127 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index/scene_manifest.json` | 1,712,537 | 6f63846da483371266a80b8969950a700fdee33d236a732d29f140169e505800 | 是 | 否 | 是 | 相符 |
| 128 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/autobot.result.json` | 251,019 | b59d2bce5b271581054b928900e912e1172a404176fe4e29b05d0694e6fdb614 | 是 | 否 | 是 | 相符 |
| 129 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/autobot_sample/0.h5` | 734,189,343 | 3baf525147fed3fbf8d4b1aaebc1092a8c1c1d716fe0edfe7999aeb4f5b2349b | 是 | 否 | 是 | 相符 |
| 130 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/autobot_sample/file_list.pkl` | 993,351 | 4d7db9bb3e2c58257dd697c952b6cc39a507e07278f2cd980b83682989b19e5c | 是 | 否 | 是 | 相符 |
| 131 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/dispatch.result.json` | 2,657,189 | 2e48a4eb132d1755c8eba285a8757403114812b71be33b0b736e36ff92a7e7cf | 是 | 否 | 是 | 相符 |
| 132 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index/conversion_binding.json` | 5,843,976 | 568a37fe9b3038af86adbdf6384d1e9792d5fb221c921dc226e873d126c5b7a6 | 是 | 否 | 是 | 相符 |
| 133 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index/dataset_mapping.pkl` | 251,247 | cb763c7758986f271e604ce33fa5b81de7cfd1bee35422374ead822394005c71 | 是 | 否 | 是 | 相符 |
| 134 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index/scene_manifest.json` | 1,730,141 | 5ac4bf42657dd2e06f21f8a501a79c6dcc9f515e32dcaaeb0a6f32db41499dda | 是 | 否 | 是 | 相符 |
| 135 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/autobot.result.json` | 236,296 | 91de97815efa279d626ad55749a6036bd9b518a2ff7b6b294641a288434a1d99 | 是 | 否 | 是 | 相符 |
| 136 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/autobot_sample/0.h5` | 691,084,228 | 1c3e5a0b9f8be27347bd0db313205eeb460bd7c3cc5b5689f00e178011df940b | 是 | 否 | 是 | 相符 |
| 137 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/autobot_sample/file_list.pkl` | 982,895 | 6fa2dc4a660b550ae0659240d659291092d85a36919f9fa20d6817dcdcf1725f | 是 | 否 | 是 | 相符 |
| 138 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/dispatch.result.json` | 2,123,379 | b5c9add5fcb7c2d41f5abdf78a16dc56d89519fe7f13124c4aa24c0b4680950b | 是 | 否 | 是 | 相符 |
| 139 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index/conversion_binding.json` | 4,510,515 | 58c5fd40c4058ee909cf8dd6ff2746606b865a03a153a2cdcea5a13877583877 | 是 | 否 | 是 | 相符 |
| 140 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index/dataset_mapping.pkl` | 190,957 | eeae3b0d1e047b33b675899efa79a847039158730291983ffa4c8e3fc640c687 | 是 | 否 | 是 | 相符 |
| 141 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index/scene_manifest.json` | 1,314,980 | 4d226ea8b9875935a51d09044fa453e84a63339d3a3385a36658483f96b9ed16 | 是 | 否 | 是 | 相符 |
| 142 | `runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json` | 2,654,549 | 7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d | 是 | 否 | 是 | 相符 |
| 143 | `runtime/task_D_train_s02_batch_0001_v0_7_attempt2/lists/train-s02-batch-0001.cbound.json` | 1,558,498 | 9bdb210eee7f55beab58562a9a1703c501fb7b58114f5b8cdd1541cc7363d965 | 是 | 否 | 是 | 相符 |
| 144 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/autobot.result.json` | 182,971 | ac258138f5d75d52e86ffec01bb6d9c48dce286eb4489ced708d30d0b61856b3 | 是 | 否 | 是 | 相符 |
| 145 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/autobot_sample/0.h5` | 535,088,366 | 7fcf6f78083cec7ff7496b2ea4933dd29b822c145a1b8af4310e9714782e9f42 | 是 | 否 | 是 | 相符 |
| 146 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/autobot_sample/file_list.pkl` | 756,848 | d97c18468aa81da00075d417a7484fa02e9599ea37e719136ad31d239e751d6c | 是 | 否 | 是 | 相符 |
| 147 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/dispatch.result.json` | 602,784 | 43abb5f4ea7d78fcc80dace36c5daef2524faca16547f1502a314f372b070dee | 是 | 否 | 是 | 相符 |
| 148 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index/conversion_binding.json` | 5,978,252 | 73be363fc9c7934edf0a51c96096f21bcabd8711da9db648c48686884a48d495 | 是 | 否 | 是 | 相符 |
| 149 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index/dataset_mapping.pkl` | 257,211 | 5c4b1328e279f62ebcfd9d08c48773dec49ca01c5f24bab2eb2eac32a138ceca | 是 | 否 | 是 | 相符 |
| 150 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index/scene_manifest.json` | 1,767,595 | 934aee9a04e743e9b8cc71d27124c38bd28f00104df66c669783539281027f34 | 是 | 否 | 是 | 相符 |
| 151 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/autobot.result.json` | 158,691 | be7877501dbf4c4622225900a3ab2b244fe18686cbaac2be8899aa7a6109e0e6 | 是 | 否 | 是 | 相符 |
| 152 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/autobot_sample/0.h5` | 460,509,770 | 83a21125c66a6ecba471a7927d8536432899c81f4201209e9f9b83fc7778aafe | 是 | 否 | 是 | 相符 |
| 153 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/autobot_sample/file_list.pkl` | 693,007 | 02a2146e3d4d14bd0807510c6cf7262bbd05a15701f40401d11381ee17a93236 | 是 | 否 | 是 | 相符 |
| 154 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/dispatch.result.json` | 627,853 | 300c47e0fc69a80979fe33c8f45aa5d8288b9f661f7b4ba5a7744f0f2d10871e | 是 | 否 | 是 | 相符 |
| 155 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index/conversion_binding.json` | 6,266,038 | 964848c792c949fe77ac344e2ebbfc85e893995ee992eb547401cce142a68d7d | 是 | 否 | 是 | 相符 |
| 156 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index/dataset_mapping.pkl` | 271,704 | 4b71f60b75aac4ca767a76a2c77aaaca25d53815498d7e48e68918a56ea5063b | 是 | 否 | 是 | 相符 |
| 157 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index/scene_manifest.json` | 1,867,147 | e687704a7629ca89be5f83693a9f1efb8487522f0d0621139b2a7cf6b8b4bff1 | 是 | 否 | 是 | 相符 |
| 158 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/autobot.result.json` | 167,003 | 16431c6ac4452ae2f4965f825d7020df59ca45b23aaeea4942007bf25cde6e30 | 是 | 否 | 是 | 相符 |
| 159 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/autobot_sample/0.h5` | 478,982,946 | 53a82e10b6703efdb3e50126fcc892aada23a8e83f875d96efe2f9605747ad88 | 是 | 否 | 是 | 相符 |
| 160 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/autobot_sample/file_list.pkl` | 634,124 | 526ed81bce99bb826fb5ea8b0882975bef5a7026f456d811503cc21813ff9bda | 是 | 否 | 是 | 相符 |
| 161 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/dispatch.result.json` | 588,313 | 9f285bf578fa7f97e6f2fbcf24dec93a0a754fbe027b66b157c79ee9d8a577a3 | 是 | 否 | 是 | 相符 |
| 162 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index/conversion_binding.json` | 5,735,800 | 52482914d6f5736e1feeddf31a0e79e9e4c3ce794d4c77cb61b3bc81bfb5354f | 是 | 否 | 是 | 相符 |
| 163 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index/dataset_mapping.pkl` | 248,620 | e3987a8f5120ff018a12190b4cdf53d213698fca2d7fe01dfdc2fbae90512f77 | 是 | 否 | 是 | 相符 |
| 164 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index/scene_manifest.json` | 1,708,547 | 49458cf7b01a38101e6c37d1749a005c8b664d747e61f630193ce8ca228d8c86 | 是 | 否 | 是 | 相符 |
| 165 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/autobot.result.json` | 174,584 | 1cb5fec06155cbbd4a61f246d10c0200691ac946f4850aa1cb2f802608026d55 | 是 | 否 | 是 | 相符 |
| 166 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/autobot_sample/0.h5` | 505,668,587 | 546c13bec27177bc8d759176efde7598711cf4818b7e35e27b6b6294e44c7284 | 是 | 否 | 是 | 相符 |
| 167 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/autobot_sample/file_list.pkl` | 756,275 | 0ead8038ab894ed3cb90a0342938baab68b18ee746563daa5bbfd0e8c12b3f3b | 是 | 否 | 是 | 相符 |
| 168 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/dispatch.result.json` | 586,338 | f5c6eda7e3b7cb3e2435700de17db3ad38068f624daa8c1abe9a5ea73a295e73 | 是 | 否 | 是 | 相符 |
| 169 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index/conversion_binding.json` | 5,731,992 | 50d76e9d9117842767e7274a3a7f3886f3d39478b62e809b3d33c7383a709c7a | 是 | 否 | 是 | 相符 |
| 170 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index/dataset_mapping.pkl` | 248,620 | 397819eff386125d7fe48d828dcdb7545af1643b4304e732f90380cff615551a | 是 | 否 | 是 | 相符 |
| 171 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index/scene_manifest.json` | 1,708,547 | 17e7160c0eb661347a7d2f6b565b62b8023a58d838d8d25d3692464b22dfac43 | 是 | 否 | 是 | 相符 |

## 4. `start_problems` 完整返回值

服务器上由已部署的驱动实跑，耗时 1910.2 秒（服务器 17:16:44 → 17:48:34）。

**返回值：**

```json
[]
```

**`evidence` 参数收集到的内容（原文）：**

```json
{
 "dev-v1": {
  "acceptance_record_present": false,
  "batch_id": "dev-v1",
  "bound_committed_residual_bytes": 22548795392,
  "bound_tree_state_sha256": "c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46",
  "close_held_receipt": {
   "bytes": 710956,
   "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/dev-v1/run-1793170699599229445/BATCH_RECEIPT.json",
   "sha256_bound": "49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6",
   "sha256_read": "49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6"
  },
  "failure_receipt": {
   "bytes": 710956,
   "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/dev-v1/run-1793170699599229445/BATCH_RECEIPT.json",
   "sha256_bound": "49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6",
   "sha256_read": "49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6"
  },
  "ledger_row": {
   "actual_written_bytes": 22548795392,
   "component": "cl63_full_autobot_h5",
   "output_root": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full",
   "reserved_bytes": 25968029696,
   "stage": "autobot_h5",
   "state": "CLOSED_RESIDUAL",
   "task_id": "cl63-dev-v1-autobot-full",
   "token": "9e73a61cde494566b926dd8424c1418b"
  },
  "ledger_tree_state_sha256": "NOT_IN_RPC_STATUS (the status row has no tree_state; not filled from the config)",
  "measured_residual": {
   "actual_allocated_bytes": 22548795392,
   "entry_count": 15,
   "file_count": 14,
   "logical_file_bytes": 22548758476,
   "tree_state_sha256": "c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46"
  },
  "measured_tree_state_sha256": "c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46",
  "output_root": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full",
  "recorded_residual": {
   "actual_allocated_bytes": 22548795392,
   "entry_count": 15,
   "file_count": 14,
   "logical_file_bytes": 22548758476,
   "tree_state_sha256": "c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46"
  },
  "recorded_tree_state_sha256": "c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46",
  "ruling_id": "CL88-1-C2R-RESUME-EXCEPTION-dev-v1",
  "ruling_record": {
   "bytes": 6035,
   "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/RESUME_EXCEPTION_RULING_dev-v1_c2r.json",
   "sha256_bound": "8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224",
   "sha256_read": "8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224"
  },
  "ruling_source_0": {
   "bytes": 2031,
   "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/ruling/APPROVAL_NOTE_CL_v0_83.md",
   "sha256_bound": "6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8",
   "sha256_read": "6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8"
  },
  "ruling_source_1": {
   "bytes": 4981,
   "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/ruling/PROMPT_CL_v0_83_driver_v4_1_local.md",
   "sha256_bound": "de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152",
   "sha256_read": "de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152"
  },
  "ruling_source_2": {
   "bytes": 4675,
   "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/APPROVAL_NOTE_CL_v0_88_1.md",
   "sha256_bound": "96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a",
   "sha256_read": "96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a"
  },
  "token": "9e73a61cde494566b926dd8424c1418b"
 }
}
```

**读这份返回值时要注意：**

- `evidence` 只收集 dev-v1。按驱动源码，这次调用还核对了配置列出的 15 批 COMMITTED（回执、账本、产物树状态、内容 manifest）和第 8 批 ACCEPTED，并确认起点及之后的批次未被占用。这些结果只体现在 `[]` 中，没有逐批读数。
- `ledger_tree_state_sha256` 为 `NOT_IN_RPC_STATUS (the status row has no tree_state; not filled from the config)`。账本 RPC 不返回 tree_state，dev-v1 的残留树只有「实测 = 回执 = 绑定」三方比较，不含账本。
- `failure_receipt` 和 `close_held_receipt` 是同一个文件，不是两份证据。
- `must_contain` 只证明文本存在于来源文件中，不证明驱动理解了授权语义。
- 空列表说明驱动的启动核对没有发现问题，并不验证 reserve 之后的路径。

## 5. 四闸

公式在 `shared_budget.evaluate`（服务器 69d650f2…，与本地副本同 SHA）。这是干跑，不预留、不写账本。本地从原始行重新算了一遍，结果相同。

**时间点：** 判定在服务器 17:48:36 计算，但输入是更早读的：`status` 17:15:50，`free` 17:15:51，相差约 33 分钟。launch 时必须重读，这些值不能沿用。

**当次输入：**

| 输入 | 值（B） | 来源 |
|---|---:|---|
| free | 7,443,720,273,920 | `statvfs` `f_bavail×f_frsize`（`f_bfree×f_frsize` 为 7,603,746,045,952，未使用） |
| production inflight | 1,073,741,824 | `status.inflight_unwritten_bytes` |
| external | 42,422,243,329 | max(configured 42,422,243,329, fresh 40,333,881,345) |
| all_unique_unwritten | 43,495,985,153 | inflight + external |
| next（0003-r2） | 32,348,696,576 | 驱动 `reservation_of` |
| future：0004 | 29,532,135,424 | A registered targets 33900 |
| future：0005 | 29,862,289,408 | A registered targets 34286 |
| future：0001 | 14,026,940,416 | A registered targets 15772 |
| future A（驱动口径） | 73,421,365,248 | 三批之和 |
| future B（含 next） | 105,770,061,824 | A + next |
| autobot_h5 committed | 490,551,922,688 | `status`，含旧 0003 残留 |
| autobot_h5 reserved | 1,073,741,824 | 只有 HELD 的 973eb53b… |
| autobot_h5 fixed | 4,294,967,296 | `status` |
| 下限 floor / 上限 cap | 4,000,000,000,000 / 1,100,000,000,000 | `shared_budget.FLOOR` / `status` |

**计算值与界限：**

| 闸 | 算式 | 口径 | 计算值 | 界限 | 余量 | 结果 |
|---|---|---|---:|---:|---:|---|
| 1 实时余量 | free − unwritten − next | A、B 相同 | 7,367,875,592,191 | ≥ 4,000,000,000,000 | 3,367,875,592,191 | 通过 |
| 2 完成余量 | free − unwritten − future | A | 7,326,802,923,519 | ≥ 4,000,000,000,000 | 3,326,802,923,519 | 通过 |
| 2 完成余量 | free − unwritten − future | B | 7,294,454,226,943 | ≥ 4,000,000,000,000 | 3,294,454,226,943 | 通过 |
| 3 阶段 + next | committed + reserved + fixed + next | A、B 相同 | 528,269,328,384 | ≤ 1,100,000,000,000 | 571,730,671,616 | 通过 |
| 4 阶段 + future | committed + reserved + fixed + future | A | 569,341,997,056 | ≤ 1,100,000,000,000 | 530,658,002,944 | 通过 |
| 4 阶段 + future | committed + reserved + fixed + future | B | 601,690,693,632 | ≤ 1,100,000,000,000 | 498,309,306,368 | 通过 |

其余两个阶段在同一次计算里也参与判定（future 与 next 都是 0）：

| 阶段 | committed | fixed | 合计 | cap | 结果 |
|---|---:|---:|---:|---:|---|
| scenes | 435,265,761,280 | 4,294,967,296 | 439,560,728,576 | 900,000,000,000 | 通过 |
| wayformer_h5 | 505,462,784 | 4,294,967,296 | 4,800,430,080 | 2,250,000,000,000 | 通过 |

与 `REPORT.md` §5 的拼接快照相比，实时余量从 7,368,141,823,999 变为 7,367,875,592,191（-266,231,808），next 和 future 不变。

## 6. 账本明细

`status` 共 2,029 行 reservations：COMMITTED 1,585、CLOSED_RESIDUAL 443、HELD 1。new_0003 的 task_id 和产物根在账本中都没有记录。`current_free_bytes` 7,443,720,282,112。

| 批次 | token | 状态 | actual（B） | 登记（B） | task_id |
|---|---|---|---:|---:|---|
| 0002 | 5e3dbde3 | COMMITTED | 25,576,890,368 | 25,576,890,368 | cl63-train-s02-batch-0002-autobot-full |
| 0006 | c8f9bda2 | COMMITTED | 28,520,534,016 | 28,520,534,016 | cl65-train-s02-batch-0006-autobot-full-r2 |
| 0007 | 12840f22 | COMMITTED | 26,093,850,624 | 26,093,850,624 | cl63-train-s02-batch-0007-autobot-full |
| 0009 | 042bb61d | COMMITTED | 24,335,785,984 | 24,335,785,984 | cl63-train-s02-batch-0009-autobot-full |
| 0010 | e64828b7 | COMMITTED | 24,126,840,832 | 24,126,840,832 | cl63-train-s02-batch-0010-autobot-full |
| 0011 | 808f2a5c | COMMITTED | 23,936,065,536 | 23,936,065,536 | cl63-train-s02-batch-0011-autobot-full |
| 0012 | c9111d24 | COMMITTED | 24,006,504,448 | 24,006,504,448 | cl63-train-s02-batch-0012-autobot-full |
| 0013 | af531d2c | COMMITTED | 23,280,398,336 | 23,280,398,336 | cl63-train-s02-batch-0013-autobot-full |
| 0014 | 54d0f2e6 | COMMITTED | 24,295,563,264 | 24,295,563,264 | cl63-train-s02-batch-0014-autobot-full |
| 0015 | 49b59e15 | COMMITTED | 30,014,562,304 | 30,014,562,304 | cl63-train-s02-batch-0015-autobot-full |
| 0016 | 644dd476 | COMMITTED | 21,577,867,264 | 21,577,867,264 | cl63-train-s02-batch-0016-autobot-full |
| 0017 | 3c48bef4 | COMMITTED | 29,195,378,688 | 29,195,378,688 | cl63-train-s02-batch-0017-autobot-full |
| 0018 | f1f06e51 | COMMITTED | 25,893,810,176 | 25,893,810,176 | cl63-train-s02-batch-0018-autobot-full |
| 0019 | 4f3adddc | COMMITTED | 25,504,079,872 | 25,504,079,872 | cl63-train-s02-batch-0019-autobot-full |
| 0020 | 015b0a94 | COMMITTED | 21,576,445,952 | 21,576,445,952 | cl63-train-s02-batch-0020-autobot-full |

**`commit_tokens` 原始摘要：**

| 批次 | count | ok | not_committed | mismatch | source | source_matches |
|---|---:|---|---|---|---|---|
| 0001 | 1 | True | [] | [] | null | None |
| 0003 | 22 | True | [] | [] | 300c47e0 | True |
| 0004 | 27 | True | [] | [] | 9f285bf5 | True |
| 0005 | 26 | True | [] | [] | f5c6eda7 | True |

0001 的 `source` 和 `source_matches` 都是 null：配置中它没有来源文件，登记为一条 scenes 预留，由 `expected_ledger` 逐字段比对（`mismatch=[]`）。v0.83.4 预检中这一行的取值相同。

## 7. 进程扫描与判据的可见范围

| 扫描 | 服务器时间 | stop_reasons | 本会话链 | 项目进程 | 引用 | 同账号不可读 | 其他用户盲区 | 僵尸（记入 exited） | 账本守护 |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| early | 17:15:49 | [] | CONFIRMED | 0 | 0 | 0 | 913 | 124 | PID 893054 |
| isolation | 17:15:50 | [] | CONFIRMED | 0 | 0 | 0 | 913 | 124 | PID 893054 |
| final | 17:48:36 | [] | CONFIRMED | 0 | 0 | 0 | 889 | 124 | PID 893054 |

- **「无进程引用」的范围：** 其他用户的进程有 889–913 个不可读 exe、cwd、root、fd，只有命令行能查。所以 `dev_residual_no_process_reference`、`old_0003_residual_no_process_reference` 等只在可读范围内成立，这些进程是否打开了目标文件无法判断。
- **（sd-pam）：** PID 1722555，例外条件全部成立，`failed=[]`，与 2026-10-24 记录相同；父进程 exe 为 `/usr/lib/systemd/systemd (deleted)`。
- **同账号其他进程：** 9 个无关进程（`dbus-daemon、gvfsd、gvfsd-fuse、pipewire、pipewire-media-、systemd、user-session-he、xdg-document-po、xdg-permission-`）；另有 1 个 `real_uid_own_but_privileged`（PID 1722791 `fusermount3`）。
- **loginctl：** `session_count=1878`，`user_manager=running`。
- **GPU（只判返回码，下列占用不进判据）：** 服务器 17:15:49 读到使用率 87%、显存 11,450 / 32,607 MiB；计算进程是 `minddrive` 的 python（6,046 MiB）和 `CarlaUE4`（5,151 MiB），不属于本项目。

## 8. 内存读数（只作背景，不是判据，也不据此放行或拦截）

两次都读到了，`read_errors` 不存在。两次读数相隔 1967.7 秒，期间跑了 `start_problems`，没有运行写入作业。

### 8.1 快照（某一时刻或短窗口的值）

| 项 | start（服务器 2026-10-30T17:15:49 CST +0800） | end（服务器 2026-10-30T17:48:36 CST +0800） |
|---|---:|---:|
| `/proc/meminfo` MemAvailable | 42177368 kB | 48540200 kB |
| `/proc/meminfo` SwapTotal | 2097148 kB | 2097148 kB |
| `/proc/meminfo` SwapFree | 148 kB | 176 kB |
| 主机 PSI some avg10 / avg60 / avg300 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.11 |
| 主机 PSI full avg10 / avg60 / avg300 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.08 |
| user@1000090.service PSI some avg10 / avg60 / avg300 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| user@1000090.service PSI full avg10 / avg60 / avg300 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| oomctl `Memory: Used` | Memory: Used: 20.1G Total: 60.4G | Memory: Used: 14.1G Total: 60.4G |
| oomctl `Swap: Used` | Swap: Used: 1.9G Total: 1.9G | Swap: Used: 1.9G Total: 1.9G |
| oomctl `Pressure: Avg10` | Pressure: Avg10: 0.00 Avg60: 0.00 Avg300: 0.00 Total: 27min 51s | Pressure: Avg10: 0.00 Avg60: 0.00 Avg300: 0.00 Total: 27min 51s |
| oomctl `Current Memory Usage` | Current Memory Usage: 11.2M | Current Memory Usage: 11.1M |
| oomctl 策略（两次相同） | Swap Used Limit 90%；Memory Pressure Limit 60%（user@ 50%），持续 20s；Dry Run: no | 同左 |

### 8.2 累计量（自开机或该 cgroup 创建以来，差值才反映这段时间）

| 项 | start | end | 差值 |
|---|---:|---:|---:|
| 主机 PSI some total（µs） | 33,527,303,481 | 33,536,535,199 | 9,231,718 |
| 主机 PSI full total（µs） | 31,130,126,340 | 31,137,588,491 | 7,462,151 |
| user@ PSI some total（µs） | 1,671,532,886 | 1,671,536,131 | 3,245 |
| user@ PSI full total（µs） | 1,671,246,751 | 1,671,249,996 | 3,245 |
| user@ Pgscan（oomctl） | 807,055,084 | 807,055,188 | 104 |
| user@ Pressure Total（oomctl） | 27min 51s | 27min 51s | 精度内无变化 |

### 8.3 需要注意和没有读到的

- **swap 两次都几乎用满：** `SwapFree` 148 kB → 176 kB，`SwapTotal` 2097148 kB。这个读数高于 oomctl 显示的 Swap Used Limit 90%。它是否触发 oomd 处置，这里读不出来。CL87 在 0003 失败约 3 小时后观测到 swap 已满；失败当时的 swap 状态本任务没有依据，失败原因也未查明，这里不下因果结论。
- **oomctl 被过滤：** 只保留全局头和 `user@1000090.service`，其他 10 个分支按设计未保存。因此 `Swap Monitored CGroups:` 下面显示为空并不说明确实没有被监控的 cgroup。
- **没有读取：** 作业 cgroup 的峰值和 MemoryMax（没有运行作业）、`memory.events`。本工具也不读系统日志和 `dmesg`（CL87 记录该账号无权限）。
- 这些读数说明不了写入作业运行时的内存情况，也不构成启动许可。

## 9. 证据与本地状态

运行后重新核验（只在本地）：`provenance_problems`、`c2r_local_problems`、`history_problems` 仍为空；stdin 仍为 preflight 19fb7173…、launch 3309611c…、deploy e3de8e32…；`evidence\launch\` 不存在；没有 `__pycache__`。原件 `POST_SSH_CHECK.json` 中 `added_outside_expected` 列出的是本次新增的 `evidence/preflight/attempt_01/` 6 个文件，属预期。`final_manifest.json` 未重新生成。

**`evidence\preflight\attempt_01\`（runner 写入）：**

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `attempt.json` | 625 | d0996d693883cce1d21356b2ecdb77485266fc21bef7880ead0379a84543d5d6 |
| `PAYLOAD.json` | 45,507 | e6655c331be4ee299972068af37be974691ef5020d633062a92aa464d0067cef |
| `SSH_EXIT.json` | 1,388 | df0d2cf23c0dc33cdb66025afaa4e698dfa404ed846948c5b6a1140e9fbb2faf |
| `stderr.raw` | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `stdin.sha256` | 66 | 59d54882611893294de909c012f4df248b9c4b5abe216f05f04486eba513e849 |
| `stdout.jsonl` | 1,519,605 | a9b58ce6a7c9d60cfa6e05044613878e0caf14aa0e8c38c90e931776fc71233c |

**`evidence\preflight\local_wrapper\`（SSH 后从会话临时目录复制）：**

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `CONFIRMATION.txt` | 29 | eadda2375a08fb5c38f2980d88093de03b1ffb1d625c59603c88f1f95b322fd9 |
| `gen_report.py` | 34,388 | 2f23b9461888a8ba627b274da1a8875fe31508ac4957af837f33a8f74852b9d5 |
| `LOCAL_PRE_SSH_CHECK.json` | 6,891 | 66dbb2afb6ee04caa8f490d87b0d78339363950757577f387a0c0ad03138bdf8 |
| `LOCAL_PRE_SSH_CHECK.stderr.txt` | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `POST_SSH_CHECK.json` | 7,491 | 1f37010e003e177ffa6d74de57685bb1c1c524540c1d6ccf73ca04f1581a8b39 |
| `pre_ssh_check.py` | 7,506 | 865106146af85e3ef7c9c3329f874661f98b8e4c436f4a95e7a4a3ba95a1e6f1 |
| `preflight_once.py` | 4,553 | 1ad90dddc15e582e62830760b127ffee0a4c809618e026822da8bdf2cc024327 |
| `PREFLIGHT_ONCE_LOG.json` | 589 | 3215909d0fe0ac6f965aaeea8a90a592824e0da29d01e47c8280319a4cc21463 |
| `RUNNER_STDERR.txt` | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `RUNNER_STDOUT.txt` | 1,390 | 16b941ffc32dc06a92824efcfa0f3d851decfffda31d626080e8e622b3d5780c |

`LOCAL_PRE_SSH_CHECK.json` 是 SSH 前紧接着那一次核验的输出；`POST_SSH_CHECK.json` 是运行后的输出。

## 10. 未验证、未批准

- 服务器未做写后目录复核（§1）；其他用户进程只在可读范围内检查（§7）。
- 第 0003 批此前失败的原因未查明，也未判断它是否会重现。
- reserve 之后的真实外壳路径、真实 H5 写入、验证和提交都没有走到。
- 判据通过时的状态可能已变化。launch 会重新观测，以当次结果为准。

本任务到此停止。launch 未获批准，需要另行批准。
