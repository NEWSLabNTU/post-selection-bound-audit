# 执行任务 CL v0.83.1：C-2 部署 / 预检 / 启动工具按 v4.1 本地改写与测试（只本地；不连服务器）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.83.1：C-2 工具 v4.1 本地改写与测试」。用户对 `STAGE_A_REPORT_v4_1.md` §10 D1–D10 的裁定与批准原文一起存为批准附言并绑定；本提示与附言冲突处以附言为准。建议在 CL v0.83 的同一执行会话中继续（该会话熟悉 v4.1），仍只本地。

依据（执行方先核全 SHA，任一不符即停）：
- `cl83_driver_v4_1\`：`STAGE_A_REPORT_v4_1.md` d23c8e2fcf2817efce3e986137557d8ae597d9bd0b212ef5bd243441628abd70；`serial_driver.py` 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70；`config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f；`PAYLOAD_MANIFEST_v4_1_DRAFT.json` 4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79；`ruling\RESUME_EXCEPTION_RULING_dev-v1.json` 790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87。
- `cl81_c2_resume\`：`remote_decide_c2_draft.py` 6362fff98d95baa3741484971b643b9ff866c518b1f004760b9a149a7cbe3d01（24 项判据草案）；`C2_LAUNCH_NOTES_DRAFT.md` 4e2357fefca95078a1912b1daab8658ba526b05b03e7deb688d55a2347c4d9b5；`tests\test_c2_local.py`。
- `cl75_driver_v4\stage_b\`：`run_stage_b.py`、`remote_stage_b.py`（v4 部署方式，SHA 由执行方记录）；`cl75_driver_v4\stage_c\`：`remote_stage_c.py` 4cebace281e84b35182b70fb6e559d810be1b4f312476de8811624ae625e12bf、`run_stage_c.py` c3a3254cbf566703646e817b1ea274da9e13b85af2eae7bf343da73dfc6e62cf、`poll_c.py` 45132082dc875031fb59abda7ddf01aa7b4547d4e4a63adcecf73c32cf9be3e6、`LAUNCH_NOTES.md` ca916da7e8b039a862b7cc9550a986bab0059ee1c7876649b612a3c94236e6d8（一次 SSH：预先写定的判据全部成立才 `launch`，之后只读轮询）。

## 0. 边界
- 只本地：不 SSH、不部署、不启动；不改 `cl83_driver_v4_1\`、`cl81_c2_resume\`、`cl75_driver_v4\` 中任何已有文件；新工作只写 `cl83_1_c2_tools\` 与 WSL 临时目录（用后删除）。
- v4.1 驱动、配置、裁定记录、PAYLOAD 清单按 SHA 原样使用，不为让工具通过而改动（§1(e) 除外，且仅在用户裁定要求时）。
- 只改工具，不改判据含义；判据增减只按本提示，与 v4 阶段 C 判据及 CL81 草案相比的每一处增减在报告中逐条列出。未决项标「待裁定」。

## 1. 实现（新目录 `cl83_1_c2_tools\`）
(a) 判据 `decide_c2_v4_1`：由 `remote_decide_c2_draft.py` 派生，保留仍适用的判据，改动与新增如下：
  1. `config_sha` / `load_config`：v4.1 配置（当前 b8515647…）加将部署的 v4.1 驱动。
  2. 代码目录分两组判据。部署前：`P/code/task_CL83_h5_serial_v4_1/` 不存在（存在即停，不覆盖、不删除）。部署后：恰为 11 个代码文件加 `ruling/` 3 个文件，SHA 等于 PAYLOAD 清单，mode 0444，无 `__pycache__`、无多余文件。另核 v4 代码目录的 11 个文件加 `inputs/` 4 个文件与 2afe0f9f 清单相同（输入件由此读取）。
  3. `unitraj_root`：`unitraj/datasets/common_utils.py` = f26f3866…、`base_dataset.py` = c190bd89…、`autobot_dataset.py` = 620f04d3…，不符即判失败。`types.py`、`utils/__init__.py`、`utils/visualization.py` 只记录 SHA 并与本地上游 LF 副本对照，只登记、不作判据。
  4. dev-v1：失败回执 SHA = 49df3b1b…；残留 tree_state 只做 stat 实测 = c9257f7b…，与回执记录值分列；`/proc` 中没有进程引用残留目录（作判据，不是可选）；控制目录 `acceptance/` 中没有 `ACCEPTANCE_9e73a61cde494566b926dd8424c1418b.json`；RPC status 的 dev 行为 CLOSED_RESIDUAL、actual_written_bytes 22,548,795,392、task / output_root 同绑定值。
  5. `resume_start_problems_empty`：用部署的 v4.1 驱动做 `load_config` 加 `start_problems`（只读，live RPC status），返回的 evidence 原样存档。
  6. 计划：`execution_list` 恰为 2→3→4→5→1；启动参数固定为 `train-s02-batch-0002 train-s02-batch-0001`（D4），其他 through 判失败。
  7. 控制目录 = 阶段 C 结束状态 + 已知存在的 `C/supplement/` + v4.1 配置文件；`P/code/task_CL76_supplement_v1/` 已知存在，列文件与 SHA，无进程引用。
  8. 沿用：nvidia-smi rc 0；非终态只有旧 HELD 973eb53b…；第 8 批 CLOSED_RESIDUAL；第 6、7、9–20 批 COMMITTED 且与计费一致；5 批产物目录不存在、无 COMMITTED 回执、commit token 全部 ok；第 1 批全量根 ≠ 旧 HELD 根；隔离账本先查 `/proc` 引用再 `immutable=1`、读前读后 stat 不变，新读值高于配置值即判失败（不改配置）；解释器与 user manager；四闸 A / B（同一 `shared_budget.evaluate` 与公式）。
(b) 远端脚本：由 `remote_stage_b.py` / `remote_stage_c.py` 派生，观测与启动代码尽量原样复用，三种模式，每次调用只做一种：
  - `deploy`：部署前判据 → 只写新代码目录（11 个文件 + `ruling/` 3 个）与控制目录中的 v4.1 配置文件 → 逐文件核 SHA 与 mode → 全部相符后在同一次调用中跑全部只读判据并输出 → 停，绝不启动。任一不符即停，不覆盖、不删除、不重试。
  - `preflight`：只读观测加全部判据，不启动（供复查）。
  - `launch`：与 v4 阶段 C 相同——观测加全部判据，全部成立才以 `launch <配置> <SHA> train-s02-batch-0002 train-s02-batch-0001` 分离启动，否则不启动。
  - 脚本与载荷经 stdin，记录 stdin SHA；解释器及 `-B`、`-I` 用法沿用 v4 阶段 C（需要 site-packages）。
(c) 本地编排与轮询：由 `run_stage_b.py`、`run_stage_c.py`、`poll_c.py` 派生；SSH 只用 `-i`、`-o BatchMode=yes`、`-o StrictHostKeyChecking=yes`；授权行作为参数传入并写入证据。
(d) 测试（全部本地；结论只写「夹具测试 / 快照演练通过」）：
  - 判据：基准夹具全部成立；每条判据一个只让它失败的变体，至少包括：部署前目录已存在；部署后多余文件、SHA 不符、mode 不符；common_utils 不符；残留树不符；残留被进程引用；出现 ACCEPTANCE_9e73…；新读外部在途高于配置；`start_problems` 非空；启动参数终点不是第 1 批；四闸只有 B 不过、A 与 B 都不过。
  - WSL：用真实 v4.1 驱动对夹具服务器树依次跑 `deploy` → `preflight` → `launch`（夹具账本；止于驱动自身检查或第 2 批预占之前；不接触真实服务器）；再跑一次 `deploy`，须因目录已存在而停。
  - 回归：CL81 `test_c2_local.py` 与 v4 `stage_c\test_decide_c.py` 原样运行（适用部分），结果如实列出。
(e) 仅当用户提供 10/29 11:14 裁定原文（D1）：逐字存为 `ruling\USER_RULING_2026-10-29_1114.md`，加入裁定记录的 `user_sources` 与配置的 `ruling_sources`，按 `build_v4_1_config.py` 同法重建裁定记录与配置（新 SHA、键级 diff），重跑 `test_v4_1_resume.py` 与 WSL 例 1、2，PAYLOAD 清单随之更新；否则不改。

## 2. 交付
`cl83_1_c2_tools\REPORT.md`：全部新文件 SHA；三种模式的本地命令与远端命令全文；判据清单（与 v4 阶段 C、CL81 草案逐条对照）及每个期望值的来源；测试结果；未改动核对（`cl75_driver_v4\` 138 个文件加已知新增 `ERRATUM_SERIAL_RUN_REPORT_v4_r1.md` ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016；`cl83_driver_v4_1\`；`cl81_c2_resume\`）；未决项。交付后停。阶段 B（`deploy`，一次 SSH）与阶段 C（`launch` 加只读轮询）各自另批。
