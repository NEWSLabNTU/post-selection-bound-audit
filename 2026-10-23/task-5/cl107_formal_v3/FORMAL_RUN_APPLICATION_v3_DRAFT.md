# 正式运行申请 v3 草稿（2026-11-07，不可冻结，启动未授权）

本草稿申请一次 `formal-s20261006-v3` 首种子主运行：rev10 入口，`--mode train`，`run_phase=formal`，目标 100 epoch。

**这次是从头运行：**
- `RUN_MODE="train"`，`PARENT=null`，不设 parent，不做 F8② 续跑；
- 旧运行 `formal-s20261006-main` 的 checkpoint、运行目录和输出都不用于这次运行，也不触碰。

**本草稿目前不可冻结，只剩一个原因：** 冻结等价补充还没有签字，20 根的 `basis` SHA 是占位值。这是唯一的占位。

20 根都已有证据：剩余阶段终态为 `completed_verified`，服务器时间 2026-11-07 21:14:59 CST。账本状态配对已于 2026-11-07 裁定，见第 (c) 节。在签字之前，`run_formal_v3.py` 在本地检查这一步就会拒绝，做不出 stdin，所以也没有可批准的 stdin SHA。

本草稿沿用 v2（`cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`，`943b222c…`）的结构。下面只列与 v2 不同的地方；没有列出的字段，值都与 v2 相同。依据是 `CONFIG_DIFF_v2_TO_v3.json`：共 96 处不同，458 处相同，`outside_allowed` 为空。

依据：
- 裁定 `RULINGS_2026-11-06_1157_repack.md`（`cca4c203…`）；
- 用户 11-07 10:16 的同意：workers 2 → 4，以预跑测量确认；
- 用户本日对 B.2 的裁定：选 a；新根表、`run_formal.py` 的根表绑定、`exp_name`；运行名、部署目录、写入域全部新建。

## (a) 配置：与 v2 不同的全部字段

### a1. 启动作业与已裁定值

| 字段 | v2 | v3 | 理由 |
|---|---|---|---|
| `run_identity` | `"formal-s20261006-main"` | `"formal-s20261006-v3"` | 新运行，不与旧运行冲突 |
| `decisions.load_num_workers` | `2` | `4` | 用户 11-07 10:16 同意；以预跑判定 `workers4_confirmed` 为前提 |
| `paths.deploy_dir` | `…/code/task_CL99_formal` | `…/code/task_CL107_formal_v3` | 新建 |
| `paths.write_domain` | `…/runtime/task_CL99_formal` | `…/runtime/task_CL107_formal_v3` | 新建 |
| 批准行 | `批准 CL v0.99：正式运行等卡脱离启动` | `批准 CL107：正式运行 v3 等卡脱离启动` | v2 的批准行不能启动 v3 |
| 根表绑定 | `tpack_t8r2/T8_ROOTS_FINAL.json` `8b6c1a8a…` | `cl107_formal_v3/T8_ROOTS_V3.json` `2167f64a…`（本稿版本，签字后会变） | 裁定 B.2 a |
| stdin SHA | `91fcfb1f…` | 暂无（`PENDING`） | 见上 |

其余 a1 值都与 v2 相同：`target_epochs`、`samples`、`batch`、`expected_steps_per_epoch`、`expected_tail_samples`、`SSH_TIMEOUT_S`、`stage`、`reservation_bytes`、`deploy_ceiling_bytes`、`floor_bytes`、`account`、`hostname`、`rng_sources`、`decisions` 的其余 5 项、`paths` 的其余项、`wait.*`、`caps.*`、`gpu_target.*`、`logind.*`。

### a2. 入口配置：63 个字段中不同的字段

| 字段 | v2 | v3 | 理由 |
|---|---|---|---|
| `exp_name` | `"cl99-formal-s20261006"` | `"cl107-formal-v3-s20261006"` | 裁定 B.2 |
| `load_num_workers` | `2` | `4` | 同上 |
| `run_identity` | `"formal-s20261006-main"` | `"formal-s20261006-v3"` | 新运行 |
| `output_dir` | `…/runtime/task_CL99_formal/formal-s20261006-main` | `…/runtime/task_CL107_formal_v3/formal-s20261006-v3` | 新写入域 |
| `write_domain` | `…/runtime/task_CL99_formal` | `…/runtime/task_CL107_formal_v3` | 新写入域 |
| `controlled_stop.control_path` | `…/task_CL99_formal/control/formal-s20261006-main.stop_request.json` | `…/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json` | 本运行专用，在写入域之外 |
| `formal_run_application.path` | `…/task_CL99_formal/frozen/formal_application.json` | `…/task_CL107_formal_v3/frozen/formal_application.json` | 由部署目录派生 |
| `formal_run_application.sha256` | `4e3e74bf…6971` | `739f46815d9b103d9957c7176c96667e7c5e588a757b8aa0453338fbb7f18246` | 机器申请改了运行身份、路径和 workers，SHA 随之改变 |
| `frozen_h_manifest.path`、`frozen_root_record.path` | `…/task_CL99_formal/frozen/…` | `…/task_CL107_formal_v3/frozen/…` | 由部署目录派生 |
| `frozen_h_manifest.sha256`、`frozen_root_record.sha256` | 启动时生成 | 启动时生成 | 规则不变（a4）。v3 的内容会与 v2 不同：manifest 行带新 `artifact_sha256`，根记录带新 `file_list_sha256` 和新 `basis` |
| `train_roots[i].h5_dir` | `P/data/h5/<root_id>` | `P/data/h5_trainorder/<root_id>` | 新根（20 根已填） |
| `train_roots[i].train_data_path` | `data/<root_id>/h5` | `data/<root_id>/h5_trainorder` | 经 `train_entry.py:277–291` 解析，正好得到新 `h5_dir` |
| `train_roots[i].artifact_sha256` | 旧 `0.h5` SHA | 新 `0.h5` SHA | 来自等价表（20 根已填） |

