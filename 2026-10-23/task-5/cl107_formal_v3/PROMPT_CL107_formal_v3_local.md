# CL107：重排后的正式训练 v3 本地准备（冻结等价补充、配置 v3、预跑工具）

工作目录：`D:\Codex\2026-10-23\task-5`。新建 `cl107_formal_v3\`，本任务的所有新文件只放在这里。
**只做本地工作：不连服务器、不发 SSH、不申请启动。** 剩余 19 个根的重排作业（PID 301192）正在服务器上运行，不要触碰它，也不要修改 `cl104_repack\` 下的任何文件，只读。

## 0. 背景（只读依据，先逐个核 SHA，任何一项不符立即停下报告）
- 裁定：`plan_2026-10-31_first_training\RULINGS_2026-11-06_1157_repack.md`（cca4c203…）。用户 11-07 10:16 另行同意：`load_num_workers` 由 2 改为 4，并在预跑中测量确认。
- 正式申请 v2：`cl98_server_test_d0_tools\cl99_formal\FORMAL_RUN_APPLICATION_v2.md` 及同目录 `FINAL_SHA_FORMAL.txt`、`DELIVERY_MANIFEST_FORMAL.sha256`、`make_config_diff.py`、`rev10\`。
- 旧运行的 manifest：服务器上 formal-s20261006-main 的 `sample_manifest.jsonl`，SHA `a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430`（本地不需要内容）。
- 重排工具与证据：`cl104_repack\`（`FINAL_SHA_CL104r2.txt` 9834d109…，`FINAL_SHA_CL106r2.txt` 479f4f14…）；`compare_manifest_identity.py`；`job_repack.py` 第 647 行的 override（新根 `h5_dir` 为 `P/data/h5_trainorder/<root_id>`，`train_data_path` 为 `data/<root_id>/h5_trainorder`）与第 699–735 行的 rev10 读取路径；证据在 `cl104_repack\evidence\repack_status_pilot\read_03\` 和 `cl104_repack\evidence\repack_status_rest\read_02\`（之后还会有 read_03）。
- 已核事实：`repack_h5.py` 保留 `file_list.pkl` 的键与键顺序，只改 `h5_path`；application v2 中各根 `artifact_sha256` 等于旧 `0.h5` 的 SHA-256（例：0007 为 `5d446292…`）。

## A. 冻结等价补充（草稿 + 生成脚本）
1. 写 `make_addendum.py`：只从证据目录读取 done 记录与 verify 输出（按 `FILE_NAME_MAP.json` 定位，逐个核 SHA），生成 `EQUIVALENCE_TABLE.json` 与 Markdown 表。每根一行：root_id、h_count、旧/新 `0.h5` SHA、旧/新 `file_list.pkl` SHA、verify `passed` 与 `problem_count`、同输入 order-only `passed`、`small_data_drift`（count/max/p99/median，MiB）、`u_before_close`/`u_after_close`、committed 字节、账本 artifact_id 与 token、证据文件路径与 SHA。旧 SHA 必须与 application v2 的 `train_roots[*].artifact_sha256` 逐一相等，否则停。
2. 尚无证据的根标为「待填」，不得猜。剩余阶段终态之后重跑脚本即可补齐，不要求本轮补齐。
3. 写 `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md`，含：
   - 等价的定义：组集合与键相同；每个数据集的 dtype、shape 与字节相同；根组 attrs 相同；`file_list.pkl` 的键与键顺序相同，只有 `h5_path` 不同。
   - 不等价之处：物理布局与整文件 SHA 不同，所以 `artifact_sha256` 新旧有映射；小数据集存放位置有偏移（只报告）。
   - 服务器 HDF5 为 2.0.0，本机测试为 1.10.7。
   - 账本 COMMITTED 只代表空间。
   - 全量 order-only 的结论栏（待剩余阶段终态）。
   - 签字栏留空。
   不写任何「已验收」字样。

## B. 正式配置 v3 与正式申请 v3 草稿
1. 以 v2 的入口配置为基础生成 v3，**只允许改这些字段**：
   - 20 个根的 `train_roots[*].h5_dir`、`train_roots[*].train_data_path`、`train_roots[*].artifact_sha256`（新值来自 A 的表；待填的根保持占位，并标明 v3 尚不可冻结）；
   - `load_num_workers`（以及 `decisions.load_num_workers`）由 2 改为 4；
   - 运行身份与输出路径（新 run 名，例如 `formal-s20261006-v3`，不得与旧 run 冲突；若命名规则另有约束，照约束办，不确定就停下）；
   - 由上述改动直接引起的派生 SHA 字段。
2. 若还有其他字段必须改，例如 `file_list` 的 SHA 绑定、frozen 清单的生成规则，或 `check_read_layout` 对路径的要求，**停下报告**，不要自行扩大改动范围。
3. 用现有 `make_config_diff.py` 生成 `CONFIG_DIFF_v2_TO_v3.json`，人工逐项列出每个改动字段及理由。
4. 写 `FORMAL_RUN_APPLICATION_v3_DRAFT.md`：沿用 v2 的结构，标出与 v2 的全部差异，并说明这次是从头运行（不设 parent，不做 F8② 续跑），旧 run 的 checkpoint 不用于这次运行。

## C. 预跑工具（只写本地，不启动）：数据身份核对 + workers 2/4 吞吐与内存
作用：正式启动前，用 v3 配置和同一条 rev10 读取路径，确认训练样本序列与旧运行完全相同，并测量 workers 4。**不建模型、不建优化器、`CUDA_VISIBLE_DEVICES=''`。**
1. 构建数据集，复用 `job_repack.py` 第 699–735 行的方式：`entry_config.resolve`、`load_runtime`、`check_bound_sources`、`check_read_layout`、`resolve_model_config`、`build_dataset`。按 `train_entry.py` 写 `sample_manifest.jsonl` 时用的同一个函数生成全部 705,832 行（**调用原函数，不要重写**）。然后用 `compare_manifest_identity.py` 的逻辑与旧 manifest（a5a28b88）比较 (root_id, h5_name, record_key) 序列：必须逐行相同，并输出旧→新 artifact 映射；不一致就以 `identity_mismatch` 停下。
2. 吞吐测量：根 0002（新文件），每次测量前用 CL106 的驱逐方式（读其他根约 90 GiB），并在计时前做驻留检查（要求 <10%，否则记为 inconclusive）。依次测 workers 2 和 workers 4，各按请求顺序读 20,000 个样本，batch 128。每次记录：样本/s、单样本读取时间 p50/p90、峰值进程树 PSS（复用 WK r2 的测法，见 `cl98_server_test_d0_tools\tpack_wk_r2\job_rb.py`），以及 M = min(50% MemTotal, 50% 测前 MemAvailable)。顺序固定为先 2 后 4，并在报告中披露顺序效应风险。
3. 判定规则（写进工具和申请）：samples/s(4) ≥ samples/s(2) 且 workers 4 的峰值 ≤ M → `workers4_confirmed`；否则 → `workers4_not_confirmed`，停下等用户裁定，不自动退回 2。
4. 启动前置条件：剩余阶段已有 `terminal.json` 且 state 为 `completed_verified`；能拿到 `repack.process.lock`。
5. 账本：本预跑只写少量 json，不做预占。若现有规则要求预占，停下报告。
6. 用 `runner_common_cl98.py`（651a0137…）的模式写本地启动/状态 runner 和申请草稿 `PRERUN_REQUEST_DRAFT.md`：
   - 批准行：`批准 CL107：重排后预跑作业脱离启动`、`批准 CL107：重排后预跑作业状态读取`；
   - 写清楚 stdin SHA；
   - 一次启动 SSH、不重试；
   - 估计耗时（推断，给出依据）。

## 测试（只写这些，不加其他测试）
在 WSL 下运行，环境与 CL104/CL106 相同：
1. `make_addendum.py`：用 fixture 证据生成一张表；旧 SHA 与 v2 不符时停下；有根缺证据时标「待填」。
2. 配置 v3：diff 只包含 B 中允许的字段；有任何其他字段改变就失败。
3. 预跑身份比较：序列相同 → 通过；交换两行 → `identity_mismatch`；少一行 → `identity_mismatch`。
4. 判定规则：4 等于 2 → confirmed；4 快但内存超过 M → not_confirmed；4 慢 → not_confirmed；驻留 ≥10% → inconclusive。
5. CL104 的 `test_repack.py`（33 项）和 CL106 的 `test_job_repack.py`（18 项）重跑一遍，确认没被影响。

## 停下并报告的条件
- 任一绑定 SHA 不符。
- 需要改 B 允许范围以外的字段。
- 需要修改 rev10 入口代码（`entry_code_sha256` 会因此改变）。
- 需要账本预占。
- 读取路径规则不清楚。
- 任何需要连接服务器的步骤。

## 交回
- `cl107_formal_v3\` 的文件清单与 SHA（写成 `FINAL_SHA_CL107.txt`）。
- 每个新文件的用途，各一句。
- 配置 diff 的逐字段表。
- 预跑 stdin SHA 与估计耗时。
- 测试输出（原文末尾行）。
- 所有「待填」项及其原因。
- 一份 `REPORT_CL107.md`。

不申请启动，等审查方核过再说。
