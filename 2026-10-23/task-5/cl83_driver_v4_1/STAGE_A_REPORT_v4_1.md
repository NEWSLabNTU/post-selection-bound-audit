# CL v0.83 阶段 A 报告：串行驱动 v4.1（C-2 续跑例外）本地实现与测试

状态：**DRAFT_NOT_FROZEN**。全部在本机完成：
- 没有连服务器，没有任何 SSH，没有部署，没有启动；
- 没有改 `cl75_driver_v4\` 的任何文件（§9）；
- WSL 演练只写 `/var/tmp/cl83_v41`，用后已删除（`absent`）。

本报告交付后停止。部署（阶段 B）、预检（R3）、启动（阶段 C）各自另批。

缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`V4` = `T5\cl75_driver_v4`，`D41` = `T5\cl83_driver_v4_1`，`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`C` = `P/runtime/task_CL75_h5_serial`。

所有"通过"都只是**本地 / 夹具 / 快照演练**意义上的通过；实时项一律待服务器预检。

---

## 0. 提示与附言核对

| 文件 | 实算 SHA-256 | 结论 |
|---|---|---|
| `D41\PROMPT_CL_v0_83_driver_v4_1_local.md`（4,981 B） | `de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152` | 与派发消息一致 |
| `D41\APPROVAL_NOTE_CL_v0_83.md`（2,031 B） | `6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8` | 与派发消息一致；附言绑定的提示 SHA 与上行相同 |

两个文件均未改动（交付前复核同值）。附言与提示冲突处以附言为准，见 §2。

**提示依据，本地实算**（均与提示所引前缀一致）

| 文件 | SHA-256 |
|---|---|
| `T5\cl81_local_prep\CL81_REPORT.md` | `d28b627f9778fc445f46e1fec84dfef5f1bbf8283a7137d186220f60a792b223` |
| `T5\cl81_c2_resume\SERIAL_CONFIG_C2_DRAFT.json` | `3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02` |
| `V4\stage_b\evidence\PAYLOAD_MANIFEST.json` | `2afe0f9f1a9a1cceaf9e9bf6567891aa98169cdd7a3835ecfe0089c28ba3df2f` |
| `V4\serial_driver.py`（v4） | `567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4` |
| `V4\stage_c\evidence\receipt_reads\dev-v1_BATCH_RECEIPT.json`（失败回执服务器副本） | `49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6` |
| `V4\HANDOFF.json` | `9c20b9ec9fb86a2ade7a9c61d95caa670ce56f8813379220066d82d240d59322` |
| `T5\cl81_b0_supplement\STAGE_B_REPORT.md`（派发消息状态变化 1） | `199acab6d108595b01022ba2096463cf7bbe72cf7d6890c189cf406b3b46a2bd` |

**派发消息中的两条状态变化**
1. 服务器上 `P/code/task_CL76_supplement_v1/` 与 `C/supplement/` 已存在：§8 C-2 预检项清单把两者列为"已知存在"，不写成"应不存在"。
2. `V4\ERRATUM_SERIAL_RUN_REPORT_v4_r1.md`：§9 列为已知新增。
   - 实算 `ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016`，与 `cl84_r14_r2\CL84_REPORT.md` 第 77、208 行所记相同。
   - **派发消息中写的值**是 `ad8b49f5c039a95a…1016`，只有 62 位十六进制；它等于实算值去掉第 9–10 位的 `b0`。判断为抄写漏字，不是另一个文件。该文件不属于"不符即停"的两个文件，本任务未因此停止。

---

## 1. 例外定性原文

**提示 §0 原文**（逐条照录）：
- v4.1 **新增一条续跑例外**：允许在一个未获验收的前序 dev 批次（dev-v1，账本 CLOSED_RESIDUAL）之后继续构建独立的训练批次。理由是把待裁定的 dev 残留隔离保留、不让它阻断独立训练批的构建；**不是**把 CLOSED_RESIDUAL 当作另一种 ACCEPTED，也不改变 dev-v1 的验收状态。
- 例外只适用于本次 dev-v1，由配置显式绑定：`batch_id`、`token`（9e73a61c…）、`output_root`、残留树 SHA（c9257f7b…）、失败回执 SHA（49df3b1b…）、结算（close_held）回执、用户裁定记录（文件 + SHA）。不泛化为「任意 CLOSED_RESIDUAL 都可续跑」。
- 其他前序批仍按原规则核验（COMMITTED / ACCEPTED）；任何其他失败状态的前序批仍拒绝。
- dev-v1 残留与旧 HELD 973eb53b… 继续计费；A5 与训练冻结门仍未完成——v4.1 不触碰这些。

**写入位置**
- 代码：`D41\serial_driver.py` 文档串第 23–42 行（英文，同义；"ONE NEW RESUME EXCEPTION"、"NOT treating CLOSED_RESIDUAL as another kind of ACCEPTED"）。
- 常量：第 68 行 `EXCEPTION_BATCHES = ('dev-v1',)`，第 72 行 `EXCEPTION_EFFECT = 'RESUME_PAST_STOPPED_BATCH_ONLY_NOT_ACCEPTANCE'`。
- 配置：`resume.stopped_pending_ruling[0].meaning`（沿用 C-2 草案原文："not PASS, not ACCEPTED, not counted as done; residual stays billed …"）。
- 裁定记录：`D41\ruling\RESUME_EXCEPTION_RULING_dev-v1.json` 的 `qualification`、`acceptance_status: NOT_ACCEPTED`、`still_billed`（残留 22,548,795,392 B，旧 HELD `973eb53b534e4845af2ae608751484f2`）、`not_touched`（dev-v1 验收状态、A5、训练冻结门）。

---

## 2. 绑定关系：提示 / 附言 → 代码 / 配置 / 测试

行号均指 `D41\serial_driver.py`（v4.1，`4ef75682…`）。测试名指 `tests\test_v4_1_resume.py`，"WSL" 指 `tests\rehearse_v4_1_wsl.py`。

| 条件（来源） | 落实位置 | 测试 | 状态 |
|---|---|---|---|
| 新增续跑例外，只对 dev-v1，不泛化（提示 §0） | `EXCEPTION_BATCHES` 第 68 行；`check_resume_config` 第 202–263 行：至多 1 条，`batch_id` 只能是 dev-v1，须与其 `sequence` 条目一致、在起点之前 | `test_neg_other_prior_batch_failed_state`（把例外挪给第 13 批 / 再加一条 → 拒） | 已落实 |
| 配置显式绑定 batch_id、token、output_root、残留树、失败回执、close_held 回执、裁定记录（提示 §0） | `EXCEPTION_FIELDS` 第 69–70 行（12 个字段）；第 214–234 行逐项校验形状 | `test_neg_listed_but_a_binding_field_missing`：12 个字段各删一次，均拒 | 已落实 |
| `load_config`：起点由 `resume.start` 给出，须属登记顺序（提示 §1） | 第 67 行（旧常量只留注释）；第 174 行调用 `check_resume_config`；第 207–208 行 | `test_neg_start_through_out_of_range` | 已落实 |
| **先查列明的 dev 例外，再走普通分支；列明的 dev 即使变成 ACCEPTED 也拒**（附言 1，优先于提示 §1 的分支顺序） | `start_problems` 第 1213–1219 行：例外分支在 `prior_committed` / `accepted` 两个普通循环之前；普通循环遇到列明批次直接记为问题并跳过（第 1222–1224、1249–1251 行）；`load_config` 禁止列明批次同时出现在 `prior_committed` / `accepted` / `acceptance`（第 240–246 行）；例外分支中若控制目录已有 `ACCEPTANCE_<dev token>.json` 则拒（第 1195–1199 行） | `test_neg_dev_listed_and_accepted_never_passes_ordinary_branch`（配置层 + 直接调用 `start_problems` 两种）；`test_neg_ledger_state_changed`（COMMITTED / HELD / ACTIVE / 行缺失 / ACCEPTANCE 记录出现） | 已落实 |
| **RPC status 的 dev 行无残留树 SHA：不得假设、不得用配置值冒充；区分"结算回执记录值"与"实测值"；缺证据即拒**（附言 2） | 第 1098 行：证据中 `ledger_tree_state_sha256` 固定写 `NOT_IN_RPC_STATUS`；第 1123–1145 行：从 close_held 回执取**记录值**；第 1177–1194 行：`C._tree_state` 对残留只做 stat 遍历，得**实测值**；两者各自与绑定值比较，并互相比较；残留目录缺失 → 拒 | `test_neg_wrong_tree_state`（绑定值错 / 残留多一个文件 / 残留目录缺失）；WSL 例 2（真实回执 49df3b1b 对夹具残留：记录值 c9257f7b、实测值另行报告） | 已落实 |
| 账本只用 RPC status，不做状态转换；"不对 dev 做 RPC 之外操作"收窄为不写、不重跑、不验收，允许只读完整性核验（附言 2） | 例外三个函数（第 1055–1200 行）只有读取：`read_bytes`、stat 遍历、`os.path.lexists`；`accept-residual` 不能以 dev 为目标（第 246 行） | `test_static_unchanged_functions_and_no_dev_write`（三函数中没有 `client.` `ledger.` `write_new` `mkdir` `open(` `write_*` `launcher` `subprocess`）；正例中 dev 账本行、残留树、控制目录 `dev-v1/` 前后逐项相同；`test_accept_residual_cannot_target_dev` | 已落实 |
| **失败回执、close_held 证据、裁定记录须实际读取、核完整 SHA、核身份与内容；缺失 / 内容改变 / 绑定不一致各有拒绝测试**（附言 3） | `read_bound_evidence` 第 1055–1067 行（整读 + 全 SHA）；失败回执内容 9 项（第 1111–1121 行）；close_held 9 项（第 1123–1145 行）；裁定记录 15 项 + `user_sources` 名称 / SHA + 每个来源文件的 `must_contain` 原文（第 1146–1175 行） | `test_neg_failure_receipt` / `test_neg_close_held_receipt` / `test_neg_ruling_record` / `test_neg_ruling_source`：每类都有缺失、内容改变、绑定不一致（共 15 个不一致变体） | 已落实 |
| `sequence` 不改；新增 `execution_list` 并严格只执行它（2→3→4→5→1），不自动进入 dev；须为登记顺序子序列，不含例外批（提示 §1） | `check_resume_config` 第 247–263 行：`execution_list` 必须**恰为** `ORDER[resume.start:]`，因此漏批、重复、乱序、含 dev、含非登记批都拒；`run` 第 1420 行（argv 起点 = 首项，终点 ∈ 列表），第 1443 行（只遍历列表） | `test_neg_execution_list`（8 种）；`test_pos_full_execution_list_in_order` | 已落实；终点取前缀见待裁定 D4 |
| schema 改为 `cl75-serial-config-v4.1`，旧配置被 v4.1 拒、新配置被 v4 拒（提示 §1） | 第 64 行 | `test_neg_schema_both_ways`（5 例，含真实 v4 配置 0fb017ff、真实 C-2 草案 3dd2951a、真实 v4.1 配置）；WSL 例 3、例 4 | 已落实 |
| 其余（预占公式、外壳参数、writer、checker、provenance、supervisor、四闸）一字不改（提示 §1） | 只改 4 个函数（`load_config`、`check_code`、`start_problems`、`run`），新增 5 个；其余 43 个顶层函数 / 类源码逐字相同；其他 10 个部署件不变 | `test_static_unchanged_functions_and_no_dev_write`（AST 逐函数比较）；四闸快照读数与 CL81 逐项相等（§6.4） | 已落实 |
| `common_utils.py` 加入 `code_sha256` 绑定与 PAYLOAD 清单（提示 §1） | 第 73 行 `UNITRAJ_ROOT_FILES`；第 166–167 行；`check_code` 第 271 行：该键**在 `unitraj_root` 下**核（工作者实际从那里导入）；配置 `code_sha256['unitraj/datasets/common_utils.py']`；清单 `server_resident_bound_not_deployed` | `test_neg_common_utils_binding`（文件改动 → 拒；code_dir 里放一份相同副本也不算 → 拒；未列出 → 拒） | 已落实，机制与字面有偏离，见 §7 与待裁定 D3 |
| 远端 `common_utils.py` 核验列入 C-2 预检，不重跑已完成批次（提示 §1） | §8 第 6 项 | — | 已列入 |
| C-2 配置：从 3dd2951a 派生，逐键对照与新 SHA，DRAFT_NOT_FROZEN（提示 §1） | `config\build_v4_1_config.py`；§5 | 构建脚本断言 dev-v1 条目与回执、HANDOFF 一致 | 已落实 |
| 正例、全部反例（提示 §2） | — | §6.1 | 24/24 PASS |
| 回归：原测试原样通过（提示 §2） | — | §6.2 | **部分为阻点**（§7 B1） |
| WSL 真实驱动：`load_config` + `start_problems` 通过，账本只收 status（提示 §2） | — | §6.3 | PASS |
| 四闸只写"快照演练 / 夹具测试通过"（提示 §2） | — | §6.4 | 已按此措辞 |
| 只本地，交付后停（附言） | — | §9 | 已遵守 |