其余字段都与 v2 相同，包括：
- `entry_code_sha256`（rev10 的 13 个文件一个都没改）；
- `train_roots[i]` 的 `root_id`、`h_count`、`max_data_num`、`starting_frame` 和根的顺序；
- seed、batch、学习率、精度；
- 全部 bound SHA 和环境例外；
- 预算子预留。

本草稿的完整 v3 配置是 `FORMAL_CONFIG_v3_DRAFT.json`（`b0822be1…`）。其中两项冻结 SHA 写的是标记 `MADE_AT_START_FROM_THE_FILE_LISTS`：这两个值按 a4 的规则在启动时生成，v2 申请同样没有预先填写，所以不是占位。

### a3. 根表（新文件 `T8_ROOTS_V3.json`，旧表不动）

每根写入以下内容：

| 字段 | v3 的值 |
|---|---|
| `h5_dir`、`train_data_path` | 新值 |
| `artifact_sha256` | 新 `0.h5` 的 SHA |
| `file_list_sha256` | 新 `file_list.pkl` 的 SHA |
| `ledger_state` / `acceptance_state` | `COMMITTED` / `COMMITTED`，20 根一律如此（v2 普通根的约定；0001、0008 在 v2 中是 (CLOSED_RESIDUAL, ACCEPTED)，在 v3 中也改为这一组合） |
| `basis` | `{path: P/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md, sha256: <签字后的 SHA>}`。签字前写占位值 `__CL107_PENDING_USER_SIGNATURE__` |
| `v2` | v2 的原值，原样保留 |
| `repack` | 账本 `artifact_id` 和证据 |

签字版的部署方式：由 v3 启动作为 static 文件写入 `frozen/`，权限 `0444`，与 `formal_application.json` 走同一机制（`remote_formal_start.py` 的 `write_read_back`）。`run_formal_v3.py` 的 `signed_addendum()` 还要求每根的 `basis` 都等于这个部署路径加上签字版的实际 SHA，否则不生成载荷。

`token` 与 `ledger_state` 写的是新根在证据中的实际值：重排 token，状态 COMMITTED。启动的账本检查（`remote_formal_start.py:238–241`）会用新 `h5_dir` 去核对实时账本。这一写法已获用户确认。

### a4. 冻结文件与 stdin 绑定

| 项 | 状态 |
|---|---|
| 冻结清单的生成规则 | 不变，仍是 `remote_formal_start.py:493–529` 和 `637–639`，文件未改，0 行改动 |
| 启动作业 `job_formal.py` | 不变，`de7f8d0d…` |
| `formal_application.json` | SHA `739f4681…` |
| stdin | 暂无 |

## (b) 披露：沿用 v2 的 1–9 条，以下几处补充或改变

1. **数据：** 训练读取重排后的新根。等价的定义与不等价之处，见 `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md`：
   - 组、键、dtype、shape、字节、根 attrs 和 `file_list.pkl` 的键顺序都相同；
   - 物理布局和整文件 SHA 不同；
   - 小数据集的存放位置有偏移，只报告。

   服务器的 HDF5 是 2.0.0，本机测试用的是 1.10.7。
2. **workers：** v2 第 7 条（2、4、8 档之间分不出高下）仍然成立。改为 4 是用户的同意，并以预跑判定为前提。预跑的判定规则如下：
   - 任一次测量开始计时时驻留比例 ≥ 10%，或样本数、顺序不符，判 `inconclusive`；
   - 任一次的 PSS 采样记录无效，判 `inconclusive`。有效要同时满足：采样线程无异常、运行到 `stop()`、`incomplete == 0`；在 monotonic 计时区间 `[t0, t1]` 内结束的完整采样数 ≥ 3（r7：删除按区间长度推算的门槛），`join()` 期间才完成的不算；第一个在 `t0 + 2 × 间隔` 内开始，最后一个在 `t1 − 2 × 间隔` 之后结束；相邻间隔 ≤ `3 × 间隔`；采样器在 t0 之前启动（r5 复审 P3，r6 复审 v7 R2）。细则见 `PRERUN_REQUEST_DRAFT.md`；
   - 两次测量都有效时，samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值进程树 PSS ≤ M，判 `workers4_confirmed`；
   - 否则判 `workers4_not_confirmed`，停下等用户裁定，不自动退回 2。

   测量顺序固定为先 2 后 4，所以存在顺序效应风险，见 `PRERUN_REQUEST_DRAFT.md`。
