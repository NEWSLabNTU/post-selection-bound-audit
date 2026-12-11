# DRIVER_REFERENCE_CHECK — CL v0.88.1 P2 全链源码审查（方案 B 结构）

审查日期：2026-10-30（本地 UTC+08:00）。只读本地文件，未连服务器。

**结论：审查闭合，未发现阻点。** 没有发现需要改驱动、放宽验收，或改变 1519 裁定范围以外既有条件的地方。

标注：
- 「源码已证」：结论由所引原文直接成立。
- 「须测试证」：结论依赖运行时状态，列出由哪项测试或预检覆盖。

## 0. 审查对象与依据

| 对象 | 文件（本地） | SHA-256 |
|---|---|---|
| 驱动 v4.1 | `cl83_driver_v4_1\serial_driver.py` | 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70 |
| d_parent / supervisor / run_full_autobot_h5 / verify_full_h5 / expected_set / base_dataset_provenance / ledger_client / shared_budget / dev_filter_confirm / v4_rules | `cl76_supplement_6_7\deploy\task_CL76_supplement_v1\` | 与清单 4e340c5c 的 `code_files` 逐个相符（`evidence\inputs_check.json`） |
| 账本 cross_stage_ledger.py（`c_dir` 中，配置绑定 81af7620…） | `task_D_batch6_index_gate_native_v0_4\package\C\cross_stage_ledger.py` | 81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f（= 配置 `cross_stage_ledger_sha256`） |
| 写入器 run_dynamic_autobot_sample.py（`e_dir` 中，配置绑定 74afc0e0…） | `task_D_batch6_index_gate_native_v0_4\package\E\run_dynamic_autobot_sample.py` | 74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c |

审查的假设结构，按提示 §2：
- 新配置 = 底稿 71ad3517 的 R1b 改动，加上 `stopped_pending_ruling[0].ruling_record` 改指新记录，`ruling_sources` 为原两项加第三项新批准附言；
- 新记录按提示 §3.1。

假设夹具在 `review_fixtures\`，文件名都以 `NOT_A_DEPLOY_CANDIDATE_` 开头，文件内 `status` 也写明不是部署候选。证据在 `evidence\review_check.json`。

## 1. 新增范围：读取 `stopped_pending_ruling` / `ruling_record` / `ruling_sources` 的全部位置

驱动中只有以下位置读这三项（`grep` 全文件，无遗漏）。

| # | 位置（行） | 原文（摘） | 结论 | 标注 |
|---|---|---|---|---|
| R1 | `check_resume_config` L212–214 | `stopped = resume.get('stopped_pending_ruling')` … `len(stopped) > len(EXCEPTION_BATCHES)` | 列表只含 dev-v1 一项，方案 B 不变 | 源码已证 |
| R2 | L220–222 | `lacking = [k for k in EXCEPTION_FIELDS if s.get(k) in (None, '', [], {})]` | 三项来源非空，满足 | 源码已证 |
| R3 | L235–237 | `all(is_binding(s[k]) for k in ('failure_receipt', 'close_held_receipt', 'ruling_record')) and isinstance(s['ruling_sources'], list) and all(is_binding(b) for b in s['ruling_sources'])` | 列表**长度不限**。`is_binding`（L197–199）只要求 `path` 为非空字符串、`sha256` 为 64 位十六进制，**不限目录**。runtime 目录下的记录与第三份来源都被接受 | 源码已证；假设配置经原样 `load_config` 加载为 ACCEPTED、`unbound` 为空（review_check） |
| R4 | `resume_exception_problems` L1147 | `rec = bound_json(s['ruling_record'], 'ruling_record', problems, ev)` | 读整份记录并核全 SHA；路径任意 | 源码已证 |
| R5 | L1149–1151 | `for i, b in enumerate(s['ruling_sources']): raw = read_bound_evidence(b, 'ruling_source_%d' % i, problems, ev)` | 逐项整读、核全 SHA，个数不限；第三份写入 `ev['ruling_source_2']` | 源码已证；review_check 读到 `ruling_source_2` = 96b4d6fa… |
| R6 | L1152–1161 | `want = {... 'execution_list': cfg['execution_list']}` | 新记录 `execution_list` 须等于配置的 [0003, 0004, 0005, 0001]；其余 12 个键须等于 dev-v1 绑定值（与旧记录相同） | 源码已证；review_check：新结构无 ruling 类问题；旧记录 + 新配置报 `['execution_list']` |
| R7 | L1163–1166 | `[(x.get('name'), x.get('sha256')) for x in srcs ...] != [(Path(b['path']).name, b['sha256']) for b in s['ruling_sources']]` | **名字规则**：`user_sources[i].name` 须等于配置第 i 项路径的文件名，SHA 逐项相等，**顺序与个数都必须一致** | 源码已证；review_check：两项 / 调序两个反例都报 `user_sources differ` |
| R8 | L1168–1175 | `gone = [n for n in need if not isinstance(n, str) or n not in text]` | `must_contain` 对**整份**来源文本做子串匹配。驱动无法区分子串位于用户原文段还是审查方附注段，这一层只能由本地工具核（附言实施解释 2） | 源码已证 |
| R9 | `start_problems` L1213–1218 | `stopped = {...}; found, ev = resume_exception_problems(...); problems += [...]; evidence[bid] = ev` | 先核例外，结果进 `evidence` | 源码已证 |
| R10 | `run` L1435–1442 | `common['resume_exception'] = evidence; log(event='resume_exception_checked', evidence=evidence)`；`if problems:` 写 `START_REFUSED_<run_tag>.json` 并返回 3 | 三份来源的读数都进入启动日志；任一问题即拒绝启动 | 源码已证 |

**本地复现**（真实驱动函数，未改动；`evidence\review_check.json`）：

| 用例 | ruling 类问题 |
|---|---|
| B 结构：新记录 + 三份来源 | 无 |
| 旧记录 790968ed + 新配置 | `['execution_list']`，以及 `user_sources differ` |
| 配置只列两份来源，记录三份 | `user_sources differ` |
| 配置来源调序 | `user_sources differ` |

账本行、回执、残留目录等**其余**绑定在 Windows 本地不可得，作为 5 条环境噪声列出。它们在 §5 的 WSL 成功用例中用有效夹具逐条补齐，见 REPORT。

## 2. v0.88 提示 §3 (a)–(f)，按附言一的措辞修正

### (a) 启动核对能通过

**源码已证**的条件：
- 已有回执不是 COMMITTED（L1284，`batch_receipts` 按 `control/<batch_id>/*/BATCH_RECEIPT.json` 全取，只要有一份为 COMMITTED 就拒绝）。旧 0003 回执是 FAILED_HELD_CLOSED。
- 新产物根 `…-r2` 不存在（L1282 `os.path.lexists(e['output_root'])`，只看 sequence 条目当前的 `output_root`）。
- 前序批全部覆盖（L1278–1280）：
  - 7–20 中 13 批在 `prior_committed`，0008 在 `accepted`；
  - dev-v1 在 `stopped`；
  - 0002 追加在 `prior_committed`；
  - 0006 不在 sequence。

**须测试证**：服务器上 0002 产物与回执相符（L1236–1246 tree_state、manifest），以及 dev-v1 例外各项。由 §5 的 WSL 成功用例（真实驱动 + 模拟账本 / 夹具）与将来的预检覆盖。

### (b) 新 run_tag 目录隔离；旧目录及文件不得修改，允许按绑定路径只读

| 位置 | 原文（摘） | 结论 |
|---|---|---|
| `run_entry` L1293–1294 | `bdir = control / bid / run_tag; bdir.mkdir(parents=True)` | `run_tag = 'run-%d' % time.time_ns()`（L1427）为新值。`mkdir` 不带 `exist_ok`，同名即抛错，不会进入旧目录 |
| L1384–1386 | `write_new(path, data)`（`'xb'`） | 回执排他创建 |
| `make_launcher` L399–403 | `plan_path = bdir / ...; open(plan_path, 'xb')` | 计划文件只写新目录 |
| 只读旧文件 | L1037–1042 `batch_receipts`（只读）；L1112 / L1124 dev-v1 回执（只读）；L1227 0002 回执（只读） | 旧文件只读不写 |

源码已证。旧文件逐字节不变由 §5 WSL 演练核对（须测试证）。

### (c) 挑选回执按 run_tag 或 token，不取「最新一个」

- 驱动内 `batch_receipts` 唯一的调用点是 L1284。它对全部回执做「任一为 COMMITTED」的判断，不挑最新一个，也就不会误把旧 FAILED 回执当本次回执。
- 本次回执的路径只由 L1385 `bdir / 'BATCH_RECEIPT.json'` 决定。
- 工具侧（轮询）按 progress 行的 `receipt_path` + `receipt_sha256` 选回执，并校验其 run_tag（附言二）。

源码已证（驱动侧）；工具侧见 REPORT 的测试。

### (d) `progress.jsonl` 只追加，第 16 行起为新运行

- L1396：`open(control / 'progress.jsonl', 'ab')`，追加，`fsync`。
- 行内字段（L1388–1395）有 `batch_id`、`run_tag`、`token`、`receipt_path`、`receipt_sha256` 等，**没有 `output_root`**（与第 15 行实测一致）。
- 新产物根须经回执交叉核对（附言二）。

源码已证；轮询工具的实现与测试见 REPORT。

### (e) 账本调用使用新 task_id 与新产物根，不触及旧 token

| 调用 | 位置 | 入参来源 |
|---|---|---|
| reserve | L850–851 | `task_id=cfg['task_id']`、`output_root=str(output)`。`cfg` 为 `batch_cfg`（L291–303，`BATCH_OWN` 含 `task_id`、`output_root`，取自 sequence 条目） |
| authorize_write | L856 | 本次 reserve 返回的 `token` |
| hold | L802 | 同一 `token` |
| close_held | L803 | `expected_task_id=cfg['task_id']`、`expected_output_root=str(output)` |
| commit | L920 | 同一 `token`，`artifact_path=str(output)` |

旧 token 611e9a08 不出现在任何驱动调用中，只经 RPC `status` 被动出现。

账本侧（81af7620）：
- L270 `task_id TEXT NOT NULL UNIQUE`：旧 task_id 不能复用，新 task_id `cl88-…-r2` 必须是新值，现已满足。
- L393–410 reserve：只要求 `output_root` 解析后位于 project_root 之下（`_safe_resolve_under`，L63–68），对名字无约束。
- L489–504 close_held：核 `expected_task_id` / `expected_output_root` 与本行一致。
- RPC 处理（`_RPCHandler.handle`，task_C_v1_2 本地副本 L600–618，同一 81af7620 文件）直接调用 scheduler，无 task_id 白名单。

源码已证（依据账本源码的本地副本）。服务器上常驻账本进程实际加载的代码只能由文件 SHA 间接推定，这一点登记为未决。

**辅助代码（附言五）**：
- WRITE：`d_parent.build_plan` L271–295（`writable_dirs` / `product_dir` / `output_root` = `cfg['output_root']`）；`run_full_autobot_h5.prepare` L224–226（产物目录须存在且为空，由 D 创建）；写入器 `native_write` L400–425（只用 `batch_id` 命名组，`output/'0.h5'` 守护）。
- EXPECT：`expect_plan` L362–377，`product_dir: bcfg['output_root']`；`expected_set.py` L171 只读 `plan['product_dir']`。
- VERIFY：`verify_full_h5.main` L193，`output = Path(plan['output_root'])`。
- supervisor L55–59：可写目录须为规范绝对路径。
- `exit_proof`：d_parent L133–150，按 `output_root` 查引用。
- `product_checks`：L238 起。

均只从计划取路径，没有任何对 `-autobot-full` 后缀或旧根的硬编码。源码已证。

### (f) 分两项报告

**(f-1) 旧 dev 例外仍能核对。**
- 方案 B 下由新记录承接，结构与旧记录相同（R1–R10）。
- 旧记录 790968ed 不能与新配置共用：execution_list 不同（R6）。它对旧配置 b8515647 与旧运行的历史效力不受影响，因为驱动只读当前配置所绑定的记录。
- 源码已证；成功用例须测试证（§5）。

**(f-2) accept_residual 在新配置下的覆盖程度。**
- `accept_residual` L1474–1479 只接受 `cfg['acceptance']` 中登记的目标。新配置的 `acceptance` 与原配置相同，只有第 8 批。
- dev-v1 被 `check_resume_config` L245–246 明确禁止作为验收目标。
- 旧 0003 残留（611e9a08）不在 `acceptance` 中，因此**在新配置下 accept_residual 不覆盖旧 0003 残留，也不覆盖 dev-v1**。
- 本任务不授权残留验收；未覆盖的路径不宣布可用。

源码已证。

## 3. 由 `batch_id` 派生的路径与名字（新旧两次运行同 batch_id）

| 名字 | 位置 | 同 batch_id 下是否冲突 |
|---|---|---|
| 控制目录 `control/<batch_id>/<run_tag>/` | L1293 | 不冲突：run_tag 不同 |
| unit 名 `h5-<batch_id>-<随机 8 位十六进制>` | d_parent L51–52 | 不冲突：随机后缀；旧 unit 在 CL87 时已不存在（行 71 `exists: false`） |
| `batch_receipts()` | L1037 | 同时看到新旧两份回执，规则是「任一 COMMITTED 即拒绝」（见 (c)） |
| progress 行 | L1388 | 以 run_tag 区分 |
| 驱动日志 `driver-run-<start>-<ns>` | `launch` L1625 | 新名字含 `0003`，与旧 `0002` 日志不同 |

源码已证。

## 4. 未决（不是阻点）

- 服务器上常驻账本进程实际加载的代码：只能由 `c_dir` 文件 SHA 与本地副本推定，预检照旧核文件 SHA。
- 控制目录 `train-s02-batch-0002/run-1793324090858532204/` 下除 `BATCH_RECEIPT.json` 外的文件名与 SHA 没有本地基线（CL87 未列出）。新工具对它们只记录、不判，详见 REPORT 判据表。
