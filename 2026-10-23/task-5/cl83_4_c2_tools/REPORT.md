# CL v0.83.4 报告：C-2 工具补丁——`c2.derived_from` 出处项改为本地核验、跨三个版本承接尝试历史

状态：**DRAFT_NOT_FROZEN**。全部在本机完成：
- 没有 SSH、没有部署、没有预检、没有启动；没有改服务器上的任何东西；
- 提示 §0 所列目录 `cl83_3_c2_tools\`（含 `evidence\`）、`cl83_3_stage_b\`、`cl83_2_c2_tools\`、`cl83_1_c2_tools\`、`cl83_stage_b\`、`cl81_c2_resume\`，以及 `cl75_driver_v4\`、`cl83_driver_v4_1\`，没有任何文件被改动、增加或删除（§7）；涉及旧证据的测试只在临时副本上做；
- 驱动、配置 `b8515647…`、裁定记录、PAYLOAD 清单、其余 34 项判据、扫描规则（含 D-k）一律未改；
- WSL 演练只写 `/var/tmp/cl834_c2`、`/var/tmp/cl833_dk`，以及回归运行所用的 `/var/tmp/cl833_c2`；用后均已删除（§5.7、§5.9）。

当前状态按用户原文记为：**代码与配置已部署并核验，启动预检未通过，C-2 尚未启动。** 其余 168 项绑定和 34 项判据只是在 v0.83.3 那一次观测中成立，本报告不把它扩大成"服务器、数据都没有问题"。本报告的历史核验只说明从什么状态继续，不代替新的实时检查。

本报告交付后停止。之后按顺序另批：v0.83.4 只读 preflight → 审阅结果 → 阶段 C launch（launch 重新检查全部判据，不复用 preflight 结论）。

缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`OUT` = `T5\cl83_4_c2_tools`，`V833` = `T5\cl83_3_c2_tools`，`V832` = `T5\cl83_2_c2_tools`。

所有"通过"都只是**夹具测试 / 快照演练**意义上的通过。

---

## 0. 核对

**本任务的两份绑定文件**（均相符，均未改动）

| 文件 | SHA-256 | 字节 |
|---|---|---:|
| `OUT\PROMPT_CL_v0_83_4_c2_tools_patch_local.md` | `36e515f631232d6c2830efa4b782cf1428be811cf05b7d61bd6743e76a94059e` | 8,887 |
| `OUT\APPROVAL_NOTE_CL_v0_83_4.md` | `3d07b2147dceb6acb920419aa48a150896d0bbfec4b52183b70ad9daf4ad69ba` | 4,934 |

**提示所列依据**：全部实算全 SHA，18 个文件均与提示一致；`stdin.sha256` 的内容是 `6e750e276177bf2b1c30f9bd83ba192324282aaec28cfbfb05927a6948de524e`，与提示所列该次 stdin SHA 相同。

| 文件 | SHA-256 |
|---|---|
| `V833\REPORT.md` | `76e78c94f6bba6d3d69e3550b89afb8279340f436aff6988bb236770ac548dc9` |
| `V833\remote_c2_v4_1.py` | `a74baa8d86fcb4ab26342bb363eb1346246f4c7d2e921e7da98ef5dc66333dda` |
| `V833\run_c2_v4_1.py` | `fd78d1d8f92e4bb28f0f721fa54e6044a66bbeb8157b010629f4c5229137b5a8` |
| `V833\poll_c2.py` | `543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21` |
| `V833\PROMPT_CL_v0_83_3_c2_tools_patch_local.md` | `78dc6b2772dfd6fc991b4a1649ba715750a259f4a9f4059c60bd22102f30d4f1` |
| `V833\APPROVAL_NOTE_CL_v0_83_3.md` | `b5b25c960935cf77cca5e2dc3da83007b847d42fed16f2ab0ed85e5453fcffc3` |
| `cl83_3_stage_b\PROMPT_CL_v0_83_3_stage_B_deploy.md` | `b8713da8a3d08cb4dc54c035c70c7ce275d3d7e7b4c04c2bd929752a564f9bc7` |
| `cl83_3_stage_b\APPROVAL_NOTE_CL_v0_83_3_stage_B.md` | `6ba7c266e76798786cc76f7cff93f57f988151907316e0b17ac354b7a0f4a0f3` |
| `cl83_3_stage_b\STAGE_B_REPORT.md` | `c22a1792e8357546d5f2e47087ee5f26672dbb98b4964ae8610900bd85a77039` |
| `cl83_3_stage_b\STAGE_B_PROCESS_SCANS.jsonl` | `b7c355d22ff1f6276d0fb0b192b8a3cab4d084a6306022b3b26eb45a3fa91cb9` |
| `V833\evidence\deploy\attempt_01\PAYLOAD.json` | `ee0df0842aa95a2ea7443a2fa6f98cd2982796dcc7870b2c3cf7ca3c0e840f98` |
| `…\attempt_01\SSH_EXIT.json` | `849a5c234d10e2ffe90c2e9cfabcd32e71226794af247519b8321211a35a6393` |
| `…\attempt_01\attempt.json` | `2905ab9caea8d7796dcc1e7169c324e18e6539c7db8ae2c25c873a1b18e284b7` |
| `…\attempt_01\stderr.raw` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `…\attempt_01\stdin.sha256` | `7f8843cd7e64ba40d491dcd60987bb3976e7385d66ef36a983fa7a8256288e62` |
| `…\attempt_01\stdout.jsonl` | `ec552ec81b7a077155474a4548214182690a3042941ac57890e25f9759eb2f27` |
| `cl81_c2_resume\SERIAL_CONFIG_C2_DRAFT.json`（出处文件） | `3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02` |
| `cl83_driver_v4_1\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json`（配置，不改） | `b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f` |

- v0.83.2 的历史按 v0.83.3 runner 中 `PRIOR_ATTEMPT` 的登记值（六个文件、旧 stdin `8c8a0d22…`）核对，结果 `[]`（§5.4）。
- 配置中 `c2.derived_from` 实为 `{"path": "SERIAL_CONFIG_C2_DRAFT.json", "sha256": "3dd2951a…6a02"}`，恰两个字段；v0.83.3 stdout 第 21 行 `bound_files` 共 169 项，唯一相对路径就是这一项（`exists: false`）；第 27 行 `preflight_verdict.stop_reasons` = `["bound_files_present_and_equal"]`，`bad` = `["SERIAL_CONFIG_C2_DRAFT.json"]`。与提示背景一致。
- **优先级**：附言 > 提示。v0.83.1 至 v0.83.3 的提示与附言继续有效。
- **附言比提示多出的要求**（审查方附注 (a)–(e)），全部落实，位置见 §2 表中"附注"列。

---

## 1. 结论摘要

**工具改动**：从 `V833` 复制后修改，只做了提示 §1 的四项。

| 改动 | 内容 |
|---|---|
| (a) D-q | 远端 `provenance_split`：只有 `c2.derived_from` 这一位置、且整项**恰等于** `{path: SERIAL_CONFIG_C2_DRAFT.json, sha256: 3dd2951a…}` 时，把它移出服务器绑定、单独输出为出处项（不在服务器上查找）；`bindings()` 本身不改。其余任何非绝对路径不查找、并使 `bound_files_present_and_equal` 不成立并写明。runner 在任何模式、SSH 之前本地核验出处文件与配置字段 |
| (b) D-r | runner 在任何模式、SSH 之前：先按 v0.83.3 规则核 v0.83.2 历史（不变），再用**新的专门判定** `deployed_attempt_problems` 核 v0.83.3 历史（旧 stdin `6e750e27…`，完整事件链 28 行）；不调用部署重试闸门 |
| (c) D-s | 本地入口与远端入口都拒绝 deploy；preflight 只读可重复，本版本 launch 之后 preflight 仍放行；launch 一次性按三个版本合计 |
| (d) 版本与授权行 | `cl-v0.83.4`；授权行只有「批准 CL v0.83.4 只读预检：preflight」「批准 CL v0.83.4 阶段 C：launch」；v0.83.2、v0.83.3 的授权行一律拒绝；launch 固定参数 0002 → 0001 与远端启动命令不变 |

**逐函数比较**（AST 源码段，相对 v0.83.3；`tests\test_unchanged_vs_v0833.py` PASS）

| 文件 | 改 | 新增 | 删除 | 相同 |
|---|---|---|---|---:|
| 远端脚本 | `observe`、`decide_c2_v4_1`、`main`、`TOOL_VERSION` | `provenance_split`、`PROVENANCE`、`PROVENANCE_AT` | 无 | 39 |
| 编排 | `run_mode`、`build_payload`（只改 `bound_count` 一处）、`across_versions`、`APPROVALS`、`TOOL_VERSION` | 4 个函数（`binding_pairs`、`provenance_problems`、`deployed_attempt_problems`、`v0833_history_problems`）、10 个常量 | 无 | 46 |
| 轮询 | 无（与 v0.83.3 **逐字节相同**，`543a7eb7`） | 无 | 无 | — |

- 与 v0.83.3 逐字相同的包括：`bindings`、`scan_processes`、`ProcFS`、`user_manager_companion`、`launch`、`deploy`、`decide_pre_deploy`、`prior_version_problems`、`prior_judge`、`deploy_attempt_problems`、`strict_jsonl`、`WRITE_BRANCH`、`gate`、`approval_line` 与全部 `PRIOR_*`。
- 取自 v4 的 15 个函数仍与 v4 逐字相同。

**测试结果**（详见 §5）

| 测试 | 结果 |
|---|---|
| 进程扫描 `test_proc_scan`（与 v0.83.3 逐字节相同） | 105/105 PASS |
| 判据与启动边界 `test_decide_c2_v4_1` | 9/9 组 PASS；61 个变体，35 项判据每项至少失败一次；D-q 10 个变体；真实 stdout 重算 |
| 编排 `test_runner_retry` | 8/8 PASS |
| 跨版本与出处 `test_cross_version` | 65/65 PASS |
| 逐函数比较 `test_unchanged_vs_v0833` | PASS |
| 真实内核 D-k `wsl_dk_real_kernel`（与 v0.83.3 逐字节相同） | 14/14 项成立 |
| WSL 演练 `rehearse_c2_tools_wsl` | S1、W0–W10 全部 PASS；`bad` 138 项逐项为 absent_in_fixture |
| 回归：CL81 / v4 测试 `run_regression` | 输出与 v0.83.1–v0.83.3 逐字节相同（`aa40deee…`） |
| 回归：v0.83.3 全部测试原样重跑 | 未过项全部归因于 D-q、D-s 或版本号，逐例见 §5.9 |

**新的 stdin SHA**（按当前绑定文件算出）：preflight `cfa5b97a7206000c67ff53c1a24526042a47f56ee5d77ea6bca8ef65b27c9839`，launch `6da702c877ad9228d37b1342de5508c36cc65ea7d085d027c4e76e1f572ed154`；v0.83.4 没有 deploy 的 stdin。

---

## 2. 改动与条款的对应

行号指 `OUT\remote_c2_v4_1.py`（`f5b7dc5f…`）与 `OUT\run_c2_v4_1.py`（`fd62e9ab…`）。

### 2.1 D-q（提示 §1(a)；附言第 1 项；审查方附注 (a)）

| 条款 | 实现 | 测试 |
|---|---|---|
| 按位置识别：只认 `c2.derived_from` 这一项 | 远端 `PROVENANCE_AT = ('c2','derived_from')`、`PROVENANCE` 常量；`provenance_split` 只在 `cfg['c2']['derived_from'] == PROVENANCE`（整项相等：恰两个键、文件名、全 SHA）时，从配置的浅副本中删掉**这一位置**再调用未改的 `bindings()` | `test_dq_real_config_split` |
| 不按文件名或相对路径模式放行 | 同一 path/SHA 若还出现在别的位置，照样留在服务器绑定里（`same_provenance_pair_also_elsewhere` 变体判据不成立） | `test_dq_variants` |
| 缺失、挪位、变值都失败 | 不相等时一项不移出、`provenance.item = None`、`problems` 写明；判据要求 `item` 存在且无 `problems` | `derived_from_deleted`、`_moved_to_top_level`、`_moved_within_c2`、`_other_name`、`_other_sha`、`_extra_key` |
| 其他任何非绝对路径 → 判据不成立并写明 | `observe` 对非绝对路径不做 `sha_stat`（不查找），记 `non_absolute: true, looked_up: false`；判据新增 `non_absolute` 列表，非空即不成立 | `extra_relative_pair_elsewhere` |
| 出处项单独输出、只记录 | `obs['provenance'] = {item, problems, looked_up_on_server: false}`，新事件 `provenance_item` 紧随 `bound_files` | WSL W2 `provenance_item_recorded_not_looked_up` |
| 其余 168 项照旧逐项核验 | `sha_stat` 与比较规则未改；`bound_count` = `len(provenance_split(cfg)[0])` = 168 | `test_payload_from_bound_evidence` |
| **附注 (a)** 集合相等，而非数量 | 测试：`binding_pairs(server) == binding_pairs(full) − {(SERIAL_CONFIG_C2_DRAFT.json, 3dd2951a…)}`，并且 `server == {p: s for p, s in full if p != 出处}`；runner 的 `provenance_problems` 每次运行也做同一集合比较 | `test_dq_real_config_split`；`test_real_histories_and_provenance_allowed` |
| **附注 (a)** 删除出处项 → 失败 | `derived_from_deleted`：168 项全为绝对路径、`bad` 为空、数量等于 168，判据仍不成立（`provenance.item` 为空） | `test_dq_variants` |
| **附注 (a)** 其他绑定缺失 / SHA 不符仍失败 | `other_server_binding_missing`、`other_server_binding_sha_differs`：各自 `bad` 恰为该一项 | `test_dq_variants` |
| runner：任何模式、SSH 前核验出处文件 | `provenance_problems()`：本地文件存在、SHA = `3dd2951a…`；配置（SHA 绑定的 `b8515647`）中 `c2.derived_from` 恰为该文件名与 SHA；远端常量与本地登记一致；远端拆分恰移出这一项。任一不符：`<mode> refused (provenance): …`，不 SSH、不写证据 | `test_provenance_file_missing_or_changed_refused`（缺失 / SHA 不符 / 改名，三种模式）、`test_provenance_config_variants` |
| 核验结果写入证据 | 每次运行的 `PAYLOAD.json` 新增 `provenance_check`（问题列表、文件路径与实算 SHA、配置字段、出处项、169 / 168 计数、`looked_up_on_server: false`） | `test_first_preflight_runs_and_records` |
| 配置与服务器文件均不改 | 配置仍为 `b8515647`；不涉服务器 | §7 |

### 2.2 D-r（提示 §1(b)；附言第 2 项；审查方附注 (d)）——两段历史分开核验

| | v0.83.2 段：部署前拒绝、未写入 | v0.83.3 段：已部署、唯一指定判据未过 |
|---|---|---|
| 函数 | `prior_version_problems`（与 v0.83.3 逐字相同） | `v0833_history_problems`（新） |
| 判定 | `deploy_attempt_problems`（与 v0.83.2 逐字节相同，AST 核对；不同则改用 v0.83.2 自身那份） | `deployed_attempt_problems`（新的专门判定；**不调用**也不套用部署重试闸门，AST 测试证明函数体中没有 `deploy_attempt_problems`、`gate`、`prior_judge`） |
| 旧 stdin | `8c8a0d22…` | `6e750e27…` |
| 六份证据全 SHA | `PRIOR_ATTEMPT`（不变） | `V833_ATTEMPT`（提示所列六值） |
| 允许的本地测试证据 | `PRIOR_LOCAL`（不变） | `local`、`regression`、`regression_current`、`regression_v0831`、`regression_v0832`、`wsl`、`untouched_check.json`、`RUN_RC.txt`、`START_SNAPSHOT.sha256` |
| 事件判定 | 退出码 3、`pre_deploy_verdict.all_pass` false、`done.deployed` false、无写入分支事件 | `attempt.json` 与 `SSH_EXIT.json`：mode deploy、attempt 1、退出码恰 5、无 note、stdin = 旧值；`stdin.sha256` = 旧值；输出完整可解析、首行 `nvidia_smi`、末行 `done`；**完整事件链**恰为登记的 28 行（`V833_EVENTS`）；`pre_deploy_verdict.all_pass` true；`deploy_verified.ok` true；`done.deployed` true、`launched` false；`stop_reasons` 恰 `["bound_files_present_and_equal"]`；该项 `bad` 恰 `["SERIAL_CONFIG_C2_DRAFT.json"]`；无 `launch_command` / `driver_started` |
| 名单外条目 | 原措辞 | 消息前缀只写「历史已偏离登记状态」，不推断有工具运行 |

- 两段都在任何模式、任何 SSH 之前运行；任一段有问题即 `<mode> refused (v0.83.2 history|v0.83.3 history): …`。
- 两个判定不可互换（`test_two_judges_not_interchangeable`）：重试闸门判 v0.83.3 记录 → 退出码 5 非 3、有写入分支事件；v0.83.3 判定判 v0.83.2 记录 → 退出码 3 非 5 等 8 条。
- 每次运行的 `PAYLOAD.json` 新增 `v0833_history_check` 与 `history_state`：「v0.83.3 deploy/attempt_01（总第 2 次 deploy）登记状态：代码与配置已部署并核验，启动预检未通过，C-2 尚未启动；历史核验不代替实时检查」。

### 2.3 D-s（提示 §1(c)；附言第 3 项；审查方附注 (b)(c)）

| 条款 | 实现 | 测试 |
|---|---|---|
| 本地入口不执行 deploy | `APPROVALS` 不含 deploy；`run_mode` 对 `deploy` 一律拒绝（`deploy refused (D-s): …`），在 provenance / 历史核验之后、任何 SSH 与证据写入之前；`build_payload('deploy')` 也被断言拒绝 | `test_deploy_refused_whatever_the_line`（7 种授权行）、`test_deploy_not_in_approvals` |
| **附注 (b)** 远端入口也拒绝 | 远端 `main()`：`mode == 'deploy'` 时只输出一行 `done`（deployed false、launched false、reason 含 D-s），返回 2；不调用 `observe()`、`deploy()`，不写任何东西 | `test_launch_boundary` 4 个 deploy 用例（`(2, 0, 0, 0)`，只 1 行 `done`）；WSL W0、W8（真实 `/proc`，带完整文件项的 deploy 载荷） |
| preflight 只读、可重复 | 闸门不变 | `test_preflight_repeats` |
| **附注 (c)** 本版本已有 launch 尝试后 preflight 仍放行 | 闸门按模式分目录，launch 目录不影响 preflight | `test_preflight_allowed_after_own_launch_attempt`、`test_own_launch_attempt_leaves_preflight_allowed` |
| launch 一次性按三个版本合计 | v0.83.2 `launch/` → v0.83.2 段拒绝；v0.83.3 `launch/` → v0.83.3 段拒绝；本版本 `launch/attempt_*` → 闸门拒绝 | `test_launch_dir_in_any_version_refuses_launch`、`test_launch_one_shot_whatever_the_outcome` |
| 旧两版出现未登记的新尝试（含 preflight）仍停止 | 两段都对 `preflight/`、`launch/`、`deploy/attempt_02`、其他目录下的 `attempt_*` 拒绝 | `test_cross_version` 中 v0832_* / v0833_* 用例 |

### 2.4 版本号与授权行（提示 §1(d)）

- `TOOL_VERSION = 'cl-v0.83.4'`（两端）。
- 授权行：preflight「批准 CL v0.83.4 只读预检：preflight」，launch「批准 CL v0.83.4 阶段 C：launch」。v0.83.2、v0.83.3 的 preflight / launch 行，以及任何 deploy 行，一律拒绝（`test_approval_lines_are_v0_83_4`、`test_old_lines_refused`、`test_deploy_refused_whatever_the_line`）。
- launch 的固定参数与远端启动命令不变：`<python> -B -I <code_dir>/serial_driver.py launch <config> b8515647… train-s02-batch-0002 train-s02-batch-0001`（`test_launch_boundary` 核对 argv）。

---

## 3. 新文件与 SHA（`OUT\` 下）

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `remote_c2_v4_1.py` | `f5b7dc5f3660a08d0b71839d8bb6fed42387ed2d38b6a00860c14ced719f8b5f` | 56,631 B |
| `run_c2_v4_1.py` | `fd62e9aba6fd92d8b70eba86043442e02d120fbadf80fcc06c95c72da0208e7c` | 38,310 B |
| `poll_c2.py` | `543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21` | 与 v0.83.3 逐字节相同 |
| `DIFF_tools_v0833_to_v0834.diff` | `92986dce4e96d0acb8aa9e71a7f8564b44d90bbdf3f5fd22a9b6ca662d0e02c1` | 附录 A |
| `DIFF_tests_v0833_to_v0834.diff` | `97f0446ef2af3a520981c00a74c442ff174326b13bace0bfe08afc79368f5f24` | 附录 B |
| `tests\test_decide_c2_v4_1.py` | `cb1366ed5e71428cb603ffc31109d0e3b0f107f9db96de8e0dd0f6b3a31e97dc` | 由 v0.83.3 版派生 |
| `tests\test_runner_retry.py` | `d121039f59f0a12ea71ed4a87a76552c456b52fe33cc89cb6c77f48307c92328` | 由 v0.83.3 版派生 |
| `tests\test_cross_version.py` | `0a3dc6498c4afb31015fb03771476911e1cf04c932bcc94f647cb4dc5836dd9a` | 由 v0.83.3 版派生 |
| `tests\test_unchanged_vs_v0833.py` | `7db4044f0d8084b50ba8e2b9e9a568c8ce483402440680d2393fd7ceb13c8f4f` | 由 `test_unchanged_vs_v0832.py` 派生 |
| `tests\check_untouched.py` | `d59be867f195c3776b98bed77b02cfbefcaba740f0a7b396eb7f64b503801cfd` | 由 v0.83.3 版派生 |
| `tests\rehearse_c2_tools_wsl.py` | `53a0fcf70f4c2fb5e2d3e36b205340166271366cc3a5d1e9f11d744f68e0db37` | 由 v0.83.3 版派生 |
| `tests\run_v0833_regression.py` | `d422a0542eaa5038bfa0a2032de02949f699bace4c25dc760ddae32816994d59` | 新 |
| `tests\test_proc_scan.py` | `3b3ca7bc56de8cd65366fd193f1166b8fa4c882736479cfa1a16c500cb09fac3` | 与 v0.83.3 逐字节相同 |
| `tests\wsl_dk_real_kernel.py` | `921412b54de1d67d347857136b7371c8fd05f913f3c5746cdf00a9ca8358808f` | 与 v0.83.3 逐字节相同 |
| `tests\run_regression.py` | `f7e1a968d116e69cb22f7f425c5e75372e5f2d7f8272fdc5356d2fc3e8d6f183` | 与 v0.83.3 逐字节相同 |
| `tests_v0833\*.py`（9 个） | 各与 `V833\tests\` 同名文件逐字节相同 | 回归用原样副本 |
| `evidence\START_SNAPSHOT.sha256` | `6b9697e8e1f82108cb18155dba171f4912ee19ad0e8d71bfebd934d32d07f8f6` | 开工时 8 个受保护目录 356 个文件的全 SHA |

**证据文件**（`OUT\evidence\`；运行返回码见 `RUN_RC.txt`）

| 文件 | SHA-256 | 结果 |
|---|---|---|
| `evidence\local\test_proc_scan.out.json` | `ac74413fa3c071ee34cc681e1b6727163e216d5288e0026a444e4d570f882bbd` | 105/105 |
| `evidence\local\test_decide_c2_v4_1.out.json` | `dff96bac049f930300ccbe7cc114a33a5639c64c157f7baaabf0076db71bc60c` | 9/9 组 |
| `evidence\local\test_runner_retry.out.json` | `878ddab722ca71620ddf918ca9e25843372de5d009077e9df8c5568ff562fc6a` | 8/8 |
| `evidence\local\test_cross_version.out.json` | `caa4b2b19bf65aadd0bd7db6241753a7459550579d919f528c5f16e8156e5527` | 65/65 |
| `evidence\local\test_unchanged_vs_v0833.out.json` | `ef7eba11b567c89373b31e0b751a158c71572e269954e1ae2c059f6aad764b5b` | PASS |
| `evidence\wsl\wsl_dk_real_kernel.out.json` | `e6b9ff464662a4ec9e9c769d39453044a35589d72f5a2761315ee7f5e9356aa7` | 14/14 |
| `evidence\wsl\rehearse_c2_tools_wsl.out.json` | `519f307d5998ebdd954e3989168b3382cdfffcfee3e4ac68d7631cd1fc0f133c` | S1、W0–W10 PASS |
| `evidence\regression_current\run_regression.out.json` | `aa40deeecb5cd1d6e20f38d2ce16c72f62296520050e3c0929a63b58e1c7aa40` | 与 v0.83.1–v0.83.3 逐字节相同 |
| `evidence\regression_v0833_SUMMARY.json` | `a80cbe463623a7e901ceb862ef020a03713ea7f6076a12d27520a3b572d60b46` | §5.9 |
| `evidence\untouched_check.json` | `630943e746b231b4362de3d98b20eb96ddc69f9b180ca0236c2b0de5693f6c78` | ok: true |

---

## 4. preflight 与 launch：本地命令、远端命令与 stdin SHA

### 4.1 本地命令（在 `T5\cl83_4_c2_tools` 下；**均未执行**，各自另批）

```bash
python -B run_c2_v4_1.py preflight "批准 CL v0.83.4 只读预检：preflight"
```

```bash
python -B run_c2_v4_1.py launch "批准 CL v0.83.4 阶段 C：launch"
```

- deploy 无命令：`run_c2_v4_1.py deploy <任何行>` 在 SSH 前拒绝（D-s）。
- 证据写入 `OUT\evidence\<mode>\attempt_NN\`（六个文件，同 v0.83.3）。

### 4.2 远端命令（与 v0.83.1–v0.83.3 相同）

```
ssh -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=15 thsxw@10.4.42.243 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -
```

stdin = `PAYLOAD_B64 = '<载荷>'\n` + `remote_c2_v4_1.py`（`f5b7dc5f…`）。

| 模式 | stdin SHA-256 | 字节 |
|---|---|---:|
| preflight | `cfa5b97a7206000c67ff53c1a24526042a47f56ee5d77ea6bca8ef65b27c9839` | 99,736 |
| launch | `6da702c877ad9228d37b1342de5508c36cc65ea7d085d027c4e76e1f572ed154` | 99,732 |

载荷与 v0.83.3 的差别只有 `bound_count` 169 → 168（`mode` 本来就按模式不同）。旧记录仍按旧 SHA 核验：v0.83.3 记录用新 stdin 核验不通过、用 `6e750e27…` 通过（`test_v0833_record_not_verifiable_with_new_stdin`）。

---

## 5. 测试结果（夹具测试 / 快照演练）

### 5.1 进程扫描 `tests\test_proc_scan.py`：105/105 PASS

文件与 v0.83.3 逐字节相同（`3b3ca7bc…`）；扫描代码未改。v0.83.3 的 105 例期望全部不变。

### 5.2 判据与启动边界 `tests\test_decide_c2_v4_1.py`：9/9 组 PASS

| 组 | 内容与结果 |
|---|---|
| `test_base_all_pass` | 基准观测（168 项服务器绑定 + 出处项）下 35 项判据全部成立 |
| `test_each_criterion_variant` | v0.83.3 的 61 个变体逐个只使指定判据集合失败；35 项判据每项至少失败一次。期望与 v0.83.3 相同 |
| `test_dq_real_config_split` | 真实配置 `b8515647`：全部绑定 169 项、服务器绑定 168 项；`(path, SHA)` 集合**恰等于**全集减去 `(SERIAL_CONFIG_C2_DRAFT.json, 3dd2951a…)`；服务器绑定全为绝对路径；出处项 = `{at: c2.derived_from, path, sha256}` |
| `test_dq_variants` | 10 个变体，每个都**恰好**只使 `bound_files_present_and_equal` 失败（见下表） |
| `test_dq_real_stdout_line21` | 用 v0.83.3 `deploy/attempt_01` 真实 stdout 第 9–26 行重建观测；第 21 行 169 项按拆分去掉出处项（恰去掉 1 项，`exists: false`）→ 35 项全部成立；其余 34 项的 ok 值**和明细**都与第 27 行真实 `preflight_verdict` 逐项相等，四闸门演算也相等；不拆分则仍只有该判据失败（`bad` 与 `non_absolute` 都是该项） |
| `test_launch_boundary` | 见 §5.9 的期望改变；deploy 四例都返回 `(2, 0, 0, 0)`，远端只输出一行 `done`；preflight / launch 六例不变；launch argv 尾部为 `launch <config> b8515647… train-s02-batch-0002 train-s02-batch-0001` |
| `test_pre_deploy` | `decide_pre_deploy`（未改、已不可达）在 deploy 形状载荷上的 7 例照旧 |
| `test_reused_functions_byte_identical` | 取自 v4 的 15 个函数逐字相同 |
| `test_payload_from_bound_evidence` | `bound_count` = `len(provenance_split(CFG)[0])` = 168，`len(bindings(CFG))` = 169 |

`test_dq_variants` 明细（`count` 为观测的服务器绑定数）：

| 变体 | count | `bad` | `non_absolute` | 出处项 |
|---|---:|---|---|---|
| 配置副本 `c2.extra` 再加一项相对路径 `other.json` | 169 | `other.json` | `other.json` | 正常 |
| 同一出处 path/SHA 另放一处（`provenance_copy`） | 169 | 出处文件名 | 出处文件名 | 正常（只移出了 `c2.derived_from` 那一处） |
| `derived_from` 改文件名 | 169 | 新文件名 | 新文件名 | 无，`problems` 写明 |
| `derived_from` 改 SHA | 169 | 出处文件名 | 出处文件名 | 无 |
| `derived_from` 多一个键 | 169 | 出处文件名 | 出处文件名 | 无 |
| 挪到顶层 `derived_from` | 169 | 出处文件名 | 出处文件名 | 无 |
| 挪到 `c2.source` | 169 | 出处文件名 | 出处文件名 | 无 |
| **删除** `c2.derived_from` | 168 | 无 | 无 | 无 → 判据仍不成立 |
| 另一项服务器绑定**缺失** | 168 | 恰该一项 | 无 | 正常 |
| 另一项服务器绑定 **SHA 不符** | 168 | 恰该一项 | 无 | 正常 |

### 5.3 编排 `tests\test_runner_retry.py`：8/8 PASS

| 用例 | 结果 |
|---|---|
| `test_deploy_refused_whatever_the_line` | 7 种行（v0.83.4 形状的 deploy 行及其「第 2 次」、v0.83.3 / v0.83.2 的 deploy 行及「第 2 次」、空行）都 `deploy refused (D-s)`；0 次 SSH；证据根目录为空；消息中没有 history / provenance 问题（真实文件都相符，只有 D-s） |
| `test_deploy_not_in_approvals` | `APPROVALS` 无 deploy；`build_payload('deploy')` 断言拒绝 |
| `test_first_preflight_runs_and_records` | 1 次 SSH；六个证据文件；`PAYLOAD.json` 中 `prior_version_check`（8c8a0d22）、`v0833_history_check`（6e750e27）、`provenance_check`（168）均无问题；`history_state` 为用户原文 |
| `test_launch_one_shot_whatever_the_outcome` | 第 1 次 launch 不论结果（拒绝 / 已启动 / 255 无输出 / 本地超时）之后，launch 再试一律拒绝、0 次 SSH、证据不变；`over_versions_note` =「三个版本合计第 1 次 launch 尝试；v0.83.2、v0.83.3 无 launch 尝试」 |
| `test_preflight_repeats` | 3 次 preflight 均执行；带「第 2 次」的行拒绝 |
| `test_preflight_allowed_after_own_launch_attempt` | **附注 (c)**：launch 尝试后（已启动 / 被拒），preflight 两次均执行，launch 目录不变；launch 再试拒绝 |
| `test_approval_lines_are_v0_83_4` | v0.83.3、v0.83.2 的 preflight / launch 行及「…launch 第 1 次」都拒绝 |
| `test_usage` | 未知模式、缺参数 → usage |

### 5.4 跨版本与出处 `tests\test_cross_version.py`：65/65 PASS

真实 `V832\evidence`（38 项）、`V833\evidence`（61 项）与出处文件在每个用例前后整树哈希一致。

| 组 | 用例数 | 结果 |
|---|---:|---|
| 真实文件：preflight、launch 各 1 次 SSH；deploy 只被 D-s 拒绝 | 1 | PASS |
| 两份真实证据的副本 → 允许 | 1 | PASS |
| v0.83.2 段（与 v0.83.3 的用例相同）：6 个文件改动、6 个缺失、多文件、attempt_01 / deploy / evidence 缺失、attempt_02（空、整份复制）、launch（空、带尝试）、preflight、本地测试目录下的 attempt、名单外文件 → 三种模式都 `refused (v0.83.2 history)`，0 次 SSH，不写证据 | 23 | PASS |
| v0.83.3 段：6 个文件改动、6 个缺失、多文件、attempt_01 / deploy / evidence 缺失、attempt_02（空、整份复制）、deploy 下多文件、launch（空、带尝试）、preflight（空、带尝试）、名单外目录、名单外文件、`wsl/attempt_01`、退出码改 3、`stop_reasons` 加一项、`bad` 改名 → 三种模式都 `refused (v0.83.3 history)`，0 次 SSH，不写证据；名单外条目消息前缀「历史已偏离登记状态」 | 29 | PASS |
| `test_v0833_judge_each_condition`：不经 SHA 绑定，单改一条件：退出码 3 / 4 / None+超时 note、stdin 另值、attempt 2、截断无 done、不可解析行、pre-deploy 未过、deploy 未核验、deployed false、launched true、stop_reasons 两项 / 他项、bad 他项 / 两项、`launch_command`、`driver_started`、多一个 `deploy_failed` 事件 → 各自写明；原样重序列化 → `[]` | 1（19 子例） | PASS |
| `test_v0833_record_not_verifiable_with_new_stdin` | 1 | 旧记录用新 preflight / launch stdin 判定不通过，用 `6e750e27…` 通过 |
| `test_two_judges_not_interchangeable` | 1 | 见 §2.2；v0.83.3 判定与历史函数体中不出现重试闸门名 |
| v0.83.2 判定 AST 逐字相同 / 自身不同时改用 v0.83.2 那份 / 绑定的 v0.83.2 runner 改动 → 拒绝 | 3 | PASS |
| `test_launch_dir_in_any_version_refuses_launch`（v0.83.2、v0.83.3、v0.83.4 各一） | 1 | PASS |
| `test_own_launch_attempt_leaves_preflight_allowed` | 1 | PASS |
| `test_old_lines_refused` | 1 | PASS |
| `test_provenance_file_missing_or_changed_refused`：完全相同的副本 → 放行（对照）；缺失 / SHA 不符 / 改名 → 三种模式都 `refused (provenance)`，0 次 SSH | 1 | PASS |
| `test_provenance_config_variants`：改名、改 SHA、多键、挪位、删除、无 `c2` → `provenance_problems` 写明；另加一项相对路径时 runner 不拒绝（由远端判据拒绝，见 §5.2） | 1 | PASS |

### 5.5 逐函数比较 `tests\test_unchanged_vs_v0833.py`：PASS

见 §1 表。`removed` 为空；`MUST_BE_SAME` 所列 44 项均相同；`poll_c2.py` 逐字节相同；v4 的 15 个函数逐字相同。

### 5.6 真实内核 D-k `tests\wsl_dk_real_kernel.py`：14/14 成立

文件与 v0.83.3 逐字节相同，对新远端脚本（`f5b7dc5f…`）重跑：A（删除后的自有可执行文件）、B（名义 user manager 下的 `(sd-pam)`）、C（root 属主的 `/usr/bin/sleep`）共 14 项全部成立；WSL 仍无本 uid 的 `systemd --user`。树 `/var/tmp/cl833_dk` 已删除。

### 5.7 WSL 演练 `tests\rehearse_c2_tools_wsl.py`：S1、W0–W10 全部 PASS

Ubuntu-22.04、python3.10、uid 1000、真实 `/proc`；树 `/var/tmp/cl834_c2`，用后删除（`wsl_tree_removed: absent`）。夹具配置中 `c2.derived_from` 与真实配置相同。

| 用例 | 结果 |
|---|---|
| W0 v0.83.4 deploy（另一项目作业在运行、尚未部署） | 退出码 2；唯一一行 `done`（deployed false、launched false、reason 含 D-s）；树不变；代码目录不存在；台账无任何请求 |
| S1 用 v0.83.3 远端脚本（`a74baa8d`，只读使用）在夹具上 deploy——夹具搭建，不是 v0.83.4 运行 | 部署前全过、`deploy_verified` ok、14 个文件 0444；退出码 5、未启动；**事件链与服务器上那次完全相同**（28 行）；停止原因 = `bound_files` + 两个 statvfs 闸门；`bound_files` 观测 169 项、`bad` 139 项 = 下表 138 项 + `SERIAL_CONFIG_C2_DRAFT.json`（类别 `non_absolute`）——在夹具上重现了阶段 B 的发现 |
| W2 preflight | 停止原因恰为 `bound_files` + 两个 statvfs 闸门；`bad` **逐项**见下表与附录 C：138 项全部为 `absent_in_fixture`，`non_absolute` 为空；观测数 168 = 载荷 `bound_count`；出处项单独记录、`looked_up_on_server: false`、无问题，`provenance_item` 事件一致，且出处文件名不在 `bound_files` 中；W2 的 `bad` = S1 的 `bad` 减去出处项（集合相等）；树不变；台账只有 `status` |
| W3 另一项目作业 / W4 同 uid 不可读会话 / W5 fd 持有 dev 残留 / W9 名义 user manager 下的 `(sd-pam)` | 在上面三项之外再加三个进程判据停止，同 v0.83.3；`bad` 逐项检查同 W2，均成立；W9 的 `(sd-pam)` 检查项全部成立 |
| W6 launch（真实判据） | 拒绝，未启动；`bad` 逐项检查成立 |
| W7 launch（演练豁免） | 豁免只接受**与逐项清单完全相同**的 `bad`（另加两个 statvfs 闸门，同 v0.83.3）；驱动启动一次、argv 正确、通过自身检查、进入批次 2、在预留前停止 |
| W8 v0.83.4 deploy（已部署的夹具上） | 同 W0：退出码 2、只有 `done`、树不变、无台账请求 |
| W10 两个历史判定作用于真实夹具输出 | v0.83.3 判定作用于 S1：**只**因 `stop_reasons` 与 `bad` 不是登记值而拒绝（2 条；事件链、退出码、部署与核验都与登记相符）；重试闸门作用于 S1：退出码 5 非 3、有写入分支事件；两者作用于 W0 输出都拒绝（退出码 2） |

**`bound_files_present_and_equal` 的 `bad` 逐项原因**（W2；附注 (e)）。`absent_in_fixture` 的含义是：服务器上的真实文件，本地夹具里没有它的副本（`exists: false`），不是内容不同、也不是路径问题。没有其他类别的项。

| 区域（相对 `P`） | 项数 | 内容 | 类别 |
|---|---:|---|---|
| `runtime/task_D_batch6_recovery_v0_5_attempt1` | 100 | 批次 6–20 的样本 h5、`file_list.pkl`、`autobot.result.json`、`dispatch.result.json` 与 scenes 索引三件 | absent_in_fixture |
| `runtime/task_D_train_s02_continuation_v0_27` | 24 | 批次 2–5 的样本 h5、`file_list.pkl`、`autobot.result.json` 与 scenes 索引三件 | absent_in_fixture |
| `code/task_D_batch6_recovery_v0_5` | 9 | `E/` 下 7 个代码文件、`inputs/by_sha/` 下 2 个输入 | absent_in_fixture |
| `data/scenarionet` | 2 | dev 与批次 1 的 `dataset_mapping.pkl` | absent_in_fixture |
| `runtime/task_CL72_h5_serial` | 1 | 批次 8 的 `BATCH_RECEIPT.json` | absent_in_fixture |
| `runtime/task_D_dev_conversion_2026-10-23_v1` | 1 | `lists/dev2915.cbound.json` | absent_in_fixture |
| `runtime/task_D_train_s02_batch_0001_v0_7_attempt2` | 1 | `lists/train-s02-batch-0001.cbound.json` | absent_in_fixture |
| **合计** | **138** | | |

注意：其中 9 项是代码与输入文件，不是数据产物；原因相同，都是夹具没有副本。

### 5.8 回归：CL81 / v4 测试 `tests\run_regression.py`

文件与 v0.83.3 逐字节相同。被测文件前后 SHA 不变。输出 `evidence\regression_current\run_regression.out.json` = `aa40deee…`，与 v0.83.1–v0.83.3 的原输出**逐字节相同**（含 `cl81_test_c2_local` 在 v4.1 预载下返回 1 的那一项，原样记录，非本次引入）。

### 5.9 回归：v0.83.3 的全部测试，原样在新工具上重跑

`tests_v0833\` 下 9 个文件与 `V833\tests\` 逐字节相同（`run_v0833_regression.py` 每次核对）。输出在 `evidence\regression_v0833\`，汇总 `evidence\regression_v0833_SUMMARY.json`。`as_is` 为原样运行；`shim` 为同一文件、只在 runner 模块的 `APPROVALS` 中补一项 v0.83.3 deploy 行，让测试代码能算出它的 deploy 行、建出 deploy 载荷，从而逐例列出结果。补的这一项不打开任何 deploy 路径：`run_mode` 在读授权行之前就按 D-s 拒绝 deploy，远端也在入口拒绝；逐例结果正显示这一点。

| 文件 | as_is | shim | 结论 |
|---|---|---|---|
| `test_proc_scan` | 105/105 PASS | — | 不变 |
| `check_untouched`（v0.83.3 版，按 v0.83.3 开工快照） | ok | — | 不变 |
| `run_regression` | 输出 `aa40deee…` | — | 不变 |
| `wsl_dk_real_kernel` | PASS | — | 不变 |
| `test_decide_c2_v4_1` | 导入时崩溃：`R.build_payload('deploy')` 断言失败（D-s） | 2/6 组 PASS | 见下表 |
| `test_runner_retry` | 2/17 PASS（14 例 `KeyError('deploy')`，1 例授权行断言；D-s、版本号） | 2/17 PASS | 见下表 |
| `test_cross_version` | 5/34 PASS（27 例 `KeyError('deploy')`，2 例因不能建 deploy 载荷或被 D-s 拒绝而断言失败） | 32/34 PASS | 见下表 |
| `test_unchanged_vs_v0832` | FAIL（基线是 v0.83.2） | — | 见下表 |
| `rehearse_c2_tools_wsl` | 建 deploy 载荷时崩溃（D-s） | W9 处崩溃 | 见下表 |

**原测试未过项及替代覆盖**

| 原测试（v0.83.3） | 未过原因 | 依据 | 替代覆盖（v0.83.4） |
|---|---|---|---|
| `test_decide.test_base_all_pass` | 原夹具用 `bindings()` 建 169 项观测，含相对路径、无 `provenance` → 新判据不成立 | D-q（提示 §1(a)：其余任何非绝对路径即不成立） | `test_base_all_pass`（168 项 + 出处项）、`test_dq_real_stdout_line21` |
| `test_decide.test_each_criterion_variant` | 61 个变体中 60 个只多了 `bound_files_present_and_equal` 一项（逐个核对），第 61 个本来就是该判据 | D-q，同上 | 同名测试 61/61 期望与 v0.83.3 相同 |
| `test_decide.test_launch_boundary` | deploy 四例 `(0,0,1)/(3,0,0)/(4,0,0)/(5,0,1)` 变为 `(2,0,0)` | D-s（远端入口拒绝，附注 (b)） | 同名测试：deploy 四例 `(2,0,0,0)`，`deploy()` 0 次调用、只 1 行 `done` |
| `test_decide.test_payload_from_bound_evidence` | `bound_count` 169 → 168 | D-q | 同名测试 |
| `test_runner_retry` 中 15 例（首次 deploy、重试放行、行计数错误、exit 0/4/5/255/超时/无 done/写入事件/不可解析/他 stdin/空尝试目录之后拒绝、混合历史、`test_approval_lines_are_v0_83_3`） | deploy 一律被 D-s 拒绝（shim 下消息即 `deploy refused (D-s)`；两例因无尝试目录而 FileNotFoundError）；授权行为 v0.83.4 | D-s、版本号 | `test_deploy_refused_whatever_the_line`、`test_approval_lines_are_v0_83_4`；重试闸门本身（`gate`、`deploy_attempt_problems`）AST 未改，仍作 v0.83.2 段判定（§5.4） |
| `test_cross_version` as_is 的 29 例 | 用例对三种模式循环、deploy 行取不到（`KeyError`）；`test_old_record_not_verifiable_with_new_stdin_sha` 要求能建 deploy 载荷 | D-s | shim 下 32/34 通过：v0.83.2 段全部拒绝用例在三种模式下都拒绝（deploy 的消息同时含 v0.83.2 history 与 D-s） |
| `test_cross_version.test_real_v0832_evidence_allowed_in_every_mode`、`test_retry_line_of_v0832_not_usable`（shim 下仍未过） | 两例要求 deploy 能运行或以授权行原因拒绝；现以 D-s 拒绝 | D-s | `test_real_histories_and_provenance_allowed`、`test_old_lines_refused` |
| `test_unchanged_vs_v0832` | 比较基线是 v0.83.2，本次改动必然出现在 changed / added 中 | 版本迭代 | `test_unchanged_vs_v0833`（基线 v0.83.3）PASS |
| `rehearse_c2_tools_wsl` | as_is：无 deploy 载荷；shim：W0 / W1 的 deploy 被远端入口拒绝（退出码 2），代码与配置从未写入，此后每次远端观测都在读配置时 `FileNotFoundError`，W9 找不到 final 扫描而崩溃。崩溃发生在原脚本的清理步骤之前，留下的 `/var/tmp/cl833_c2` 已手工删除，确认无残留进程 | D-s | v0.83.4 演练用 v0.83.3 远端脚本搭建已部署状态（S1），W0–W10 全部 PASS（§5.7） |

除上表外没有其他未过项；未过项全部归因于 D-q、D-s 或版本号，没有归因于 D-r 的未过项（D-r 是新增检查，v0.83.3 测试中的真实证据都满足它）。

---

## 6. 局限与阻点（未放宽）

- **L1 历史核验不是实时检查。** 两段历史只证明从"已部署、唯一指定判据未过"继续。服务器当前状态要由另批的 v0.83.4 只读 preflight 重新观测；launch 时再重新观测，不复用 preflight 结论。
- **L2 真实 stdout 重算的范围。** §5.2 的重算用的是 v0.83.3 部署时（2026-10-29 14:40–15:11 UTC）的观测；它只说明新判据在那次观测上的结果，不说明现在。
- **L3 远端保留的 deploy 代码。** `deploy()`、`decide_pre_deploy()`、`payload_files()` 以及 `main()` 末尾 `deployed=mode == 'deploy'`、`5 if mode == 'deploy'` 两处判断，为缩小 diff 原样保留，现在都不可达（入口已返回 2）。
- **L4 拒绝不落盘。** 与 v0.83.3 相同：runner 拒绝时只以 SystemExit 消息说明原因，不建尝试目录、不写证据文件（否则会在本版本 `evidence\` 下产生未登记条目）。"核验结果写入证据"落实在每次实际运行的 `PAYLOAD.json`（`provenance_check`、`prior_version_check`、`v0833_history_check`、`history_state`）。
- **L5 runner 不单独拒绝"其他相对路径"。** 配置是 SHA 绑定的 `b8515647`，本地不能出现另一项相对路径；若出现，由远端判据拒绝并写明（§5.2）。runner 只核出处项本身。
- **L6 WSL 局限不变。** 豁免成立的 `(sd-pam)` 路径仍只在伪 `/proc` 上验证；WSL 没有 `systemd --user`；`bound_files` 与两个 statvfs 闸门在夹具上不可能成立，只能逐项说明（§5.7）。

---

## 7. 未改动核对（`evidence\untouched_check.json`，`ok: true`）

开工时（写任何文件之前）对 8 个目录 356 个文件取全 SHA（`evidence\START_SNAPSHOT.sha256`）。收尾时逐目录比较：文件集合与字节全部相同，无 `__pycache__`。

| 目录 | 文件数 | 与开工快照 |
|---|---:|---|
| `cl75_driver_v4\`（含勘误 `ad8b49f5…`） | 138 | 相同 |
| `cl83_driver_v4_1\`（含配置 `b8515647…`） | 34 | 相同 |
| `cl81_c2_resume\`（含出处文件 `3dd2951a…`） | 13 | 相同 |
| `cl83_1_c2_tools\` | 29 | 相同 |
| `cl83_2_c2_tools\` | 52 | 相同；`evidence\deploy\` 只有 `attempt_01` |
| `cl83_stage_b\` | 4 | 相同 |
| `cl83_3_c2_tools\` | 82 | 相同；`evidence\deploy\` 只有 `attempt_01` |
| `cl83_3_stage_b\` | 4 | 相同 |

另核 26 个绑定 SHA（勘误、配置、出处文件、v0.83.3 三个工具及提示 / 附言 / 报告、阶段 B 四件、v0.83.2 runner、两段历史各 6 个证据文件），全部相符。`T5` 顶层与 `OUT` 下无 `__pycache__`。

---

## 8. 未决项（待裁定 / 另批）

1. **v0.83.4 只读 preflight**：授权行「批准 CL v0.83.4 只读预检：preflight」；stdin `cfa5b97a…`（若绑定文件变化会变）。审阅结果后再决定阶段 C。
2. **阶段 C launch**：授权行「批准 CL v0.83.4 阶段 C：launch」；stdin `6da702c8…`；launch 重新检查全部 35 项判据；一次性（三个版本合计）。
3. 服务器上已部署的代码目录与配置文件保持原样（配置里 `c2.derived_from` 仍在，由新远端脚本按位置移出）；本次无需删除、覆盖或重新部署任何服务器文件。
4. L4：如希望拒绝也落盘，需另行裁定落盘位置（避免产生未登记条目）。

---

## 9. 停止点

本地实现、测试、报告、diff、新 SHA 均已交付。没有 SSH，没有改服务器。按用户指示在此停止。

---

## 附录 C：W2 `bound_files_present_and_equal` 的 `bad` 全部 138 项（均为 `absent_in_fixture`；路径相对 `/var/tmp/cl834_c2/P`）

| # | 路径 | 类别 | 原因 |
|---:|---|---|---|
| 1 | `code/task_D_batch6_recovery_v0_5/E/corrected_target_gate.py` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 2 | `code/task_D_batch6_recovery_v0_5/E/external_approval_contract.py` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 3 | `code/task_D_batch6_recovery_v0_5/E/frozen_sample_expectations.py` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 4 | `code/task_D_batch6_recovery_v0_5/E/ledger_client.py` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 5 | `code/task_D_batch6_recovery_v0_5/E/native_h5_ledger_adapter.py` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 6 | `code/task_D_batch6_recovery_v0_5/E/reservation_semantics_v1.py` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 7 | `code/task_D_batch6_recovery_v0_5/E/run_dynamic_autobot_sample.py` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 8 | `code/task_D_batch6_recovery_v0_5/inputs/by_sha/355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3/train_anchors_stride_02s_cap500.csv.gz` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 9 | `code/task_D_batch6_recovery_v0_5/inputs/by_sha/c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103/autobot_read_config.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 10 | `data/scenarionet/task_D_dev_anchors_2026-10-23_v1/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 11 | `data/scenarionet/train-s02-batch-0001/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 12 | `runtime/task_CL72_h5_serial/train-s02-batch-0008/run-1793119436212479036/BATCH_RECEIPT.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 13 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 14 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 15 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 16 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 17 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 18 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 19 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 20 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 21 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 22 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 23 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 24 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 25 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 26 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 27 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 28 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 29 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 30 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 31 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 32 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 33 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 34 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 35 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 36 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 37 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 38 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 39 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 40 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 41 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 42 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 43 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 44 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 45 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 46 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 47 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 48 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 49 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 50 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 51 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 52 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 53 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 54 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 55 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 56 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 57 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 58 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 59 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 60 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 61 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 62 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 63 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 64 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 65 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 66 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 67 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 68 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 69 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 70 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 71 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 72 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 73 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 74 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 75 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 76 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 77 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 78 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 79 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 80 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 81 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 82 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 83 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 84 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 85 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 86 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 87 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 88 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 89 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 90 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 91 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 92 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 93 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 94 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 95 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 96 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 97 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 98 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 99 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 100 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 101 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 102 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 103 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 104 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 105 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 106 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 107 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 108 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 109 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/dispatch.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 110 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 111 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 112 | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 113 | `runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 114 | `runtime/task_D_train_s02_batch_0001_v0_7_attempt2/lists/train-s02-batch-0001.cbound.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 115 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 116 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 117 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 118 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 119 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 120 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 121 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 122 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 123 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 124 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 125 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 126 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 127 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 128 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 129 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 130 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 131 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 132 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 133 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/autobot.result.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 134 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/autobot_sample/0.h5` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 135 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/autobot_sample/file_list.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 136 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index/conversion_binding.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 137 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index/dataset_mapping.pkl` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |
| 138 | `runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index/scene_manifest.json` | absent_in_fixture | 夹具中没有该真实文件（exists: false） |

---

## 附录 A：三个工具相对 v0.83.3 的 diff 全文（`DIFF_tools_v0833_to_v0834.diff`）

```diff
--- cl83_3_c2_tools/remote_c2_v4_1.py
+++ cl83_4_c2_tools/remote_c2_v4_1.py
@@ -1,4 +1,4 @@
-"""CL v0.83.3 C-2 server side for driver v4.1 (stdin to python -B -I -; the runner prepends PAYLOAD_B64).  One mode per
+"""CL v0.83.4 C-2 server side for driver v4.1 (stdin to python -B -I -; the runner prepends PAYLOAD_B64).  One mode per
 call (PAYLOAD['mode']), one SSH per call.  -B keeps bytecode out of the code dir, -I keeps the user site / environment
 out; no -S: the deployed v4_rules (imported by the driver's load_config / start_problems) needs numpy.
   deploy     pre-deploy criteria (target code dir absent, config file absent, control dir = expected state, payload =
@@ -22,7 +22,14 @@
 the suffix ` (deleted)` (four strings, nothing stripped or matched loosely), and the file the parent is running --
 stat of /proc/<ppid>/exe, following the link -- must be owned by root (new check parent_exe_target_root_owned; a
 failed stat does not hold).  Recorded only: the raw exe string, its form (plain / deleted), st_uid, st_nlink, st_ino,
-st_dev, st_size, st_mode.  ProcFS gains exe_stat()."""
+st_dev, st_size, st_mode.  ProcFS gains exe_stat().
+v0.83.4 (approval note 23:26): D-q -- the one record at the config's c2.derived_from, when it is exactly PROVENANCE
+(that position, that file name, that full SHA, nothing else), is taken out of the server bindings before bindings()
+runs and reported apart as the provenance item (recorded, never looked up here; the runner checks it locally).
+Missing, moved or changed, it is not taken out, and bound_files_present_and_equal does not hold.  Any other binding
+whose path is not absolute is not looked up either and also makes that criterion fail, named.  D-s -- deploy is
+refused at the mode entry (the code and config were deployed by v0.83.3 deploy/attempt_01): nothing observed, nothing
+written; preflight and launch are unchanged."""
 import base64
 import hashlib
 import json
@@ -39,7 +46,10 @@
 FIXED_START, FIXED_THROUGH = 'train-s02-batch-0002', 'train-s02-batch-0001'  # D4: the formal launch arguments
 PLAN = ('train-s02-batch-0002', 'train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001')
 MODES = ('deploy', 'preflight', 'launch')
-TOOL_VERSION = 'cl-v0.83.3'
+TOOL_VERSION = 'cl-v0.83.4'
+# D-q: the provenance record of the config (where the v4.1 config was derived from; only on the local machine)
+PROVENANCE_AT = ('c2', 'derived_from')
+PROVENANCE = {'path': 'SERIAL_CONFIG_C2_DRAFT.json', 'sha256': '3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02'}
 # the system systemd binary (readlink of exe), plain or unlinked since the process started (D-k: exact strings only)
 USER_MANAGER_EXES = ('/usr/lib/systemd/systemd', '/lib/systemd/systemd',
                      '/usr/lib/systemd/systemd (deleted)', '/lib/systemd/systemd (deleted)')
@@ -575,6 +585,20 @@
 
 
 # ---------- new: observation for v4.1 ----------
+def provenance_split(cfg):
+    """D-q: (server bindings, provenance item or None, problems).  Only the record at cfg['c2']['derived_from'] that
+    equals PROVENANCE exactly (both keys, both values, no other key) is the provenance item; it is removed from a
+    shallow copy of the config at that one position and bindings() -- unchanged -- runs on the rest, so a path / SHA
+    pair at any other position, the same one included, stays a server binding.  Otherwise nothing is removed."""
+    c2 = cfg.get(PROVENANCE_AT[0])
+    rec = c2.get(PROVENANCE_AT[1]) if isinstance(c2, dict) else None
+    if rec != PROVENANCE:
+        return bindings(cfg), None, ['%s is %r, not exactly %r' % ('.'.join(PROVENANCE_AT), rec, PROVENANCE)]
+    rest = dict(cfg)
+    rest[PROVENANCE_AT[0]] = {k: v for k, v in c2.items() if k != PROVENANCE_AT[1]}
+    return bindings(rest), {'at': '.'.join(PROVENANCE_AT), **rec}, []
+
+
 def control_state_problems(found, expected):
     """Every expected entry present with the same kind and, where recorded, size / mode / mtime_ns / sha256; nothing
     else present."""
@@ -680,10 +704,14 @@
     emit('product_dirs', products=obs['products'], plan_receipts=obs['plan_receipts'])
 
     t0 = time.time()
-    obs['bound'] = [{**sha_stat(p), 'expected_sha256': s} for p, s in bindings(cfg).items()]
+    server, item, problems = provenance_split(cfg)
+    obs['bound'] = [{**sha_stat(p), 'expected_sha256': s} if p.startswith('/') else
+                    {'path': p, 'non_absolute': True, 'looked_up': False, 'expected_sha256': s} for p, s in server.items()]
+    obs['provenance'] = {'item': item, 'problems': problems, 'looked_up_on_server': False}
     obs['interpreter'] = {'path': cfg['python'], 'exists': os.path.lexists(cfg['python']), 'is_file': os.path.isfile(cfg['python']),
                           'executable': os.access(cfg['python'], os.X_OK), 'realpath': os.path.realpath(cfg['python'])}
     emit('bound_files', files=obs['bound'], interpreter=obs['interpreter'], seconds=round(time.time() - t0, 1))
+    emit('provenance_item', **obs['provenance'])
     obs['unitraj'] = {rel: sha_stat(cfg['unitraj_root'] + '/' + rel) for rel in sorted(set(PAYLOAD['unitraj_bound']) | set(PAYLOAD['unitraj_register_only']))}
     emit('unitraj_root', root=cfg['unitraj_root'], files=obs['unitraj'], bound=PAYLOAD['unitraj_bound'],
          register_only_local_upstream_lf=PAYLOAD['unitraj_register_only'])
@@ -818,7 +846,11 @@
     configured = cfg['external_inflight_bytes']
     check('isolation_fresh_not_above_configured', fresh <= configured, fresh_active_held_reserved_total=fresh, configured=configured)
     badb = [b['path'] for b in obs['bound'] if not (b.get('is_file') and b.get('stable') is True and b.get('sha256') in b['expected_sha256'])]
-    check('bound_files_present_and_equal', not badb and len(obs['bound']) == payload['bound_count'], count=len(obs['bound']), bad=badb)
+    relb = [b['path'] for b in obs['bound'] if not b['path'].startswith('/')]
+    prov = obs.get('provenance') or {}
+    check('bound_files_present_and_equal', not badb and not relb and len(obs['bound']) == payload['bound_count']
+          and prov.get('item') is not None and not prov.get('problems'), count=len(obs['bound']), bad=badb, non_absolute=relb,
+          provenance=prov)
     it = obs['interpreter']
     check('interpreter_present', it['is_file'] and it['executable'], **it)
     check('user_manager_running', obs['loginctl'].get('user_manager') == 'running', user_manager=obs['loginctl'].get('user_manager'))
@@ -908,15 +940,16 @@
 
 
 def main(launcher=None):
-    """One mode.  deploy and preflight never reach the launcher; launch reaches it only when every criterion holds."""
+    """One mode.  deploy is refused at once (D-s); preflight never reaches the launcher; launch reaches it only when
+    every criterion holds."""
     mode = PAYLOAD.get('mode')
     if mode not in MODES:
         emit('done', launched=False, reason='unknown mode %r' % (mode,))
         return 2
-    if mode == 'deploy':
-        rc = deploy()
-        if rc is not None:
-            return rc
+    if mode == 'deploy':  # D-s: nothing observed, nothing written; deploy() is not called
+        emit('done', deployed=False, launched=False, reason='deploy refused: %s never deploys (D-s; deployed by v0.83.3 '
+                                                            'deploy/attempt_01)' % TOOL_VERSION)
+        return 2
     obs, cfg, S, D, shared_budget = observe()
     verdict = decide_c2_v4_1(obs, cfg, S, D, shared_budget, PAYLOAD)
     emit('preflight_verdict', **verdict)
--- cl83_3_c2_tools/run_c2_v4_1.py
+++ cl83_4_c2_tools/run_c2_v4_1.py
@@ -1,4 +1,4 @@
-"""CL v0.83.3 C-2 local runner for driver v4.1: ONE ssh per call, one mode per call.
+"""CL v0.83.4 C-2 local runner for driver v4.1: ONE ssh per call, one mode per call.
 argv: <deploy|preflight|launch> "<approval line>"   (the line must equal approval_line(mode, n); it is written to the
 evidence together with the attempt number n)
 Attempt gates (v0.83.2, approval note 19:50 item 2; every earlier attempt dir is kept, nothing is overwritten):
@@ -17,6 +17,15 @@
 8c8a0d22...  Anything else (a changed or missing file, attempt_02, launch/, preflight/, any other attempt entry)
 refuses.  This version's own attempts are numbered from 1 in its own evidence/; its deploy attempts carry the count
 over both versions (attempt 1 = the 2nd deploy attempt in all); launch is one-shot over both versions.
+v0.83.4 (approval note 23:26): before any SSH, in every mode, in this order -- (D-q) provenance_problems: the local
+file cl81_c2_resume/SERIAL_CONFIG_C2_DRAFT.json exists with SHA 3dd2951a..., the bound config's c2.derived_from is
+exactly that name and SHA, and the remote provenance_split takes exactly that one record out (169 -> 168 server
+bindings, the set equal to the full one minus it); (D-r) the v0.83.2 history exactly as in v0.83.3 (pre-deploy
+refusal, nothing written; old stdin 8c8a0d22...), then v0833_history_problems: cl83_3_c2_tools/evidence holds only
+deploy/attempt_01 (6 files, full SHAs bound) besides its local test evidence, judged by deployed_attempt_problems --
+its own judge "deployed, only the named criterion failed" with the old stdin 6e750e27..., not the deploy-retry gate;
+(D-s) deploy is refused in this version, whatever the line.  Any problem refuses the mode.  launch is one-shot over
+the three versions; preflight stays repeatable, also after a launch attempt of this version.
 Server side: remote_c2_v4_1.py (stdin; python -B -I -, site-packages needed for numpy).  The payload is built only from
 bound local files, each SHA-checked here (see build_payload); deploy adds the file contents.  SSH parameters as in
 v4 stage B / C: -i, BatchMode=yes, StrictHostKeyChecking=yes."""
@@ -37,9 +46,29 @@
 R2 = T5 / 'cl61_h5_contract/stage1r2/code'
 P = '/mnt/disk1/thsxw/unitraj_av2_v1'
 REMOTE_SCRIPT = HERE / 'remote_c2_v4_1.py'
-TOOL_VERSION = 'cl-v0.83.3'
-APPROVALS = {'deploy': '批准 CL v0.83.3 阶段 B：deploy', 'preflight': '批准 CL v0.83.3 只读预检：preflight',
-             'launch': '批准 CL v0.83.3 阶段 C：launch'}
+TOOL_VERSION = 'cl-v0.83.4'
+APPROVALS = {'preflight': '批准 CL v0.83.4 只读预检：preflight', 'launch': '批准 CL v0.83.4 阶段 C：launch'}  # D-s: no deploy
+MODES = ('deploy', 'preflight', 'launch')
+# D-q: the provenance file of the config's c2.derived_from (local only)
+PROVENANCE_FILE = (T5 / 'cl81_c2_resume/SERIAL_CONFIG_C2_DRAFT.json', '3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02')
+# D-r: the v0.83.3 history (read only): deployed and verified, only bound_files_present_and_equal failed
+V833_EV = T5 / 'cl83_3_c2_tools' / 'evidence'
+V833_ATTEMPT = {'PAYLOAD.json': 'ee0df0842aa95a2ea7443a2fa6f98cd2982796dcc7870b2c3cf7ca3c0e840f98',
+                'SSH_EXIT.json': '849a5c234d10e2ffe90c2e9cfabcd32e71226794af247519b8321211a35a6393',
+                'attempt.json': '2905ab9caea8d7796dcc1e7169c324e18e6539c7db8ae2c25c873a1b18e284b7',
+                'stderr.raw': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
+                'stdin.sha256': '7f8843cd7e64ba40d491dcd60987bb3976e7385d66ef36a983fa7a8256288e62',
+                'stdout.jsonl': 'ec552ec81b7a077155474a4548214182690a3042941ac57890e25f9759eb2f27'}
+V833_STDIN_SHA = '6e750e276177bf2b1c30f9bd83ba192324282aaec28cfbfb05927a6948de524e'
+V833_LOCAL = ('local', 'regression', 'regression_current', 'regression_v0831', 'regression_v0832', 'wsl', 'untouched_check.json',
+              'RUN_RC.txt', 'START_SNAPSHOT.sha256')  # local test evidence, not attempts
+V833_EVENTS = ('nvidia_smi', 'identity', 'server_clock', 'process_scan', 'pre_deploy_verdict', 'code_deployed', 'config_written',
+               'deploy_verified', 'nvidia_smi', 'identity', 'server_clock', 'loginctl_before', 'process_scan', 'config_and_dirs',
+               'load_config', 'ledger_status', 'process_scan', 'isolation_ledgers', 'free_bytes', 'product_dirs', 'bound_files',
+               'unitraj_root', 'dev_v1', 'start_problems', 'commit_tokens', 'process_scan', 'preflight_verdict', 'done')
+V833_STOP = ['bound_files_present_and_equal']
+V833_BAD = ['SERIAL_CONFIG_C2_DRAFT.json']
+STATE = '代码与配置已部署并核验，启动预检未通过，C-2 尚未启动'  # the user's wording (approval note 23:26) of the v0.83.3 end state
 # D-l: the v0.83.2 history (read only)
 PRIOR_DIR = T5 / 'cl83_2_c2_tools'
 PRIOR_EV = PRIOR_DIR / 'evidence'
@@ -207,7 +236,7 @@
         'old_held': OLD_HELD, 'old_held_output_root': OLD_HELD_ROOT, 'accepted_token': cfg['acceptance'][0]['token'],
         'acceptance_sha256': ACCEPTANCE_SHA, 'committed_billed': billed,
         'start': 'train-s02-batch-0002', 'through': 'train-s02-batch-0001',
-        'isolation_root': cfg['project_root'] + '/isolation', 'bound_count': len(remote_module()['bindings'](cfg)),
+        'isolation_root': cfg['project_root'] + '/isolation', 'bound_count': len(remote_module()['provenance_split'](cfg)[0]),
         'target_roots': [cfg['project_root'] + '/data/h5', cfg['control_dir'], cfg['code_dir'], v4m['code_dir'], supplement,
                          cfg['project_root'] + '/isolation'],
         'ledger_daemon_argv': daemon_argv, 'watch_names': list(WATCH_NAMES)}
@@ -373,25 +402,156 @@
     return problems, info
 
 
+def binding_pairs(found):
+    """{(path, sha256)} of a bindings() result."""
+    return {(p, s) for p, digests in found.items() for s in digests}
+
+
+def provenance_problems(cfg=None, prov_file=None):
+    """D-q, local, before any SSH: ([] = the config's c2.derived_from is exactly the local provenance file, which exists
+    with its registered SHA, and the remote split takes out that one record and nothing else; info).
+    cfg: the parsed config to check (default: the bound config); prov_file: (path, SHA) (default PROVENANCE_FILE)."""
+    path, want = prov_file or PROVENANCE_FILE
+    try:
+        cfg = json.loads(bound('config')) if cfg is None else cfg
+        ns = remote_module()
+    except (SystemExit, Exception) as exc:
+        return ['config or remote script not usable: %s' % exc], {}
+    c2 = cfg.get('c2')
+    rec = c2.get('derived_from') if isinstance(c2, dict) else None
+    got = sha(path.read_bytes()) if path.is_file() else None
+    reg = {'path': path.name, 'sha256': want}
+    info = {'file': str(path), 'file_sha256': got, 'registered_sha256': want, 'config_c2_derived_from': rec}
+    problems = []
+    if got is None:
+        problems.append('provenance file missing: %s' % path)
+    elif got != want:
+        problems.append('provenance file SHA %s, registered %s' % (got, want))
+    if rec != reg:
+        problems.append('config c2.derived_from is %r, not exactly %r' % (rec, reg))
+    if ns['PROVENANCE'] != reg or ns['PROVENANCE_AT'] != ('c2', 'derived_from'):
+        problems.append('remote PROVENANCE %r at %r differs from the local registration' % (ns['PROVENANCE'], ns['PROVENANCE_AT']))
+    full = ns['bindings'](cfg)
+    server, item, split = ns['provenance_split'](cfg)
+    problems += ['remote provenance_split: %s' % p for p in split]
+    if item is None and not split:
+        problems.append('remote provenance_split gave no provenance item')
+    left = binding_pairs(full) - {(reg['path'], reg['sha256'])}
+    if binding_pairs(server) != left:
+        problems.append('server bindings are not the full bindings minus the provenance record: extra %s, missing %s'
+                        % (sorted(binding_pairs(server) - left), sorted(left - binding_pairs(server))))
+    info.update(item=item, bindings_full=len(full), server_bindings=len(server), looked_up_on_server=False)
+    return problems, info
+
+
+def deployed_attempt_problems(adir, stdin_sha):
+    """D-r: why the v0.83.3 deploy attempt is NOT the registered "deployed and verified, only the named criterion
+    failed" ([] = it is).  Its own judge, not the deploy-retry gate deploy_attempt_problems (exit 3, nothing written)."""
+    missing = [n for n in sorted(V833_ATTEMPT) if not (adir / n).is_file()]
+    if missing:
+        return ['evidence files missing: %s' % missing]
+    problems = []
+    for name in ('attempt.json', 'SSH_EXIT.json'):
+        rec = json.loads((adir / name).read_text(encoding='utf-8'))
+        if rec.get('mode') != 'deploy' or rec.get('attempt') != 1:
+            problems.append('%s: mode %r attempt %r, not deploy 1' % (name, rec.get('mode'), rec.get('attempt')))
+        if rec.get('exit_code') != 5:
+            problems.append('%s: remote exit code %r, not 5' % (name, rec.get('exit_code')))
+        if rec.get('note'):
+            problems.append('%s: note %r' % (name, rec.get('note')))
+        if rec.get('stdin_sha256') != stdin_sha:
+            problems.append('%s: stdin SHA %r, not the old %s' % (name, rec.get('stdin_sha256'), stdin_sha))
+    if (adir / 'stdin.sha256').read_text(encoding='utf-8').strip() != stdin_sha:
+        problems.append('stdin.sha256 is not the old stdin SHA %s' % stdin_sha)
+    rows = strict_jsonl((adir / 'stdout.jsonl').read_bytes())
+    if rows is None:
+        return problems + ['stdout not completely parseable']
+    kinds = [r['kind'] for r in rows]
+    if not rows or kinds[0] != 'nvidia_smi' or kinds[-1] != 'done':
+        problems.append('stdout incomplete: first %r, last %r' % (kinds[:1], kinds[-1:]))
+    if tuple(kinds) != V833_EVENTS:
+        problems.append('event chain differs from the registered one: %s' % kinds)
+    one = lambda kind: next((r for r in rows if r['kind'] == kind), {})  # noqa: E731
+    if one('pre_deploy_verdict').get('all_pass') is not True:
+        problems.append('no pre_deploy_verdict with all_pass true')
+    if one('deploy_verified').get('ok') is not True:
+        problems.append('no deploy_verified with ok true')
+    done = rows[-1] if rows and kinds[-1] == 'done' else {}
+    if done.get('deployed') is not True or done.get('launched') is not False:
+        problems.append('done says deployed=%r launched=%r, not true / false' % (done.get('deployed'), done.get('launched')))
+    pv = one('preflight_verdict')
+    if pv.get('stop_reasons') != V833_STOP:
+        problems.append('preflight_verdict stop_reasons %r, not %r' % (pv.get('stop_reasons'), V833_STOP))
+    bad = ((pv.get('checks') or {}).get(V833_STOP[0]) or {}).get('bad')
+    if bad != V833_BAD:
+        problems.append('%s bad %r, not %r' % (V833_STOP[0], bad, V833_BAD))
+    entered = sorted(set(kinds) & {'launch_command', 'driver_started'})
+    if entered:
+        problems.append('launch events present: %s' % entered)
+    return problems
+
+
+def v0833_history_problems(ev=None):
+    """D-r: ([] = cl83_3_c2_tools/evidence is exactly the registered deploy/attempt_01, judged "deployed, only the named
+    criterion failed", plus local test evidence; info).  Read only; judged with the OLD stdin SHA, never this version's.
+    The check says where this version continues from; it replaces no live check."""
+    ev = ev or V833_EV
+    info = {'evidence': str(ev), 'judge': 'deployed_attempt_problems (not the deploy-retry gate)', 'stdin_sha256': V833_STDIN_SHA,
+            'registered_state': STATE}
+    if not ev.is_dir():
+        return ['历史已偏离登记状态: v0.83.3 evidence dir missing: %s' % ev], info
+    problems = []
+    for name in ('launch', 'preflight'):
+        if (ev / name).exists():
+            problems.append('历史已偏离登记状态: v0.83.3 %s/ exists%s' % (name, ' (launch is one-shot over the three versions)' if name == 'launch' else ''))
+    other = sorted(p.name for p in ev.iterdir() if p.name not in ('deploy', 'launch', 'preflight') + V833_LOCAL)
+    if other:
+        problems.append('历史已偏离登记状态: v0.83.3 evidence has unregistered entries: %s' % other)
+    stray = sorted(p.relative_to(ev).as_posix() for p in ev.rglob('attempt_*') if p.relative_to(ev).as_posix() != 'deploy/attempt_01')
+    if stray:
+        problems.append('历史已偏离登记状态: v0.83.3 attempt entries other than deploy/attempt_01: %s' % stray)
+    a = ev / 'deploy' / 'attempt_01'
+    if not a.is_dir():
+        return problems + ['历史已偏离登记状态: v0.83.3 deploy/attempt_01 missing'], info
+    names = sorted(p.name for p in (ev / 'deploy').iterdir())
+    if names != ['attempt_01']:
+        problems.append('历史已偏离登记状态: v0.83.3 deploy/ holds %s, not exactly [attempt_01]' % names)
+    files = sorted(p.name for p in a.iterdir())
+    if files != sorted(V833_ATTEMPT):
+        problems.append('历史已偏离登记状态: v0.83.3 deploy/attempt_01 holds %s, not exactly the 6 registered files' % files)
+    for name, want in sorted(V833_ATTEMPT.items()):
+        got = sha((a / name).read_bytes()) if (a / name).is_file() else None
+        if got != want:
+            problems.append('v0.83.3 deploy/attempt_01/%s SHA %s, registered %s' % (name, got, want))
+    try:
+        problems += ['v0.83.3 deploy/attempt_01: %s' % p for p in deployed_attempt_problems(a, V833_STDIN_SHA)]
+    except Exception as exc:
+        problems.append('v0.83.3 deploy/attempt_01 not judgeable: %r' % exc)
+    return problems, info
+
+
 def across_versions(mode, n):
-    """D-l: the attempt counted over v0.83.2 and v0.83.3 (v0.83.2: one deploy attempt, refused before deploying)."""
-    if mode == 'deploy':
-        note = ('总第 2 次 deploy 尝试；前次为 v0.83.2 attempt_01，部署前拒绝' if n == 1 else
-                '总第 %d 次 deploy 尝试；前次为 v0.83.2 attempt_01（部署前拒绝）与 v0.83.3 attempt_01..%02d' % (n + 1, n - 1))
-        return {'deploy_attempt_over_versions': n + 1, 'over_versions_note': note}
+    """D-r / D-s: the state this version continues from (as registered by the history check, not a live check) and the
+    launch attempt counted over v0.83.2, v0.83.3 and v0.83.4 (neither earlier version has one)."""
+    out = {'history_state': 'v0.83.3 deploy/attempt_01（总第 2 次 deploy）登记状态：%s；历史核验不代替实时检查' % STATE}
     if mode == 'launch':
-        return {'launch_attempt_over_versions': n, 'over_versions_note': '两个版本合计第 %d 次 launch 尝试；v0.83.2 无 launch 尝试' % n}
-    return {}
+        out.update(launch_attempt_over_versions=n, over_versions_note='三个版本合计第 %d 次 launch 尝试；v0.83.2、v0.83.3 无 launch 尝试' % n)
+    return out
 
 
-def run_mode(argv, ssh=None, ev_root=None, prior_ev=None):
-    """One call: the v0.83.2 history, the gate, then one SSH (injectable for tests), then every evidence file."""
-    if len(argv) != 3 or argv[1] not in APPROVALS:
+def run_mode(argv, ssh=None, ev_root=None, prior_ev=None, v833_ev=None, prov_file=None):
+    """One call: the provenance, the v0.83.2 and v0.83.3 histories, D-s, the gate, then one SSH (injectable for tests),
+    then every evidence file."""
+    if len(argv) != 3 or argv[1] not in MODES:
         raise SystemExit('usage: run_c2_v4_1.py <mode> "<approval line>"; modes: %s' % sorted(APPROVALS))
     mode, approval = argv[1], argv[2]
+    prov, prov_info = provenance_problems(prov_file=prov_file)
     prior, prior_info = prior_version_problems(prior_ev)
-    if prior:
-        raise SystemExit('%s refused (v0.83.2 history): %s' % (mode, json.dumps(prior, ensure_ascii=False)))
+    v833, v833_info = v0833_history_problems(v833_ev)
+    ds = ['deploy is not allowed in %s: code and config were deployed by v0.83.3 deploy/attempt_01' % TOOL_VERSION] if mode == 'deploy' else []
+    refused = [(label, p) for label, p in (('provenance', prov), ('v0.83.2 history', prior), ('v0.83.3 history', v833), ('D-s', ds)) if p]
+    if refused:
+        raise SystemExit('; '.join('%s refused (%s): %s' % (mode, label, json.dumps(p, ensure_ascii=False)) for label, p in refused))
     ev = (ev_root or HERE / 'evidence') / mode
     ev.mkdir(parents=True, exist_ok=True)
     payload = build_payload(mode)
@@ -407,7 +567,9 @@
     (adir / 'PAYLOAD.json').write_text(json.dumps({**summary_payload(payload), 'remote_script_sha256': sha(REMOTE_SCRIPT.read_bytes()),
                                                    'runner_sha256': sha(Path(__file__).read_bytes()), 'tool_version': TOOL_VERSION,
                                                    'approval_line': approval, 'attempt': n, **across_versions(mode, n),
-                                                   'prior_version_check': {'problems': prior, **prior_info}},
+                                                   'prior_version_check': {'problems': prior, **prior_info},
+                                                   'v0833_history_check': {'problems': v833, **v833_info},
+                                                   'provenance_check': {'problems': prov, **prov_info}},
                                                   indent=1, sort_keys=True, ensure_ascii=False), encoding='utf-8')
     start = datetime.datetime.now(datetime.timezone.utc)
     try:
```

## 附录 B：测试相对 v0.83.3 的 diff 全文（`DIFF_tests_v0833_to_v0834.diff`）

`test_proc_scan.py`、`wsl_dk_real_kernel.py`、`run_regression.py` 与 v0.83.3 逐字节相同，不列。`test_unchanged_vs_v0833.py` 对照 `test_unchanged_vs_v0832.py`；`run_v0833_regression.py` 为新文件。

```diff
--- cl83_3_c2_tools/tests/test_decide_c2_v4_1.py
+++ cl83_4_c2_tools/tests/test_decide_c2_v4_1.py
@@ -1,4 +1,20 @@
-"""CL v0.83.3 (derived from tests_v0832/test_decide_c2_v4_1.py, kept unchanged; no changed expectation): three D-k
+"""CL v0.83.4 (derived from tests_v0833/test_decide_c2_v4_1.py, kept unchanged): D-q and D-s.
+  * base observation: obs['bound'] / obs['provenance'] built as observe() builds them, from provenance_split (168
+    server bindings + the provenance item), instead of bindings() (169);
+  * test_dq_real_config_split: on the real config b8515647 the server bindings' (path, SHA) set is exactly the full
+    set minus the one provenance pair (set equality, not only 168), every server path absolute, the item not among them;
+  * test_dq_variants: each of -- another relative path / SHA pair in a config copy, the same provenance pair also at
+    another position, derived_from with another name / another SHA / an extra key, the record moved elsewhere, the
+    record deleted, another server binding missing, another server binding with another SHA -- makes exactly
+    bound_files_present_and_equal fail;
+  * test_dq_real_stdout_line21: the 35 criteria recomputed on the REAL v0.83.3 deploy/attempt_01 observation (stdout
+    lines 9-26, line 21 = the 169 bound_files): with the provenance entry taken out by the split, all 35 hold and the
+    other 34 are the same as in the real preflight_verdict (line 27); left in, only that criterion fails, as on the
+    server;
+  * test_launch_boundary: the four deploy cases change (D-s): deploy now returns 2 at once, deploy() and observe()
+    are never called, the launcher never; the remote emits only `done` (deployed false).  The pre-deploy criteria
+    (decide_pre_deploy, unchanged and no longer reachable) keep their test on a deploy-shaped payload.
+CL v0.83.3 (derived from tests_v0832/test_decide_c2_v4_1.py, kept unchanged; no changed expectation): three D-k
 variants added -- the stage B server form (parent exe `... (deleted)`, running file root-owned: all criteria hold),
 the same with a running file not owned by root, and a suffix variant (both: the two process criteria fail).
 CL v0.83.2 (derived from tests_v0831/test_decide_c2_v4_1.py, kept unchanged): the `(sd-pam)` variant of v0.83.1
@@ -39,7 +55,7 @@
 spec.loader.exec_module(S)
 NS = R.remote_module()
 PAY = R.build_payload('preflight')
-PAY_DEPLOY = R.build_payload('deploy')
+PAY_DEPLOY = dict(R.build_payload('preflight', with_files=True), mode='deploy')  # v0.83.4: no deploy payload (D-s)
 CFG_RAW = R.bound('config')
 CFG = json.loads(CFG_RAW)
 POLL20 = json.loads((V4 / r'stage_c\evidence\polls\poll_020.json').read_bytes())
@@ -76,7 +92,22 @@
     return TPS.run(TPS.baseline())
 
 
-def base_obs():
+def bound_obs(cfg, missing=(), other_sha=()):
+    """obs['bound'] and obs['provenance'] as observe() builds them (v0.83.4): every absolute server binding present with
+    its SHA unless named in missing / other_sha; non-absolute ones not looked up."""
+    server, item, problems = NS['provenance_split'](cfg)
+    bound = []
+    for p, s in server.items():
+        if not p.startswith('/'):
+            bound.append({'path': p, 'non_absolute': True, 'looked_up': False, 'expected_sha256': s})
+        elif p in missing:
+            bound.append({'path': p, 'exists': False, 'is_file': False, 'is_symlink': False, 'expected_sha256': s})
+        else:
+            bound.append({'path': p, 'is_file': True, 'stable': True, 'sha256': '0' * 64 if p in other_sha else s[0], 'expected_sha256': s})
+    return bound, {'item': item, 'problems': problems, 'looked_up_on_server': False}
+
+
+def base_obs(cfg=None):
     NS['PAYLOAD'] = PAY
     f = lambda s: {'kind': 'f', 'mode': '0o100444', 'sha256': s}
     code = {**{n: f(s) for n, s in PAY['code_files'].items()}, **{r: f(s) for r, s in PAY['ruling_files'].items()},
@@ -97,7 +128,7 @@
         'isolation': [{'path': 'a', 'open': 'mode=ro&immutable=1', 'active_held_reserved_sum': FRESH, 'stat_before': {'': [1]}, 'stat_after': {'': [1]}}],
         'free': FREE, 'products': {b: {'output_root': 'x', 'exists': False} for b in NS['PLAN']},
         'plan_receipts': {b: [] for b in NS['PLAN']},
-        'bound': [{'path': p, 'is_file': True, 'stable': True, 'sha256': s[0], 'expected_sha256': s} for p, s in NS['bindings'](CFG).items()],
+        'bound': bound_obs(cfg or CFG)[0], 'provenance': bound_obs(cfg or CFG)[1],
         'interpreter': {'is_file': True, 'executable': True},
         'unitraj': {r: {'is_file': True, 'stable': True, 'sha256': s} for r, s in {**PAY['unitraj_bound'], **PAY['unitraj_register_only']}.items()},
         'dev': {'failure_receipt': {'is_file': True, 'stable': True, 'sha256': dev['failure_receipt_sha256'],
@@ -311,18 +342,27 @@
         self.calls.append((cfg, obs))
 
 
+EMITTED = []
+
+
 def run_main(mode, obs, payload_edit=None, deploy_rc=None, decide_stub=None):
+    """(return code, launcher calls, observe calls, deploy calls); the emitted rows go to EMITTED."""
     payload = copy.deepcopy(PAY_DEPLOY if mode == 'deploy' else PAY)
     payload['mode'] = mode
     if payload_edit:
         payload_edit(payload)
     saved = {k: NS[k] for k in ('observe', 'deploy', 'decide_c2_v4_1', 'emit')}
-    seen = {'observe': 0}
+    seen = {'observe': 0, 'deploy': 0}
+    del EMITTED[:]
 
     def observe():
         seen['observe'] += 1
         return obs, CFG, S, D, shared_budget
-    NS.update(PAYLOAD=payload, observe=observe, deploy=lambda: deploy_rc, emit=lambda kind, **kw: None)
+
+    def deploy():
+        seen['deploy'] += 1
+        return deploy_rc
+    NS.update(PAYLOAD=payload, observe=observe, deploy=deploy, emit=lambda kind, **kw: EMITTED.append((kind, kw)))
     if decide_stub:
         NS['decide_c2_v4_1'] = decide_stub
     launcher = Counter()
@@ -330,30 +370,39 @@
         rc = NS['main'](launcher=launcher)
     finally:
         NS.update(saved)
-    return rc, len(launcher.calls), seen['observe']
+    return rc, len(launcher.calls), seen['observe'], seen['deploy']
 
 
 def test_launch_boundary():
     ok_obs, bad_obs = base_obs(), base_obs()
     bad_obs['control_listing']['stray.log'] = {'kind': 'f'}
     all_pass = lambda *a, **k: {'all_pass': True, 'stop_reasons': [], 'checks': {}}
+    deploy_emits = {}
+
+    def deploy_case(name, **kw):
+        got = run_main('deploy', **kw)
+        deploy_emits[name] = [(k, e.get('deployed'), e.get('launched'), e.get('reason')) for k, e in EMITTED]
+        return got
     cases = {
-        'deploy_all_pass_never_launches': (run_main('deploy', ok_obs), (0, 0, 1)),
-        'deploy_refused_before_writing_no_observe_no_launch': (run_main('deploy', ok_obs, deploy_rc=3), (3, 0, 0)),
-        'deploy_write_failed_no_launch': (run_main('deploy', ok_obs, deploy_rc=4), (4, 0, 0)),
-        'deploy_post_criteria_fail_no_launch': (run_main('deploy', bad_obs), (5, 0, 1)),
-        'preflight_all_pass_never_launches': (run_main('preflight', ok_obs), (0, 0, 1)),
-        'preflight_fail_no_launch': (run_main('preflight', bad_obs), (3, 0, 1)),
-        'launch_one_criterion_fails_zero_calls': (run_main('launch', bad_obs), (3, 0, 1)),
-        'launch_all_pass_exactly_one_call': (run_main('launch', ok_obs), (0, 1, 1)),
+        # CHANGED (D-s): v0.83.3 expected (0, 0, 1), (3, 0, 0), (4, 0, 0), (5, 0, 1) -- deploy() ran, then the criteria
+        'deploy_all_pass_refused_at_entry': (deploy_case('a', obs=ok_obs), (2, 0, 0, 0)),
+        'deploy_pre_deploy_refusal_stub_refused_at_entry': (deploy_case('b', obs=ok_obs, deploy_rc=3), (2, 0, 0, 0)),
+        'deploy_write_failed_stub_refused_at_entry': (deploy_case('c', obs=ok_obs, deploy_rc=4), (2, 0, 0, 0)),
+        'deploy_post_criteria_fail_refused_at_entry': (deploy_case('d', obs=bad_obs), (2, 0, 0, 0)),
+        'preflight_all_pass_never_launches': (run_main('preflight', ok_obs), (0, 0, 1, 0)),
+        'preflight_fail_no_launch': (run_main('preflight', bad_obs), (3, 0, 1, 0)),
+        'launch_one_criterion_fails_zero_calls': (run_main('launch', bad_obs), (3, 0, 1, 0)),
+        'launch_all_pass_exactly_one_call': (run_main('launch', ok_obs), (0, 1, 1, 0)),
         'launch_through_0005_even_if_verdict_stubbed_pass': (run_main('launch', ok_obs, payload_edit=lambda p: p.update(through='train-s02-batch-0005'),
-                                                                      decide_stub=all_pass), (3, 0, 1)),
-        'unknown_mode': (run_main('run', ok_obs), (2, 0, 0)),
+                                                                      decide_stub=all_pass), (3, 0, 1, 0)),
+        'unknown_mode': (run_main('run', ok_obs), (2, 0, 0, 0)),
     }
     bad = {k: {'got': got, 'want': want} for k, (got, want) in cases.items() if got != want}
     assert not bad, bad
+    for name, em in deploy_emits.items():  # D-s: the remote entry emits only `done`, deployed false, never launched
+        assert len(em) == 1 and em[0][:3] == ('done', False, False) and 'D-s' in em[0][3], (name, em)
     # the real launch(): the argv handed to run() ends exactly with launch <config> <sha> 0002 0001
-    tmp = Path(tempfile.mkdtemp(prefix='cl831_launch_'))
+    tmp = Path(tempfile.mkdtemp(prefix='cl834_launch_'))
     captured = []
 
     def fake_run(cmd, timeout=120):
@@ -372,7 +421,7 @@
     argv = captured[0]
     assert argv == [CFG['python'], '-B', '-I', PAY['code_dir'] + '/serial_driver.py' if False else __import__('os').path.join(PAY['code_dir'], 'serial_driver.py'),
                     'launch', obs['config']['path'], obs['config']['sha256'], 'train-s02-batch-0002', 'train-s02-batch-0001'], argv
-    return {'cases': {k: got for k, (got, want) in cases.items()}, 'launch_argv_tail': argv[4:]}
+    return {'cases': {k: got for k, (got, want) in cases.items()}, 'deploy_emitted': deploy_emits['a'], 'launch_argv_tail': argv[4:]}
 
 
 REUSE = {'remote_stage_c.py': (V4 / 'stage_c/remote_stage_c.py', '4cebace281e84b35182b70fb6e559d810be1b4f312476de8811624ae625e12bf',
@@ -401,13 +450,129 @@
 def test_payload_from_bound_evidence():
     exp, source = R.control_expected(CFG)
     assert len(exp) == 155 and sum('sha256' in v for v in exp.values()) == 41
-    assert PAY['bound_count'] == len(NS['bindings'](CFG)) and PAY['config_sha256'] == R.B['config'][1]
+    assert PAY['bound_count'] == len(NS['provenance_split'](CFG)[0]) == 168 and len(NS['bindings'](CFG)) == 169  # v0.83.4 (D-q)
+    assert PAY['config_sha256'] == R.B['config'][1]
     assert set(PAY['committed_billed']) == {'train-s02-batch-%04d' % n for n in [6, 7] + list(range(9, 21))}
     return {'control_expected_entries': len(exp), 'with_sha256': 41, 'bound_count': PAY['bound_count'],
             'ledger_daemon_argv': PAY['ledger_daemon_argv'], 'unitraj_register_only': PAY['unitraj_register_only'],
             'sources': sorted(set(source.values()))}
 
 
+# ---------- v0.83.4: D-q ----------
+PROV = ('SERIAL_CONFIG_C2_DRAFT.json', '3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02')
+REAL_V833 = (T5 / 'cl83_3_c2_tools/evidence/deploy/attempt_01/stdout.jsonl', 'ec552ec81b7a077155474a4548214182690a3042941ac57890e25f9759eb2f27')
+
+
+def test_dq_real_config_split():
+    full = NS['bindings'](CFG)
+    server, item, problems = NS['provenance_split'](CFG)
+    pairs = R.binding_pairs
+    assert problems == [] and item == {'at': 'c2.derived_from', 'path': PROV[0], 'sha256': PROV[1]}
+    assert pairs(server) == pairs(full) - {PROV} and PROV in pairs(full) and PROV not in pairs(server)
+    assert len(full) == 169 and len(server) == 168 and set(full) - set(server) == {PROV[0]}
+    assert all(p.startswith('/') for p in server) and [p for p in full if not p.startswith('/')] == [PROV[0]]
+    assert server == {p: s for p, s in full.items() if p != PROV[0]}
+    return {'full': len(full), 'server': len(server), 'item': item, 'removed_pairs': sorted(pairs(full) - pairs(server))}
+
+
+def test_dq_variants():
+    """config copy mutation / observation mutation -> exactly bound_files_present_and_equal fails."""
+    a_path = sorted(p for p in NS['bindings'](CFG) if p.startswith('/'))[0]
+    b_path = sorted(p for p in NS['bindings'](CFG) if p.startswith('/'))[-1]
+
+    def drop(c):
+        c['c2'].pop('derived_from')
+    cases = {
+        'extra_relative_pair_elsewhere': (lambda c: c['c2'].update(extra={'path': 'other.json', 'sha256': '1' * 64}), {}, ['other.json']),
+        'same_provenance_pair_also_elsewhere': (lambda c: c.update(provenance_copy={'path': PROV[0], 'sha256': PROV[1]}), {}, [PROV[0]]),
+        'derived_from_other_name': (lambda c: c['c2']['derived_from'].update(path='SERIAL_CONFIG_C2_DRAFT_v2.json'), {}, ['SERIAL_CONFIG_C2_DRAFT_v2.json']),
+        'derived_from_other_sha': (lambda c: c['c2']['derived_from'].update(sha256='2' * 64), {}, [PROV[0]]),
+        'derived_from_extra_key': (lambda c: c['c2']['derived_from'].update(note='x'), {}, [PROV[0]]),
+        'derived_from_moved_to_top_level': (lambda c: (c.update(derived_from=c['c2']['derived_from']), drop(c)), {}, [PROV[0]]),
+        'derived_from_moved_within_c2': (lambda c: (c['c2'].update(source=c['c2']['derived_from']), drop(c)), {}, [PROV[0]]),
+        'derived_from_deleted': (drop, {}, []),
+        'other_server_binding_missing': (lambda c: None, {'missing': (a_path,)}, []),
+        'other_server_binding_sha_differs': (lambda c: None, {'other_sha': (b_path,)}, []),
+    }
+    out = {}
+    for name, (mutate, obs_kw, rel) in cases.items():
+        c = copy.deepcopy(CFG)
+        mutate(c)
+        o = base_obs(c)
+        o['bound'], o['provenance'] = bound_obs(c, **obs_kw)
+        r = decide(o, c)
+        chk = r['checks']['bound_files_present_and_equal']
+        assert set(r['stop_reasons']) == {'bound_files_present_and_equal'}, (name, r['stop_reasons'])
+        assert chk['non_absolute'] == rel, (name, chk['non_absolute'])
+        if name in ('derived_from_deleted', 'derived_from_other_name', 'derived_from_other_sha', 'derived_from_extra_key') or name.startswith('derived_from_moved'):
+            assert chk['provenance']['item'] is None and chk['provenance']['problems'], name
+        else:
+            assert chk['provenance']['item'] is not None, name
+        if name == 'derived_from_deleted':
+            assert chk['count'] == PAY['bound_count'] == 168 and chk['bad'] == [] and chk['non_absolute'] == [], chk
+        if name.startswith('other_server_binding'):
+            assert chk['bad'] == [obs_kw.get('missing', obs_kw.get('other_sha'))[0]], chk['bad']
+        out[name] = {'stop_reasons': r['stop_reasons'], 'count': chk['count'], 'bad': chk['bad'], 'non_absolute': chk['non_absolute'],
+                     'provenance_problems': chk['provenance']['problems']}
+    return out
+
+
+def real_v833_obs():
+    """The observation of the real v0.83.3 deploy/attempt_01 (stdout rows 9-26), shaped as observe() returns it."""
+    raw = REAL_V833[0].read_bytes()
+    assert sha(raw) == REAL_V833[1]
+    rows = R.strict_jsonl(raw)
+    post = rows[8:]
+    one = lambda kind: {k: v for k, v in next(r for r in post if r['kind'] == kind).items() if k not in ('kind', 't_ns')}  # noqa: E731
+    scans = {r['label']: r for r in post if r['kind'] == 'process_scan'}
+    cd, lc, ls, il, pd, bf, dv = (one(k) for k in ('config_and_dirs', 'load_config', 'ledger_status', 'isolation_ledgers', 'product_dirs',
+                                                    'bound_files', 'dev_v1'))
+    obs = {'mode': 'deploy', 'nvidia_smi': one('nvidia_smi'), 'user': one('identity')['user'], 'loginctl': one('loginctl_before'),
+           'scans': {k: scans[k] for k in ('early', 'isolation', 'final')}, 'config': cd['config'], 'code_listing': cd['code_listing'],
+           'v4_code_listing': cd['v4_code_listing'], 'control_listing': cd['control_listing'],
+           'supplement_code_listing': cd['supplement_code_listing'], 'driver': lc['driver'], 'load_config': lc['result'],
+           'idx0': S.ORDER.index(B2), 'status_ok': ls['ok'], 'status': ls['status'], 'isolation_files': il['files'], 'isolation': il['ledgers'],
+           'free': one('free_bytes')['f_bavail_x_f_frsize'], 'products': pd['products'], 'plan_receipts': pd['plan_receipts'],
+           'bound': bf['files'], 'interpreter': bf['interpreter'], 'unitraj': one('unitraj_root')['files'],
+           'dev': {k: dv[k] for k in ('failure_receipt', 'measured_residual', 'acceptance_record_path', 'acceptance_record_present')},
+           'start_problems': one('start_problems')['problems'], 'commit_tokens': one('commit_tokens')['per_batch']}
+    if ls.get('error') is not None:
+        obs['status_error'] = ls['error']
+    verdict = next(r for r in rows if r['kind'] == 'preflight_verdict')
+    assert rows.index(next(r for r in rows if r['kind'] == 'bound_files')) == 20  # line 21
+    return obs, verdict
+
+
+def norm(x):
+    return json.loads(json.dumps(x, sort_keys=True, default=str))
+
+
+def test_dq_real_stdout_line21():
+    obs, real = real_v833_obs()
+    assert len(obs['bound']) == 169 and real['stop_reasons'] == ['bound_files_present_and_equal']
+    server = NS['provenance_split'](CFG)[0]
+    taken = [b for b in obs['bound'] if b['path'] not in server]
+    assert [(b['path'], b['expected_sha256']) for b in taken] == [(PROV[0], [PROV[1]])] and taken[0]['exists'] is False
+    kept = copy.deepcopy(obs)
+    kept['bound'] = [b for b in obs['bound'] if b['path'] in server]
+    kept['provenance'] = {'item': NS['provenance_split'](CFG)[1], 'problems': [], 'looked_up_on_server': False}
+    assert sorted(b['path'] for b in kept['bound']) == sorted(server) and all(b['expected_sha256'] == server[b['path']] for b in kept['bound'])
+    r = decide(kept)
+    others = [k for k in real['checks'] if k != 'bound_files_present_and_equal']
+    assert len(r['checks']) == len(real['checks']) == 35 and set(r['checks']) == set(real['checks'])  # emitted with sort_keys
+    assert r['all_pass'] and r['stop_reasons'] == [], r['stop_reasons']
+    assert all(r['checks'][k]['ok'] == real['checks'][k]['ok'] for k in others)
+    detail_equal = {k: norm(r['checks'][k]) == norm(real['checks'][k]) for k in others}
+    assert all(detail_equal.values()), sorted(k for k, v in detail_equal.items() if not v)
+    assert norm(r['four_gate_dry_run']) == norm(real['four_gate_dry_run'])
+    left = decide(obs)  # unsplit, as v0.83.3 observed it: only the same criterion fails, the record named twice
+    lb = left['checks']['bound_files_present_and_equal']
+    assert left['stop_reasons'] == ['bound_files_present_and_equal'] and lb['bad'] == [PROV[0]] and lb['non_absolute'] == [PROV[0]]
+    return {'bound_recomputed': r['checks']['bound_files_present_and_equal'], 'other_34_ok_and_detail_equal_to_real': len(others),
+            'unsplit_observation': {'stop_reasons': left['stop_reasons'], 'bad': lb['bad'], 'non_absolute': lb['non_absolute'],
+                                    'count': lb['count'], 'provenance': lb['provenance']}}
+
+
 def main():
     for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
         record(fn.__name__, fn)
--- cl83_3_c2_tools/tests/test_runner_retry.py
+++ cl83_4_c2_tools/tests/test_runner_retry.py
@@ -1,17 +1,19 @@
-"""CL v0.83.3 (derived from tests_v0832/test_runner_retry.py, kept unchanged): the same 17 cases on the v0.83.3
-runner, its gate unchanged; changed only where prompt §1(b)/(c) changes the result: the version and approval lines
-are v0.83.3 (test_approval_lines_are_v0_83_3, also refusing the v0.83.2 lines), and the first deploy records the
-count over both versions (总第 2 次).  The v0.83.2 history check runs on every call against the real
-cl83_2_c2_tools/evidence (read only); its own cases are tests/test_cross_version.py.
-CL v0.83.2: local tests of the attempt gates of run_c2_v4_1.run_mode (prompt §1(b), approval note item 2).
-The SSH call is replaced by a fake that returns canned remote outputs (rows shaped like remote_c2_v4_1's), each in a
-fresh temporary evidence root; the real payload / stdin are built every call.  Checked: when a deploy retry is
-allowed (every earlier attempt: exit exactly 3, complete output, pre-deploy refusal, deployed=false, no write-branch
-event, same stdin), that every other earlier outcome refuses (exit 0 / 4 / 5 / 255 without output / local timeout /
-missing `done` / a write event / unparseable output / other stdin / an attempt dir without evidence), that the line
-must carry the right count, that launch stays one-shot whatever the earlier outcome, that preflight repeats, and that
-earlier evidence is never changed.  夹具测试 only."""
+"""CL v0.83.4 (derived from tests_v0833/test_runner_retry.py, kept unchanged): the attempt gates of run_c2_v4_1.run_mode
+under D-s.  Changed only where prompt §1(c)/(d) and approval note item 3 change the result:
+  * deploy: refused in this version whatever the line (the v0.83.3 line, its retry line `第 n 次`, a v0.83.4-shaped
+    line, the v0.83.2 lines), before any SSH, nothing written -- this replaces the v0.83.3 cases that ran deploy
+    (first deploy, retry after a pre-deploy refusal, wrong count, refusal after exit 0 / 4 / 5 / 255 / timeout /
+    missing done / write event / unparseable output / other stdin / an empty attempt dir, mixed history); the gate
+    those cases exercised (gate, deploy_attempt_problems) is unchanged and is still the v0.83.2 judge, see
+    test_cross_version.py and test_unchanged_vs_v0833.py;
+  * the version and the lines are v0.83.4; the v0.83.2 and v0.83.3 lines refuse;
+  * launch is one-shot whatever the outcome (unchanged), and counts over the three versions;
+  * preflight repeats (unchanged) and stays allowed after a launch attempt of this version (reviewer note (c)).
+The provenance and both histories are checked on every call against the real local files (read only); their own
+cases are tests/test_cross_version.py.  The SSH call is a fake returning canned remote outputs; 夹具测试 only."""
+import contextlib
 import hashlib
+import io
 import json
 import shutil
 import subprocess
@@ -26,35 +28,23 @@
 sys.path.insert(0, str(TOOLS))
 import run_c2_v4_1 as R  # noqa: E402
 
-LINE = {m: R.APPROVALS[m] for m in R.APPROVALS}
+LINE = dict(R.APPROVALS)
 
 
 def rows_bytes(*rows):
     return (''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows)).encode('utf-8')
 
 
-HEAD = [{'kind': 'nvidia_smi', 'returncode': 0}, {'kind': 'identity', 'tool_version': R.TOOL_VERSION}, {'kind': 'server_clock'},
-        {'kind': 'process_scan', 'label': 'pre_deploy', 'ok': False}]
+HEAD = [{'kind': 'nvidia_smi', 'returncode': 0}, {'kind': 'identity', 'tool_version': R.TOOL_VERSION}, {'kind': 'server_clock'}]
 OUT = {
-    'refused': (3, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': False, 'stop_reasons': ['processes_no_other_job_reference_or_unreadable']},
-                              {'kind': 'done', 'deployed': False, 'launched': False, 'reason': 'pre-deploy criteria'})),
-    'deployed_ok': (0, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'code_deployed'},
-                                  {'kind': 'config_written'}, {'kind': 'deploy_verified', 'ok': True},
-                                  {'kind': 'preflight_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'done', 'deployed': True, 'launched': False})),
-    'write_failed': (4, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'deploy_failed'},
-                                   {'kind': 'done', 'deployed': False, 'launched': False, 'reason': 'write failed'})),
-    'deployed_criteria_fail': (5, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'code_deployed'},
-                                             {'kind': 'config_written'}, {'kind': 'deploy_verified', 'ok': True},
-                                             {'kind': 'preflight_verdict', 'all_pass': False, 'stop_reasons': ['x']},
-                                             {'kind': 'done', 'deployed': True, 'launched': False})),
+    'preflight_ok': (0, rows_bytes(*HEAD, {'kind': 'preflight_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'done', 'launched': False})),
+    'preflight_fail': (3, rows_bytes(*HEAD, {'kind': 'preflight_verdict', 'all_pass': False, 'stop_reasons': ['x']}, {'kind': 'done', 'launched': False})),
+    'launch_refused': (3, rows_bytes(*HEAD, {'kind': 'preflight_verdict', 'all_pass': False, 'stop_reasons': ['x']}, {'kind': 'done', 'launched': False})),
+    'launched': (0, rows_bytes(*HEAD, {'kind': 'preflight_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'launch_command'},
+                               {'kind': 'driver_started', 'pid': 1, 'stat': {}, 'ppid_is_1': True, 'own_session': True, 'alive': True, 'logs': []},
+                               {'kind': 'done', 'launched': True})),
     'exit_255_no_output': (255, b''),
-    'refused_truncated_no_done': (3, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': False, 'stop_reasons': ['x']})),
-    'refused_but_write_event': (3, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': False, 'stop_reasons': ['x']}, {'kind': 'code_deployed'},
-                                              {'kind': 'done', 'deployed': False, 'launched': False})),
-    'preflight_ok': (0, rows_bytes(*HEAD[:3], {'kind': 'preflight_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'done', 'launched': False})),
-    'launch_refused': (3, rows_bytes(*HEAD[:3], {'kind': 'preflight_verdict', 'all_pass': False, 'stop_reasons': ['x']}, {'kind': 'done', 'launched': False})),
 }
-OUT['refused_garbage_line'] = (3, OUT['refused'][1].replace(b'{"kind": "server_clock"}\n', b'{"kind": "server_clock"}\nTraceback (most recent call last)\n'))
 
 
 class FakeSSH:
@@ -78,7 +68,7 @@
     """(ran, ssh calls, message): ran False when run_mode refused before any SSH."""
     ssh = FakeSSH(outcome)
     try:
-        with __import__('contextlib').redirect_stdout(__import__('io').StringIO()):  # run_mode prints the attempt summary
+        with contextlib.redirect_stdout(io.StringIO()):  # run_mode prints the attempt summary
             R.run_mode(['run_c2_v4_1.py', mode, line], ssh=ssh, ev_root=root)
         return True, ssh.calls, None
     except SystemExit as exc:
@@ -89,7 +79,7 @@
 
 
 def case(fn):
-    root = Path(tempfile.mkdtemp(prefix='cl832_retry_'))
+    root = Path(tempfile.mkdtemp(prefix='cl834_retry_'))
     try:
         DETAILS[fn.__name__] = fn(root)
         RESULTS[fn.__name__] = 'PASS'
@@ -99,122 +89,54 @@
         shutil.rmtree(root, ignore_errors=True)
 
 
-def second(n):
-    return '%s 第 %d 次' % (LINE['deploy'], n)
+DEPLOY_LINES = ('批准 CL v0.83.4 阶段 B：deploy', '批准 CL v0.83.4 阶段 B：deploy 第 2 次', '批准 CL v0.83.3 阶段 B：deploy',
+                '批准 CL v0.83.3 阶段 B：deploy 第 2 次', '批准 CL v0.83.2 阶段 B：deploy', '批准 CL v0.83.2 阶段 B：deploy 第 2 次', '')
 
 
-def test_first_deploy_runs_and_records(root):
-    ran, calls, _ = call(root, 'deploy', LINE['deploy'], 'refused')
-    a = root / 'deploy/attempt_01'
-    pay = json.loads((a / 'PAYLOAD.json').read_text(encoding='utf-8'))
-    att = json.loads((a / 'attempt.json').read_text(encoding='utf-8'))
-    assert ran and calls == 1 and pay['approval_line'] == LINE['deploy'] and pay['attempt'] == 1 and pay['tool_version'] == 'cl-v0.83.3'
-    assert att['exit_code'] == 3 and att['approval_line'] == LINE['deploy'] and sorted(p.name for p in a.iterdir()) == \
-        ['PAYLOAD.json', 'SSH_EXIT.json', 'attempt.json', 'stderr.raw', 'stdin.sha256', 'stdout.jsonl']
-    note = '总第 2 次 deploy 尝试；前次为 v0.83.2 attempt_01，部署前拒绝'
-    assert pay['deploy_attempt_over_versions'] == att['deploy_attempt_over_versions'] == 2 and pay['over_versions_note'] == att['over_versions_note'] == note
-    assert pay['prior_version_check']['problems'] == [] and pay['prior_version_check']['stdin_sha256'].startswith('8c8a0d22')
-    return {'files': sorted(p.name for p in a.iterdir()), 'over_versions_note': note, 'prior_version_check': pay['prior_version_check']}
-
-
-def test_retry_after_pre_deploy_refusal_allowed_with_count(root):
-    call(root, 'deploy', LINE['deploy'], 'refused')
-    before = tree(root / 'deploy/attempt_01')
-    ran, calls, _ = call(root, 'deploy', second(2), 'refused')
-    assert ran and calls == 1 and tree(root / 'deploy/attempt_01') == before
-    pay = json.loads((root / 'deploy/attempt_02/PAYLOAD.json').read_text(encoding='utf-8'))
-    assert pay['approval_line'] == second(2) and pay['attempt'] == 2 and pay['deploy_attempt_over_versions'] == 3
-    ran, calls, _ = call(root, 'deploy', second(3), 'refused')
-    assert ran and calls == 1 and (root / 'deploy/attempt_03').is_dir()
-    return {'attempts': sorted(p.name for p in (root / 'deploy').iterdir())}
-
-
-def test_retry_line_without_or_with_wrong_count_refused(root):
-    call(root, 'deploy', LINE['deploy'], 'refused')
+def test_deploy_refused_whatever_the_line(root):
     out = {}
-    for name, line in (('no_count', LINE['deploy']), ('count_3_for_attempt_2', second(3)), ('count_1', second(1))):
-        ran, calls, msg = call(root, 'deploy', line, 'refused')
-        assert not ran and calls == 0 and 'needs the approval line' in msg, (name, msg)
-        out[name] = msg
-    assert sorted(p.name for p in (root / 'deploy').iterdir()) == ['attempt_01']
+    for line in DEPLOY_LINES:
+        ran, calls, msg = call(root, 'deploy', line, 'preflight_ok')
+        assert not ran and calls == 0 and msg.startswith('deploy refused (D-s):'), (line, msg)
+        assert 'history' not in msg and 'provenance' not in msg, msg  # the real histories and provenance hold: D-s alone
+        out[line or '(empty)'] = msg
+    assert not any(root.iterdir()), 'evidence written although refused'
     return out
 
 
-def refused_after(root, outcome, text):
-    call(root, 'deploy', LINE['deploy'], outcome)
-    before = tree(root)
-    ran, calls, msg = call(root, 'deploy', second(2), 'refused')
-    assert not ran and calls == 0 and text in msg, (outcome, msg)
-    assert tree(root) == before and not (root / 'deploy/attempt_02').exists()
-    return msg
-
-
-def test_prior_exit_0_refused(root):
-    return refused_after(root, 'deployed_ok', 'remote exit code 0, not 3')
-
-
-def test_prior_exit_4_refused(root):
-    return refused_after(root, 'write_failed', 'remote exit code 4, not 3')
-
-
-def test_prior_exit_5_refused(root):
-    return refused_after(root, 'deployed_criteria_fail', 'remote exit code 5, not 3')
-
-
-def test_prior_exit_255_without_output_refused(root):
-    msg = refused_after(root, 'exit_255_no_output', 'remote exit code 255, not 3')
-    sx = json.loads((root / 'deploy/attempt_01/SSH_EXIT.json').read_text(encoding='utf-8'))
-    assert 'not taken as "never connected"' in sx['note_255']
-    return msg
-
-
-def test_prior_local_timeout_refused(root):
-    msg = refused_after(root, 'timeout', 'remote exit code None, not 3')
-    assert 'local timeout' in msg
-    return msg
-
-
-def test_prior_output_missing_done_refused(root):
-    return refused_after(root, 'refused_truncated_no_done', 'stdout incomplete')
-
-
-def test_prior_with_write_event_refused(root):
-    return refused_after(root, 'refused_but_write_event', "write-branch events present: ['code_deployed']")
-
-
-def test_prior_unparseable_output_refused(root):
-    return refused_after(root, 'refused_garbage_line', 'stdout not completely parseable')
-
-
-def test_prior_other_tool_or_payload_refused(root):
-    call(root, 'deploy', LINE['deploy'], 'refused')
-    (root / 'deploy/attempt_01/stdin.sha256').write_text('0' * 64 + '\n', encoding='utf-8')  # as if another tool / payload had run
-    ran, calls, msg = call(root, 'deploy', second(2), 'refused')
-    assert not ran and calls == 0 and 'stdin SHA differs' in msg, msg
-    return msg
-
-
-def test_prior_attempt_dir_without_evidence_refused(root):
-    (root / 'deploy/attempt_01').mkdir(parents=True)  # e.g. the runner died before the SSH returned
-    ran, calls, msg = call(root, 'deploy', second(2), 'refused')
-    assert not ran and calls == 0 and 'evidence files missing' in msg, msg
-    return msg
+def test_deploy_not_in_approvals(root):
+    assert 'deploy' not in R.APPROVALS and R.MODES == ('deploy', 'preflight', 'launch')
+    try:
+        R.build_payload('deploy')
+    except AssertionError:
+        return 'build_payload(deploy) refused (mode not in APPROVALS)'
+    raise AssertionError('build_payload(deploy) was built')
 
 
-def test_mixed_history_one_bad_attempt_blocks_forever(root):
-    call(root, 'deploy', LINE['deploy'], 'refused')
-    call(root, 'deploy', second(2), 'timeout')
-    ran, calls, msg = call(root, 'deploy', second(3), 'refused')
-    assert not ran and calls == 0 and 'attempt_02' in msg and 'attempt_01' not in msg, msg
-    return msg
+def test_first_preflight_runs_and_records(root):
+    ran, calls, _ = call(root, 'preflight', LINE['preflight'], 'preflight_ok')
+    a = root / 'preflight/attempt_01'
+    pay = json.loads((a / 'PAYLOAD.json').read_text(encoding='utf-8'))
+    att = json.loads((a / 'attempt.json').read_text(encoding='utf-8'))
+    assert ran and calls == 1 and pay['approval_line'] == LINE['preflight'] and pay['attempt'] == 1 and pay['tool_version'] == 'cl-v0.83.4'
+    assert sorted(p.name for p in a.iterdir()) == ['PAYLOAD.json', 'SSH_EXIT.json', 'attempt.json', 'stderr.raw', 'stdin.sha256', 'stdout.jsonl']
+    assert pay['prior_version_check']['problems'] == [] and pay['prior_version_check']['stdin_sha256'].startswith('8c8a0d22')
+    assert pay['v0833_history_check']['problems'] == [] and pay['v0833_history_check']['stdin_sha256'].startswith('6e750e27')
+    assert pay['provenance_check']['problems'] == [] and pay['provenance_check']['server_bindings'] == 168 == pay['bound_count']
+    assert pay['history_state'] == att['history_state'] and R.STATE in pay['history_state']
+    assert 'file_items' not in pay and 'config_item' not in pay and 'launch_attempt_over_versions' not in pay
+    return {'files': sorted(p.name for p in a.iterdir()), 'history_state': pay['history_state'],
+            'checks': {k: pay[k] for k in ('prior_version_check', 'v0833_history_check', 'provenance_check')}}
 
 
 def test_launch_one_shot_whatever_the_outcome(root):
     out = {}
-    for outcome in ('launch_refused', 'exit_255_no_output', 'timeout'):
+    for outcome in ('launch_refused', 'launched', 'exit_255_no_output', 'timeout'):
         sub = root / outcome
         ran, calls, _ = call(sub, 'launch', LINE['launch'], outcome)
         assert ran and calls == 1
+        pay = json.loads((sub / 'launch/attempt_01/PAYLOAD.json').read_text(encoding='utf-8'))
+        assert pay['launch_attempt_over_versions'] == 1 and pay['over_versions_note'] == '三个版本合计第 1 次 launch 尝试；v0.83.2、v0.83.3 无 launch 尝试'
         before = tree(sub)
         for line in (LINE['launch'], LINE['launch'] + ' 第 2 次'):
             ran, calls, msg = call(sub, 'launch', line, 'launch_refused')
@@ -226,26 +148,55 @@
 
 def test_preflight_repeats(root):
     for _ in range(3):
-        ran, calls, _ = call(root, 'preflight', LINE['preflight'], 'preflight_ok')
+        ran, calls, _ = call(root, 'preflight', LINE['preflight'], 'preflight_fail')
         assert ran and calls == 1
     ran, calls, msg = call(root, 'preflight', LINE['preflight'] + ' 第 2 次', 'preflight_ok')
     assert not ran and calls == 0
     return {'attempts': sorted(p.name for p in (root / 'preflight').iterdir())}
 
 
-def test_approval_lines_are_v0_83_3(root):
-    assert R.APPROVALS == {'deploy': '批准 CL v0.83.3 阶段 B：deploy', 'preflight': '批准 CL v0.83.3 只读预检：preflight',
-                           'launch': '批准 CL v0.83.3 阶段 C：launch'}
-    assert R.approval_line('deploy', 2) == '批准 CL v0.83.3 阶段 B：deploy 第 2 次' and R.approval_line('launch', 1) == R.APPROVALS['launch']
+def test_preflight_allowed_after_own_launch_attempt(root):
+    """reviewer note (c): one-shot holds for launch only; read-only preflight stays allowed after a launch attempt."""
+    out = {}
+    for outcome in ('launched', 'launch_refused'):
+        sub = root / outcome
+        ran, calls, _ = call(sub, 'launch', LINE['launch'], outcome)
+        assert ran and calls == 1 and (sub / 'launch/attempt_01').is_dir()
+        before = tree(sub / 'launch')
+        for n in (1, 2):
+            ran, calls, msg = call(sub, 'preflight', LINE['preflight'], 'preflight_ok')
+            assert ran and calls == 1 and (sub / ('preflight/attempt_%02d' % n)).is_dir(), (outcome, msg)
+        assert tree(sub / 'launch') == before
+        ran, calls, msg = call(sub, 'launch', LINE['launch'], 'launch_refused')
+        assert not ran and calls == 0 and 'launch is one-shot' in msg
+        out[outcome] = sorted(p.relative_to(sub).as_posix() for p in sub.glob('*/attempt_*'))
+    return out
+
+
+def test_approval_lines_are_v0_83_4(root):
+    assert R.APPROVALS == {'preflight': '批准 CL v0.83.4 只读预检：preflight', 'launch': '批准 CL v0.83.4 阶段 C：launch'}
+    assert R.approval_line('launch', 1) == R.APPROVALS['launch'] and R.approval_line('preflight', 3) == R.APPROVALS['preflight']
     refused = {}
-    for mode, line in (('deploy', '批准 CL v0.83.1 阶段 B：deploy'), ('deploy', '批准 CL v0.83.2 阶段 B：deploy'),
-                       ('deploy', '批准 CL v0.83.2 阶段 B：deploy 第 2 次'), ('preflight', '批准 CL v0.83.2 只读预检：preflight'),
-                       ('launch', '批准 CL v0.83.2 阶段 C：launch')):
-        ran, calls, msg = call(root, mode, line, 'refused' if mode == 'deploy' else 'launch_refused')
+    for mode, line in (('preflight', '批准 CL v0.83.3 只读预检：preflight'), ('launch', '批准 CL v0.83.3 阶段 C：launch'),
+                       ('preflight', '批准 CL v0.83.2 只读预检：preflight'), ('launch', '批准 CL v0.83.2 阶段 C：launch'),
+                       ('launch', '批准 CL v0.83.4 阶段 C：launch 第 1 次')):
+        ran, calls, msg = call(root, mode, line, 'launch_refused')
         assert not ran and calls == 0 and 'needs the approval line' in msg, (line, msg)
         refused[line] = msg
     assert not any((root / m).exists() and any((root / m).iterdir()) for m in ('deploy', 'preflight', 'launch'))
-    return {'lines': R.APPROVALS, 'retry_example': R.approval_line('deploy', 2), 'refused': refused}
+    return {'lines': R.APPROVALS, 'refused': refused}
+
+
+def test_usage(root):
+    out = {}
+    for argv in (['run_c2_v4_1.py', 'run', 'x'], ['run_c2_v4_1.py', 'preflight'], ['run_c2_v4_1.py']):
+        try:
+            R.run_mode(argv, ssh=FakeSSH('preflight_ok'), ev_root=root)
+            raise AssertionError('ran')
+        except SystemExit as exc:
+            assert str(exc).startswith('usage:'), exc
+            out[' '.join(argv[1:]) or '(none)'] = str(exc)
+    return out
 
 
 def main():
--- cl83_3_c2_tools/tests/test_cross_version.py
+++ cl83_4_c2_tools/tests/test_cross_version.py
@@ -1,13 +1,26 @@
-"""CL v0.83.3 D-l (prompt §1(b) / §2; approval note 21:33 item 3): the v0.83.2 history check of run_c2_v4_1.
-  * the real cl83_2_c2_tools/evidence (read only; its tree hashed before and after every case) -> allowed, in all
-    three modes, judged with the OLD stdin SHA 8c8a0d22..., by deploy_attempt_problems byte-identical to v0.83.2;
-  * on temporary COPIES of that evidence: each of the 6 attempt_01 files changed, each missing, an extra file,
-    attempt_01 missing, deploy/attempt_02, launch/ (empty and with an attempt), preflight/, an attempt under another
-    or a local-test directory, an unregistered entry -> refused in every mode before any SSH, nothing written;
-  * the bound v0.83.2 runner changed -> refused; the own judge differing -> the v0.83.2 judge is loaded instead;
-  * the old record cannot be verified with the new stdin SHA (and is not: the check uses the old one);
-  * v0.83.3's own launch attempt dir -> launch refused (one-shot over both versions); first deploy -> 总第 2 次.
+"""CL v0.83.4 (derived from tests_v0833/test_cross_version.py, kept unchanged): D-q (runner side) and D-r, D-s over the
+three versions.  Prompt §1(a)(b)(c) / §2; approval note 23:26 items 1-3; reviewer notes (b)-(d).
+  * the real cl83_2_c2_tools/evidence, cl83_3_c2_tools/evidence and cl81_c2_resume/SERIAL_CONFIG_C2_DRAFT.json (read
+    only; hashed before and after every case) -> preflight and launch run (one fake SSH each), deploy is refused by
+    D-s alone;
+  * v0.83.2 history, unchanged from v0.83.3 (pre-deploy refusal, nothing written; old stdin 8c8a0d22..., judge
+    deploy_attempt_problems byte-identical to v0.83.2): the v0.83.3 cases on COPIES -> refused in all three modes;
+  * v0.83.3 history (deployed, only bound_files_present_and_equal failed; old stdin 6e750e27...): on COPIES, each of
+    the 6 attempt_01 files changed or missing, an extra file, attempt_01 / deploy / evidence missing, deploy/attempt_02
+    (empty, full copy), launch/ (empty, with an attempt), preflight/ (empty, with an attempt), an unregistered entry, an
+    attempt under a local-test dir, the exit code / stop_reasons / bad rewritten -> refused in all three modes, no SSH,
+    nothing written; the unregistered-entry messages say only 「历史已偏离登记状态」;
+  * its judge deployed_attempt_problems on copies WITHOUT the SHA pins, one condition at a time (exit 3 / 4, a note,
+    another stdin, truncated, unparseable, pre-deploy not passed, deploy not verified, deployed false, launched true,
+    other stop_reasons, other bad, a launch event) -> each named; the two judges are not interchangeable (the retry
+    gate refuses the v0.83.3 attempt, the v0.83.3 judge refuses the v0.83.2 one) and the v0.83.3 check does not call
+    the retry gate (AST);
+  * D-q, runner: the provenance file missing / with another SHA / under another name -> refused in all modes before
+    SSH; config variants (other name / SHA, an extra key, moved, deleted, no c2) -> provenance_problems names them;
+  * launch over three versions: a launch attempt dir in any version refuses launch; this version's own launch attempt
+    leaves preflight allowed.
 SSH is a fake.  夹具测试 only."""
+import ast
 import contextlib
 import hashlib
 import io
@@ -25,18 +38,21 @@
 sys.path.insert(0, str(TOOLS))
 import run_c2_v4_1 as R  # noqa: E402
 
-REAL = R.PRIOR_EV
+REAL2, REAL3, PROVF = R.PRIOR_EV, R.V833_EV, R.PROVENANCE_FILE[0]
 MODES = ('deploy', 'preflight', 'launch')
-OUT_REFUSED = (3, (json.dumps({'kind': 'nvidia_smi'}) + '\n' + json.dumps({'kind': 'pre_deploy_verdict', 'all_pass': False, 'stop_reasons': ['x']})
-                   + '\n' + json.dumps({'kind': 'done', 'deployed': False, 'launched': False}) + '\n').encode())
+OUT_OK = (3, (json.dumps({'kind': 'nvidia_smi'}) + '\n' + json.dumps({'kind': 'preflight_verdict', 'all_pass': False, 'stop_reasons': ['x']})
+              + '\n' + json.dumps({'kind': 'done', 'launched': False}) + '\n').encode())
 
 
 def tree(root):
+    root = Path(root)
+    if root.is_file():
+        return {root.name: hashlib.sha256(root.read_bytes()).hexdigest()}
     return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'dir'
             for p in sorted(root.rglob('*'))}
 
 
-REAL_BEFORE = tree(REAL)
+BEFORE = {str(p): tree(p) for p in (REAL2, REAL3, PROVF)}
 
 
 class FakeSSH:
@@ -45,14 +61,19 @@
 
     def __call__(self, cmd, input=None, capture_output=True, timeout=None):
         self.calls += 1
-        return subprocess.CompletedProcess(cmd, *OUT_REFUSED, b'')
+        return subprocess.CompletedProcess(cmd, *OUT_OK, b'')
 
 
-def call(mode, prior_ev=None, ev_root=None, line=None):
+def line_for(mode):
+    return '批准 CL v0.83.3 阶段 B：deploy' if mode == 'deploy' else R.approval_line(mode, 1)
+
+
+def call(mode, ev_root, prior_ev=None, v833_ev=None, prov_file=None, line=None):
     ssh = FakeSSH()
     try:
         with contextlib.redirect_stdout(io.StringIO()):
-            R.run_mode(['run_c2_v4_1.py', mode, line or R.approval_line(mode, 1)], ssh=ssh, ev_root=ev_root, prior_ev=prior_ev)
+            R.run_mode(['run_c2_v4_1.py', mode, line or line_for(mode)], ssh=ssh, ev_root=ev_root, prior_ev=prior_ev, v833_ev=v833_ev,
+                       prov_file=prov_file)
         return True, ssh.calls, None
     except SystemExit as exc:
         return False, ssh.calls, str(exc)
@@ -62,10 +83,10 @@
 
 
 def case(name, fn):
-    tmp = Path(tempfile.mkdtemp(prefix='cl833_xv_'))
+    tmp = Path(tempfile.mkdtemp(prefix='cl834_xv_'))
     try:
         DETAILS[name] = fn(tmp)
-        assert tree(REAL) == REAL_BEFORE, 'the real v0.83.2 evidence changed'
+        assert {str(p): tree(p) for p in (REAL2, REAL3, PROVF)} == BEFORE, 'real evidence or provenance file changed'
         RESULTS[name] = 'PASS'
     except Exception as exc:
         RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-900:])
@@ -73,70 +94,144 @@
         shutil.rmtree(tmp, ignore_errors=True)
 
 
-def copy_prior(tmp):
-    dst = tmp / 'prior_evidence'
-    shutil.copytree(REAL, dst)
-    assert tree(dst) == REAL_BEFORE
+def copy_of(real, tmp, name):
+    dst = tmp / name
+    shutil.copytree(real, dst)
+    assert tree(dst) == BEFORE[str(real)]
     return dst
 
 
-def refused_everywhere(tmp, mutate, text):
-    """mutate a copy of the v0.83.2 evidence; every mode must refuse before SSH, writing nothing."""
-    prior = copy_prior(tmp)
-    mutate(prior)
-    problems, _ = R.prior_version_problems(prior)
+def refused_everywhere(tmp, version, mutate, text):
+    """mutate a copy of the v0.83.2 or v0.83.3 evidence; every mode must refuse before SSH, writing nothing."""
+    real, fn, label = (REAL2, R.prior_version_problems, 'v0.83.2 history') if version == 2 else (REAL3, R.v0833_history_problems, 'v0.83.3 history')
+    ev = copy_of(real, tmp, 'v%d_evidence' % version)
+    mutate(ev)
+    problems, _ = fn(ev)
     assert problems and any(text in p for p in problems), problems
     out = {'problems': problems}
-    ev = tmp / 'ev'
+    root = tmp / 'ev'
     for mode in MODES:
-        ran, calls, msg = call(mode, prior_ev=prior, ev_root=ev)
-        assert not ran and calls == 0 and 'refused (v0.83.2 history)' in msg, (mode, msg)
-        out[mode] = msg[:300]
-    assert not ev.exists(), 'evidence written although refused'
+        kw = {'prior_ev': ev} if version == 2 else {'v833_ev': ev}
+        ran, calls, msg = call(mode, root, **kw)
+        assert not ran and calls == 0 and 'refused (%s)' % label in msg, (mode, msg)
+        out[mode] = msg[:400]
+    assert not root.exists(), 'evidence written although refused'
     return out
 
 
-def test_real_v0832_evidence_allowed_in_every_mode(tmp):
-    problems, info = R.prior_version_problems()
-    assert problems == [] and info['stdin_sha256'] == R.PRIOR_STDIN_SHA and info['judge'].startswith('own (byte-identical')
-    out = {'problems': problems, 'info': info}
-    for mode in MODES:
-        ran, calls, msg = call(mode, ev_root=tmp / mode)
+# ---------- the real files ----------
+def test_real_histories_and_provenance_allowed(tmp):
+    p2, i2 = R.prior_version_problems()
+    p3, i3 = R.v0833_history_problems()
+    pp, ip = R.provenance_problems()
+    assert p2 == [] and p3 == [] and pp == [] and i2['stdin_sha256'] == R.PRIOR_STDIN_SHA and i3['stdin_sha256'] == R.V833_STDIN_SHA
+    assert i2['judge'].startswith('own (byte-identical') and i3['judge'].startswith('deployed_attempt_problems')
+    out = {'v0832': i2, 'v0833': i3, 'provenance': ip}
+    for mode in ('preflight', 'launch'):
+        ran, calls, msg = call(mode, tmp / mode)
         assert ran and calls == 1, (mode, msg)
         pay = json.loads((tmp / mode / mode / 'attempt_01' / 'PAYLOAD.json').read_text(encoding='utf-8'))
-        assert pay['prior_version_check']['problems'] == [] and pay['tool_version'] == 'cl-v0.83.3'
-        out[mode] = {k: pay.get(k) for k in ('attempt', 'approval_line', 'deploy_attempt_over_versions', 'launch_attempt_over_versions', 'over_versions_note')}
-    assert out['deploy']['over_versions_note'] == '总第 2 次 deploy 尝试；前次为 v0.83.2 attempt_01，部署前拒绝'
-    assert out['deploy']['deploy_attempt_over_versions'] == 2 and out['launch']['launch_attempt_over_versions'] == 1
+        assert pay['prior_version_check']['problems'] == pay['v0833_history_check']['problems'] == pay['provenance_check']['problems'] == []
+        assert pay['tool_version'] == 'cl-v0.83.4' and pay['bound_count'] == 168
+        out[mode] = {k: pay.get(k) for k in ('attempt', 'approval_line', 'launch_attempt_over_versions', 'over_versions_note', 'history_state')}
+    ran, calls, msg = call('deploy', tmp / 'deploy')
+    assert not ran and calls == 0 and msg.startswith('deploy refused (D-s):') and 'history' not in msg and 'provenance' not in msg, msg
+    assert not (tmp / 'deploy').exists()
+    out['deploy'] = msg
     return out
 
 
-def test_copy_of_real_evidence_allowed(tmp):
-    problems, _ = R.prior_version_problems(copy_prior(tmp))
-    assert problems == []
-    return problems
-
-
-def make_changed(name):
-    def mutate(prior):
-        p = prior / 'deploy/attempt_01' / name
-        p.write_bytes(p.read_bytes() + b' ')
-    return mutate
-
-
-def make_missing(name):
-    return lambda prior: (prior / 'deploy/attempt_01' / name).unlink()
+def test_copies_of_real_evidence_allowed(tmp):
+    assert R.prior_version_problems(copy_of(REAL2, tmp, 'a'))[0] == [] and R.v0833_history_problems(copy_of(REAL3, tmp, 'b'))[0] == []
+    return 'both copies allowed'
+
+
+# ---------- v0.83.3 judge, one condition at a time (no SHA pins) ----------
+def judge_on(tmp, edit):
+    a = tmp / 'attempt_01'
+    shutil.copytree(REAL3 / 'deploy/attempt_01', a)
+    rows = [json.loads(l) for l in (a / 'stdout.jsonl').read_text(encoding='utf-8').splitlines()]
+    files = {n: json.loads((a / n).read_text(encoding='utf-8')) for n in ('attempt.json', 'SSH_EXIT.json')}
+    raw = edit(rows, files, a)
+    (a / 'stdout.jsonl').write_bytes(raw if raw is not None else ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows).encode('utf-8'))
+    for n, rec in files.items():
+        (a / n).write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding='utf-8')
+    return R.deployed_attempt_problems(a, R.V833_STDIN_SHA)
+
+
+def row(rows, kind):
+    return next(r for r in rows if r['kind'] == kind)
+
+
+def test_v0833_judge_each_condition(tmp):
+    def setall(key, value):
+        return lambda rows, files, a: [f.update({key: value}) for f in files.values()] and None
+    cases = {
+        'unchanged_reserialized': (lambda rows, files, a: None, None),
+        'exit_3': (setall('exit_code', 3), 'remote exit code 3, not 5'),
+        'exit_4_attempt_json_only': (lambda rows, files, a: files['attempt.json'].update(exit_code=4), 'attempt.json: remote exit code 4, not 5'),
+        'exit_none_local_timeout': (lambda rows, files, a: [f.update(exit_code=None, note='local timeout') for f in files.values()] and None, "note 'local timeout'"),
+        'other_stdin_recorded': (lambda rows, files, a: (a / 'stdin.sha256').write_text('0' * 64 + '\n', encoding='utf-8') and None,
+                                 'stdin.sha256 is not the old stdin SHA'),
+        'attempt_2_recorded': (setall('attempt', 2), 'not deploy 1'),
+        'truncated_no_done': (lambda rows, files, a: rows.pop() and None, 'stdout incomplete'),
+        'unparseable_line': (lambda rows, files, a: ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows[:3]).encode() + b'Traceback\n'
+                             + ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows[3:]).encode(), 'stdout not completely parseable'),
+        'pre_deploy_not_passed': (lambda rows, files, a: row(rows, 'pre_deploy_verdict').update(all_pass=False), 'no pre_deploy_verdict with all_pass true'),
+        'deploy_not_verified': (lambda rows, files, a: row(rows, 'deploy_verified').update(ok=False), 'no deploy_verified with ok true'),
+        'done_deployed_false': (lambda rows, files, a: rows[-1].update(deployed=False), 'done says deployed=False'),
+        'done_launched_true': (lambda rows, files, a: rows[-1].update(launched=True), 'launched=True'),
+        'stop_reasons_two': (lambda rows, files, a: row(rows, 'preflight_verdict').update(stop_reasons=R.V833_STOP + ['four_gates_A_driver']),
+                             'preflight_verdict stop_reasons'),
+        'stop_reasons_other': (lambda rows, files, a: row(rows, 'preflight_verdict').update(stop_reasons=['config_sha']), 'preflight_verdict stop_reasons'),
+        'bad_other_file': (lambda rows, files, a: row(rows, 'preflight_verdict')['checks']['bound_files_present_and_equal'].update(bad=['/x/y.json']),
+                           "bad ['/x/y.json']"),
+        'bad_two_files': (lambda rows, files, a: row(rows, 'preflight_verdict')['checks']['bound_files_present_and_equal'].update(
+            bad=R.V833_BAD + ['/x/y.json']), 'bound_files_present_and_equal bad'),
+        'launch_command_event': (lambda rows, files, a: rows.insert(-1, {'kind': 'launch_command'}) and None, "launch events present: ['launch_command']"),
+        'driver_started_event': (lambda rows, files, a: rows.insert(-1, {'kind': 'driver_started'}) and None, "launch events present: ['driver_started']"),
+        'deploy_failed_event_added': (lambda rows, files, a: rows.insert(6, {'kind': 'deploy_failed'}) and None, 'event chain differs'),
+    }
+    out = {}
+    for name, (edit, text) in cases.items():
+        sub = tmp / name
+        sub.mkdir()
+        got = judge_on(sub, edit)
+        if text is None:
+            assert got == [], (name, got)
+        else:
+            assert got and any(text in p for p in got), (name, got)
+        out[name] = got
+    return out
 
 
-def test_old_record_not_verifiable_with_new_stdin_sha(tmp):
-    new = R.sha(R.script_for(R.build_payload('deploy')))
-    got_new = R.deploy_attempt_problems(REAL / 'deploy/attempt_01', new)
-    got_old = R.deploy_attempt_problems(REAL / 'deploy/attempt_01', R.PRIOR_STDIN_SHA)
-    assert new != R.PRIOR_STDIN_SHA and got_old == [] and got_new == ['stdin SHA differs from this run (other tool or payload)'], (got_new, got_old)
-    return {'new_deploy_stdin_sha256': new, 'with_new_sha': got_new, 'with_old_sha': got_old}
+def test_v0833_record_not_verifiable_with_new_stdin(tmp):
+    new = {m: R.sha(R.script_for(R.build_payload(m))) for m in ('preflight', 'launch')}
+    a = REAL3 / 'deploy/attempt_01'
+    old = R.deployed_attempt_problems(a, R.V833_STDIN_SHA)
+    with_new = {m: R.deployed_attempt_problems(a, s) for m, s in new.items()}
+    assert old == [] and all(any('stdin.sha256 is not the old stdin SHA' in p for p in v) for v in with_new.values())
+    assert R.V833_STDIN_SHA not in new.values() and R.PRIOR_STDIN_SHA not in new.values()
+    return {'new_stdin': new, 'with_old': old, 'with_new': with_new}
+
+
+def test_two_judges_not_interchangeable(tmp):
+    retry_gate_on_v0833 = R.deploy_attempt_problems(REAL3 / 'deploy/attempt_01', R.V833_STDIN_SHA)
+    v0833_judge_on_v0832 = R.deployed_attempt_problems(REAL2 / 'deploy/attempt_01', R.PRIOR_STDIN_SHA)
+    assert any('remote exit code 5, not 3' in p for p in retry_gate_on_v0833) and any('write-branch events present' in p for p in retry_gate_on_v0833)
+    assert any('remote exit code 3, not 5' in p for p in v0833_judge_on_v0832)
+    src = (TOOLS / 'run_c2_v4_1.py').read_text(encoding='utf-8')
+    called = {}
+    for n in ast.parse(src).body:
+        if isinstance(n, ast.FunctionDef) and n.name in ('v0833_history_problems', 'deployed_attempt_problems'):
+            called[n.name] = sorted({x.id for x in ast.walk(n) if isinstance(x, ast.Name)} & {'deploy_attempt_problems', 'gate', 'prior_judge'})
+    assert called == {'v0833_history_problems': [], 'deployed_attempt_problems': []}, called
+    return {'retry_gate_on_v0833_attempt': retry_gate_on_v0833, 'v0833_judge_on_v0832_attempt': v0833_judge_on_v0832,
+            'retry_gate_names_used_by_v0833_check': called}
 
 
-def test_judge_identical_to_v0832_ast(tmp):
+# ---------- v0.83.2 judge identity (unchanged from v0.83.3) ----------
+def test_v0832_judge_identical_to_v0832_ast(tmp):
     old = R.top_segments(R.PRIOR_RUNNER[0].read_text(encoding='utf-8'), R.PRIOR_SAME)
     new = R.top_segments((TOOLS / 'run_c2_v4_1.py').read_text(encoding='utf-8'), R.PRIOR_SAME)
     assert all(old.values()) and old == new
@@ -148,8 +243,7 @@
                                                                           "problems.append('no pre_deploy_verdict with all_pass false (edited)')")
     judge, how = R.prior_judge(own=src)
     assert how.startswith('loaded from v0.83.2') and judge is not R.deploy_attempt_problems
-    assert judge(REAL / 'deploy/attempt_01', R.PRIOR_STDIN_SHA) == []
-    assert judge(REAL / 'deploy/attempt_01', '0' * 64) == ['stdin SHA differs from this run (other tool or payload)']
+    assert judge(REAL2 / 'deploy/attempt_01', R.PRIOR_STDIN_SHA) == []
     return how
 
 
@@ -161,23 +255,103 @@
     return problems
 
 
-def test_own_launch_attempt_refuses_launch(tmp):
+# ---------- launch over three versions; preflight after this version's launch ----------
+def test_launch_dir_in_any_version_refuses_launch(tmp):
+    out = {}
+    v2 = copy_of(REAL2, tmp, 'v2')
+    (v2 / 'launch/attempt_01').mkdir(parents=True)
+    out['v0832'] = call('launch', tmp / 'e2', prior_ev=v2)
+    v3 = copy_of(REAL3, tmp, 'v3')
+    (v3 / 'launch/attempt_01').mkdir(parents=True)
+    out['v0833'] = call('launch', tmp / 'e3', v833_ev=v3)
+    (tmp / 'e4/launch/attempt_01').mkdir(parents=True)
+    out['v0834'] = call('launch', tmp / 'e4')
+    assert all(not ran and calls == 0 for ran, calls, _ in out.values())
+    assert 'launch is one-shot over both versions' in out['v0832'][2] and 'launch is one-shot over the three versions' in out['v0833'][2]
+    assert 'launch is one-shot' in out['v0834'][2]
+    return {k: v[2][:300] for k, v in out.items()}
+
+
+def test_own_launch_attempt_leaves_preflight_allowed(tmp):
     (tmp / 'launch/attempt_01').mkdir(parents=True)
-    ran, calls, msg = call('launch', ev_root=tmp)
-    assert not ran and calls == 0 and 'launch is one-shot' in msg, msg
-    return msg
+    ran, calls, msg = call('preflight', tmp)
+    assert ran and calls == 1 and (tmp / 'preflight/attempt_01').is_dir(), msg
+    ran2, calls2, msg2 = call('launch', tmp)
+    assert not ran2 and calls2 == 0 and 'launch is one-shot' in msg2
+    return {'preflight': 'ran', 'launch': msg2}
 
 
-def test_retry_line_of_v0832_not_usable(tmp):
-    ran, calls, msg = call('deploy', ev_root=tmp, line='批准 CL v0.83.2 阶段 B：deploy 第 2 次')
-    assert not ran and calls == 0 and "needs the approval line '批准 CL v0.83.3 阶段 B：deploy'" in msg, msg
-    return msg
+def test_old_lines_refused(tmp):
+    out = {}
+    for mode, line in (('deploy', '批准 CL v0.83.3 阶段 B：deploy 第 2 次'), ('preflight', '批准 CL v0.83.3 只读预检：preflight'),
+                       ('launch', '批准 CL v0.83.3 阶段 C：launch'), ('launch', '批准 CL v0.83.2 阶段 C：launch')):
+        ran, calls, msg = call(mode, tmp / 'ev', line=line)
+        assert not ran and calls == 0, msg
+        assert ('refused (D-s)' in msg) if mode == 'deploy' else ('needs the approval line' in msg), msg
+        out[line] = msg
+    return out
+
+
+# ---------- D-q, runner ----------
+def test_provenance_file_missing_or_changed_refused(tmp):
+    out = {}
+    exact = tmp / 'exact' / PROVF.name
+    exact.parent.mkdir()
+    exact.write_bytes(PROVF.read_bytes())
+    ran, calls, msg = call('preflight', tmp / 'ok', prov_file=(exact, R.PROVENANCE_FILE[1]))
+    assert ran and calls == 1, msg  # control: an exact copy is accepted
+    changed = tmp / 'changed' / PROVF.name
+    changed.parent.mkdir()
+    changed.write_bytes(PROVF.read_bytes() + b' ')
+    renamed = tmp / 'renamed' / 'SERIAL_CONFIG_C2_DRAFT_copy.json'
+    renamed.parent.mkdir()
+    renamed.write_bytes(PROVF.read_bytes())
+    for name, pf, text in (('missing', (tmp / 'none' / PROVF.name, R.PROVENANCE_FILE[1]), 'provenance file missing'),
+                           ('sha_differs', (changed, R.PROVENANCE_FILE[1]), 'provenance file SHA'),
+                           ('other_name', (renamed, R.PROVENANCE_FILE[1]), 'config c2.derived_from is')):
+        problems, _ = R.provenance_problems(prov_file=pf)
+        assert any(text in p for p in problems), (name, problems)
+        for mode in MODES:
+            ran, calls, msg = call(mode, tmp / ('ev_' + name), prov_file=pf)
+            assert not ran and calls == 0 and 'refused (provenance)' in msg, (name, mode, msg)
+        assert not (tmp / ('ev_' + name)).exists()
+        out[name] = problems
+    return out
+
+
+def test_provenance_config_variants(tmp):
+    cfg = json.loads(R.bound('config'))
+    prov = dict(cfg['c2']['derived_from'])
+
+    def variant(edit):
+        c = json.loads(json.dumps(cfg))
+        edit(c)
+        return c
+    cases = {
+        'other_name': (lambda c: c['c2']['derived_from'].update(path='SERIAL_CONFIG_C2_DRAFT_v2.json'), 'config c2.derived_from is'),
+        'other_sha': (lambda c: c['c2']['derived_from'].update(sha256='2' * 64), 'config c2.derived_from is'),
+        'extra_key': (lambda c: c['c2']['derived_from'].update(note='x'), 'config c2.derived_from is'),
+        'moved': (lambda c: (c.update(derived_from=prov), c['c2'].pop('derived_from')), 'config c2.derived_from is None'),
+        'deleted': (lambda c: c['c2'].pop('derived_from'), 'config c2.derived_from is None'),
+        'no_c2': (lambda c: c.pop('c2'), 'config c2.derived_from is None'),
+    }
+    out = {}
+    for name, (edit, text) in cases.items():
+        problems, info = R.provenance_problems(cfg=variant(edit))
+        assert any(text in p for p in problems) and any('remote provenance_split' in p for p in problems), (name, problems)
+        out[name] = problems
+    extra, _ = R.provenance_problems(cfg=variant(lambda c: c['c2'].update(extra={'path': 'other.json', 'sha256': '1' * 64})))
+    assert extra == []  # the runner checks the provenance record; the extra relative binding fails the remote criterion (test_decide)
+    out['extra_relative_pair_elsewhere_runner'] = 'no runner problem; criterion fails remotely (test_decide_c2_v4_1.test_dq_variants)'
+    return out
 
 
 def main():
-    for name in sorted(R.PRIOR_ATTEMPT):
-        case('changed_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, make_changed(n), 'deploy/attempt_01/%s SHA' % n))
-        case('missing_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, make_missing(n), 'not exactly the 6 registered files'))
+    for name in sorted(R.PRIOR_ATTEMPT):  # v0.83.2: the v0.83.3 cases, unchanged
+        case('v0832_changed_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, 2, lambda p: (p / 'deploy/attempt_01' / n).write_bytes(
+            (p / 'deploy/attempt_01' / n).read_bytes() + b' '), 'deploy/attempt_01/%s SHA' % n))
+        case('v0832_missing_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, 2, lambda p: (p / 'deploy/attempt_01' / n).unlink(),
+                                                                                        'not exactly the 6 registered files'))
     for name, mutate, text in (
             ('extra_file_in_attempt_01_refused', lambda p: (p / 'deploy/attempt_01/notes.txt').write_text('x'), 'not exactly the 6 registered files'),
             ('attempt_01_missing_refused', lambda p: shutil.rmtree(p / 'deploy/attempt_01'), 'deploy/attempt_01 missing'),
@@ -185,21 +359,52 @@
             ('evidence_dir_missing_refused', lambda p: shutil.rmtree(p), 'evidence dir missing'),
             ('deploy_attempt_02_empty_refused', lambda p: (p / 'deploy/attempt_02').mkdir(), 'not exactly [attempt_01]'),
             ('deploy_attempt_02_full_copy_refused', lambda p: shutil.copytree(p / 'deploy/attempt_01', p / 'deploy/attempt_02'), 'deploy/attempt_02'),
-            ('deploy_extra_file_refused', lambda p: (p / 'deploy/README.txt').write_text('x'), 'not exactly [attempt_01]'),
-            ('launch_dir_empty_refused', lambda p: (p / 'launch').mkdir(), 'launch is one-shot over both versions'),
-            ('launch_attempt_01_refused', lambda p: (p / 'launch/attempt_01').mkdir(parents=True), 'launch is one-shot over both versions'),
-            ('preflight_dir_refused', lambda p: (p / 'preflight/attempt_01').mkdir(parents=True), 'v0.83.2 preflight/ exists'),
-            ('attempt_under_other_dir_refused', lambda p: (p / 'launch_v2/attempt_01').mkdir(parents=True), 'unregistered entries'),
+            ('launch_dir_empty_refused', lambda p: (p / 'launch').mkdir(), 'launch'),
+            ('launch_attempt_01_refused', lambda p: (p / 'launch/attempt_01').mkdir(parents=True), 'launch'),
+            ('preflight_dir_refused', lambda p: (p / 'preflight/attempt_01').mkdir(parents=True), 'preflight/ exists'),
             ('attempt_under_local_test_dir_refused', lambda p: (p / 'local/attempt_01').mkdir(), "other than deploy/attempt_01: ['local/attempt_01']"),
-            ('unregistered_top_level_file_refused', lambda p: (p / 'notes.json').write_text('{}'), 'unregistered entries'),
-            ('stdout_rewritten_as_deployed_refused', lambda p: (p / 'deploy/attempt_01/stdout.jsonl').write_bytes(
-                (p / 'deploy/attempt_01/stdout.jsonl').read_bytes().replace(b'"deployed": false', b'"deployed": true')), 'stdout.jsonl SHA')):
-        case(name, lambda tmp, m=mutate, t=text: refused_everywhere(tmp, m, t))
+            ('unregistered_top_level_file_refused', lambda p: (p / 'notes.json').write_text('{}'), 'unregistered entries')):
+        case('v0832_' + name, lambda tmp, m=mutate, t=text: refused_everywhere(tmp, 2, m, t))
+    for name in sorted(R.V833_ATTEMPT):  # v0.83.3
+        case('v0833_changed_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, 3, lambda p: (p / 'deploy/attempt_01' / n).write_bytes(
+            (p / 'deploy/attempt_01' / n).read_bytes() + b' '), 'deploy/attempt_01/%s SHA' % n))
+        case('v0833_missing_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, 3, lambda p: (p / 'deploy/attempt_01' / n).unlink(),
+                                                                                        '历史已偏离登记状态: v0.83.3 deploy/attempt_01 holds'))
+
+    def rewrite(old, new):
+        def mutate(p):
+            f = p / 'deploy/attempt_01' / ('attempt.json' if old.startswith(b'"exit_code"') else 'stdout.jsonl')
+            raw = f.read_bytes()
+            assert raw.count(old) == 1, (old, raw.count(old))
+            f.write_bytes(raw.replace(old, new))
+        return mutate
+    for name, mutate, text in (
+            ('extra_file_in_attempt_01_refused', lambda p: (p / 'deploy/attempt_01/notes.txt').write_text('x'), '历史已偏离登记状态'),
+            ('attempt_01_missing_refused', lambda p: shutil.rmtree(p / 'deploy/attempt_01'), '历史已偏离登记状态: v0.83.3 deploy/attempt_01 missing'),
+            ('deploy_dir_missing_refused', lambda p: shutil.rmtree(p / 'deploy'), 'deploy/attempt_01 missing'),
+            ('evidence_dir_missing_refused', lambda p: shutil.rmtree(p), 'evidence dir missing'),
+            ('deploy_attempt_02_empty_refused', lambda p: (p / 'deploy/attempt_02').mkdir(), 'not exactly [attempt_01]'),
+            ('deploy_attempt_02_full_copy_refused', lambda p: shutil.copytree(p / 'deploy/attempt_01', p / 'deploy/attempt_02'), 'deploy/attempt_02'),
+            ('deploy_extra_file_refused', lambda p: (p / 'deploy/README.txt').write_text('x'), 'not exactly [attempt_01]'),
+            ('launch_dir_empty_refused', lambda p: (p / 'launch').mkdir(), '历史已偏离登记状态: v0.83.3 launch/ exists'),
+            ('launch_attempt_01_refused', lambda p: (p / 'launch/attempt_01').mkdir(parents=True), 'launch is one-shot over the three versions'),
+            ('preflight_dir_empty_refused', lambda p: (p / 'preflight').mkdir(), '历史已偏离登记状态: v0.83.3 preflight/ exists'),
+            ('preflight_attempt_01_refused', lambda p: (p / 'preflight/attempt_01').mkdir(parents=True), 'preflight/attempt_01'),
+            ('unregistered_dir_refused', lambda p: (p / 'regression_v0834').mkdir(), "历史已偏离登记状态: v0.83.3 evidence has unregistered entries: ['regression_v0834']"),
+            ('unregistered_top_level_file_refused', lambda p: (p / 'notes.json').write_text('{}'), '历史已偏离登记状态: v0.83.3 evidence has unregistered entries'),
+            ('attempt_under_local_test_dir_refused', lambda p: (p / 'wsl/attempt_01').mkdir(), "other than deploy/attempt_01: ['wsl/attempt_01']"),
+            ('exit_code_rewritten_3_refused', rewrite(b'"exit_code": 5', b'"exit_code": 3'), 'attempt.json: remote exit code 3, not 5'),
+            ('stop_reasons_rewritten_refused', rewrite(b'"stop_reasons": ["bound_files_present_and_equal"]',
+                                                       b'"stop_reasons": ["bound_files_present_and_equal", "config_sha"]'), 'preflight_verdict stop_reasons'),
+            ('bad_rewritten_refused', rewrite(b'"bad": ["SERIAL_CONFIG_C2_DRAFT.json"]', b'"bad": ["SERIAL_CONFIG_C2_DRAFT_v2.json"]'),
+             "bad ['SERIAL_CONFIG_C2_DRAFT_v2.json']")):
+        case('v0833_' + name, lambda tmp, m=mutate, t=text: refused_everywhere(tmp, 3, m, t))
     for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
         case(fn.__name__, fn)
+    now = {str(p): tree(p) for p in (REAL2, REAL3, PROVF)}
     out = {'cases': RESULTS, 'details': DETAILS, 'runner_sha256': hashlib.sha256((TOOLS / 'run_c2_v4_1.py').read_bytes()).hexdigest(),
-           'real_v0832_evidence_unchanged': tree(REAL) == REAL_BEFORE, 'real_v0832_evidence_entries': len(REAL_BEFORE),
-           'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) and tree(REAL) == REAL_BEFORE else 'FAIL'}
+           'real_unchanged': now == BEFORE, 'real_entries': {k: len(v) for k, v in BEFORE.items()},
+           'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) and now == BEFORE else 'FAIL'}
     print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
     return 0 if out['status'].startswith('PASS') else 1
 
--- cl83_3_c2_tools/tests/check_untouched.py
+++ cl83_4_c2_tools/tests/check_untouched.py
@@ -1,8 +1,10 @@
-"""CL v0.83.3: the directories this task must not change (prompt §0, §3), against the full SHA snapshot taken at the
-start of this task (evidence/START_SNAPSHOT.sha256, sha256sum format, relative to T5) and their own bound records:
+"""CL v0.83.4 (derived from tests_v0833/check_untouched.py): the directories this task must not change (prompt §0, §3),
+against the full SHA snapshot taken at the start of this task (evidence/START_SNAPSHOT.sha256, sha256sum format,
+relative to T5) and their own bound records:
   cl75_driver_v4    138 files, the erratum ERRATUM_SERIAL_RUN_REPORT_v4_r1.md ad8b49f5... among them;
-  cl83_driver_v4_1, cl81_c2_resume, cl83_1_c2_tools, cl83_stage_b;
-  cl83_2_c2_tools   with evidence/deploy/attempt_01 (its 6 files against the SHAs bound in prompt §0 / the runner).
+  cl83_driver_v4_1  (the config b8515647), cl81_c2_resume (the provenance file 3dd2951a), cl83_1_c2_tools,
+  cl83_2_c2_tools   with evidence/deploy/attempt_01 (6 files, PRIOR_ATTEMPT), cl83_stage_b,
+  cl83_3_c2_tools   with evidence/deploy/attempt_01 (6 files, V833_ATTEMPT) and its three tools, cl83_3_stage_b.
 Every directory: identical to the snapshot (same file set, same bytes), no __pycache__.
 argv: <START_SNAPSHOT.sha256>"""
 import hashlib
@@ -17,16 +19,24 @@
 sys.path.insert(0, str(TOOLS))
 import run_c2_v4_1 as R  # noqa: E402
 
-DIRS = ('cl75_driver_v4', 'cl83_driver_v4_1', 'cl81_c2_resume', 'cl83_1_c2_tools', 'cl83_2_c2_tools', 'cl83_stage_b')
+DIRS = ('cl75_driver_v4', 'cl83_driver_v4_1', 'cl81_c2_resume', 'cl83_1_c2_tools', 'cl83_2_c2_tools', 'cl83_stage_b', 'cl83_3_c2_tools',
+        'cl83_3_stage_b')
 BOUND = {'cl75_driver_v4/ERRATUM_SERIAL_RUN_REPORT_v4_r1.md': 'ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016',
-         'cl83_2_c2_tools/REPORT.md': 'd77ed128c28d58e9f0ed38ccf9685a3c73040bd9978382808f9c86a871bf8cbc',
-         'cl83_2_c2_tools/remote_c2_v4_1.py': '98b5b31dc78b7c80a648ed3ffd9d3bdec25520e511edc4a8de9892804e44d907',
+         'cl83_driver_v4_1/config/SERIAL_CONFIG_C2_v4_1_DRAFT.json': 'b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f',
+         'cl81_c2_resume/SERIAL_CONFIG_C2_DRAFT.json': '3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02',
+         'cl83_3_c2_tools/REPORT.md': '76e78c94f6bba6d3d69e3550b89afb8279340f436aff6988bb236770ac548dc9',
+         'cl83_3_c2_tools/remote_c2_v4_1.py': 'a74baa8d86fcb4ab26342bb363eb1346246f4c7d2e921e7da98ef5dc66333dda',
+         'cl83_3_c2_tools/run_c2_v4_1.py': 'fd78d1d8f92e4bb28f0f721fa54e6044a66bbeb8157b010629f4c5229137b5a8',
+         'cl83_3_c2_tools/poll_c2.py': '543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21',
+         'cl83_3_c2_tools/PROMPT_CL_v0_83_3_c2_tools_patch_local.md': '78dc6b2772dfd6fc991b4a1649ba715750a259f4a9f4059c60bd22102f30d4f1',
+         'cl83_3_c2_tools/APPROVAL_NOTE_CL_v0_83_3.md': 'b5b25c960935cf77cca5e2dc3da83007b847d42fed16f2ab0ed85e5453fcffc3',
+         'cl83_3_stage_b/PROMPT_CL_v0_83_3_stage_B_deploy.md': 'b8713da8a3d08cb4dc54c035c70c7ce275d3d7e7b4c04c2bd929752a564f9bc7',
+         'cl83_3_stage_b/APPROVAL_NOTE_CL_v0_83_3_stage_B.md': '6ba7c266e76798786cc76f7cff93f57f988151907316e0b17ac354b7a0f4a0f3',
+         'cl83_3_stage_b/STAGE_B_REPORT.md': 'c22a1792e8357546d5f2e47087ee5f26672dbb98b4964ae8610900bd85a77039',
+         'cl83_3_stage_b/STAGE_B_PROCESS_SCANS.jsonl': 'b7c355d22ff1f6276d0fb0b192b8a3cab4d084a6306022b3b26eb45a3fa91cb9',
          'cl83_2_c2_tools/run_c2_v4_1.py': '6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c',
-         'cl83_2_c2_tools/poll_c2.py': '543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21',
-         'cl83_stage_b/STAGE_B_REPORT.md': '01a31cd619d2b0da970f870c631c9884c0ac7e2543c6cce35e53e84a6e6b903d',
-         'cl83_stage_b/STAGE_B_process_scan_pre_deploy.jsonl': 'ca1b65e475caff46d237b46613232b784d26964fa5a0eaada209482d06092ee3',
-         'cl83_1_c2_tools/REPORT.md': '29e6b165bbf28a46a2fc765dc659ccf235476c541bfcfccbe2f85279ea472f2f',
-         **{'cl83_2_c2_tools/evidence/deploy/attempt_01/' + k: v for k, v in R.PRIOR_ATTEMPT.items()}}
+         **{'cl83_2_c2_tools/evidence/deploy/attempt_01/' + k: v for k, v in R.PRIOR_ATTEMPT.items()},
+         **{'cl83_3_c2_tools/evidence/deploy/attempt_01/' + k: v for k, v in R.V833_ATTEMPT.items()}}
 
 
 def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
@@ -49,12 +59,13 @@
         out[d] = r
     out['bound'] = {k: {'sha256': sha(T5 / k), 'ok': sha(T5 / k) == v} for k, v in BOUND.items()}
     out['cl75_driver_v4']['is_138_files'] = out['cl75_driver_v4']['files_now'] == 138
-    out['cl83_2_c2_tools_evidence_entries'] = sorted(p.name for p in (T5 / 'cl83_2_c2_tools/evidence').iterdir())
-    out['cl83_2_c2_tools_deploy_entries'] = sorted(p.name for p in (T5 / 'cl83_2_c2_tools/evidence/deploy').iterdir())
+    for v in ('cl83_2_c2_tools', 'cl83_3_c2_tools'):
+        out[v + '_evidence_entries'] = sorted(p.name for p in (T5 / v / 'evidence').iterdir())
+        out[v + '_deploy_entries'] = sorted(p.name for p in (T5 / v / 'evidence/deploy').iterdir())
+        ok &= out[v + '_deploy_entries'] == ['attempt_01']
     ok &= all(v['ok'] for v in out['bound'].values()) and out['cl75_driver_v4']['is_138_files']
-    ok &= out['cl83_2_c2_tools_deploy_entries'] == ['attempt_01']
     out['t5_pycache'] = sorted(p.relative_to(T5).as_posix() for p in T5.glob('*/__pycache__')) + \
-        sorted(p.relative_to(T5).as_posix() for p in (T5 / 'cl83_3_c2_tools').rglob('__pycache__'))
+        sorted(p.relative_to(T5).as_posix() for p in (T5 / 'cl83_4_c2_tools').rglob('__pycache__'))
     ok &= not out['t5_pycache']
     out['ok'] = ok
     print(json.dumps(out, indent=1))
--- cl83_3_c2_tools/tests/rehearse_c2_tools_wsl.py
+++ cl83_4_c2_tools/tests/rehearse_c2_tools_wsl.py
@@ -1,4 +1,23 @@
-"""CL v0.83.3 (derived from tests_v0832/rehearse_c2_tools_wsl.py, kept unchanged): the same W0-W10 on the v0.83.3
+"""CL v0.83.4 (derived from tests_v0833/rehearse_c2_tools_wsl.py, kept unchanged), tree /var/tmp/cl834_c2.  Changed only
+where D-q / D-s / approval note item 4 change it:
+  * the deployed state is made the way the server got it: S1 runs the v0.83.3 remote script (cl83_3_c2_tools a74baa8d,
+    used read-only, its v0.83.3 deploy payload) in deploy mode on the fixture -- it writes the code dir and config and
+    stops with exit 5; its bound_files `bad` is itemized and includes SERIAL_CONFIG_C2_DRAFT.json (the stage B finding);
+  * W0 / W8: the v0.83.4 deploy mode, with a complete deploy-shaped payload (file items included), before and after
+    S1: exit 2, the only row is `done` (deployed false), nothing written, no ledger contact (v0.83.3: W0 a pre-deploy
+    refusal, W1 the deploy itself, W8 a pre-deploy refusal);
+  * every v0.83.4 preflight / launch: bound_files_present_and_equal is NOT taken as a whole as "fixture inherent":
+    each `bad` item is listed with its reason class -- `absent_in_fixture` (a real file the fixture does not have)
+    or another class (present with other content, non-absolute, ...) -- and the case passes only if every item is
+    absent_in_fixture, none is non-absolute, the provenance item is recorded (not looked up) and the 168 server
+    bindings are the ones observed; the S1 list minus SERIAL_CONFIG_C2_DRAFT.json must equal it exactly;
+  * W7: the launch-path waiver no longer waives that criterion whole: it waives it only if its `bad` list equals the
+    itemized absent_in_fixture list exactly (plus the two statvfs gates, unchanged);
+  * W10: the two history judges on the real fixture outputs: deployed_attempt_problems (v0.83.3 judge) on S1 -- the
+    same event chain as the server's, exit 5, deployed and verified, refused only because its stop_reasons / bad are
+    the fixture's, not the registered ones; deploy_attempt_problems (retry gate) on S1 refuses; on the v0.83.4 W0
+    output both refuse (exit 2, no deploy rows).
+CL v0.83.3 (derived from tests_v0832/rehearse_c2_tools_wsl.py, kept unchanged): the same W0-W10 on the v0.83.3
 tools, tree /var/tmp/cl833_c2; W9 additionally records the parent's exe form and the stat of its running file (the
 name-only user manager runs the root-owned python3, so parent_exe_target_root_owned holds there and W9 still stops on
 the path / PPID / cgroup evidence).  The deleted-exe case on a real kernel is wsl_dk_real_kernel.py.
@@ -30,6 +49,7 @@
 import base64
 import copy
 import hashlib
+import importlib.util
 import json
 import sys
 from pathlib import Path
@@ -46,9 +66,15 @@
 import rehearse_stage_b3_wsl as RB3  # noqa: E402
 from build_c2_config import key_diff  # noqa: E402
 
-T = '/var/tmp/cl833_c2'
+V833 = T5 / 'cl83_3_c2_tools'
+assert hashlib.sha256((V833 / 'run_c2_v4_1.py').read_bytes()).hexdigest() == 'fd78d1d8f92e4bb28f0f721fa54e6044a66bbeb8157b010629f4c5229137b5a8'
+assert hashlib.sha256((V833 / 'remote_c2_v4_1.py').read_bytes()).hexdigest() == 'a74baa8d86fcb4ab26342bb363eb1346246f4c7d2e921e7da98ef5dc66333dda'
+_spec = importlib.util.spec_from_file_location('run_c2_v4_1_v0833', str(V833 / 'run_c2_v4_1.py'))
+R3 = importlib.util.module_from_spec(_spec)  # the v0.83.3 runner, used read-only to build its deploy payload (S1)
+_spec.loader.exec_module(R3)
+T = '/var/tmp/cl834_c2'
 P = T + '/P'
-KILL = '[/]var/tmp/cl833_c2/'      # pkill -f pattern that does not match the shell running pkill itself
+KILL = '[/]var/tmp/cl834_c2/'      # pkill -f pattern that does not match the shell running pkill itself
 LAST = {}                          # raw stdout and stdin SHA of the last run_case (W10)
 FAKE_UM = r'''
 import os, subprocess, sys, time
@@ -70,6 +96,7 @@
 FIXTURE_INHERENT = {'bound_files_present_and_equal', 'four_gates_A_driver', 'four_gates_B_including_next'}
 SRC048 = T5 / 'task_D_v0_48_streaming_feasibility/sources/unitraj/datasets'
 NS = R.remote_module()
+NS3 = R3.remote_module()
 
 FAKE_DAEMON = r'''
 import json, os, socket, sys
@@ -198,11 +225,17 @@
 ns = {'PAYLOAD_B64': PB64, '__name__': 'remote_c2_v4_1'}
 exec(compile(open(SRC).read(), 'remote_c2_v4_1.py', 'exec'), ns)
 real = ns['decide_c2_v4_1']
+ITEMS = ALLOWED_BAD
 def waived(*a, **k):
     v = real(*a, **k)
     for name in WAIVED:
         c = v['checks'][name]
-        v['checks'][name] = {'ok': True, 'rehearsal_waived': True, 'real_ok': c['ok']}
+        if name == 'bound_files_present_and_equal' and not (sorted(c['bad']) == ITEMS and c['non_absolute'] == []
+                                                          and c['provenance'].get('item') and not c['provenance'].get('problems')):
+            v['checks'][name] = dict(c, rehearsal_not_waived='bad list is not exactly the itemized absent_in_fixture list')
+            continue
+        v['checks'][name] = {'ok': True, 'rehearsal_waived': True, 'real_ok': c['ok'],
+                             'waived_items': c.get('bad') if name == 'bound_files_present_and_equal' else None}
     v['stop_reasons'] = [n for n, c in v['checks'].items() if not c['ok']]
     v['all_pass'] = not v['stop_reasons']
     v['rehearsal_waived'] = sorted(WAIVED)
@@ -259,6 +292,7 @@
     wsl_ok('cat > %s/jobs/serial_driver.py' % T, stdin=SLEEPER.encode())  # a sleeper named like the driver
     wsl_ok('python3 %s/iso.py %s/isolation' % (T, P))
     wsl_ok('cat > %s/remote_c2_v4_1.py' % T, stdin=(TOOLS / 'remote_c2_v4_1.py').read_bytes())
+    wsl_ok('cat > %s/remote_c2_v4_1_v0833.py' % T, stdin=(V833 / 'remote_c2_v4_1.py').read_bytes())
     return cfg
 
 
@@ -320,8 +354,14 @@
             'reservations': rows}
 
 
-def fixture_payload(mode, rcfg, rraw, rec_raw, fx, control_expected):
-    real = prefix(R.build_payload(mode))
+def fixture_payload(mode, rcfg, rraw, rec_raw, fx, control_expected, runner=None):
+    """v0.83.4: runner R3 builds the v0.83.3 deploy payload (S1); the v0.83.4 deploy-shaped payload is the preflight
+    one with the file items and mode deploy (the v0.83.4 runner builds no deploy payload)."""
+    runner = runner or R
+    if runner is R and mode == 'deploy':
+        real = dict(prefix(R.build_payload('preflight', with_files=True)), mode='deploy')
+    else:
+        real = prefix(runner.build_payload(mode))
     p = copy.deepcopy(real)
     p['config_sha256'] = sha(rraw)
     p['ruling_files']['ruling/RESUME_EXCEPTION_RULING_dev-v1.json'] = sha(rec_raw)
@@ -335,7 +375,7 @@
     p['committed_billed'] = {r_['batch_id']: [r_['token'], next(x for x in fx['rows'] if x['token'] == r_['token'])['actual_written_bytes']]
                              for r_ in rcfg['resume']['prior_committed']}
     p['acceptance_sha256'] = fx['acceptance_sha256']
-    p['bound_count'] = len(NS['bindings'](rcfg))
+    p['bound_count'] = len(NS['provenance_split'](rcfg)[0]) if runner is R else len(NS3['bindings'](rcfg))
     changed = sorted(k for k in set(p) | set(real) if p.get(k) != real.get(k))
     return p, changed
 
@@ -350,14 +390,16 @@
     wsl_ok('cat > %s/configs/task_C_cross_stage_ledger_v1_0/production.json' % P, stdin=json.dumps(daemon_cfg).encode())
 
 
-def run_case(cfg, payload, extras=(), waive=False, wait_driver=False):
-    """One remote call under the sshd-like chain, with the fake daemon (and optional extra processes) running."""
+def run_case(cfg, payload, extras=(), waive=False, wait_driver=False, remote=None, allowed_bad=None):
+    """One remote call under the sshd-like chain, with the fake daemon (and optional extra processes) running.
+    remote: the remote script (default this version's); allowed_bad: the itemized list the W7 waiver may accept."""
     body = {k: v for k, v in payload.items() if k != '__status__'}
     pb64 = base64.b64encode(json.dumps(body, sort_keys=True).encode('utf-8')).decode('ascii')
     if waive:
-        script = WAIVE.replace('PB64', repr(pb64)).replace('SRC', repr(T + '/remote_c2_v4_1.py')).replace('WAIVED', repr(sorted(FIXTURE_INHERENT)))
+        script = WAIVE.replace('PB64', repr(pb64)).replace('SRC', repr(T + '/remote_c2_v4_1.py')).replace('WAIVED', repr(sorted(FIXTURE_INHERENT))) \
+            .replace('ALLOWED_BAD', repr(sorted(allowed_bad or [])))
     else:
-        script = 'PAYLOAD_B64 = %r\n' % pb64 + (TOOLS / 'remote_c2_v4_1.py').read_text(encoding='utf-8')
+        script = 'PAYLOAD_B64 = %r\n' % pb64 + (remote or TOOLS / 'remote_c2_v4_1.py').read_text(encoding='utf-8')
     wsl_ok('cat > %s/script.py' % T, stdin=script.encode('utf-8'))
     starts = ''.join('%s &\n' % x for x in extras)
     wait = ('for i in $(seq 1 180); do grep -qsE \'"driver_stop"|"driver_end"|"start_refused"\' %s/driver-run-*.stdout.log && break; sleep 1; done\n'
@@ -378,20 +420,46 @@
     return cp.returncode, rows, err, ops
 
 
-def retry_gate_on(case_raw, rc, stdin_sha):
-    """The runner's own check (deploy_attempt_problems) on a real remote output, as an earlier attempt dir."""
+def judge_on(judge, case_raw, rc, stdin_sha):
+    """A runner judge on a real remote output, laid out as an attempt dir (the 6 files, as run_mode writes them)."""
     import tempfile
-    d = Path(tempfile.mkdtemp(prefix='cl832_gate_'))
+    d = Path(tempfile.mkdtemp(prefix='cl834_gate_'))
     try:
-        (d / 'attempt.json').write_text(json.dumps({'exit_code': rc, 'note': None}), encoding='utf-8')
+        rec = json.dumps({'mode': 'deploy', 'attempt': 1, 'exit_code': rc, 'note': None, 'stdin_sha256': stdin_sha})
+        for n in ('attempt.json', 'SSH_EXIT.json'):
+            (d / n).write_text(rec, encoding='utf-8')
         (d / 'stdin.sha256').write_text(stdin_sha + '\n', encoding='utf-8')
         (d / 'PAYLOAD.json').write_text('{}', encoding='utf-8')
+        (d / 'stderr.raw').write_bytes(b'')
         (d / 'stdout.jsonl').write_bytes(case_raw)
-        return R.deploy_attempt_problems(d, stdin_sha)
+        return judge(d, stdin_sha)
     finally:
         __import__('shutil').rmtree(d, ignore_errors=True)
 
 
+def itemize(rows):
+    """D-q / approval note item 4: every `bad` item of bound_files_present_and_equal with its reason class, from the
+    bound_files observation of the same run."""
+    v = row(rows, 'preflight_verdict')
+    c = (v.get('checks') or {}).get('bound_files_present_and_equal') or {}
+    obs = {b['path']: b for b in row(rows, 'bound_files').get('files', [])}
+    items = []
+    for path in c.get('bad', []):
+        b = obs.get(path, {})
+        if b.get('non_absolute') or not path.startswith('/'):
+            cls, why = 'non_absolute', 'relative path: not a server file (v0.83.4 does not look it up)'
+        elif b.get('exists') is False:
+            cls, why = 'absent_in_fixture', 'real file not present in the local fixture (the fixture has no copy of it)'
+        elif b.get('is_file') and b.get('sha256') not in b.get('expected_sha256', []):
+            cls, why = 'present_other_content', 'present in the fixture with SHA %s, bound %s' % (b.get('sha256'), b.get('expected_sha256'))
+        else:
+            cls, why = 'other', json.dumps({k: b.get(k) for k in ('exists', 'is_file', 'is_symlink', 'stable', 'error')})
+        rel = path[len(P) + 1:] if path.startswith(P + '/') else path
+        items.append({'path': path, 'area': '/'.join(rel.split('/')[:2]), 'class': cls, 'reason': why})
+    return {'ok': c.get('ok'), 'count': c.get('count'), 'bad_count': len(items), 'non_absolute': c.get('non_absolute'),
+            'provenance': c.get('provenance'), 'classes': sorted({i['class'] for i in items}), 'items': items}
+
+
 def row(rows, kind):
     return next((r for r in rows if r['kind'] == kind), {})
 
@@ -432,54 +500,75 @@
         pay[mode], changed = fixture_payload(mode, rcfg, rraw, rec_raw, fx, control_expected)
         pay[mode]['__status__'] = status
         out['fixture_payload_changed_keys_' + mode] = changed
+    pay3, changed = fixture_payload('deploy', rcfg, rraw, rec_raw, fx, control_expected, runner=R3)
+    out['fixture_payload_changed_keys_v0833_deploy'] = changed
+    out['fixture_config_c2_derived_from'] = rcfg['c2']['derived_from']
     code = cfg['code_dir']
     job_driver = 'python3 %s/jobs/serial_driver.py run %s/train-s02-batch-0002' % (T, cfg['control_dir'])
     job_nondump = 'bash -c \'exec -a "sshd: thsxw@pts/1" python3 %s/jobs/sleeper.py nondump\'' % T
     wsl_ok('printf "%s/0.h5" > %s/jobs/holder.path' % (rcfg['resume']['stopped_pending_ruling'][0]['output_root'], T))
     job_holder = 'python3 %s/jobs/sleeper.py holder %s/jobs/holder.path' % (T, T)
 
-    # W0: deploy while another project job runs -> refused before any write
-    rc, rows, err, ops = run_case(cfg, pay['deploy'], extras=[job_driver])
-    pre = row(rows, 'pre_deploy_verdict')
-    c = {'exit_3': rc == 3, 'refused_on_processes_only': pre.get('stop_reasons') == ['processes_no_other_job_reference_or_unreadable'],
-         'nothing_written': RB3.wsl('test -e %s && echo y || echo n' % code).stdout.decode().strip() == 'n'
-         and 'code_deployed' not in [r['kind'] for r in rows], 'no_ledger_contact': ops == [], 'chain_confirmed': chain_ok(rows)}
-    out['W0_deploy_refused_concurrent_job'] = {'ok': all(c.values()), 'checks': c, 'scans': scans_summary(rows), 'stderr': err if not all(c.values()) else ''}
-    w0 = dict(LAST)
+    def deploy_refused_case(name, extras):
+        """v0.83.4 deploy at the remote entry: exit 2, only `done`, nothing written, no ledger contact."""
+        before = tree(P)
+        rc, rows, err, ops = run_case(cfg, pay['deploy'], extras=extras)
+        kinds = [r['kind'] for r in rows]
+        c = {'exit_2': rc == 2, 'only_done_row': kinds == ['done'], 'done_deployed_false': (rows or [{}])[-1].get('deployed') is False
+             and (rows or [{}])[-1].get('launched') is False and 'D-s' in ((rows or [{}])[-1].get('reason') or ''),
+             'tree_unchanged': tree(P) == before, 'no_ledger_contact': ops == []}
+        out[name] = {'ok': all(c.values()), 'checks': c, 'rows': rows, 'stderr': err if not all(c.values()) else ''}
+        return dict(LAST)
+
+    # W0: the v0.83.4 deploy while another project job runs and before anything is deployed -> refused at the entry
+    w0 = deploy_refused_case('W0_v0834_deploy_refused_at_entry', [job_driver])
+    out['W0_v0834_deploy_refused_at_entry']['checks']['code_dir_absent'] = RB3.wsl('test -e %s && echo y || echo n' % code).stdout.decode().strip() == 'n'
+    out['W0_v0834_deploy_refused_at_entry']['ok'] &= out['W0_v0834_deploy_refused_at_entry']['checks']['code_dir_absent']
 
-    # W1: deploy -> written, verified, full read-only criteria (only the fixture-inherent three fail), never launches
+    # S1: the deployed state made as on the server: the v0.83.3 remote script deploys (fixture setup, not a v0.83.4 run)
     before_other = tree(P + '/data')
-    rc, rows, err, ops = run_case(cfg, pay['deploy'])
+    rc, rows, err, ops = run_case(cfg, pay3, remote=V833 / 'remote_c2_v4_1.py')
     v = row(rows, 'preflight_verdict')
     kinds = [r['kind'] for r in rows]
     listing = json.loads(wsl_ok('python3 -B %s/listing.py %s/remote_c2_v4_1.py %s' % (T, T, code)).stdout.decode())
+    s1_items = itemize(rows)
     c = {'pre_deploy_pass': row(rows, 'pre_deploy_verdict').get('all_pass') is True, 'deploy_verified': row(rows, 'deploy_verified').get('ok') is True,
-         'exact_files': sorted(k for k, x in listing.items() if x['kind'] == 'f') == sorted({**pay['deploy']['code_files'], **pay['deploy']['ruling_files']})
+         'exact_files': sorted(k for k, x in listing.items() if x['kind'] == 'f') == sorted({**pay3['code_files'], **pay3['ruling_files']})
          and all(x['mode'] == '0o100444' for x in listing.values() if x['kind'] == 'f'),
-         'only_fixture_inherent_stops': set(v.get('stop_reasons') or []) == FIXTURE_INHERENT, 'exit_5_not_launched': rc == 5 and 'launch_command' not in kinds,
+         'stops_fixture_inherent_three': set(v.get('stop_reasons') or []) == FIXTURE_INHERENT, 'exit_5_not_launched': rc == 5 and 'launch_command' not in kinds,
+         'event_chain_as_server': tuple(kinds) == R.V833_EVENTS, 'v0833_bound_bad_has_provenance_record': R.V833_BAD[0] in [i['path'] for i in s1_items['items']]
+         and next(i for i in s1_items['items'] if i['path'] == R.V833_BAD[0])['class'] == 'non_absolute' and s1_items['count'] == len(NS3['bindings'](rcfg)),
          'ledger_status_only': bool(ops) and all(o == {'op': 'status'} for o in ops), 'products_untouched': tree(P + '/data') == before_other,
          'chain_confirmed': chain_ok(rows)}
-    out['W1_deploy'] = {'ok': all(c.values()), 'checks': c, 'stop_reasons': v.get('stop_reasons'), 'scans': scans_summary(rows),
-                        'start_problems': row(rows, 'start_problems').get('problems'), 'stderr': err if not all(c.values()) else ''}
-    w1 = dict(LAST)
-
-    # W10: the runner's retry gate on these two real outputs (same stdin: both came from the deploy payload)
-    g0 = retry_gate_on(w0['raw'], w0['returncode'], w0['stdin_sha256'])
-    g1 = retry_gate_on(w1['raw'], w1['returncode'], w1['stdin_sha256'])
-    c = {'same_stdin_both': w0['stdin_sha256'] == w1['stdin_sha256'], 'w0_pre_deploy_refusal_allows_retry': g0 == [],
-         'w1_deployed_refuses_retry': any('remote exit code 5' in p for p in g1) and any('write-branch events' in p for p in g1)}
-    out['W10_retry_gate_on_real_outputs'] = {'ok': all(c.values()), 'checks': c, 'w0_problems': g0, 'w1_problems': g1}
+    out['S1_v0833_deploy_fixture_setup'] = {'ok': all(c.values()), 'checks': c, 'stop_reasons': v.get('stop_reasons'), 'bound_itemized': s1_items,
+                                            'start_problems': row(rows, 'start_problems').get('problems'), 'stderr': err if not all(c.values()) else ''}
+    s1 = dict(LAST)
+    allowed = {}
 
     def preflight_case(name, extras, extra_stops, mode='preflight'):
         before = tree(P)
         rc, rows, err, ops = run_case(cfg, pay[mode], extras=extras)
         v = row(rows, 'preflight_verdict')
+        items = itemize(rows)
+        absent = sorted(i['path'] for i in items['items'] if i['class'] == 'absent_in_fixture')
+        s1_less = sorted(set(i['path'] for i in s1_items['items']) - {R.V833_BAD[0]})
+        allowed.setdefault('list', absent)
         c = {'stops_as_expected': set(v.get('stop_reasons') or []) == FIXTURE_INHERENT | extra_stops, 'exit_3': rc == 3,
              'not_launched': 'launch_command' not in [r['kind'] for r in rows], 'tree_unchanged': tree(P) == before,
              'ledger_status_only': bool(ops) and all(o == {'op': 'status'} for o in ops), 'chain_confirmed': chain_ok(rows),
-             'start_problems_empty': row(rows, 'start_problems').get('problems') == []}
+             'start_problems_empty': row(rows, 'start_problems').get('problems') == [],
+             'bound_bad_each_absent_in_fixture': items['classes'] == ['absent_in_fixture'] and items['non_absolute'] == [],
+             'bound_bad_equals_s1_minus_provenance_record': absent == s1_less and absent == allowed['list'],
+             'bound_count_168_server_bindings': items['count'] == pay[mode]['bound_count'] == len(NS['provenance_split'](rcfg)[0]),
+             'provenance_item_recorded_not_looked_up': ((items['provenance'] or {}).get('item') or {}).get('path') == R.V833_BAD[0]
+             and items['provenance'].get('looked_up_on_server') is False and items['provenance'].get('problems') == []
+             and row(rows, 'provenance_item').get('item') == items['provenance']['item'],
+             'provenance_record_not_in_bound_files': R.V833_BAD[0] not in [b['path'] for b in row(rows, 'bound_files').get('files', [])]}
         out[name] = {'ok': all(c.values()), 'checks': c, 'stop_reasons': v.get('stop_reasons'), 'scans': scans_summary(rows),
+                     'bound_itemized': {k: items[k] for k in ('count', 'bad_count', 'classes', 'non_absolute', 'provenance')},
                      'stderr': err if not all(c.values()) else ''}
+        if name == 'W2_preflight':
+            out[name]['bound_itemized']['items'] = items['items']
     # the extra process is seen by all three scans; with the isolation-time scan not clean the isolation ledgers are
     # not opened at all, so that criterion fails too (by design)
     proc = {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference', 'isolation_no_reference_all_opened_unchanged'}
@@ -509,15 +598,17 @@
     out['W9_preflight_sd_pam_under_name_only_user_manager']['ok'] &= all(c.values())
     preflight_case('W6_launch_real_criteria_refuses', [], set(), mode='launch')
 
-    # W7: launch under the rehearsal waiver of the three fixture-inherent criteria -> the launcher runs once
-    rc, rows, err, ops = run_case(cfg, pay['launch'], waive=True, wait_driver=True)
+    # W7: launch under the rehearsal waiver: the two statvfs gates, and bound_files only for exactly the itemized list
+    rc, rows, err, ops = run_case(cfg, pay['launch'], waive=True, wait_driver=True, allowed_bad=allowed['list'])
     v = row(rows, 'preflight_verdict')
     lc = row(rows, 'launch_command')
     started = row(rows, 'driver_started')
     logs = RB3.wsl('cat %s/driver-run-train-s02-batch-0002-*.stdout.log' % cfg['control_dir']).stdout.decode().splitlines()
     ev = [json.loads(l) for l in logs if l.startswith('{')]
     bend = next((e for e in ev if e.get('event') == 'batch_end'), {})
+    bw = (v.get('checks') or {}).get('bound_files_present_and_equal') or {}
     c = {'waived_exactly_three': v.get('rehearsal_waived') == sorted(FIXTURE_INHERENT) and v.get('all_pass') is True,
+         'bound_waived_only_itemized_list': bw.get('rehearsal_waived') is True and sorted(bw.get('waived_items') or []) == allowed['list'],
          'launch_called_once': [r['kind'] for r in rows].count('launch_command') == 1,
          'argv_exact': (lc.get('cmd') or [])[4:] == ['launch', cfg['control_dir'] + '/' + R.CONFIG_NAME, pay['launch']['config_sha256'],
                                                     'train-s02-batch-0002', 'train-s02-batch-0001'],
@@ -531,20 +622,26 @@
                                                 'real_values_of_waived': {n: v['checks'][n].get('real_ok') for n in FIXTURE_INHERENT} if v.get('checks') else None,
                                                 'stderr': err if not all(c.values()) else ''}
 
-    # W8: deploy again -> refused, nothing written
-    before = tree(P)
-    rc, rows, err, ops = run_case(cfg, pay['deploy'])
-    pre = row(rows, 'pre_deploy_verdict')
-    c = {'exit_3': rc == 3, 'code_dir_exists_refused': 'code_dir_absent_before_deploy' in (pre.get('stop_reasons') or [])
-         and 'config_file_absent_before_deploy' in (pre.get('stop_reasons') or []), 'nothing_written': tree(P) == before and 'code_deployed' not in [r['kind'] for r in rows],
-         'no_ledger_contact': ops == []}
-    out['W8_deploy_again_refused'] = {'ok': all(c.values()), 'checks': c, 'stop_reasons': pre.get('stop_reasons'), 'stderr': err if not all(c.values()) else ''}
+    # W8: the v0.83.4 deploy on the deployed fixture -> refused at the entry, nothing written
+    deploy_refused_case('W8_v0834_deploy_refused_on_deployed_state', [])
+
+    # W10: the two history judges on the real fixture outputs (S1 by the v0.83.3 tool, W0 by this one)
+    j3_s1 = judge_on(R.deployed_attempt_problems, s1['raw'], s1['returncode'], s1['stdin_sha256'])
+    g_s1 = judge_on(R.deploy_attempt_problems, s1['raw'], s1['returncode'], s1['stdin_sha256'])
+    j3_w0 = judge_on(R.deployed_attempt_problems, w0['raw'], w0['returncode'], w0['stdin_sha256'])
+    g_w0 = judge_on(R.deploy_attempt_problems, w0['raw'], w0['returncode'], w0['stdin_sha256'])
+    c = {'s1_v0833_judge_refuses_only_on_fixture_stops': len(j3_s1) == 2 and any('preflight_verdict stop_reasons' in p for p in j3_s1)
+         and any('bound_files_present_and_equal bad' in p for p in j3_s1),
+         's1_retry_gate_refuses': any('remote exit code 5, not 3' in p for p in g_s1) and any('write-branch events' in p for p in g_s1),
+         'w0_both_refuse': any('remote exit code 2, not 5' in p for p in j3_w0) and any('remote exit code 2, not 3' in p for p in g_w0)}
+    out['W10_history_judges_on_real_fixture_outputs'] = {'ok': all(c.values()), 'checks': c, 's1_v0833_judge': j3_s1, 's1_retry_gate': g_s1,
+                                                         'w0_v0833_judge': j3_w0, 'w0_retry_gate': g_w0}
 
     RB3.wsl('pkill -u $(id -u) -f "%s"' % KILL)
     RB3.wsl('rm -rf %s' % T)
     out['wsl_tree_removed'] = RB3.wsl('test -e %s && echo present || echo absent' % T).stdout.decode().strip()
     out['remote_sha256'] = sha((TOOLS / 'remote_c2_v4_1.py').read_bytes())
-    ok = all(v['ok'] for k, v in out.items() if k[:1] == 'W') and out['wsl_tree_removed'] == 'absent'
+    ok = all(v['ok'] for k, v in out.items() if k[:1] in 'WS' and isinstance(v, dict) and 'ok' in v) and out['wsl_tree_removed'] == 'absent'
     out['status'] = 'PASS (夹具测试 / 快照演练通过)' if ok else 'FAIL'
     print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
     return 0 if ok else 1
--- cl83_3_c2_tools/tests/test_unchanged_vs_v0832.py
+++ cl83_4_c2_tools/tests/test_unchanged_vs_v0833.py
@@ -1,7 +1,10 @@
-"""CL v0.83.3: every top-level function / class / assignment of the three tools against v0.83.2 (cl83_2_c2_tools,
-SHA-checked): the changed and added sets must be exactly the ones the patch names (prompt §1; D-k, D-l, version and
-lines); everything else byte-identical (AST source segment).  Explicitly: deploy_attempt_problems, strict_jsonl,
-WRITE_BRANCH and gate byte-identical (prompt §1(b)); the 15 functions taken verbatim from v4 stage C / B still verbatim."""
+"""CL v0.83.4 (derived from tests_v0833/test_unchanged_vs_v0832.py): every top-level function / class / assignment of the
+three tools against v0.83.3 (cl83_3_c2_tools, SHA-checked): the changed and added sets must be exactly the ones the
+patch names (prompt §1; D-q, D-r, D-s, version and lines); nothing removed; everything else byte-identical (AST source
+segment).  Explicitly unchanged: bindings (the D-q split wraps it), the v0.83.2 history check and its judge
+(prior_version_problems, prior_judge, deploy_attempt_problems, strict_jsonl, WRITE_BRANCH, PRIOR_*), the retry gate
+and the approval-line rule, the process scan and ProcFS (D-k), deploy / decide_pre_deploy (kept, no longer reachable),
+launch; the 15 functions taken verbatim from v4 stage C / B still verbatim."""
 import ast
 import hashlib
 import json
@@ -12,21 +15,26 @@
 HERE = Path(__file__).resolve().parent
 TOOLS = HERE.parent
 T5 = TOOLS.parent
-OLD = T5 / 'cl83_2_c2_tools'
-OLD_SHA = {'remote_c2_v4_1.py': '98b5b31dc78b7c80a648ed3ffd9d3bdec25520e511edc4a8de9892804e44d907',
-           'run_c2_v4_1.py': '6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c',
+OLD = T5 / 'cl83_3_c2_tools'
+OLD_SHA = {'remote_c2_v4_1.py': 'a74baa8d86fcb4ab26342bb363eb1346246f4c7d2e921e7da98ef5dc66333dda',
+           'run_c2_v4_1.py': 'fd78d1d8f92e4bb28f0f721fa54e6044a66bbeb8157b010629f4c5229137b5a8',
            'poll_c2.py': '543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21'}
 EXPECTED = {
-    'remote_c2_v4_1.py': {'changed': {'ProcFS', 'companion_first_look', 'user_manager_companion', 'TOOL_VERSION', 'USER_MANAGER_EXES'},
-                          'added': {'EXE_STAT_FIELDS'}},
-    'run_c2_v4_1.py': {'changed': {'run_mode', 'TOOL_VERSION', 'APPROVALS'},
-                       'added': {'top_segments', 'prior_judge', 'prior_version_problems', 'across_versions', 'PRIOR_DIR', 'PRIOR_EV',
-                                 'PRIOR_RUNNER', 'PRIOR_ATTEMPT', 'PRIOR_STDIN_SHA', 'PRIOR_LOCAL', 'PRIOR_SAME'}},
+    'remote_c2_v4_1.py': {'changed': {'TOOL_VERSION', 'observe', 'decide_c2_v4_1', 'main'},
+                          'added': {'PROVENANCE_AT', 'PROVENANCE', 'provenance_split'}},
+    'run_c2_v4_1.py': {'changed': {'TOOL_VERSION', 'APPROVALS', 'build_payload', 'across_versions', 'run_mode'},
+                       'added': {'MODES', 'PROVENANCE_FILE', 'V833_EV', 'V833_ATTEMPT', 'V833_STDIN_SHA', 'V833_LOCAL', 'V833_EVENTS',
+                                 'V833_STOP', 'V833_BAD', 'STATE', 'binding_pairs', 'provenance_problems', 'deployed_attempt_problems',
+                                 'v0833_history_problems'}},
     'poll_c2.py': {'changed': set(), 'added': set()}}
 MUST_BE_SAME = {'run_c2_v4_1.py': ['deploy_attempt_problems', 'strict_jsonl', 'WRITE_BRANCH', 'gate', 'approval_line', 'attempt_dirs',
-                                   'build_payload', 'script_for', 'control_expected'],
-                'remote_c2_v4_1.py': ['scan_processes', 'observe', 'deploy', 'main', 'launch', 'decide_c2_v4_1', 'decide_pre_deploy',
-                                      'read_items', 'cgroup_path', 'visible_paths', 'hits_of', 'own_chain', 'SD_PAM_HISTORY']}
+                                   'script_for', 'control_expected', 'summary_payload', 'prior_judge', 'prior_version_problems', 'top_segments',
+                                   'PRIOR_DIR', 'PRIOR_EV', 'PRIOR_RUNNER', 'PRIOR_ATTEMPT', 'PRIOR_STDIN_SHA', 'PRIOR_LOCAL', 'PRIOR_SAME',
+                                   'B', 'SSH', 'REMOTE', 'TIMEOUT'],
+                'remote_c2_v4_1.py': ['bindings', 'scan_processes', 'ProcFS', 'user_manager_companion', 'companion_first_look', 'deploy',
+                                      'decide_pre_deploy', 'payload_files', 'launch', 'read_items', 'cgroup_path', 'visible_paths', 'hits_of',
+                                      'own_chain', 'SD_PAM_HISTORY', 'USER_MANAGER_EXES', 'EXE_STAT_FIELDS', 'control_state_problems',
+                                      'expected_control', 'MODES', 'PLAN']}
 V4_REUSED = {'remote_stage_c.py': (T5 / 'cl75_driver_v4/stage_c/remote_stage_c.py', ['emit', 'run', 'sha_file', 'stat_tuple', 'sha_stat', 'listing',
                                                                                     'status_rpc', 'isolation_ledger', 'bindings', 'loginctl',
                                                                                     'four_gates', 'stat_fields', 'launch']),
@@ -64,6 +72,7 @@
         out[name] = {'ok': good, 'module_docstring_changed': doc_changed, 'changed': sorted(changed), 'added': sorted(added),
                      'removed': sorted(removed), 'must_be_same_but_differ': must, 'unchanged': same, 'unchanged_count': len(same),
                      'file_identical': sha(OLD / name) == sha(TOOLS / name)}
+    ok &= out['poll_c2.py']['file_identical']
     new = defs(TOOLS / 'remote_c2_v4_1.py')
     for label, (path, names) in V4_REUSED.items():
         old = defs(path)
--- /dev/null
+++ cl83_4_c2_tools/tests/run_v0833_regression.py
@@ -0,0 +1,82 @@
+"""CL v0.83.4 regression (prompt §2 fourth item): every v0.83.3 test file, byte-identical copies in tests_v0833/ (SHA
+checked against cl83_3_c2_tools/tests/), run on the v0.83.4 tools; outputs in evidence/regression_v0833/.
+Two runs per file where the first cannot list its cases:
+  as_is  -- the file as it is (python -B <file>).
+  shim   -- the same file, unchanged, after the v0.83.4 runner module has been imported and ONE entry added to its
+            APPROVALS dict: 'deploy' -> the v0.83.3 deploy line.  The v0.83.3 tests compute deploy lines and build a
+            deploy payload through APPROVALS (KeyError / AssertionError at import otherwise), so without it none of
+            their cases is listed.  The shim does not open a deploy path: run_mode refuses mode deploy by D-s before it
+            reads any approval line, and the remote script refuses deploy at its entry; both are what the listed
+            cases then show.
+Results are recorded as they come; nothing is changed to make a case pass.
+argv: [name ...]  (default: all)"""
+import hashlib
+import json
+import os
+import subprocess
+import sys
+from pathlib import Path
+
+HERE = Path(__file__).resolve().parent
+TOOLS = HERE.parent
+T5 = TOOLS.parent
+OLD = TOOLS / 'tests_v0833'
+SRC = T5 / 'cl83_3_c2_tools' / 'tests'
+EV = TOOLS / 'evidence' / 'regression_v0833'
+SHIM = r'''
+import runpy, sys
+sys.dont_write_bytecode = True
+sys.path.insert(0, sys.argv[1])
+import run_c2_v4_1 as R
+R.APPROVALS = dict(R.APPROVALS, deploy='批准 CL v0.83.3 阶段 B：deploy')  # regression shim; run_mode refuses deploy by D-s first
+path = sys.argv[2]
+sys.argv = [path] + sys.argv[3:]
+runpy.run_path(path, run_name='__main__')
+'''
+RUNS = {'test_proc_scan': ('as_is',), 'test_decide_c2_v4_1': ('as_is', 'shim'), 'test_runner_retry': ('as_is', 'shim'),
+        'test_cross_version': ('as_is', 'shim'), 'test_unchanged_vs_v0832': ('as_is',),
+        'check_untouched': ('as_is',), 'run_regression': ('as_is',), 'wsl_dk_real_kernel': ('as_is',),
+        'rehearse_c2_tools_wsl': ('as_is', 'shim')}
+ARGS = {'check_untouched': [str(T5 / 'cl83_3_c2_tools/evidence/START_SNAPSHOT.sha256')]}
+
+
+def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
+
+
+def summary(doc):
+    if not isinstance(doc, dict):
+        return None
+    cases = doc.get('cases')
+    if isinstance(cases, dict):
+        failed = {k: v.split('\n')[0][:300] for k, v in cases.items() if v != 'PASS'}
+        return {'status': doc.get('status'), 'passed': len(cases) - len(failed), 'total': len(cases), 'failed': failed}
+    flags = {k: v.get('ok') for k, v in doc.items() if isinstance(v, dict) and 'ok' in v}
+    return {'status': doc.get('status', doc.get('ok')), 'parts': flags}
+
+
+def main(argv):
+    EV.mkdir(parents=True, exist_ok=True)
+    names = argv[1:] or list(RUNS)
+    out = {}
+    for name in names:
+        f = OLD / (name + '.py')
+        same = sha(f) == sha(SRC / (name + '.py'))
+        res = {'file': str(f), 'sha256': sha(f), 'byte_identical_to_v0833': same}
+        for mode in RUNS[name]:
+            cmd = ([sys.executable, '-B', str(f)] if mode == 'as_is' else [sys.executable, '-B', '-c', SHIM, str(TOOLS), str(f)]) + ARGS.get(name, [])
+            cp = subprocess.run(cmd, capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'), timeout=5400)
+            (EV / ('%s.%s.out.json' % (name, mode))).write_bytes(cp.stdout)
+            (EV / ('%s.%s.stderr.txt' % (name, mode))).write_bytes(cp.stderr)
+            try:
+                doc = json.loads(cp.stdout.decode('utf-8'))
+            except ValueError:
+                doc = None
+            res[mode] = {'returncode': cp.returncode, 'summary': summary(doc),
+                         'stderr_tail': cp.stderr.decode('utf-8', 'replace')[-600:] if doc is None else ''}
+        out[name] = res
+    print(json.dumps(out, indent=1, ensure_ascii=False))
+    return 0
+
+
+if __name__ == '__main__':
+    raise SystemExit(main(sys.argv))
```