3. **身份：** 启动前，预跑要确认 v3 配置读出的 705,832 行 `(root_id, h5_name, record_key)` 序列与旧 manifest `a5a28b88…` 逐行相同。
   - **证明范围（复审 P1(2)）：** 预跑只证明数据集索引序列的身份，不重新哈希 H5。文件字节由正式入口核对，即 `entry_samples.check_read_binding` 实际哈希每个 `0.h5` 和 `file_list.pkl`。
   - **loader 行为（复审 C1，r6 复审 v7 R3）：** 预跑记录 loader 的 sampler 类、`in_order`、torch 版本、dataset 类继承链和 collate 名，并对读取顺序作判定：只有 `train_shuffle is False`、sampler 为 `SequentialSampler`、batch_sampler 为 `BatchSampler`、`in_order` 为 `True`（或为 `None` 且 torch < 2.6）、没有 `worker_init_fn` 时，才写成 `identity_passed`；否则写成 `loader_order_unverified`。即使通过，也不能把它扩大为完整可复现性的证明。静态审计见 `SOURCE_AUDIT_C1_P1.md`。
4. **COMMITTED 只代表空间。** 新根在账本中是 COMMITTED。数据层面以签字后的等价补充为依据。
5. **从头运行：** 不使用旧运行的任何 checkpoint，不设 parent，不做 F8② 续跑。

## (c) 已裁定与仍待补齐

1. **账本状态与验收状态的配对（2026-11-07 已裁定）。** 20 个新根一律写 (ledger COMMITTED, acceptance COMMITTED)，`basis` 仍指向签字版冻结等价补充。`run_formal_v3.py` 的配对检查（`tpack_t8r2/run_t8.py:191`）不改。上一轮写 ACCEPTED，是审查方没有核对 v2 约定造成的：v2 中普通根是 (COMMITTED, COMMITTED)，ACCEPTED 只用于 CLOSED_RESIDUAL 经裁定接收的根。0001 和 0008 的原依据和说明写在冻结等价补充里：两根原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件。
2. **`token` 和 `ledger_state` 写新根证据中的实际值（已确认）。**
3. **仍待补齐：** 等价补充的签字（可签字版为 `FREEZE_EQUIVALENCE_ADDENDUM_v1_FOR_SIGNATURE.md`）；第二次预跑 s02 的 `workers4_confirmed`。顺序证据第 ③ 环已由第一次预跑 s01 给出 `identity_passed`（范围见补充 v1）；s02 会再核一遍身份，两次结果不同就停下。

## (d) 启动前必做步骤：核对启动材料与预跑（复审 P2）

申请正式 v3 启动之前，必须在本地运行 `check_launch_vs_prerun.py`，并把它的输出结果文件附在批准材料里。`run_formal_v3.py` 的检查逻辑不改，这一步在批准环节完成。

- **输入：** 都是路径加 SHA，另加 `--prerun-code-sha`，即预跑 stdin 绑定的 `job_prerun.py` 的 SHA（r6 时为 `52ff2d8c…`）。
  - 预跑结果：`identity.json`、`workers_verdict.json`、`config_v3.json`、`job.json`，取自预跑的状态读取；
  - 启动材料：签字版 `T8_ROOTS_V3.json`，以及由 `make_config_diff_v3.py` 生成的 `FORMAL_CONFIG_v3_DRAFT.json`。
- **通过条件：**
  0. 同一次预跑（r6，复审 v7 R4）：判定文件和 identity 都引用所给 `job.json` 的 SHA、所给 config 的 SHA、所绑定的 `prerun_code_sha256` 和同一个 `run_id`；判定文件的 `identity_sha256` 等于所给 `identity.json`；`job.json` 绑定的 `job_prerun.py` 也是这份；
  1. 身份核对通过：`identity_passed`，且它引用的配置 SHA 就是所给的 `config_v3.json`；
  2. 预跑判定为 `workers4_confirmed`；
  3. 启动根表与预跑实际读取的根表逐根相同，只允许每根 `basis.sha256` 不同，且启动一侧必须是签字后的完整 SHA；
  4. 启动配置与预跑解析的配置逐字段相同，只允许 `frozen_h_manifest.sha256` 和 `frozen_root_record.sha256` 不同，启动一侧这两项**必须**是 `MADE_AT_START_FROM_THE_FILE_LISTS` 标记（按 a4 在启动时生成），即使它们与预跑一侧相同也要单独检查。签字 SHA 的格式检查只核语法，签字版的实际绑定仍由 `run_formal_v3.py` 的 `signed_addendum()` 负责。
- **其余任何差异都判失败，** 包括根、artifact 或 file_list 的 SHA、与顺序相关的配置、源码绑定、workers。失败时须重新评估，或重跑受影响的测试。

门 3 待用户签定。服务器启动授权未授予。本草稿不申请启动。