---

## 3. 实现：相对 v4 的改动

- 新目录 `D41\`。`serial_driver.py` 从 `V4\serial_driver.py`（567968a6）复制后修改。行尾与 v4 相同，均为 CRLF。
- 其余 10 个部署件不复制、不改，部署时用 v4 原件（§5.3）。

| 块 | v4 行 | v4.1 行 | 内容 |
|---|---|---|---|
| 1 | 20–25 | 20–47 | 文档串：新增 v4.1 段（定性原文的英文同义） |
| 2 | 39–48 | 61–76 | `SCHEMA` → v4.1；`RESUME_START` 只留注释；新常量 `EXCEPTION_BATCHES`、`EXCEPTION_FIELDS`、`EXCEPTION_RULING_SCHEMA`、`EXCEPTION_EFFECT`、`UNITRAJ_ROOT_FILES` |
| 3 | 65–71 | 93–99 | `DRIVER_VERSION` → `cl75-serial-v4.1`（写进各批回执） |
| 4 | 135–150 | 163–177 | `load_config`：`code_sha256` 键集加 common_utils；`resume.start` 常量检查换成 `check_resume_config(cfg)` |
| 5 | 167–178 | 194–275 | 新增 `is_binding`、`check_resume_config`；`check_code`：`UNITRAJ_ROOT_FILES` 的条目在 `unitraj_root` 下核 |
| 6 | 955–971 | 1052–1227 | 新增 `read_bound_evidence`、`bound_json`、`resume_exception_problems`；`start_problems` 先跑例外分支，`prior_committed` 循环加守卫 |
| 7 | 990–995 | 1246–1254 | `accepted` 循环加守卫 |
| 8 | 1154–1164 | 1413–1424 | `run`：`execution_list`；argv 起点 = 首项，终点 ∈ 列表 |
| 9 | 1167–1183 | 1427–1446 | `run`：`common` 加 `execution_list` 与 `resume_exception` 证据（写入 START_REFUSED 和各批回执的 `serial`）；日志事件 `resume_exception_checked`；只遍历 `execution_list` |

**规模**：9 个块，新增 263 行、删除 17 行（v4 1,375 行 → v4.1 1,638 行）。

**逐字未改的函数**（AST 源码段逐字比较，43 个）：
- 批次流程：`run_train_batch`、`run_dev_batch`、`ledger_settle`、`run_entry`；
- 预占与外壳：`batch_cfg`、`future_obligations`、`reservation_of`、`make_launcher`、`make_proof`、`shell_section`、`expect_plan`、`devfilter_plan`；
- 判定：`judge_expected`、`write_accept`、`product_acceptance`、`dev_judgement`、`commit_tokens`；
- 验收与启动：`accept_residual`、`StatusOnly`、`detach`、`launch`、`main`；
- 等等。

**diff 全文**（`diff -u`，已去掉 CR；同一内容另存为 `D41\DIFF_serial_driver_v4_to_v4_1.diff`，SHA 见 §4）：

```diff
--- cl75_driver_v4/serial_driver.py (v4 567968a6)
+++ cl83_driver_v4_1/serial_driver.py (v4.1 4ef75682)
@@ -20,6 +20,28 @@
     product dir, ACCEPTANCE record); no ledger write call at all;
   * resume (§10 (h)): start must be the registered batch 9; batches 6 and 7 COMMITTED; batch 8 by its ACCEPTANCE
     record, every field checked against the product and the ledger.
+
+v4.1 (CL v0.83; user ruling 10/29 11:14 option 1, approval note 11:27) adds ONE NEW RESUME EXCEPTION:
+  * the driver may build the independent train batches that follow a prior dev batch which was NOT accepted
+    (dev-v1, ledger CLOSED_RESIDUAL), so that the dev residual awaiting a ruling stays isolated and kept and does not
+    block them.  This is NOT treating CLOSED_RESIDUAL as another kind of ACCEPTED and does not change dev-v1's
+    acceptance status; the residual and the old HELD 973eb53b stay billed; A5 and the training freeze gate are open.
+  * the exception covers only the batch listed in resume.stopped_pending_ruling (only dev-v1 may be listed), bound
+    in the config to batch_id, token, task_id, output_root, the residual tree_state, the failure receipt, the
+    close_held receipt and the user ruling record (file + SHA).  It is checked BEFORE the ordinary prior-batch
+    branch: a listed batch is never passed by the COMMITTED / ACCEPTED branch, and a listed batch whose state has
+    changed (COMMITTED, HELD, missing, an ACCEPTANCE record) is refused.  The RPC status row has no residual
+    tree_state: the tree_state recorded in the close_held receipt and the tree_state measured read-only on the
+    residual now are separate values and both must equal the bound one.  Evidence files are read and SHA-checked
+    in full, never only checked for presence.  Toward dev nothing is written, re-run or accepted; the ledger is used
+    through RPC status only for it.  Every other prior batch is checked by the unchanged v4 rules.
+  * resume.start comes from the config (a batch of the registered order) instead of the constant batch 9;
+    `sequence` stays the full registered order; the new key `execution_list` is the only list executed
+    (ORDER from resume.start to the end, no dev batch, no stopped batch); argv start must be its first element and
+    through one of its elements.
+  * code_sha256 also binds unitraj/datasets/common_utils.py, checked under unitraj_root (where the workers'
+    stubbed `unitraj.datasets` package imports it from), not under code_dir.
+  * schema cl75-serial-config-v4.1; a v4 config is refused (and v4 refuses a v4.1 config).
 Nothing here deletes, renames, truncates or rewrites a product file.
 argv: run|launch <config.json> <config-sha256> <start-batch-id> [<through-batch-id>]
       accept-residual|launch-accept <config.json> <config-sha256> <batch-id> <token> <output-root>
@@ -39,10 +61,16 @@
 import time
 from pathlib import Path
 
-SCHEMA = 'cl75-serial-config-v4'
+SCHEMA = 'cl75-serial-config-v4.1'
 ORDER = (['train-s02-batch-%04d' % n for n in range(7, 21)] + ['dev-v1']
          + ['train-s02-batch-%04d' % n for n in range(2, 6)] + ['train-s02-batch-0001'])
