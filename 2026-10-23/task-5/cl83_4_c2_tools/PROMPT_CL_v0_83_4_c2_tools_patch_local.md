# 执行任务 CL v0.83.4：C-2 工具补丁——`c2.derived_from` 出处项改为本地核验、跨三个版本承接尝试历史（只本地；不连服务器）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.83.4：C-2 工具补丁本地实现与测试」。用户对 D-q、D-r、D-s 的裁定与批准原文另存为批准附言并绑定；本提示与附言冲突处以附言为准。可在新的本地会话中进行，仍只本地。

背景：CL v0.83.3 阶段 B（累计第 2 次 deploy）退出码 5：部署前 6 项全部成立，14 个文件与配置已写入且 `deploy_verified` ok；部署后 35 项判据 34 项成立，唯 `bound_files_present_and_equal` 不成立，`bad` = `["SERIAL_CONFIG_C2_DRAFT.json"]`。原因（本地代码已核）：配置 b8515647 的 `c2.derived_from` = `{"path": "SERIAL_CONFIG_C2_DRAFT.json", "sha256": "3dd2951a…6a02"}` 是出处记录、相对路径，169 项绑定中唯一的相对路径；远端 `bindings(cfg)` 收集任何同时带 `path` 与 `sha256` 的字典，因而把它当成服务器上的绑定文件去查。驱动 v4.1 源码不引用 `derived_from`；该文件只在本地 `cl81_c2_resume\` 下。WSL 演练把此判据列为「夹具固有失败」，没有逐项检查 `bad` 内容，所以未能发现。服务器上已写入的代码目录与配置保留原样。

依据（执行方先核全 SHA，任一不符即停）：
- `cl83_3_c2_tools\`：`REPORT.md` 76e78c94f6bba6d3d69e3550b89afb8279340f436aff6988bb236770ac548dc9；`remote_c2_v4_1.py` a74baa8d86fcb4ab26342bb363eb1346246f4c7d2e921e7da98ef5dc66333dda；`run_c2_v4_1.py` fd78d1d8f92e4bb28f0f721fa54e6044a66bbeb8157b010629f4c5229137b5a8；`poll_c2.py` 543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21；`PROMPT_CL_v0_83_3_c2_tools_patch_local.md` 78dc6b2772dfd6fc991b4a1649ba715750a259f4a9f4059c60bd22102f30d4f1；`APPROVAL_NOTE_CL_v0_83_3.md` b5b25c960935cf77cca5e2dc3da83007b847d42fed16f2ab0ed85e5453fcffc3。v0.83.1、v0.83.2、v0.83.3 的提示与附言（含 D-k、D-l、D-m 至 D-p 的裁定）继续有效，本任务只在其上做 §1 的改动。
- `cl83_3_stage_b\`：`PROMPT_CL_v0_83_3_stage_B_deploy.md` b8713da8a3d08cb4dc54c035c70c7ce275d3d7e7b4c04c2bd929752a564f9bc7；`APPROVAL_NOTE_CL_v0_83_3_stage_B.md` 6ba7c266e76798786cc76f7cff93f57f988151907316e0b17ac354b7a0f4a0f3；`STAGE_B_REPORT.md` c22a1792e8357546d5f2e47087ee5f26672dbb98b4964ae8610900bd85a77039；`STAGE_B_PROCESS_SCANS.jsonl` b7c355d22ff1f6276d0fb0b192b8a3cab4d084a6306022b3b26eb45a3fa91cb9。
- `cl83_3_c2_tools\evidence\deploy\attempt_01\`：`PAYLOAD.json` ee0df0842aa95a2ea7443a2fa6f98cd2982796dcc7870b2c3cf7ca3c0e840f98；`SSH_EXIT.json` 849a5c234d10e2ffe90c2e9cfabcd32e71226794af247519b8321211a35a6393；`attempt.json` 2905ab9caea8d7796dcc1e7169c324e18e6539c7db8ae2c25c873a1b18e284b7；`stderr.raw` e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855；`stdin.sha256` 7f8843cd7e64ba40d491dcd60987bb3976e7385d66ef36a983fa7a8256288e62；`stdout.jsonl` ec552ec81b7a077155474a4548214182690a3042941ac57890e25f9759eb2f27。该次 stdin SHA：6e750e276177bf2b1c30f9bd83ba192324282aaec28cfbfb05927a6948de524e。
- v0.83.2 的历史（`cl83_2_c2_tools\evidence\deploy\attempt_01\` 六个文件与旧 stdin SHA 8c8a0d22…）按 v0.83.3 runner 中 `PRIOR_ATTEMPT` 的登记值，不变。
- 出处文件：`cl81_c2_resume\SERIAL_CONFIG_C2_DRAFT.json` 3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02。配置 `cl83_driver_v4_1\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f 不改。

## 0. 边界
- 只本地：不 SSH、不部署、不预检、不启动。
- 新目录 `cl83_4_c2_tools\`：工具由 `cl83_3_c2_tools\` 复制后修改。`cl83_3_c2_tools\`（含 `evidence\`）、`cl83_3_stage_b\`、`cl83_2_c2_tools\`、`cl83_1_c2_tools\`、`cl83_stage_b\`、`cl81_c2_resume\` 中已有文件一个不改；涉及这些证据的测试只在临时副本上做。
- 只做 §1 的改动；驱动、配置、裁定记录、PAYLOAD 清单、其余 34 项判据、扫描规则（含 D-k）一律不改。给出相对 v0.83.3 的 diff 全文。
- 若发现 §1 无法可靠实现，报告具体阻点，不自行添加其他例外。

## 1. 改动
(a) D-q：出处项。远端 `bindings` 只把配置中位于 `c2.derived_from` 这一确定位置的那一项（path 恰为 `SERIAL_CONFIG_C2_DRAFT.json`、sha256 恰为 3dd2951a…6a02）移出服务器端绑定，单独作为「出处项」输出（只记录，不在服务器上查找）。按位置识别，不按文件名或相对路径模式放行。除此之外，绑定集合中只要还有任何非绝对路径，`bound_files_present_and_equal` 即不成立并写明该项。其余 168 项照旧逐项核验。本地 runner 在任何模式、任何 SSH 之前核验出处文件：`cl81_c2_resume\SERIAL_CONFIG_C2_DRAFT.json` 存在、SHA 等于 3dd2951a…6a02，且配置 b8515647 中 `c2.derived_from` 的两个字段恰为上述值；任一不符即拒绝该模式。核验结果写入证据。
(b) D-r：跨三个版本承接历史。v0.83.4 的 runner 在任何模式下、SSH 之前，先按 v0.83.3 的规则只读核对 v0.83.2 历史（不变），再只读核对 v0.83.3 历史：`cl83_3_c2_tools\evidence\` 下除本地测试证据（`local`、`regression`、`regression_current`、`regression_v0831`、`regression_v0832`、`wsl`、`untouched_check.json`、`RUN_RC.txt`、`START_SNAPSHOT.sha256`）外只有 `deploy\attempt_01`；其六个文件 SHA 与上面登记值逐一相等；按旧 stdin SHA 6e750e27… 判定：输出可完整解析、首行 `nvidia_smi`、末行 `done`，远端退出码恰为 5，`pre_deploy_verdict.all_pass` 为 true，`deploy_verified.ok` 为 true，`done.deployed` 为 true、`launched` 为 false，`preflight_verdict.stop_reasons` 恰为 `["bound_files_present_and_equal"]` 且该项 `bad` 恰为 `["SERIAL_CONFIG_C2_DRAFT.json"]`，无 `launch_command` / `driver_started` 事件。任一不满足即拒绝该模式。旧证据出现名单外条目时，报告只写「历史已偏离登记状态」，不推断有工具运行。
(c) D-s：模式。v0.83.4 的 deploy 模式一律拒绝（代码已于 v0.83.3 attempt_01 部署；重新部署须先另行裁定服务器上已写入文件的处理）。preflight 只读、可重复。launch 一次性按三个版本合计：任一版本存在 launch 尝试目录即拒绝。
(d) 版本号 `cl-v0.83.4`；授权行「批准 CL v0.83.4 只读预检：preflight」「批准 CL v0.83.4 阶段 C：launch」；v0.83.2、v0.83.3 的所有授权行一律拒绝。launch 的固定参数 0002 → 0001 与远端启动命令不变。

## 2. 测试（全部本地；结论只写「夹具测试 / 快照演练通过」）
- 出处项：用真实配置 b8515647 计算绑定，得 168 项服务器绑定与 1 项出处项；出处项不进入服务器查找。以下各自使判据不成立或 runner 拒绝：配置副本中再加一项相对路径的 path/sha256；`derived_from` 改为其他文件名或其他 SHA；出处项被挪到其他位置；本地出处文件缺失或 SHA 不符（runner 在 SSH 前拒绝）。
- 判据：35 项判据中，用本次真实 stdout 第 21 行的 169 项 `bound_files` 观测值去掉出处项后重算，`bound_files_present_and_equal` 成立；其余判据期望不变。WSL 演练中该判据不再整体列为「夹具固有失败」：须逐项列出 `bad`，并区分「夹具中缺真实数据文件」与其他原因。
- 跨版本：真实的 v0.83.2、v0.83.3 证据（只读）→ preflight、launch 放行，deploy 拒绝；在临时副本上：改动、删除、增加 v0.83.3 attempt_01 的任一文件，增加 `deploy\attempt_02`、`preflight\`、`launch\` 或名单外条目，把退出码或 `stop_reasons` / `bad` 改成其他值 → 各自在三种模式下拒绝且不 SSH。任一版本已有 launch 尝试目录 → launch 拒绝。v0.83.2、v0.83.3 授权行 → 拒绝。
- 回归：v0.83.3 的全部测试在新工具上重跑，逐项列出；期望改变只限 D-q、D-r、D-s 与版本号相关用例，逐例给依据，按「原测试未过项及替代覆盖」登记。与 v0.83.3 共用、未改的函数做逐字比较（AST）。

## 3. 交付
`cl83_4_c2_tools\REPORT.md`：新文件 SHA；相对 v0.83.3 的 diff 全文；改动与附言条款的对应；测试结果；preflight 与 launch 的本地命令、远端命令与按当前绑定文件算出的 stdin SHA；未改动核对（`cl75_driver_v4\` 138 个文件含勘误 ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016；`cl83_driver_v4_1\`；`cl81_c2_resume\`；`cl83_1_c2_tools\`；`cl83_2_c2_tools\`；`cl83_3_c2_tools\`；`cl83_stage_b\`；`cl83_3_stage_b\`）；未决项。交付后停。v0.83.4 的只读预检与阶段 C（launch 加只读轮询）各自另批。