-RESUME_START = 'train-s02-batch-0009'  # contract revision v0.74 §10 (h)
+# v4: RESUME_START = 'train-s02-batch-0009' (contract revision v0.74 §10 (h)); v4.1: config resume.start
+EXCEPTION_BATCHES = ('dev-v1',)  # v4.1 resume exception (CL v0.83): the only batch resume.stopped_pending_ruling may list
+EXCEPTION_FIELDS = ('batch_id', 'token', 'task_id', 'output_root', 'ledger_state', 'outcome', 'expected_tree_state_sha256',
+                    'committed_residual_bytes', 'failure_receipt', 'close_held_receipt', 'ruling_record', 'ruling_sources')
+EXCEPTION_RULING_SCHEMA = 'cl83-resume-exception-ruling-v1'
+EXCEPTION_EFFECT = 'RESUME_PAST_STOPPED_BATCH_ONLY_NOT_ACCEPTANCE'
+UNITRAJ_ROOT_FILES = ('unitraj/datasets/common_utils.py',)  # in code_sha256, checked under unitraj_root (v4.1)
 NO_SAMPLE_ALLOWED = ('train-s02-batch-0001',)
 PREFLIGHT = 'PREFLIGHT_REQUIRED'
 CHECKER_SHA = 'dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f'
@@ -65,7 +93,7 @@
 BATCH_OWN = ('batch_id', 'task_id', 'component', 'output_root', 'a_targets', 'scene_manifest', 'conversion_binding',
              'start_tokens', 'dataset_mapping', 'scenario_root', 'targets')
 SLEEP = time.sleep
-DRIVER_VERSION = 'cl75-serial-v4'  # v3 cl63-serial-v3 (CL v0.72); v4 CL v0.75 (S / E_recalc / accept-residual / resume)
+DRIVER_VERSION = 'cl75-serial-v4.1'  # v3 cl63-serial-v3 (CL v0.72); v4 CL v0.75 (S / E_recalc / accept-residual / resume); v4.1 CL v0.83 (resume exception)
 STATUS_ORDER = ('EXPECT_INVALID', 'ORDER_VIOLATION', 'MEMBERSHIP_MISMATCH', 'PENDING_REVIEW', 'S_NE_H', 'D_BLOCKED')
 CST = datetime.timezone(datetime.timedelta(hours=8))
 
@@ -135,16 +163,15 @@
         raise SystemExit('unbound preflight items, refusing to start: %s' % missing)
     if [e['batch_id'] for e in cfg['sequence']] != ORDER:
         raise SystemExit('sequence must be exactly %s' % ORDER)
-    if set(cfg['code_sha256']) != set(CODE_FILES):
-        raise SystemExit('code_sha256 must list exactly %s' % (CODE_FILES,))
+    if set(cfg['code_sha256']) != set(CODE_FILES + UNITRAJ_ROOT_FILES):
+        raise SystemExit('code_sha256 must list exactly %s' % (CODE_FILES + UNITRAJ_ROOT_FILES,))
     if type(cfg['external_inflight_bytes']) is not int or cfg['external_inflight_bytes'] < 0:
         raise SystemExit('external_inflight_bytes must be a nonnegative int')
     import v4_rules as R
     if (cfg.get('approved_contract_sha256') != R.APPROVED_CONTRACT_SHA256 or cfg.get('rule_version') != R.RULE_VERSION
             or cfg.get('checker_sha256') != CHECKER_SHA):
         raise SystemExit('config is not bound to the approved contract revision / rule version / checker')
-    if cfg['resume'].get('start') != RESUME_START:
-        raise SystemExit('resume start must be the registered %s' % RESUME_START)
+    check_resume_config(cfg)
     no_sample = cfg['section_1_1_not_applicable']
     if not isinstance(no_sample, list) or len(set(no_sample)) != len(no_sample) or not set(no_sample) <= set(NO_SAMPLE_ALLOWED):
         raise SystemExit('section_1_1_not_applicable may list only %s' % (NO_SAMPLE_ALLOWED,))
@@ -167,12 +194,82 @@
     return cfg
 
 
+def is_binding(node):
+    return (isinstance(node, dict) and isinstance(node.get('path'), str) and bool(node['path'])
+            and isinstance(node.get('sha256'), str) and re.fullmatch('[0-9a-f]{64}', node['sha256']) is not None)
+
+
+def check_resume_config(cfg):
+    """v4.1 static resume checks on the config alone (the ledger and evidence are checked in start_problems):
+    resume.start is a batch of the registered order; resume.stopped_pending_ruling lists at most the resume exception
+    (dev-v1 only), complete, equal to its sequence entry and before the start, and nowhere else in the config as
+    COMMITTED / ACCEPTED / acceptance target; execution_list is exactly the registered order from resume.start to its
+    end, with no batch repeated, left out, reordered or added, and no dev or stopped batch."""
+    resume = cfg['resume']
+    start = resume.get('start')
+    if start not in ORDER:
+        raise SystemExit('resume start must be a batch of the registered order, not %r' % (start,))
+    stopped = resume.get('stopped_pending_ruling')
+    if not isinstance(stopped, list) or len(stopped) > len(EXCEPTION_BATCHES):
+        raise SystemExit('resume.stopped_pending_ruling must be a list of at most %d entries' % len(EXCEPTION_BATCHES))
+    by_id = {e['batch_id']: e for e in cfg['sequence']}
+    stopped_ids = []
+    for s in stopped:
+        if not isinstance(s, dict):
+            raise SystemExit('resume exception entry is not an object')
+        lacking = [k for k in EXCEPTION_FIELDS if s.get(k) in (None, '', [], {})]
+        if lacking:
+            raise SystemExit('resume exception entry lacks binding fields %s' % lacking)
+        bid = s['batch_id']
+        if bid not in EXCEPTION_BATCHES or bid in stopped_ids:
+            raise SystemExit('the resume exception covers only %s (once), not %r' % (EXCEPTION_BATCHES, bid))
+        e = by_id[bid]
+        if e['kind'] != 'DEV' or s['task_id'] != e['task_id'] or s['output_root'] != e['output_root']:
+            raise SystemExit('resume exception entry differs from its sequence entry: ' + bid)
+        if s['ledger_state'] != 'CLOSED_RESIDUAL':
+            raise SystemExit('resume exception entry must be bound to ledger state CLOSED_RESIDUAL: ' + bid)
+        if type(s['committed_residual_bytes']) is not int or s['committed_residual_bytes'] <= 0:
+            raise SystemExit('resume exception committed_residual_bytes must be a positive int: ' + bid)
+        if not re.fullmatch('[0-9a-f]{64}', str(s['expected_tree_state_sha256'])) or not re.fullmatch('[0-9a-f]{32}', str(s['token'])):
+            raise SystemExit('resume exception tree_state / token malformed: ' + bid)
+        if not (all(is_binding(s[k]) for k in ('failure_receipt', 'close_held_receipt', 'ruling_record'))
+                and isinstance(s['ruling_sources'], list) and all(is_binding(b) for b in s['ruling_sources'])):
+            raise SystemExit('resume exception evidence must be file bindings {path, sha256}: ' + bid)
+        if ORDER.index(bid) >= ORDER.index(start):
+            raise SystemExit('a resume exception batch must precede resume.start: ' + bid)
+        stopped_ids.append(bid)
+    for key in ('prior_committed', 'accepted'):
+        both = [p['batch_id'] for p in resume[key] if p['batch_id'] in stopped_ids]
+        if both:
+            raise SystemExit('resume exception batch also listed in resume.%s: %s' % (key, both))
+    if any(a['batch_id'] in stopped_ids for a in cfg['acceptance']):
+        raise SystemExit('a resume exception batch cannot be an acceptance target of v4.1')
+    elist = cfg.get('execution_list')
+    if not isinstance(elist, list) or not elist or not all(isinstance(b, str) for b in elist):
+        raise SystemExit('execution_list must be a non-empty list of batch ids')
+    if len(set(elist)) != len(elist):
+        raise SystemExit('execution_list repeats a batch: %s' % elist)
+    outside = [b for b in elist if b not in ORDER]
+    if outside:
+        raise SystemExit('execution_list has batches outside the registered order: %s' % outside)
+    if [b for b in elist if b in stopped_ids]:
+        raise SystemExit('execution_list contains a stopped (resume exception) batch: %s' % elist)
+    if [b for b in elist if by_id[b]['kind'] != 'TRAIN']:
+        raise SystemExit('execution_list contains a dev batch; v4.1 never enters dev: %s' % elist)
+    if elist[0] != start:
+        raise SystemExit('execution_list must begin at resume.start %s' % start)
+    if elist != ORDER[ORDER.index(start):]:
+        raise SystemExit('execution_list must be the registered order from resume.start to its end %s, not %s'
+                         % (ORDER[ORDER.index(start):], elist))
+
+
 def check_code(cfg):
     code = Path(cfg['code_dir'])
     if Path(__file__).resolve() != (code / 'serial_driver.py').resolve():
         raise SystemExit('driver must run from the bound code dir')
     for name, digest in cfg['code_sha256'].items():
-        if sha_file(code / name) != digest:
+        base = Path(cfg['unitraj_root']) if name in UNITRAJ_ROOT_FILES else code  # v4.1: where the workers import it
+        if sha_file(base / name) != digest:
             raise SystemExit('code SHA mismatch: ' + name)
     if sha_file(Path(cfg['c_dir']) / 'cross_stage_ledger.py') != cfg['cross_stage_ledger_sha256']:
         raise SystemExit('cross_stage_ledger SHA mismatch')
@@ -955,17 +1052,176 @@
             'provenance_sha256': sha_file(out / 'provenance.jsonl')}
 
 
-def start_problems(cfg, seq, idx0, control, status, D, C):
+def read_bound_evidence(binding, label, problems, ev):
+    """v4.1: read an evidence file in full and check its full SHA-256 (never presence only); None on any failure."""
+    try:
+        raw = Path(binding['path']).read_bytes()
+    except OSError as exc:
+        problems.append('%s unreadable: %s: %s' % (label, type(exc).__name__, exc))
+        ev[label] = {'path': binding['path'], 'sha256_bound': binding['sha256'], 'sha256_read': None}
+        return None
+    ev[label] = {'path': binding['path'], 'sha256_bound': binding['sha256'], 'sha256_read': sha_bytes(raw), 'bytes': len(raw)}
+    if ev[label]['sha256_read'] != binding['sha256']:
+        problems.append('%s SHA %s differs from the bound %s' % (label, ev[label]['sha256_read'], binding['sha256']))
+        return None
+    return raw
+
+
+def bound_json(binding, label, problems, ev):
+    raw = read_bound_evidence(binding, label, problems, ev)
+    try:
+        doc = None if raw is None else json.loads(raw)
+    except ValueError as exc:
+        problems.append('%s is not JSON: %s' % (label, exc))
+        return None
+    if raw is not None and not isinstance(doc, dict):
+        problems.append('%s is not a JSON object' % label)
+        return None
+    return doc
+
+
+def resume_exception_problems(cfg, s, by_token, control, C):
+    """v4.1 resume exception for one listed batch (dev-v1), every bound value re-read now, read-only: the RPC status
+    row (no residual tree_state in it), the failure receipt, the close_held receipt, the ruling record and its user
+    sources (each read in full, full SHA, identity and content against the binding), the residual's tree_state
+    measured by stat only (no file opened), and the absence of an ACCEPTANCE record.  The batch is never written,
+    re-run or accepted.  Returns (problems, evidence); the evidence keeps recorded and measured values apart."""
+    problems = []
+    token, out = s['token'], Path(s['output_root'])
+    ev = {'batch_id': s['batch_id'], 'token': token, 'output_root': s['output_root'],
+          'bound_tree_state_sha256': s['expected_tree_state_sha256'],
+          'bound_committed_residual_bytes': s['committed_residual_bytes']}
+
+    # ledger: RPC status only
+    row = by_token.get(token)
+    ev['ledger_row'] = row
+    ev['ledger_tree_state_sha256'] = 'NOT_IN_RPC_STATUS (the status row has no tree_state; not filled from the config)'
+    if not row:
+        problems.append('listed, but the ledger has no reservation for token %s' % token)
+    else:
+        if row['state'] != s['ledger_state']:
+            problems.append('ledger state %s, bound %s: state changed' % (row['state'], s['ledger_state']))
+        for key, want in (('task_id', s['task_id']), ('output_root', s['output_root']), ('stage', 'autobot_h5'),
+                          ('actual_written_bytes', s['committed_residual_bytes'])):
+            if row.get(key) != want:
+                problems.append('ledger %s %r differs from the bound %r' % (key, row.get(key), want))
+    if str(out.resolve()) != s['output_root']:
+        problems.append('bound output_root is not the resolved path %s' % out.resolve())
+
+    # failure receipt
+    rx = bound_json(s['failure_receipt'], 'failure_receipt', problems, ev)
+    if rx is not None:
+        want = {'schema': 'cl61-d-parent-receipt-v1', 'variant': 'cl63-dev', 'batch_id': s['batch_id'], 'token': token,
+                'status': 'FAILED_HELD_CLOSED', 'status_label': s['outcome'], 'ledger_state': s['ledger_state'],
+                'ledger_actual_written_bytes': s['committed_residual_bytes'], 'ledger_unsettled': False}
+        bad = {k: rx.get(k) for k, v in want.items() if rx.get(k) != v}
+        if bad:
+            problems.append('failure receipt content differs from the binding: %s' % bad)
+        if step_of(rx, 'commit') is not None or rx.get('verification_status') == 'PASS':
+            problems.append('failure receipt records a commit / PASS')
+
+    # close_held receipt (v4: the close_held step of the batch receipt, as for acceptance[].close_receipt)
+    crx = bound_json(s['close_held_receipt'], 'close_held_receipt', problems, ev)
+    recorded = None
+    if crx is not None:
+        close = (step_of(crx, 'close_held') or {}).get('result') or {}
+        hold = (step_of(crx, 'hold') or {}).get('result') or {}
+        recorded = close.get('residual') if isinstance(close.get('residual'), dict) else None
+        ev['recorded_residual'] = recorded
+        ev['recorded_tree_state_sha256'] = (recorded or {}).get('tree_state_sha256')
+        checks = {'receipt batch_id / token': crx.get('batch_id') == s['batch_id'] and crx.get('token') == token,
+                  'hold step of this token': hold.get('token') == token and hold.get('state') == 'HELD',
+                  'close_held token': close.get('token') == token,
+                  'close_held state CLOSED_RESIDUAL': close.get('state') == 'CLOSED_RESIDUAL',
+                  'files_modified_or_deleted false': close.get('files_modified_or_deleted') is False,
+                  'committed_residual_bytes': close.get('committed_residual_bytes') == s['committed_residual_bytes'],
+                  'residual allocated = committed residual': (recorded or {}).get('actual_allocated_bytes') == s['committed_residual_bytes'],
+                  'recorded residual tree_state = bound': ev['recorded_tree_state_sha256'] == s['expected_tree_state_sha256'],
+                  'worker exit proof PID_START_IDENTITY_EXITED': (close.get('worker_exit_proof') or {}).get('mode') == 'PID_START_IDENTITY_EXITED'}
+        bad = [k for k, ok in checks.items() if not ok]
+        if bad:
+            problems.append('close_held receipt differs from the binding: %s (recorded tree_state %s)'
+                            % (bad, ev['recorded_tree_state_sha256']))
+
+    # ruling record + the user text it rests on
+    rec = bound_json(s['ruling_record'], 'ruling_record', problems, ev)
+    texts = []
+    for i, b in enumerate(s['ruling_sources']):
+        raw = read_bound_evidence(b, 'ruling_source_%d' % i, problems, ev)
+        texts.append(None if raw is None else raw.decode('utf-8', errors='replace'))
+    if rec is not None:
+        want = {'schema': EXCEPTION_RULING_SCHEMA, 'effect': EXCEPTION_EFFECT, 'acceptance_status': 'NOT_ACCEPTED',
+                'batch_id': s['batch_id'], 'token': token, 'task_id': s['task_id'], 'output_root': s['output_root'],
+                'ledger_state': s['ledger_state'], 'expected_tree_state_sha256': s['expected_tree_state_sha256'],
+                'committed_residual_bytes': s['committed_residual_bytes'],
+                'failure_receipt_sha256': s['failure_receipt']['sha256'],
+                'close_held_receipt_sha256': s['close_held_receipt']['sha256'], 'execution_list': cfg['execution_list']}
+        bad = {k: rec.get(k) for k, v in want.items() if rec.get(k) != v}
+        if bad:
+            problems.append('ruling record content differs from the binding: %s' % sorted(bad))
+        ev['ruling_id'] = rec.get('ruling_id')
+        srcs = rec.get('user_sources') if isinstance(rec.get('user_sources'), list) else []
+        if [(x.get('name'), x.get('sha256')) for x in srcs if isinstance(x, dict)] != [
+                (Path(b['path']).name, b['sha256']) for b in s['ruling_sources']]:
+            problems.append('ruling record user_sources differ from the bound ruling_sources')
+        else:
+            for x, text in zip(srcs, texts):
+                need = x.get('must_contain')
+                if not isinstance(need, list) or not need:
+                    problems.append('ruling record names no text to find in %s' % x.get('name'))
+                elif text is not None:
+                    gone = [n for n in need if not isinstance(n, str) or n not in text]
+                    if gone:
+                        problems.append('user source %s does not contain %s' % (x.get('name'), gone))
+
+    # residual now: measured read-only (stat walk), compared with the bound and the recorded values separately
+    if not out.is_dir() or out.is_symlink():
+        problems.append('residual dir missing: the measured tree_state is not available')
+        ev['measured_residual'] = ev['measured_tree_state_sha256'] = None
+    else:
+        try:
+            measured = C._tree_state(out)
+        except Exception as exc:
+            measured = None
+            problems.append('residual tree_state not measurable: %s: %s' % (type(exc).__name__, exc))
+        ev['measured_residual'] = measured
+        ev['measured_tree_state_sha256'] = (measured or {}).get('tree_state_sha256')
+        if measured and measured['tree_state_sha256'] != s['expected_tree_state_sha256']:
+            problems.append('measured residual tree_state %s differs from the bound %s'
+                            % (measured['tree_state_sha256'], s['expected_tree_state_sha256']))
+        if measured and recorded is not None and measured != {k: recorded.get(k) for k in measured}:
+            problems.append('measured residual differs from the close_held record (recorded tree_state %s, measured %s)'
+                            % (ev.get('recorded_tree_state_sha256'), measured['tree_state_sha256']))
+    acc = control / 'acceptance' / ('ACCEPTANCE_%s.json' % token)
+    ev['acceptance_record_present'] = os.path.lexists(acc)
+    if ev['acceptance_record_present']:
+        problems.append('an ACCEPTANCE record exists for this token (%s): state changed, the exception covers a '
+                        'not-accepted batch only' % acc.name)
+    return problems, ev
+
+
+def start_problems(cfg, seq, idx0, control, status, D, C, evidence=None):
     """§10 (h) resume: batch 6 and 7 COMMITTED (ledger + product equal to their receipts), batch 8 by its ACCEPTANCE
-    record (every field against the product and the ledger); the start batch and every later batch untouched."""
+    record (every field against the product and the ledger); the start batch and every later batch untouched.
+    v4.1: the listed resume exception (dev-v1) is checked FIRST (resume_exception_problems; `evidence` collects what was
+    read); a listed batch never enters the ordinary COMMITTED / ACCEPTED branch below."""
     import v4_rules as R
     problems = []
     by_token = {r['token']: r for r in status['reservations']}
     if seq[idx0]['batch_id'] != cfg['resume']['start']:
         problems.append('start %s is not the registered resume start %s' % (seq[idx0]['batch_id'], cfg['resume']['start']))
-    covered = set()
+    stopped = {s['batch_id']: s for s in cfg['resume']['stopped_pending_ruling']}
+    for bid, s in stopped.items():
+        found, ev = resume_exception_problems(cfg, s, by_token, control, C)
+        problems += ['%s: resume exception: %s' % (bid, p) for p in found]
+        if evidence is not None:
+            evidence[bid] = ev
+    covered = set(stopped)
     for p in cfg['resume']['prior_committed']:
         bid, out = p['batch_id'], Path(p['output_root'])
+        if bid in stopped:
+            problems.append('%s: listed as a resume exception; the COMMITTED branch does not apply' % bid)
+            continue
         covered.add(bid)
         try:
             rx = json.loads(bound_bytes(p['receipt'], bid + ' receipt'))
@@ -990,6 +1246,9 @@
             problems.append('%s: product content manifest differs from its receipt' % bid)
     for a in cfg['resume']['accepted']:
         bid, out = a['batch_id'], Path(a['output_root'])
+        if bid in stopped:
+            problems.append('%s: listed as a resume exception; the ACCEPTED branch does not apply' % bid)
+            continue
         covered.add(bid)
         rec = load_json(a['acceptance_record'])
         if not isinstance(rec, dict):
@@ -1154,11 +1413,12 @@
 
 def run(argv):
     cfg = load_config(argv[2], argv[3])
+    elist = cfg['execution_list']
     start = argv[4]
-    through = argv[5] if len(argv) > 5 else ORDER[-1]
+    through = argv[5] if len(argv) > 5 else elist[-1]
     check_code(cfg)
-    if start not in ORDER or through not in ORDER or ORDER.index(through) < ORDER.index(start):
-        raise SystemExit('start/through must be batch ids of the fixed order, start <= through')
+    if start != elist[0] or through not in elist:  # v4.1: only the execution_list, from its first batch
+        raise SystemExit('start must be the first batch of execution_list %s and through one of its batches' % elist)
     C, D, shared_budget, LedgerClient = imports(cfg)
     control = Path(cfg['control_dir'])
     if not control.is_dir():
@@ -1167,17 +1427,20 @@
     run_tag = 'run-%d' % time.time_ns()
     common = {'driver_pid': os.getpid(), 'driver_ppid_at_start': os.getppid(),
               'driver_sid': os.getsid(0) if hasattr(os, 'getsid') else None, 'config_sha256': argv[3],
-              'start': start, 'through': through, 'driver_version': DRIVER_VERSION}
+              'start': start, 'through': through, 'driver_version': DRIVER_VERSION, 'execution_list': elist}
     log(event='driver_start', run_tag=run_tag, **common)
     seq = cfg['sequence']
-    idx0, idx_end = ORDER.index(start), ORDER.index(through)
-    problems = start_problems(cfg, seq, idx0, control, client.status(), D, C)
+    idx0 = ORDER.index(start)
+    evidence = {}
+    problems = start_problems(cfg, seq, idx0, control, client.status(), D, C, evidence=evidence)
+    common['resume_exception'] = evidence
+    log(event='resume_exception_checked', evidence=evidence)
     if problems:
         refusal = {'kind': 'start_refused', 't_ns': time.time_ns(), 'run_tag': run_tag, **common, 'problems': problems}
         write_new(control / ('START_REFUSED_%s.json' % run_tag), json.dumps(refusal, sort_keys=True, indent=1).encode('utf-8'))
         log(event='start_refused', problems=problems)
         return 3
-    for idx in range(idx0, idx_end + 1):
+    for idx in [ORDER.index(b) for b in elist[:elist.index(through) + 1]]:  # v4.1: exactly the execution_list
         receipt = run_entry(cfg, seq, idx, client, D, C, shared_budget, control, run_tag, common)
         if receipt.get('status') != 'COMMITTED':
             log(event='driver_stop', batch_id=seq[idx]['batch_id'], status=receipt.get('status'),
```

---

## 4. 新文件与 SHA

| 文件（`D41\` 下） | SHA-256 | 说明 |
|---|---|---|
| `serial_driver.py` | `4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70` | **v4.1 驱动** |
| `DIFF_serial_driver_v4_to_v4_1.diff` | `d623d149df356f7e0e8cf812bfdeed3a653e15716b3299bf196bd7391ee5540b` | diff 全文 |
| `config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` | `b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f` | **v4.1 C-2 配置**（DRAFT_NOT_FROZEN） |
| `config\CONFIG_DIFF_v4_1.json` | `e32de3828d1c165bb4bf991b000f449eef997b87f590386684c4d21a86900911` | 逐键对照 |
| `config\build_v4_1_config.py` | `f148519a148b4d5a14581e8841e437e0667a102ca0abe575497ad429b188dfa7` | 派生脚本（须 `python -B`；会导入 `cl81_c2_resume\build_c2_config.key_diff`） |
| `ruling\RESUME_EXCEPTION_RULING_dev-v1.json` | `790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87` | 裁定记录（执行方起草，见 D1） |
| `PAYLOAD_MANIFEST_v4_1_DRAFT.json` | `4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79` | **PAYLOAD 清单草案** |
| `tests\test_v4_1_resume.py` | `d6f4d76dce437a1b4830ec3d81a3231c1479765755aa0a07ac2550d3d9ed4e31` | 本地正例 / 反例 / 静态 |
| `tests\run_regression_on_v4_1.py` | `18b1209dfd75b83dbaa3e9544202b23dcf38479f0d0f6b97b51ed0491daaca45` | 原测试回归 |
| `tests\rehearse_v4_1_wsl.py` | `13f4722144f7037501863302f68c3b3362ca5328614c2d66826ec134885e3102` | WSL 真实驱动演练 |
| `tests\four_gates_snapshot_v4_1.py` | `89c8a3986639866799af3e8833395b80673c4617f62a2aaf22c025581e7b4609` | 四闸快照演练 |
| `tests\check_common_utils_imports.py` | `3ffa7e9027d09ba341e7715b4bd09bbb4f48ada53351d2a7e8f3fdbeaf999419` | common_utils 导入关系 |
| `evidence\test_v4_1_resume.out.json` | `83d56ea5b6b1bd51cd8de05e63b92ccb81b9dcaebcf4d04f2872f9c702a7d201` | 24/24 PASS |
| `evidence\run_regression_on_v4_1.out.json` | `8efe0c3aa445b31fb7e0d032d8931c031937b5b82c3e3ed5c59ad14ebb21c824` | 回归汇总 |
| `evidence\regression_test_decide_c.out.json` | `7e99a5230a873dabdb5436e2147c022f5e1b524d037fc1db7a7b8915ca55f56a` | 与 CL81 在 v4 上的回归输出**逐字节相同** |
| `evidence\regression_test_expected_set_worker.out.json` | `8c99e1d46820925e7dffe663bff6530cbfbfaf5fe8bcaef8fd812ea80e7ab27a` | PASS |
| `evidence\regression_test_serial_driver_v4_mirror.out.json` | `e4044f7d9fc21fdd4fbf76675e11cc8944e1fd423d25efe6b517a954905263ba` | 1/19，见 §7 B1 |
| `evidence\baseline_v4_test_serial_driver_v4.out.json` | `3089a27089dc9ae41ae2a8c8d429a8d338155f9d965e0bb8b40300ae8ebed3c9` | 同一测试在 v4 上 19/19 |
| `evidence\rehearse_v4_1_wsl.out.json` | `95baf676fe13c05e44ab4ceda1e753f7ef797685e49f64f3fd661f6d79fceff8` | WSL 4 例 PASS |
| `evidence\four_gates_snapshot_v4_1.out.json` | `891355864c6e054c5a4debfad667fe46cc8688d9fca36e9197214bfba28082c0` | 快照演练 |
| `evidence\check_common_utils_imports.out.json` | `3eb9c0072f850a116992a75f1a6ebd4032eeb0948a3208e226ebf365eb31e2c2` | 导入关系 |
| `evidence\cl75_driver_v4_unchanged_check.json` | `fa0d5210215b91e1e8f5294f501b004025245610935de9b0ad83d3e0f4e5ade4` | §9 |

另有：
- 上表每个测试的 `*.stderr.txt` 均为空（`e3b0c442…`）；
- 提示与附言原件，SHA 见 §0。

---

## 5. C-2 配置（v4.1）

### 5.1 来源与新 SHA

| 文件 | 旧 | 新 |
|---|---|---|
| 串行配置 | `SERIAL_CONFIG_C2_DRAFT.json` `3dd2951a…` | `SERIAL_CONFIG_C2_v4_1_DRAFT.json` `b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f` |

### 5.2 逐键对照（全文见 `config\CONFIG_DIFF_v4_1.json`）

| 键 | 旧（C-2 草案） | 新 |
|---|---|---|
| `schema` | `cl75-serial-config-v4` | `cl75-serial-config-v4.1` |
| `revision` | CL v0.81 草案说明 | CL v0.83 v4.1 派生说明 |
| `code_dir` | `P/code/task_CL75_h5_serial_v4` | `P/code/task_CL83_h5_serial_v4_1`（新目录，D5） |
| `code_sha256.serial_driver.py` | `567968a6…` | `4ef75682…` |
| `code_sha256.unitraj/datasets/common_utils.py` | （无） | `f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a`（新增） |
| `execution_list` | （无） | `[0002, 0003, 0004, 0005, 0001]`（新增） |
| `resume.stopped_pending_ruling[dev-v1]` | 含 `receipt` | `receipt` 改名为 `failure_receipt`；新增 `close_held_receipt`、`close_held_receipt_note`、`ruling_record`、`ruling_sources`（D6） |
| `c2.order_source` / `c2.derived_from` / `c2.live_items_left_to_server_preflight` | v4 说明 | v4.1 说明；预检项加 4 条 |
| `sources` | 13 项 | 加 3 项：C-2 草案、提示、附言 |
| 其余 32 个顶层键 | — | 逐键相同 |

逐键相同的部分包括：
- `sequence`（`sequence_unchanged: true`）；
- `resume.start`（第 2 批）、`resume.prior_committed`（14 条）、`resume.accepted`；
- `acceptance`、`external_inflight_bytes`、`inputs_deploy`、合同 / 规则 / checker / 外壳参数。

**dev-v1 例外条目（新值）**
- 基本字段：
  - `token` = `9e73a61cde494566b926dd8424c1418b`；`task_id` = `cl63-dev-v1-autobot-full`；
  - `output_root` = `P/data/h5/dev-v1-autobot-full`；
  - `ledger_state` = `CLOSED_RESIDUAL`；`outcome` = `DEV_JUDGEMENT_FAILED + CLOSED_RESIDUAL`；
  - `expected_tree_state_sha256` = `c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46`；
  - `committed_residual_bytes` = 22,548,795,392。
- `failure_receipt` = `close_held_receipt` = `C/dev-v1/run-1793170699599229445/BATCH_RECEIPT.json` `49df3b1b…`（D2）。
- `ruling_record` = `P/code/task_CL83_h5_serial_v4_1/ruling/RESUME_EXCEPTION_RULING_dev-v1.json` `790968ed…`。
- `ruling_sources`：同一目录下 `APPROVAL_NOTE_CL_v0_83.md` `6e37ea53…`、`PROMPT_CL_v0_83_driver_v4_1_local.md` `de68bee7…`。
- 构建脚本断言：token、回执 SHA、树 SHA、残留字节、outcome、output_root、task_id 在 C-2 草案、失败回执 49df3b1b、HANDOFF 三处互相一致。
- 构建脚本断言：C-2 草案的 `code_sha256` 等于 v4 PAYLOAD 清单。

### 5.3 PAYLOAD 清单草案（`PAYLOAD_MANIFEST_v4_1_DRAFT.json`）

- 代码目录：`P/code/task_CL83_h5_serial_v4_1`。
  - 11 个代码文件：`serial_driver.py` 用 v4.1；其余 10 个为 v4 原件，SHA 同 2afe0f9f 清单。
  - `ruling/` 3 个文件：裁定记录、附言、提示。
- 服务器驻留、只核不部署：`<unitraj_root>/unitraj/datasets/common_utils.py`，绑定 `f26f3866…`。
- 输入件：仍由 v4 代码目录的 `inputs/` 读取。`sequence` 不改，绑定路径不变，4 个文件的 SHA 同 v4 清单。
- 配置：`serial_config_c2_v4_1.json` `b8515647…`。
- v4 代码目录 `task_CL75_h5_serial_v4` 原样保留，不覆盖。

---

## 6. 测试结果

运行方式：Windows 测试都用 `python -B`，`PYTHONIOENCODING=utf-8`。

### 6.1 本地（`tests\test_v4_1_resume.py`）：**24/24 PASS（夹具测试通过）**

**夹具**
- 原 v4 流程测试的夹具机制原样导入，文件未改：
  - 真实 `cross_stage_ledger.py` 81af7620 作为进程内账本；
  - 真实 `d_parent` / `shared_budget`；
  - 假外壳。
- 代码目录换成 v4.1 驱动加 v4 其他文件。
- 在此基础上构造 C-2 状态：
  - 第 6、7、9–20 批 COMMITTED（产物 + 回执 + 账本行），第 8 批 ACCEPTED；
  - dev-v1 由真实 `close_held` 结算为 CLOSED_RESIDUAL，失败回执含 hold / close_held 步骤；
  - 裁定记录由 `build_v4_1_config.make_ruling_record` 生成，来源是**真实**的附言与提示文件。

**正例**

| 用例 | 结果 |
|---|---|
| `test_pos_enters_batch2_reservation_dev_untouched` | through = 第 2 批：账本写调用恰为 `reserve, authorize_write, commit`，第 2 批 COMMITTED，第 3 批未预占；dev 账本行、残留树、`C/dev-v1/` 列表前后相同，没有任何 dev 外壳；证据中记录值 = 实测值 = 绑定值，`ledger_tree_state_sha256` = `NOT_IN_RPC_STATUS…`；`future_obligations` = 第 3、4、5、1 批 |
| `test_pos_full_execution_list_in_order` | 2→3→4→5→1 全部 COMMITTED，progress 顺序一致；写调用为 5 组 `reserve, authorize_write, commit`；dev 不变；第 1 批 §1.1 = NOT_APPLICABLE |
| `test_failure_at_batch2_stops_serial_control` | 第 2 批分别出现 ORDER_VIOLATION / D_BLOCKED / PENDING_REVIEW：停止，第 3 批不预占，`status_label` = `… + CLOSED_RESIDUAL` |
| `test_write_checker_only_failure_accepted` | 写入只因 checker 失败时仍被接受（v4 原规则）→ COMMITTED |
| `test_real_config_and_real_evidence` | 真实 v4.1 配置通过 v4.1 `load_config`；真实失败回执 49df3b1b、裁定记录 790968ed、两份用户原文经 `resume_exception_problems` 全部内容检查通过；账本行以 HANDOFF `stop.ledger_row` 替身（标明非 RPC 读取）；只剩两条本机无法满足的位置性问题：服务器路径、残留目录 |

**反例**：全部拒绝。"载入"指 `load_config` / `run` 以 SystemExit 拒绝，没有账本调用；"启动"指 START_REFUSED、退出码 3、账本只收 `status`、没有任何训练批预占、dev 不变。

| 反例 | 拒于 | 原因文本（节选） |
|---|---|---|
| 错 token | 启动 | `listed, but the ledger has no reservation for token ffff…`；回执内容 / close_held 身份不符 |
| 错 output_root：配置侧 | 载入 | `resume exception entry differs from its sequence entry: dev-v1` |
| 错 output_root：账本侧 | 启动 | `ledger output_root '/elsewhere' differs from the bound …` |
| 错残留树 SHA：绑定值 | 启动 | `measured residual tree_state … differs from the bound 0000…`；close_held `recorded residual tree_state = bound` 不过 |
| 错残留树 SHA：残留被改 | 启动 | `measured residual tree_state … differs`；`measured residual differs from the close_held record (recorded …, measured …)` |
| 错残留树 SHA：残留缺失 | 启动 | `residual dir missing: the measured tree_state is not available` |
| 账本状态非 CLOSED_RESIDUAL（HELD / COMMITTED / ACTIVE） | 启动 | `ledger state X, bound CLOSED_RESIDUAL: state changed` |
| 账本行不存在 | 启动 | `listed, but the ledger has no reservation for token 9e73…` |
| 已变 ACCEPTED：出现 ACCEPTANCE 记录 | 启动 | `an ACCEPTANCE record exists for this token … state changed` |
| 已变 ACCEPTED：配置又列入 accepted | 载入 | `resume exception batch also listed in resume.accepted` |
| 已变 ACCEPTED：直接调用 `start_problems` | 问题列表 | `listed as a resume exception; the ACCEPTED branch does not apply`，加上 ACCEPTANCE 记录一条；普通分支的 `ACCEPTANCE record missing` **未出现**（证明普通分支没跑） |
| 配置未列出例外，但账本有 CLOSED_RESIDUAL | 启动 | 唯一问题：`dev-v1: earlier batch neither COMMITTED-checked nor ACCEPTED in the config` |
| 列出例外但缺任一绑定字段（12 个字段各一次） | 载入 | `resume exception entry lacks binding fields ['<字段>']` |
| 执行列表遗漏一批 / 乱序 / 提前结束 | 载入 | `execution_list must be the registered order from resume.start to its end …` |
| 执行列表重复一批 | 载入 | `execution_list repeats a batch` |
| 执行列表含 dev（dev 为例外批） | 载入 | `execution_list contains a stopped (resume exception) batch` |
| 执行列表含 dev（dev 未列为例外，起点设为 dev） | 载入 | `execution_list contains a dev batch; v4.1 never enters dev` |
| 执行列表含非登记批（第 21 批） | 载入 | `execution_list has batches outside the registered order` |
| 执行列表键缺失 | 载入 | `execution_list must be a non-empty list of batch ids` |
| 起点越界：`resume.start` 未登记（第 99 批） | 载入 | `resume start must be a batch of the registered order` |
| 起点越界：`resume.start` = dev | 载入 | `a resume exception batch must precede resume.start` |
| 起点越界：argv 起点 = 第 3 批 / dev | 载入 | `start must be the first batch of execution_list … and through one of its batches` |
| 起点越界：`resume.start` = 第 3 批 | 启动 | `train-s02-batch-0002: earlier batch neither COMMITTED-checked nor ACCEPTED` |
| 终点越界：argv 终点 = dev / 第 9 批 / 第 21 批 | 载入 | 同上 `start must be the first batch …` |
| 另一前序批为其他失败状态（第 13 批 FAILED_HELD_CLOSED + CLOSED_RESIDUAL） | 启动 | `receipt is not the COMMITTED receipt …`；`ledger state CLOSED_RESIDUAL` |
| 例外挪给第 13 批 | 载入 | `covers only ('dev-v1',)` |
| 例外再加一条 | 载入 | `at most 1 entries` |
| 旧 schema：v4.1 读 v4 夹具配置 / 真实 0fb017ff / 真实 C-2 草案 | 载入 | `unsupported config schema` |
| 旧 schema：v4 读 v4.1 夹具配置 / 真实 b8515647 | 载入 | `unsupported config schema` |
| `sequence` 被改动：互换两批 / 删 dev / 删第 1 批 | 载入 | `sequence must be exactly …` |
| `sequence` 被改动：dev 条目 kind / output_root 改动 | 载入 | `resume exception entry differs from its sequence entry: dev-v1` |
| 失败回执缺失 | 启动 | `failure_receipt unreadable` |
| 失败回执内容改变 | 启动 | `failure_receipt SHA … differs from the bound …` |
| 失败回执绑定不一致：status=COMMITTED | 启动 | `failure receipt content differs … {'status': 'COMMITTED'}` |
| 失败回执绑定不一致：他批 batch_id | 启动 | `failure receipt content differs … {'batch_id': …}` |
| 失败回执绑定不一致：含 commit 步 | 启动 | `failure receipt records a commit / PASS` |
| close_held 回执缺失 / 内容改变（独立文件变体） | 启动 | `close_held_receipt unreadable` / `close_held_receipt SHA … differs` |
| close_held 绑定不一致 | 启动 | 记录树 ≠ 绑定、`files_modified_or_deleted` 为 true、他 token、state HELD、无 close_held 步，各一例，均点名对应检查项 |
| 裁定记录缺失 / 内容改变 | 启动 | `ruling_record unreadable` / `ruling_record SHA … differs` |
| 裁定记录绑定不一致 | 启动 | effect=ACCEPTANCE、他 token、他执行列表、失败回执 SHA 不符 → `ruling record content differs … ['<键>']`；`user_sources` SHA 不符 → `user_sources differ`；`must_contain` 找不到 → `does not contain` |
| 用户来源（附言副本）缺失 / 内容改变 | 启动 | `ruling_source_0 unreadable` / `ruling_source_0 SHA … differs` |
| 用户来源绑定不一致：删去"批准 CL v0.83"并重新封存 | 启动 | `user source APPROVAL_NOTE_CL_v0_83.md does not contain [...]` |
| common_utils：unitraj_root 文件改动 | 载入（`check_code`） | `code SHA mismatch: unitraj/datasets/common_utils.py` |
| common_utils：code_dir 放一份相同副本也不算 | 载入 | 同上 |
| common_utils：未列出 | 载入 | `code_sha256 must list exactly …` |
| `accept-residual` 以 dev 为目标 | 载入 | `a resume exception batch cannot be an acceptance target of v4.1`；没有 ACCEPTANCE 文件 |

**静态检查**（`test_static_unchanged_functions_and_no_dev_write`）
- 改动函数恰为 4 个，新增 5 个，其余 43 个逐字相同。
- v4.1 全文没有 `remove` / `unlink` / `rmtree` / `rename` / `replace` / `truncate` / `kill` 属性调用。
- 例外三函数中没有任何写入或账本写接口。
- `RESUME_START` 只出现在注释里。

### 6.2 回归：原测试原样运行在 v4.1 上（`tests\run_regression_on_v4_1.py`）

每个原测试文件运行前后 SHA 相同，且都未改动。

| 原测试（SHA） | 方式 | 结果 |
|---|---|---|
| `V4\stage_c\test_decide_c.py`（`ef3d900e…`） | 预载 v4.1 为 `serial_driver` 后原样运行 | **PASS**；输出 `7e99a523…` 与 CL81 在 v4 上的回归输出逐字节相同 |
| `V4\tests\test_expected_set_worker.py`（`55b7eeca…`） | 同上 | **PASS** |
| `V4\tests\test_serial_driver_v4.py`（`1104b1e6…`） | 镜像目录（测试原样拷贝，其父目录的 `serial_driver.py` = v4.1），逐个用例调用 | **1/19 PASS**（`test_static_no_destructive_paths`）；其余 18 个都在第一步被 v4.1 以 `unsupported config schema` 拒绝 → **阻点 B1** |
| 同一文件在 v4 上（基线） | 原样运行 | 19/19 PASS，证明 18 个失败只来自 schema 拒绝 |

### 6.3 WSL 真实驱动演练（`tests\rehearse_v4_1_wsl.py`）：**PASS（快照演练 / 夹具测试通过）**

**环境**：Ubuntu-22.04，python3.10，numpy 用替身；`cross_stage_ledger.py` 是真实的 81af7620；假账本只答 `status` 并记录每个请求。

**演练配置**：真实 v4.1 配置 `b8515647…`，服务器前缀换成假 P。另外只替换夹具值，由键级 diff 断言：
- 14 个 `prior_committed[*].receipt.sha256`（夹具回执）；
- dev 条目的 `expected_tree_state_sha256`、`committed_residual_bytes`、`failure_receipt.sha256`、`close_held_receipt.sha256`、`ruling_record.sha256`，路径不变；
- dev 失败回执 = **真实 49df3b1b 回执**，只把残留值换成夹具残留的值。

| 例 | 结果 |
|---|---|
| 1. `run 0002 0001` | 通过 `load_config`、`check_code`（含 unitraj_root 下 common_utils `f26f3866`）、`start_problems`，没有 START_REFUSED；随后进入第 2 批（`batch_start`），记录值 = 实测值 = 绑定值；第 2 批因夹具缺 commit token 源文件（`…/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/dispatch.result.json`）在预占前停止（`STOPPED_BEFORE_RESERVE`），退出码 1；账本请求只有 `[status, status]`；控制目录外没有任何写入；dev 残留、代码目录前后不变；第 2–5、1 批产物目录都未创建 |
| 2. 真实 dev 证据对夹具残留 | 退出码 3，START_REFUSED；两条问题分开报告："实测 6d217a2f… 不等于绑定 c9257f7b…"，"实测与 close_held 记录 c9257f7b… 不同"；读到的回执 SHA = 49df3b1b；账本只收 `status`；没有进入任何批 |
| 3. v4 驱动（567968a6）读 v4.1 配置 | `unsupported config schema`，退出码 1，无账本调用 |
| 4. v4.1 驱动读 v4 配置（0fb017ff） | 同上 |

WSL 树 `/var/tmp/cl83_v41` 用后已删除。

### 6.4 四闸：快照演练（`tests\four_gates_snapshot_v4_1.py`）

**做法**
- 执行 v4.1 的真实 `run_train_batch`（v4 原函数体）对第 2 批的四闸计算。
- 在 `shared_budget.require` 处截取结果后停止，没有任何账本客户端。
- 输入与 CL81 相同：09:07:41 账本快照（`poll_020`）、dev-v1 批开始时的另两阶段与 free（已过时，只作夹具）、配置外部在途 42,422,243,329。

**读数**
- future = 第 3、4、5、1 批，合计 105,770,061,824；next R2 = 32,432,517,120；在途 43,495,985,153。
- A（驱动口径）：passed；实时 7,624,841,445,375，完成 7,551,503,900,671，阶段 + future 550,621,749,248，阶段 + next 477,284,204,544。
- B（future 含 next）：passed；完成 7,519,071,383,551，阶段 + future 583,054,266,368。
- A、B 读数与 CL81 `test_c2_local.out.json`（`169f73f6…`）**逐项相等**。

**措辞**：快照演练 / 夹具测试通过。实时项待服务器预检。

---

## 7. 阻点（未放宽）与核查结论

**B1. "原测试在 v4.1 上原样通过"无法全部落实**
- `test_serial_driver_v4.py` 的每个流程用例都先构造 v4 schema 配置。提示同时要求 v4.1 拒绝旧 schema，两条互斥。
- 它的流程从第 9 批起跑，dev 在其后；v4.1 按"执行列表不含 dev"也必拒。
- 未放宽，未改测试。
- 替代覆盖：
  - 同一夹具机制在 v4.1 上的 C-2 用例（§6.1）；
  - 43 个函数逐字相同；
  - 同一测试在 v4 上 19/19；
  - `test_decide_c.py` 与 `test_expected_set_worker.py` 原样 PASS。
- 是否接受此替代，见 D7。

**B2. "用户裁定记录（文件 + SHA）"：10/29 11:14 裁定的原文本地未找到文件**
- 已检索 `T5` 与 `D:\Codex`：只在提示、`STAGE_B_ADDENDUM_B0.md`、CL82 / CL85 提示中有引用，没有原文。
- 现做法：裁定记录 JSON 由执行方起草（`prepared_by` 写明），把以下两份文件绑定到 dev-v1 的身份：
  - 11:27 附言（用户原文，6e37ea53）；
  - 提示 §0（de68bee7）。
- 驱动逐个读取、核全 SHA，并核原文片段（`must_contain`）。
- 是否采用为裁定记录，或补入 11:14 原文文件作为第三个来源，见 D1。

**B3. 远端 `common_utils.py` 现状未核（只本地）**

| 证据 | 结论 |
|---|---|
| 本地上游 LF 副本 `task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\common_utils.py` | `f26f3866…`，19,831 B |
| Task D v0.48 的远端读数记录 `helper_sources_INDEX.json`（`72b4cc95…`；本地文件时间 2026-10-25 10:45） | 记录的正是 `P/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py`，SHA `f26f3866…`、19,831 B。这是**历史读数**，不代表现在，也不代表 v4 各批运行时的状态 |

列入 §8 第 6 项。若不符，v4.1 `check_code` 拒绝启动；已完成批次不重跑。

**`common_utils.py` 导入关系**（`evidence\check_common_utils_imports.out.json`；每个本地副本的 SHA 都等于绑定值）

| 部署件 / 链 | 导入 | 解析位置 |
|---|---|---|
| WRITE：`run_full_autobot_h5.py` e7f999e0 | L83 把 `unitraj.datasets` 存根包的 `__path__` 设为 `unitraj_root/unitraj/datasets`；L85 `spec_from_file_location` 执行 `base_dataset_provenance.py` 8eb457b6；后者 L14 `from unitraj.datasets import common_utils`、L15 `from unitraj.datasets.common_utils import …` | `unitraj_root` |
| EXPECT / ACCEPT_EXPECT / SUPP_EXPECT：`expected_set.py` 99d29000 | L140 `import dev_filter_confirm` → `native_instance`（L106 存根，L108 `import unitraj.datasets.base_dataset`，c190bd89 的 L14–15） | `unitraj_root` |
| DEVFILTER：`dev_filter_confirm.py` c2751410 | 同上 | `unitraj_root` |
| VERIFY / ACCEPT_VERIFY：`verify_full_h5.py` a379a0df | L169 存根，L171 `autobot_dataset`（620f04d3 L1 `.base_dataset`）→ common_utils；这一链只核 base_dataset | `unitraj_root` |
| E 写入器 `run_dynamic_autobot_sample.py` 74afc0e0 | L405 存根，L407–408 | `unitraj_root` |
| B-0 补证工具 `supplement_committed.py` fa3c6266 | 只 `import serial_driver`（12 处，其目录中的 v4 副本）；SUPP_EXPECT 外壳经 `expected_set.py` 间接导入 | `unitraj_root`（经其自身配置）；**未绑定**，本任务不改 |
| 确认外壳草案 `dev_confirm_standalone_draft.py` 8d8eecf1 | 不直接导入；`plan_for(S, …)` 用 `S.devfilter_plan` 起 `dev_filter_confirm.py` 外壳 | 间接，**未绑定**，本任务不改 |
| `serial_driver` / `d_parent` / `supervisor` / `shared_budget` / `ledger_client` / `v4_rules` | 无 unitraj 导入 | — |

**结论**
- 存根包的 `__path__` 只指向 `unitraj_root`，code_dir 中的副本**永远不会被导入**。
- 按字面"加入 `code_sha256`、在 code_dir 核"会绑定一个不被使用的文件，所以没有这样做。
- 实际做法：`code_sha256` 加键 `unitraj/datasets/common_utils.py`，由 `check_code` 在 `unitraj_root` 下核；测试证明 code_dir 副本不能满足它。
- 局限：
  - 只在驱动启动时（`run` / `accept-residual`）核一次，工作者导入时不复核（工作者代码一字不改）；
  - 补证工具与确认外壳草案的绑定不在本任务内。

---

## 8. C-2 预检项清单（供 R3 另批；本任务未执行任何一项）

**共同约束**
- 先 `nvidia-smi`；
- SSH 只用 `-i` + `BatchMode=yes` + `StrictHostKeyChecking=yes`；
- 远端脚本经 stdin；
- 不写服务器；
- 账本只用 RPC `status`，SQLite 用 `immutable=1`。

| # | 项 | 期望 |
|---|---|---|
| 1 | 配置 SHA | = 冻结后的 v4.1 配置（现草案 `b8515647…`） |
| 2 | 用将部署的 v4.1 驱动跑 `load_config` | 通过 |
| 3 | 代码目录 `P/code/task_CL83_h5_serial_v4_1/` | 恰为 11 个代码文件 + `ruling/` 3 个文件；SHA = PAYLOAD 清单草案；mode 0444；无 `__pycache__`、无多余文件；若目录已存在则停下报告 |
| 4 | v4 代码目录 `P/code/task_CL75_h5_serial_v4/` | 11 个文件 + `inputs/` 4 个文件，与 2afe0f9f 清单相同（输入件由此读取） |
| 5 | `P/code/task_CL76_supplement_v1/` | **已知存在**（CL v0.76.2 阶段 B）；列出文件、SHA；没有进程运行其中的工具 |
| 6 | **远端 `<unitraj_root>/unitraj/datasets/common_utils.py`** | SHA = `f26f3866…`（只读）；同时复核 `base_dataset.py` c190bd89、`autobot_dataset.py` 620f04d3 |
| 7 | 控制目录 `C/` 列表 | = 阶段 C 结束状态 + **已知存在的 `C/supplement/`**（CL v0.76.2 阶段 B）+ v4.1 配置；`acceptance/` 只有 `ACCEPTANCE_b7e7505a….json`，**没有** `ACCEPTANCE_9e73a61c….json` |
| 8 | dev-v1 失败回执 `C/dev-v1/run-1793170699599229445/BATCH_RECEIPT.json` | SHA = `49df3b1b…` |
| 9 | dev-v1 残留实测 `tree_state`（只做 stat） | = `c9257f7b…`；可另做 /proc 引用扫描；如需内容级核对，见 D8 |
| 10 | RPC status：dev-v1 行 | CLOSED_RESIDUAL，task / output_root 同绑定，`actual_written_bytes` = 22,548,795,392 |
| 11 | RPC status：其他行 | 非终态只有旧 HELD `973eb53b…`；第 8 批 CLOSED_RESIDUAL；第 6、7、9–20 批 COMMITTED，且与计费一致 |
| 12 | 无驱动进程在跑 | 没有 `serial_driver` 进程；没有 ACTIVE 预占 |
| 13 | v4.1 `start_problems`（只读调用，用 RPC status） | 空 |
| 14 | 第 2–5、1 批 | 产物目录不存在；没有 COMMITTED 回执；commit token 全部 ok |
| 15 | 第 1 批全量根 | ≠ 旧 HELD 的根 |
| 16 | 隔离账本新读（先查 /proc 引用，再 `immutable=1`，读前读后 stat 不变） | 外部在途 = max（配置值，新读值） |
| 17 | 四闸 A / B（实时） | 按 §6.4 的公式 |
| 18 | 解释器存在；user manager running | — |
| 19 | 预检判据脚本 | CL81 `remote_decide_c2_draft.py`（6362fff9）尚未按 v4.1 更新，R3 前须改（D10） |

---

## 9. 未改动核对

**`V4\`**（`evidence\cl75_driver_v4_unchanged_check.json`）
- 本任务开工与收尾两次全量 SHA 快照：138 个文件逐字节相同。
- `evidence\SERIAL_RUN_EVIDENCE_INDEX.json` 所列 36 个文件：SHA 与字节数全部相符。
- 2026-10-29 09:17（阶段 C 收尾）之后修改过的文件只有已知新增的 `ERRATUM_SERIAL_RUN_REPORT_v4_r1.md`（`ad8b49f5b0c0…`，CL v0.84）。
- 没有 `__pycache__`。

**其他目录**
- 只读引用、未改动：`cl81_c2_resume\`（`build_c2_config.py` `c336af2a…`、C-2 草案 `3dd2951a…` 复核同值）、`cl81_b0_supplement\`、`cl84_r14_r2\`、`task_D_*`、`cl61_h5_contract\`。
- `T5` 下没有本任务生成的 `__pycache__`。
- `cl61_h5_contract\stage0\code\__pycache__\d_parent.cpython-39.pyc` 的时间是 2026-10-28 17:56，早于本任务，未动。

**新工作**只写入 `D41\` 与 WSL `/var/tmp/cl83_v41`（已删除）。

---

## 10. 未决项（待裁定）

| # | 事项 |
|---|---|
| D1 | 裁定记录 `RESUME_EXCEPTION_RULING_dev-v1.json`（790968ed）由执行方起草，以附言 6e37ea53 和提示 de68bee7 为用户来源；11:14 原文没有文件。是否采用，或补入原文文件作为第三个来源（会改记录 SHA 与配置 SHA） |
| D2 | close_held 回执 = 失败回执 49df3b1b 内的 `close_held` 步骤。v4 不生成独立文件，与 `acceptance[].close_receipt` 同法，两个绑定同路径同 SHA。是否接受。驱动也支持独立文件，已测 |
| D3 | common_utils 绑定机制：`code_sha256` 键在 `unitraj_root` 下核，只在启动时核。另一方案是加入 `unitraj_source_sha256`，让 WRITE / EXPECT / DEVFILTER 的工作者在导入前自核；但这会改各外壳计划内容，VERIFY 仍不核。采用哪种 |
| D4 | argv 终点可取 `execution_list` 中的任一批，只执行前缀，不跳批、不越界。是否改为必须等于末批（第 1 批） |
| D5 | 新代码目录名 `task_CL83_h5_serial_v4_1`；输入件仍读 v4 目录；`ruling/` 随代码目录部署 |
| D6 | 键名与语义：`execution_list`；`receipt` 改名为 `failure_receipt`；新增 `close_held_receipt`、`ruling_record`、`ruling_sources`、`close_held_receipt_note`；记录 schema `cl83-resume-exception-ruling-v1`；`effect` 常量；回执 `driver_version` 变为 `cl75-serial-v4.1` |
| D7 | 接受 B1 的替代覆盖，或另行处理 `test_serial_driver_v4.py` |
| D8 | 残留实测只用 `tree_state`（stat 元数据），不读内容。与 v4 `close_held` 和验收层 (a) 同口径。预检是否另加 `0.h5` 等内容哈希（约 22.5 GB，只读） |
| D9 | v4.1 只能从 dev 之后起跑：执行列表含 DEV 一律拒；v4 原有"第 9 批起、含 dev"的运行只能用 v4。确认这一边界 |
| D10 | CL81 C-2 预检判据草案须按 v4.1 改写（§8 第 19 项），属 R3 准备 |

CL81 待裁定 #9–#12 的去向：
- #9 → D3；
- #10 → 已由用户裁定（方案 1），本任务实现；
- #11 → schema 已按提示改为 v4.1；
- #12 → D6。

CL81 其余待裁定（#1–#8、#13–#18）不受本任务影响。

---

## 11. 停止点

本报告交付后停止。下列事项各自另批，本任务不含：
- 阶段 B 部署：v4.1 代码目录、`ruling/`、配置；
- R3 预检：§8；
- 阶段 C 启动：C-2 续跑；
- dev-v1 残留的验收或任何处置。
