# LAUNCH REVIEW PACKET v1 — CL111: final review of the formal v3 launch material

Section A was written by the forwarding agent. Section B holds the attachments; each heading gives the file path and SHA-256. Full attachments are pasted byte for byte. Excerpts carry the file's line numbers as a `NNNNN| ` prefix on each line; that prefix is the only change made to an excerpt. Section C holds the questions. Paths are relative to the project root `task-5/`. Most source documents are in Chinese and are quoted unchanged.

## A. Background and scope

- This is the last review before the formal AutoBot training run is launched (one GPU, 100 epochs, expected to take more than 3 days). It reviews whether the **final launch material is internally consistent**, and whether it has any defect that could void the run after the fact.
- The forwarding agent recomputed every file listed in `cl107_formal_v3/FINAL_SHA_CL107.txt` (SHA-256 8727d8b50d2022ddd4d260ef05c2622a1679efe46bc1cbffa509c03e618fdc40, 126 entries): all match.
- The user has already ruled on the following. They are **out of scope**; only inconsistencies in how they are implemented are in scope:
  - training order A: `plan_2026-10-31_first_training/RULINGS_2026-11-08_1100_order_D1.md` (B14);
  - workers 4: `plan_2026-10-31_first_training/RULINGS_2026-11-08_1104_workers4.md` (B14);
  - diagnostic definitions D-b and P-a: chosen by the user, recorded in `DEVIATION_TRAINING_ORDER_A.md` lines 3 and 52–53 (B3);
  - the content of the equivalence addendum: signed, see `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` (B13).
- Already cross-family reviewed: the equivalence addendum, the prerun tools and the config diff (`cl108_cross_review/cross_review_06`, `cross_review_07`); the training order (`cl110_order_review`). Those reviews are not attached.
- The executor reported two things, reproduced here as reported:
  1. On the first run of the launch check, `inputs.workers-ruling.sha256` was recorded as `"d"`. The verdict itself was not affected. One line was changed and the check was rerun; the first output is kept as `LAUNCH_CHECK_VS_PRERUN_S02_run1_SUPERSEDED.json` (B5). (The forwarding agent compared B5 with B4: the only differing line is that field, `"d"` versus `"5d81128bf69427b09fde80a546e13e0c44f926a21e7ef9c77d8bc5838e4dd7b8"`.)
  2. The helper script that wrote the stdin SHA into the runner is in a scratchpad, not in the delivered folder. If `make_run_formal_v3.py` is run again, `EXPECTED_STDIN_SHA` goes back to `PENDING`.

## B. Attachments

All files are under `cl107_formal_v3/` unless the path says otherwise.

#### B1. `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3.md` (full text, SHA-256 1fae13dfe7469dc5964840cfe98c47df0536b3d889c0181c44a09ccd4c24148a)

```markdown
# 正式运行申请 v3（2026-11-08，待用户批准，启动未授权）

本申请一次 `formal-s20261006-v3` 首种子主运行：rev10 入口，`--mode train`，`run_phase=formal`，目标 100 epoch。

**这次是从头运行：**
- `RUN_MODE="train"`，`PARENT=null`，不设 parent，不做 F8② 续跑；
- 旧运行 `formal-s20261006-main` 的 checkpoint、运行目录和输出都不用于这次运行，也不触碰。

**状态：** 材料已齐，没有占位值，待用户批准。
- 冻结等价补充已签字：`FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`，SHA `d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6`。它是在 v1.1（`8e2839f9…`）上只填写第 6 节签字表而成。
- 20 根的 `basis.sha256` 已回填。
- 启动 stdin 已生成。
- 启动材料与预跑 s02 的核对已通过。

20 根都已有证据：剩余阶段终态为 `completed_verified`，服务器时间 2026-11-07 21:14:59 CST。账本状态配对已于 2026-11-07 裁定，见第 (c) 节。

本申请沿用 v2（`cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`，`943b222c…`）的结构。下面只列与 v2 不同的地方；没有列出的字段，值都与 v2 相同。依据是 `CONFIG_DIFF_v2_TO_v3.json`（`d2607af4d1d56ebb1385f679b23dd7934e894cbf063d7fd8517409e3b2bfdf44`）：共 96 处不同，458 处相同，`outside_allowed` 为空。

依据：
- 裁定 `RULINGS_2026-11-06_1157_repack.md`（`cca4c203…`）；
- 用户 11-07 10:16 的同意：workers 2 → 4，以预跑测量确认；两次预跑的 workers 判定都是 `inconclusive`，用户于 2026-11-08 11:04 裁定采用 workers 4（`RULINGS_2026-11-08_1104_workers4.md`，`281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1`；绑定 `WORKERS4_RULING_BINDING.json`，`5d81128b…`）；
- 用户 11-07 对 B.2 的裁定：选 a；新根表、`run_formal.py` 的根表绑定、`exp_name`；运行名、部署目录、写入域全部新建；
- 用户 2026-11-08 对顺序的裁定：三个种子统一采用顺序 A（`RULINGS_2026-11-08_1100_order_D1.md`，`a808ae18…`；偏离登记 `DEVIATION_TRAINING_ORDER_A.md`，`39b04247…`）。

## (a) 配置：与 v2 不同的全部字段

### a1. 启动作业与已裁定值

| 字段 | v2 | v3 | 理由 |
|---|---|---|---|
| `run_identity` | `"formal-s20261006-main"` | `"formal-s20261006-v3"` | 新运行，不与旧运行冲突 |
| `decisions.load_num_workers` | `2` | `4` | 用户 11-07 10:16 同意；预跑判定为 `inconclusive`，由 2026-11-08 11:04 裁定采用 |
| `paths.deploy_dir` | `…/code/task_CL99_formal` | `…/code/task_CL107_formal_v3` | 新建 |
| `paths.write_domain` | `…/runtime/task_CL99_formal` | `…/runtime/task_CL107_formal_v3` | 新建 |
| 批准行 | `批准 CL v0.99：正式运行等卡脱离启动` | `批准 CL107：正式运行 v3 等卡脱离启动` | v2 的批准行不能启动 v3 |
| 根表绑定 | `tpack_t8r2/T8_ROOTS_FINAL.json` `8b6c1a8a…` | `cl107_formal_v3/T8_ROOTS_V3.json` `243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25` | 裁定 B.2 a |
| stdin SHA | `91fcfb1f…` | `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf` | 见 a4 |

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

完整 v3 配置是 `FORMAL_CONFIG_v3_DRAFT.json`（`b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d`）。文件名沿用生成脚本的写法；签字回填后重跑生成脚本，内容逐字节不变，因为 `basis` 不在入口配置里。其中两项冻结 SHA 写的是标记 `MADE_AT_START_FROM_THE_FILE_LISTS`：这两个值按 a4 的规则在启动时生成，v2 申请同样没有预先填写，所以不是占位。

### a3. 根表（新文件 `T8_ROOTS_V3.json`，旧表不动）

`T8_ROOTS_V3.json` 为 `243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25`，`status` 为 `FINAL_V3`，`pending_roots` 为 0。每根写入以下内容：

| 字段 | v3 的值 |
|---|---|
| `h5_dir`、`train_data_path` | 新值 |
| `artifact_sha256` | 新 `0.h5` 的 SHA |
| `file_list_sha256` | 新 `file_list.pkl` 的 SHA |
| `ledger_state` / `acceptance_state` | `COMMITTED` / `COMMITTED`，20 根一律如此（v2 普通根的约定；0001、0008 在 v2 中是 (CLOSED_RESIDUAL, ACCEPTED)，在 v3 中也改为这一组合） |
| `basis` | `{path: P/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md, sha256: d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6}` |
| `v2` | v2 的原值，原样保留 |
| `repack` | 账本 `artifact_id` 和证据 |

签字版的部署方式：由 v3 启动作为 static 文件写入 `frozen/`，权限 `0444`，与 `formal_application.json` 走同一机制（`remote_formal_start.py` 的 `write_read_back`）。`run_formal_v3.py` 的 `signed_addendum()` 还要求每根的 `basis` 都等于这个部署路径加上签字版的实际 SHA，否则不生成载荷；本次本地检查已生成载荷，说明 20 根全部满足。

`token` 与 `ledger_state` 写的是新根在证据中的实际值：重排 token，状态 COMMITTED。启动的账本检查（`remote_formal_start.py:238–241`）会用新 `h5_dir` 去核对实时账本。这一写法已获用户确认。

### a4. 冻结文件与 stdin 绑定

| 项 | 状态 |
|---|---|
| 冻结清单的生成规则 | 不变，仍是 `remote_formal_start.py:493–529` 和 `637–639`，文件未改，0 行改动 |
| 启动作业 `job_formal.py` | 不变，`de7f8d0d…` |
| `formal_application.json` | SHA `739f4681…` |
| 启动 runner `run_formal_v3.py` | `4699149ac6b976a89f05876abbd67e6cceffac84ac634b8ccd8c9ffee176d2db`（检查逻辑未改；只把 `EXPECTED_STDIN_SHA` 从 `PENDING` 写成下面的值） |
| stdin | `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf`，916,933 B。由 `runner_common_cl98.prepare` 在本地算出（不联网、不写文件）：绑定、token 扫描、identity 扫描、编译、载荷检查全部无问题。stdin 不含 runner 字节，写入 SHA 后重算结果相同 |

## (b) 披露：沿用 v2 的 1–9 条，以下几处补充或改变

1. **数据：** 训练读取重排后的新根。等价的定义与不等价之处，见已签字的 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`（`d847c1c5…`）：
   - 组、键、dtype、shape、字节、根 attrs 和 `file_list.pkl` 的键顺序都相同；
   - 物理布局和整文件 SHA 不同；
   - 小数据集的存放位置有偏移，只报告。

   服务器的 HDF5 是 2.0.0，本机测试用的是 1.10.7。
2. **workers：** v2 第 7 条（2、4、8 档之间分不出高下）仍然成立。两次预跑的 workers 判定都是 `inconclusive`：
   - s01 因 workers 2 的 PSS 完整采样数不足（123，旧门槛 124）；
   - s02 因 workers 4 的 PSS 有 1 个不完整采样。
   - s02 测得的吞吐为 workers 4 281.74 samples/s，workers 2 161.07 samples/s。
   - workers 4 由用户 2026-11-08 11:04 裁定采用，不是预跑判定 `workers4_confirmed`。预跑测量顺序固定为先 2 后 4，存在顺序效应风险，见 `PRERUN_REQUEST_DRAFT.md`。
3. **身份：** 两次预跑都确认 v3 配置读出的 705,832 行 `(root_id, h5_name, record_key)` 序列与旧 manifest `a5a28b88…` 逐行相同（`identity_passed`），新 manifest 均为 `3ffda6be…`。
   - **证明范围（复审 P1(2)）：** 预跑只证明数据集索引序列的身份，不重新哈希 H5。文件字节由正式入口核对，即 `entry_samples.check_read_binding` 实际哈希每个 `0.h5` 和 `file_list.pkl`。
   - **loader 行为（复审 C1，r6 复审 v7 R3）：** 预跑记录并判定了 loader 的读取顺序：`train_shuffle is False`、`SequentialSampler`、`BatchSampler`、`in_order` 为 `True`、没有 `worker_init_fn`。即使通过，也不能把它扩大为完整可复现性的证明。静态审计见 `SOURCE_AUDIT_C1_P1.md`。
4. **COMMITTED 只代表空间。** 新根在账本中是 COMMITTED。数据层面以签字后的等价补充为依据。
5. **从头运行：** 不使用旧运行的任何 checkpoint，不设 parent，不做 F8② 续跑。
6. **训练顺序：** 顺序 A（固定、按根分块、每个 epoch 相同），偏离登记与预先写定的诊断见 `DEVIATION_TRAINING_ORDER_A.md`（`39b04247…`）。

## (c) 已裁定事项

1. **账本状态与验收状态的配对（2026-11-07 已裁定）。** 20 个新根一律写 (ledger COMMITTED, acceptance COMMITTED)，`basis` 指向签字版冻结等价补充。`run_formal_v3.py` 的配对检查（`tpack_t8r2/run_t8.py:191`）不改。上一轮写 ACCEPTED，是审查方没有核对 v2 约定造成的：v2 中普通根是 (COMMITTED, COMMITTED)，ACCEPTED 只用于 CLOSED_RESIDUAL 经裁定接收的根。0001 和 0008 的原依据和说明写在冻结等价补充里：两根原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件。
2. **`token` 和 `ledger_state` 写新根证据中的实际值（已确认）。**
3. **等价补充已签字**（`d847c1c5…`）；**workers 4 已由用户裁定**（`281c3d77…`）；顺序证据第 ③ 环由 s01、s02 两次 `identity_passed` 给出，两次一致。

## (d) 启动前必做步骤：核对启动材料与预跑（复审 P2）——已完成

`check_launch_vs_prerun.py`（`f15fe7570582a607fcdee761cff5d8adfdc4898f5d88296c57d49b82ab4ace3f`）已在本地运行，结果文件附在批准材料里：`LAUNCH_CHECK_VS_PRERUN_S02.json`（`a9ca005b1fe22a8fa60b2fcf9a7f8a6b909951a8a7179ff67a30f9ee0451cac9`），`passed: true`，`problems` 为空。`run_formal_v3.py` 的检查逻辑不改。

- **输入（路径加 SHA）：**
  - 预跑 s02 的结果：`identity.json` `e579f47d…`、`workers_verdict.json` `f6c521b4…`、`config_v3.json` `9b694320…`、`job.json` `4273adf9…`，取自 s02 状态读取 read_01；
  - `--prerun-code-sha 2ace5fc2…`（s02 预跑 stdin 绑定的 `job_prerun.py`）；
  - `--workers-ruling WORKERS4_RULING_BINDING.json 5d81128b…`；
  - 启动材料：`T8_ROOTS_V3.json` `243a50ae…`、`FORMAL_CONFIG_v3_DRAFT.json` `b0822be1…`。
- **通过条件：**
  0. 同一次预跑（r6，复审 v7 R4）：判定文件和 identity 都引用所给 `job.json` 的 SHA、所给 config 的 SHA、所绑定的 `prerun_code_sha256` 和同一个 `run_id`；判定文件的 `identity_sha256` 等于所给 `identity.json`；`job.json` 绑定的 `job_prerun.py` 也是这份；
  1. 身份核对通过：`identity_passed`，且它引用的配置 SHA 就是所给的 `config_v3.json`；
  2. 预跑判定为 `workers4_confirmed`；或（r8）经 `--workers-ruling` 绑定的用户裁定：绑定中点名的预跑必须正是所给的判定文件、identity 文件和 `run_id`，判定状态一致，且磁盘上裁定文件的 SHA 等于绑定记录的值。本次走的是后一条；
  3. 启动根表与预跑实际读取的根表逐根相同，只允许每根 `basis.sha256` 不同，且启动一侧必须是签字后的完整 SHA；
  4. 启动配置与预跑解析的配置逐字段相同，只允许 `frozen_h_manifest.sha256` 和 `frozen_root_record.sha256` 不同，启动一侧这两项**必须**是 `MADE_AT_START_FROM_THE_FILE_LISTS` 标记（按 a4 在启动时生成），即使它们与预跑一侧相同也要单独检查。签字 SHA 的格式检查只核语法，签字版的实际绑定仍由 `run_formal_v3.py` 的 `signed_addendum()` 负责。
- **其余任何差异都判失败，** 包括根、artifact 或 file_list 的 SHA、与顺序相关的配置、源码绑定、workers。
- **本次的允许差异：** workers 判定经裁定放行；20 根的 `basis.sha256`；两项冻结 SHA 标记。

## (e) 批准

门 3 待用户签定（`GATE3_SIGNOFF_RECORD_v3_DRAFT.md`）。本申请**待用户批准**，服务器启动授权未授予。批准时需给出批准行 `批准 CL107：正式运行 v3 等卡脱离启动`，并绑定 stdin `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf`。
```

#### B2. `cl107_formal_v3/GATE3_SIGNOFF_RECORD_v3_DRAFT.md` (full text, SHA-256 00048604586499af9e27bf61410137b9511854b6a08290a74bbf715e06ac3db1)

```markdown
# 门 3 签结记录 v3（草稿，2026-11-08，未签字，启动未授权）

本记录列出正式 v3 运行（`formal-s20261006-v3`）的全部取值，每项都附出处，供用户签结门 3。签结门 3 不等于批准启动：启动还需要第 4 节列出的全部前提，并另行批准。

**本记录主要依据的文件：**
| 文件 | SHA-256 |
|---|---|
| `cl107_formal_v3/FORMAL_CONFIG_v3_DRAFT.json`（v3 入口配置，由原规则生成） | `b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d` |
| `cl107_formal_v3/run_formal_v3.py`（启动 runner，`EXPECTED_STDIN_SHA` 已写入） | `4699149ac6b976a89f05876abbd67e6cceffac84ac634b8ccd8c9ffee176d2db` |
| 正式 v3 启动 stdin（`runner_common_cl98.prepare` 本地算出，916,933 B） | `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf` |
| `cl107_formal_v3/T8_ROOTS_V3.json`（根表，20 根 `basis` 已回填，`FINAL_V3`） | `243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25` |
| `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`（已签字的冻结等价补充） | `d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6` |
| `cl107_formal_v3/CONFIG_DIFF_v2_TO_v3.json`（v2→v3 共 96 处差异，全部在允许范围内） | `d2607af4d1d56ebb1385f679b23dd7934e894cbf063d7fd8517409e3b2bfdf44` |
| `cl107_formal_v3/LAUNCH_CHECK_VS_PRERUN_S02.json`（启动材料与预跑 s02 的核对结果，`passed: true`） | `a9ca005b1fe22a8fa60b2fcf9a7f8a6b909951a8a7179ff67a30f9ee0451cac9` |
| `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3.md`（正式申请 v3 终稿，待用户批准） | `1fae13dfe7469dc5964840cfe98c47df0536b3d889c0181c44a09ccd4c24148a` |
| `cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`（v2 申请，下文简称「v2 申请」） | `943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3` |

## 1. 训练取值

| 项 | 值 | 出处 |
|---|---|---|
| seed | 20261006（后续种子 20261007、20261008 另行运行） | v3 配置 `seed`、`seed_policy`；v2 申请 a2 |
| epoch 数 | 100 | `max_epochs`；`autobot.yaml:15`；v2 申请 a1 `target_epochs` |
| batch | 128；每个 epoch 5515 步，最后一批 40 个样本 | `train_batch_size`；v2 申请 a1；`batch_count_audit.json`（`steps_128`、`tail_128`） |
| 学习率 | 0.00075，不随 batch 缩放 | `learning_rate`、`lr_scale_with_batch=false`；`autobot.yaml:16` |
| 学习率调度 | `MultiStepLR`，gamma 0.5，milestones `[10,20,30,40,50]`；适配器 `drop_verbose_keyword_v1` | `autobot.py:388`、`autobot.yaml:17`；`multistep_lr_adapter` |
| 梯度累积 | 1 | `accumulate_grad_batches` |
| 精度 | `32-true`；matmul `medium` | `precision`、`float32_matmul_precision` |
| 确定性 | 严格确定性：`enable_strict_determinism`、`deterministic=True`、`benchmark=False`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、`PYTHONHASHSEED=20261006` | `train_entry.py:663`、`:343`（rev10）；`required_process_env` |
| 验证 | 不做验证：训练期不构建 dev loader，`num_sanity_val_steps=0`，没有依赖验证指标的调度、早停或模型选择 | `cl86_training_gate_prep/RULINGS_2026-10-30_1357_training_config.md`（`23f4994a…`）第 10 行；v3 配置 |
| 主检查点 | 最后一个 epoch（第 100 个） | 1357 裁定第 11 行 |
| checkpoint 保存 | 每个完成的 epoch 都保存，共 100 个；`checkpoint_monitor=null`，不按 dev 指标淘汰 | 1357 裁定第 14 行；`checkpoint_monitor` |
| 读取顺序 | `train_shuffle=false`，`drop_last=false`；顺序 A（固定、按根分块、每个 epoch 相同），manifest `3ffda6be…` | `RULINGS_2026-11-08_1100_order_D1.md`（`a808ae18…`）；`DEVIATION_TRAINING_ORDER_A.md`（`39b04247…`） |
| 运行方式 | `strategy=auto`，单卡 `devices=[0]`，`accelerator=gpu` | v3 配置 |
| `load_num_workers` | 4 | `RULINGS_2026-11-08_1104_workers4.md`（`281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1`）；`WORKERS4_RULING_BINDING.json` |
| 数据 | 20 个重排后的新根，705,832 个样本；根表 `T8_ROOTS_V3.json`（`243a50ae…`） | 冻结等价补充 v1 签字版（`d847c1c5…`）；申请 v3 a3 |
| 运行身份与路径 | run `formal-s20261006-v3`，exp_name `cl107-formal-v3-s20261006`；部署目录 `…/code/task_CL107_formal_v3`，写入域 `…/runtime/task_CL107_formal_v3` | B.2 裁定；`run_formal_v3.py` |
| 运行性质 | 从头运行，不设 parent，不做 F8② 续跑，不使用旧运行的 checkpoint | 申请 v3 开头 |

## 2. 预算与运行策略（与 v2 逐项对照）

| 项 | v2 | v3 | 是否相同 |
|---|---|---|---|
| 预占 `budget_reservation_bytes` | 4,294,967,296 | 4,294,967,296 | 相同 |
| 子预留（log 1,342,177,280 / save 134,217,728 / recovery 134,217,728 / failure 67,108,864 / verification 16,777,216） | 同左 | 同左 | 相同 |
| 阶段额度 `formal_stage_cap_bytes`（`autobot_training`） | 17,179,869,184 | 17,179,869,184 | 相同 |
| `run_wait_s` | 1,814,400 | 1,814,400 | 相同 |
| F8③ 内存约束 | 无主机内存 cgroup 硬限，内存只作观测，OOM 或非零退出按失败处理 | 同左 | 相同 |
| F10 `gpu_allocator_limit_mib` | null | null | 相同 |
| 他人进程策略 `others_on_card_policy` | `continue_disclose` | `continue_disclose` | 相同 |
| 等卡 `wait.interval` / `wait.limit` | 1800 / 86400 | 1800 / 86400 | 相同 |
| 启动 SSH 限时 | 900 s | 900 s | 相同 |
| `load_num_workers` | 2 | **4** | 不同（1104 裁定） |
| 运行身份、exp_name、部署目录、写入域、控制路径 | v2 的值 | v3 的值 | 不同（新运行） |
| 根表与 `train_roots` 的 `h5_dir` / `train_data_path` / `artifact_sha256` | 旧根 | 新根 | 不同（重排） |
| 批准行 | `批准 CL v0.99：正式运行等卡脱离启动` | `批准 CL107：正式运行 v3 等卡脱离启动` | 不同 |

出处：`run_formal_v3.py` 的 `DECISIONS`（第 23–29 行）和常量；v2 申请 a1；`CONFIG_DIFF_v2_TO_v3.json`。

## 3. 偏离清单

| 偏离 | 内容 | 登记文件 |
|---|---|---|
| 顺序 A | 固定、按根分块、每个 epoch 相同的训练顺序，不同于上游单路径一次全局打乱 | `DEVIATION_TRAINING_ORDER_A.md`（`39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146`）；诊断的日期分段和诊断总体已选定 D-b + P-a（2026-11-08），见 `DEVIATION_TRAINING_ORDER_A.md` |
| H5 重排及等价补充 | 20 个根按训练读取顺序重排；整文件 SHA 改变，内容等价 | `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`（`d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6`，已签字；签字对象为 v1.1 `8e2839f9…`） |
| workers 4 裁定 | 两次预跑的 workers 判定都是 `inconclusive`，由用户裁定采用 workers 4 | `RULINGS_2026-11-08_1104_workers4.md`；`WORKERS4_RULING_BINDING.json` |
| 单卡 `auto` | 上游 `train.py:58` 在非 debug 时用 `strategy="ddp"`（`0deb418f…`）；本次是单卡 `strategy=auto` | v3 配置；`DEVIATION_TRAINING_ORDER_A.md` 第 3 节 |

## 4. 启动前提（五项全部满足后才能申请启动）

1. 冻结等价补充已签字，并以 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 的文件名存档；（已满足，`d847c1c5…`）
2. 20 根的 `basis.sha256` 已回填，并已重跑 `make_roots_v3.py`、`make_run_formal_v3.py`、`make_config_diff_v3.py`；（已满足，根表 `243a50ae…`，stdin `726d2f36…`）
3. `check_launch_vs_prerun.py` 已用 s02 的预跑文件、`WORKERS4_RULING_BINDING.json` 和最终的启动材料运行通过，输出附在批准材料里；（已满足，`LAUNCH_CHECK_VS_PRERUN_S02.json` `a9ca005b…`）
4. 门 3 已由用户签字（本记录）；
5. 正式申请 v3（`FORMAL_RUN_APPLICATION_v3.md`，`1fae13df…`）已获批准。

## 5. 签字

| 项 | 由用户填写 |
|---|---|
| 签字人 | |
| 日期时间（含时区） | |
| 签字原文 | |
```

#### B3. `cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md` (full text, SHA-256 39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146)

```markdown
# 偏离登记：训练样本顺序 A（固定、按根分块、每个 epoch 相同）（草稿，2026-11-08）

**状态：** 训练前登记的草稿，待门 3 一并签结。第 4 节的两项定义已由用户选定（2026-11-08：日期分段 D-b，诊断总体 P-a）。

**依据：**
- 用户裁定 `plan_2026-10-31_first_training/RULINGS_2026-11-08_1100_order_D1.md`（`a808ae189617fa7602243e065a4fb72665aa140fcc7b36ceee7a32b91fac9061`）：三个预测器种子统一采用 A。
- 措辞底稿：跨家族咨询 CL110 `cl110_order_review/response_01/response.md`（`4a8520a51e534dbe4ec3744d33380c14d3e871298d1db391f64e8e3c3c0fe0a7`）Q4 的「Suggested deviation-registration wording」，在原文第 146–150 行。PROMPT 写的是第 260–268 行，但这份文件只有 210 行，Q4 的建议措辞就在第 140–207 行；文件 SHA 与 1100 裁定引用的一致，所以按内容取用。

## 1. 登记正文（CL110 Q4 措辞，方括号处已按本项目事实填写）

> **CL110-A: fixed, root-blocked training order.** Training traverses the 20 declared roots in their manifest order, including the designated `-r2` replacements. Within each root, the training index order is generated once by **the `np.random.shuffle` call in `unitraj/datasets/base_dataset.py:528` (`c190bd89…`), run once per root path while the dataset is built, after `entry_determinism.seed_all` with seed 20261006 at `train_entry.py:665` (rev10, `4cb72ba6…`)** and frozen in **the sample manifest `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e` (705,832 rows; identical in prerun s01 and s02)**. The same concatenated order is used every epoch, with no epoch-wise sampler reshuffling. The effective training loader uses **`torch.utils.data.sampler.SequentialSampler` with `BatchSampler`, `in_order=True`, `train_shuffle=False`, no `worker_init_fn`, torch 2.11.0+cu128 (recorded and judged by both preruns)**, batch size 128, `drop_last=False`, and ordered delivery. H5 repacking changes physical layout only; identity and content equivalence are documented separately.
>
> This differs from a single-path construction-time global permutation because minibatches and long update sequences remain restricted to one root. It also differs from upstream DDP if the verified upstream Lightning configuration applies epoch-wise distributed shuffling. The attached root-composition table documents city, recording, and date composition, but does not establish equality of all relevant distributions.
>
> This choice preserves measured sequential-read performance. It may affect optimization, checkpoint quality, oracle headroom, and policy gains. All confirmatory policy comparisons remain conditional on the same frozen predictor and common evaluation population. Passing the minimum usability gate is not claimed to establish training optimality or generality to stronger predictors.

**说明（中文）：** 训练按 manifest 中 20 个根的顺序依次遍历（0003 和 0006 用的是 `-r2` 根）。每个根内部的样本顺序只生成一次：在种子 20261006 下，由构建数据集时每个根路径各执行一次的 `np.random.shuffle` 生成，并冻结在 manifest `3ffda6be…` 中。每个 epoch 都使用同一个拼接顺序，不在 epoch 之间重新打乱。

## 2. 同时绑定的事实

| 项 | 事实 | 出处 |
|---|---|---|
| 身份与顺序 manifest | `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e`，705,832 行，与旧运行的 manifest `a5a28b88…` 逐行相同 | 预跑 s01 的 `identity.json` `c118f8a7…`，s02 的 `identity.json` `e579f47d…` |
| 代码与软件 | rev10 入口（`entry_code_sha256` 共 13 项，与 application v2 相同），torch 2.11.0+cu128，PL 2.6.6 | 申请 v3 a2 表；预跑 `loader_record`；CL92 环境读取 |
| 逐根构成 | `cl110_order_review/ROOT_COMPOSITION.md`（`cfbc99b47b89b9b2aa724a4779bedc9e70771adb2397031ebdac369f3162aa7c`）：每根的 recording 数、锚点、目标、城市份额、日期范围 | 附表 |
| 学习率 | `MultiStepLR`，gamma 0.5，按 epoch 步进；milestones `[10, 20, 30, 40, 50]`；初始 lr 0.00075，不随 batch 缩放。各 epoch 的学习率依次为：1–10 为 0.00075，11–20 为 0.000375，21–30 为 0.0001875，31–40 为 0.00009375，41–50 为 0.000046875，51–100 为 0.0000234375 | `unitraj/models/autobot/autobot.py:388`（`ab3e1f1e…`）；`unitraj/configs/method/autobot.yaml:17`（`df0d98e9…`）；入口 `multistep_lr_adapter=drop_verbose_keyword_v1` |
| 主检查点 | 最后一个 epoch（第 100 个）；保存全部 100 个 checkpoint | `cl86_training_gate_prep/RULINGS_2026-10-30_1357_training_config.md`（`23f4994a9b0f4316d55bdfe56ebad551a40bab6a35ef4579c93b853f91b68d10`）第 11 行；同文件第 14 行（每个 epoch 都保存） |
| 种子之间的顺序政策 | 三个预测器种子统一采用 A；D2（另外两个种子是否共用数据顺序种子）**尚未裁定**，须在第二个种子开训前裁定 | 1100 裁定 |
| 恢复 | 本次从头运行，不设 parent；恢复必须指定路径、SHA 和运行身份，不按 mtime 自动续训 | 申请 v3；1357 裁定第 15 行 |
| 705,832 与 705,826 | 两者不能当成同一个数：`sum_S` = 705,832（20 根 H5 的键总数，即训练样本数）；`sum_A` = 705,826（批次计划中的目标总数，即 `ROOT_COMPOSITION` 的合计）；差额 6 来自 6 个 class I 条目，分别在批次 0002、0003、0005、0008、0013、0019，每批 1 个；`N_match` = true（`N_claim` = 705,832） | `plan_2026-10-31_first_training/count_audit/batch_count_audit.json`（`41e6d0892b326b9f1aa574aaf703845dae9ff444d0786638e9a3694515ae2a18`） |

## 3. 明确写出的限定

1. **上游在 DDP 下是否每个 epoch 重新打乱，未核实。** 本次是单卡运行，`strategy=auto`、`devices=[0]`，实际 sampler 已由两次预跑记录为 `SequentialSampler`。
2. **D2 尚未裁定：** 另外两个种子的数据顺序是否与本种子相同，未定。
3. **研究结论限定于所用的冻结预测器。** 通过最低可用性门不代表训练已最优，也不代表结论能推广到更强的预测器。

## 4. 预先写定的诊断（训练前冻结；结果出来后不得增删，也不得挑选）

1. **顺序与 sampler 核对：** 跑完第 1、2 个 epoch 后，用入口写出的曝光表（`exposure_rank0.jsonl`，由 `entry_samples.py:155–165` 的 `ExposureRecorder` 写出，每步一行，记录样本索引）核对：
   - 实际取样顺序与 manifest `3ffda6be…` 逐项一致；
   - 两个 epoch 的顺序相同；
   - 同时记录 Trainer 实际使用的 sampler 类名。
2. **主检查点的最低可用性与分层质量：** 训练结束后，主检查点（第 100 个 epoch）按 V1_2 §3.3（`EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` 第 141–150 行，`9e69eb48…`）的最低可用性门判定，参照和阈值都不改。同时报告 Top-1 ADE 与 minADE@6，按城市分层，并按**预先定好的日期分段**（D-b，见下方「用户选定」）分层，附样本数和 vehicle-day 数；不确定性估计保留 vehicle-day 聚类。
3. **固定检查点面板：** 在第 10、50、100 个 epoch 的 checkpoint 上，用**同一个诊断总体**（P-a，见下方「用户选定」）报告质量。三者全部报告，不拿表现最好的替代主检查点。
4. **失败时照实报告：** 主检查点未通过最低门时，照实报告为失败或弱模型，不用其他 checkpoint 顶替。

**执行时点：** 诊断 2、3 在评估侧方法冻结之后、首次查看 dev 结果时执行。

### 用户选定（2026-11-08）

- **日期分段（诊断 2）：D-b。** 诊断总体中的 vehicle-day 按日期排序，等数量分成三段；同一日期内按 vehicle_day 字符串排序。
- **诊断总体（诊断 2、3）：P-a。** 即 V1_2 §3.3 最低可用性门所用的「开发 matched」总体，与最低门共用同一批预测。
- **不取 D-c 的理由（审查方给出，用户采纳）：** 开发 matched 与 full 的日期全部落在训练日期范围内，按 D-c 分段时会有一段为空。

以下为当时列出的候选，保留作记录。

**D. 日期分段（诊断 2）的候选：**
- D-a：按诊断总体中各 vehicle-day 的日历月份分段；
- D-b：按诊断总体中 vehicle-day 的日期排序，等数量分成三段（同日期按 vehicle_day 字符串排序）；
- D-c：按日期是否落在训练数据的日期范围内（2021.05.12–2021.10.18，见 `ROOT_COMPOSITION.md` 合计行）分成两段。

**P. 诊断总体（诊断 2、3）的候选：**
- P-a：V1_2 §3.3 最低可用性门所用的「开发 matched」总体（与门判定共用同一批预测）；
- P-b：`development_v2_full` 中 2,915 个登记锚点的 ego 记录（v0.70 §1 的 dev 窗口总体）；
- P-c：事先哈希固定的小样本，例如 V1_2 §4.3 第 182 行规定的 7a 吞吐抽样名单（每模型至多 100 窗）。

两项已选定，本节诊断 2、3 的口径随本登记一并冻结。
```

#### B4. `cl107_formal_v3/LAUNCH_CHECK_VS_PRERUN_S02.json` (full text, SHA-256 a9ca005b1fe22a8fa60b2fcf9a7f8a6b909951a8a7179ff67a30f9ee0451cac9)

```json
{
 "allowed_differences": [
  "workers verdict 'inconclusive' accepted through the bound user ruling",
  "train-s02-batch-0001-autobot-full: basis.sha256",
  "train-s02-batch-0002-autobot-full: basis.sha256",
  "train-s02-batch-0003-autobot-full-r2: basis.sha256",
  "train-s02-batch-0004-autobot-full: basis.sha256",
  "train-s02-batch-0005-autobot-full: basis.sha256",
  "train-s02-batch-0006-autobot-full-r2: basis.sha256",
  "train-s02-batch-0007-autobot-full: basis.sha256",
  "train-s02-batch-0008-autobot-full: basis.sha256",
  "train-s02-batch-0009-autobot-full: basis.sha256",
  "train-s02-batch-0010-autobot-full: basis.sha256",
  "train-s02-batch-0011-autobot-full: basis.sha256",
  "train-s02-batch-0012-autobot-full: basis.sha256",
  "train-s02-batch-0013-autobot-full: basis.sha256",
  "train-s02-batch-0014-autobot-full: basis.sha256",
  "train-s02-batch-0015-autobot-full: basis.sha256",
  "train-s02-batch-0016-autobot-full: basis.sha256",
  "train-s02-batch-0017-autobot-full: basis.sha256",
  "train-s02-batch-0018-autobot-full: basis.sha256",
  "train-s02-batch-0019-autobot-full: basis.sha256",
  "train-s02-batch-0020-autobot-full: basis.sha256",
  "config fields.frozen_h_manifest.value.sha256",
  "config fields.frozen_root_record.value.sha256"
 ],
 "inputs": {
  "identity": {
   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/30b54f6fd2e28fc3_identity.json",
   "sha256": "e579f47df7ac77937e43a817ac1ab54ee42f85f74ec05a079cf637632d5d36b7"
  },
  "launch-config": {
   "path": "FORMAL_CONFIG_v3_DRAFT.json",
   "sha256": "b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d"
  },
  "launch-roots": {
   "path": "T8_ROOTS_V3.json",
   "sha256": "243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25"
  },
  "prerun-config": {
   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/46179857f92813e0_config_v3.json",
   "sha256": "9b694320c18679ead8efd5100665a0bfde2dc7634e0d886bcbaab11e34925821"
  },
  "prerun-job": {
   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/c1435cc5fdae01b7_job.json",
   "sha256": "4273adf904e241b1f67f028bb679509d193ba27d0655370340ec071dddaa503e"
  },
  "verdict": {
   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/2d09428941a10f6b_workers_verdict.json",
   "sha256": "f6c521b4d11c28cfc342d4bbb2323ebc0ec23e5ea10c349adcfc8c72f10bb8b3"
  },
  "workers-ruling": {
   "path": "WORKERS4_RULING_BINDING.json",
   "sha256": "5d81128bf69427b09fde80a546e13e0c44f926a21e7ef9c77d8bc5838e4dd7b8"
  }
 },
 "note": "attach this result to the formal v3 approval material; a failure needs renewed assessment or a rerun of the affected test",
 "passed": true,
 "prerun_code_sha256": "2ace5fc2ed0a2dda2f50f491f4517e414b09798d60cc3189abf70fdc676ba038",
 "problems": [],
 "schema": "cl107-launch-vs-prerun-v1",
 "workers_ruling_file_sha256_on_disk": "281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1"
}
```

#### B5. `cl107_formal_v3/LAUNCH_CHECK_VS_PRERUN_S02_run1_SUPERSEDED.json` (full text, SHA-256 abf5a2ff4ebddaba61ae4c94cb42e150817fe21366dade8c502fd3d11335520d)

```json
{
 "allowed_differences": [
  "workers verdict 'inconclusive' accepted through the bound user ruling",
  "train-s02-batch-0001-autobot-full: basis.sha256",
  "train-s02-batch-0002-autobot-full: basis.sha256",
  "train-s02-batch-0003-autobot-full-r2: basis.sha256",
  "train-s02-batch-0004-autobot-full: basis.sha256",
  "train-s02-batch-0005-autobot-full: basis.sha256",
  "train-s02-batch-0006-autobot-full-r2: basis.sha256",
  "train-s02-batch-0007-autobot-full: basis.sha256",
  "train-s02-batch-0008-autobot-full: basis.sha256",
  "train-s02-batch-0009-autobot-full: basis.sha256",
  "train-s02-batch-0010-autobot-full: basis.sha256",
  "train-s02-batch-0011-autobot-full: basis.sha256",
  "train-s02-batch-0012-autobot-full: basis.sha256",
  "train-s02-batch-0013-autobot-full: basis.sha256",
  "train-s02-batch-0014-autobot-full: basis.sha256",
  "train-s02-batch-0015-autobot-full: basis.sha256",
  "train-s02-batch-0016-autobot-full: basis.sha256",
  "train-s02-batch-0017-autobot-full: basis.sha256",
  "train-s02-batch-0018-autobot-full: basis.sha256",
  "train-s02-batch-0019-autobot-full: basis.sha256",
  "train-s02-batch-0020-autobot-full: basis.sha256",
  "config fields.frozen_h_manifest.value.sha256",
  "config fields.frozen_root_record.value.sha256"
 ],
 "inputs": {
  "identity": {
   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/30b54f6fd2e28fc3_identity.json",
   "sha256": "e579f47df7ac77937e43a817ac1ab54ee42f85f74ec05a079cf637632d5d36b7"
  },
  "launch-config": {
   "path": "FORMAL_CONFIG_v3_DRAFT.json",
   "sha256": "b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d"
  },
  "launch-roots": {
   "path": "T8_ROOTS_V3.json",
   "sha256": "243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25"
  },
  "prerun-config": {
   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/46179857f92813e0_config_v3.json",
   "sha256": "9b694320c18679ead8efd5100665a0bfde2dc7634e0d886bcbaab11e34925821"
  },
  "prerun-job": {
   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/c1435cc5fdae01b7_job.json",
   "sha256": "4273adf904e241b1f67f028bb679509d193ba27d0655370340ec071dddaa503e"
  },
  "verdict": {
   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/2d09428941a10f6b_workers_verdict.json",
   "sha256": "f6c521b4d11c28cfc342d4bbb2323ebc0ec23e5ea10c349adcfc8c72f10bb8b3"
  },
  "workers-ruling": {
   "path": "WORKERS4_RULING_BINDING.json",
   "sha256": "d"
  }
 },
 "note": "attach this result to the formal v3 approval material; a failure needs renewed assessment or a rerun of the affected test",
 "passed": true,
 "prerun_code_sha256": "2ace5fc2ed0a2dda2f50f491f4517e414b09798d60cc3189abf70fdc676ba038",
 "problems": [],
 "schema": "cl107-launch-vs-prerun-v1",
 "workers_ruling_file_sha256_on_disk": "281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1"
}
```

#### B6. `cl107_formal_v3/check_launch_vs_prerun.py` (full text, SHA-256 f15fe7570582a607fcdee761cff5d8adfdc4898f5d88296c57d49b82ab4ace3f)

```python
# -*- coding: utf-8 -*-
"""CL107 r5 item 4 (review P2): the pre-launch check that ties a formal v3 launch to the prerun that was actually run.
Local only; reads files, writes one result file; changes nothing in run_formal_v3.py or rev10.

Inputs, each a path with its SHA-256 (a file whose bytes differ from the given SHA stops the check):
  prerun   identity.json, workers_verdict.json, config_v3.json, job.json (as a prerun status read saved them)
  launch   the roots table the start will bind (T8_ROOTS_V3.json, signed version) and the formal v3 config the start rule makes
           (FORMAL_CONFIG_v3_DRAFT.json from make_config_diff_v3.py, frozen SHAs as the MADE_AT_START mark)
  plus --prerun-code-sha: the SHA of the job_prerun.py the prerun stdin bound (r6, review v7 R4)
Pass needs all of:
  0. one prerun (r6, review v7 R4): identity and verdict both name the given job.json (job_sha256), the given config
     (config_sha256), the bound prerun code (prerun_code_sha256) and the same run_id; the verdict names the given identity.json
     (identity_sha256); job.json binds the same job_prerun.py;
  1. identity.json state identity_passed, and its config_sha256 is the SHA of the given config_v3.json;
  2. workers_verdict.json state workers4_confirmed; or (r8, user ruling 2026-11-08 11:04) another state together with
     --workers-ruling PATH SHA (WORKERS4_RULING_BINDING.json): its entry named by launch_check_prerun must name exactly the given
     verdict and identity files (SHA-256), their run_id and the given verdict state, and the ruling file it binds must have, on
     disk, the SHA-256 the binding records;
  3. the launch roots equal the roots the prerun job read, root for root and in order, except each root's basis.sha256
     (the signed addendum's SHA), which in the launch table must be a full SHA-256;
  4. the launch config equals the config the prerun resolved, field for field, except frozen_h_manifest.sha256 and
     frozen_root_record.sha256 (made at the start by the a4 rule); on the launch side both must be the MADE_AT_START mark,
     checked on their own even where they equal the prerun side (r6, review v7 R4).
Any other difference (a root, an artifact or file_list SHA, order-relevant config, source bindings, workers, ...) fails.
usage: python -B check_launch_vs_prerun.py --identity P SHA --verdict P SHA --prerun-config P SHA --prerun-job P SHA
                                           --launch-roots P SHA --launch-config P SHA --prerun-code-sha SHA
                                           [--workers-ruling P SHA] [--out FILE]
exit: 0 passed; 1 failed (differences listed); 3 an input could not be used."""
import argparse
import hashlib
import json
import os
import re
import sys

T5 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # relative ruling paths in a binding resolve against task-5

SHA_RE = re.compile(r'^[0-9a-f]{64}$')
FROZEN_MARK = 'MADE_AT_START_FROM_THE_FILE_LISTS'
ALLOWED_CONFIG_PATHS = ('fields.frozen_h_manifest.value.sha256', 'fields.frozen_root_record.value.sha256')
ALLOWED_ROOT_FIELD = 'basis.sha256'


class InputError(Exception):
    pass


def load(path, want):
    with open(path, 'rb') as fh:
        data = fh.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        raise InputError('%s: SHA-256 %s, given %s' % (path, got, want))
    return json.loads(data.decode('utf-8')), got


def flatten(value, prefix, out):
    if isinstance(value, dict):
        if not value:
            out[prefix] = {}
        for k in sorted(value):
            flatten(value[k], '%s.%s' % (prefix, k) if prefix else k, out)
    elif isinstance(value, list):
        if not value:
            out[prefix] = []
        for i, x in enumerate(value):
            flatten(x, '%s[%d]' % (prefix, i), out)
    else:
        out[prefix] = value
    return out


def diff_paths(a, b):
    fa, fb = flatten(a, '', {}), flatten(b, '', {})
    return [k for k in sorted(set(fa) | set(fb)) if fa.get(k, '<absent>') != fb.get(k, '<absent>')]


def provenance_problems(identity, verdict, prerun_job, shas, prerun_code_sha):
    """r6 (review v7 R4): the four prerun files belong to one prerun.  shas: SHA-256 of the given identity, config and job files."""
    problems = []
    want = {'job_sha256': shas['prerun-job'], 'config_sha256': shas['prerun-config'], 'prerun_code_sha256': prerun_code_sha}
    for name, doc in (('identity', identity), ('verdict', verdict)):
        for key, value in want.items():
            if doc.get(key) != value:
                problems.append('%s %s %r, expected %s' % (name, key, doc.get(key), value))
    if verdict.get('identity_sha256') != shas['identity']:
        problems.append('verdict identity_sha256 %r, the given identity.json is %s' % (verdict.get('identity_sha256'), shas['identity']))
    if not identity.get('run_id') or verdict.get('run_id') != identity.get('run_id'):
        problems.append('run_id differs: identity %r, verdict %r' % (identity.get('run_id'), verdict.get('run_id')))
    if (prerun_job.get('files') or {}).get('job_prerun.py') != prerun_code_sha:
        problems.append('job.json binds job_prerun.py %r, expected %s' % ((prerun_job.get('files') or {}).get('job_prerun.py'), prerun_code_sha))
    return problems


def file_sha(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def ruling_path(binding):
    path = (binding.get('ruling') or {}).get('path') or ''
    return path if os.path.isabs(path) else os.path.join(T5, path)


def workers_ruling_problems(verdict, identity, shas, binding, ruling_file_sha):
    """r8: a verdict other than workers4_confirmed passes only through the bound user ruling.  binding: the parsed
    WORKERS4_RULING_BINDING.json; ruling_file_sha: SHA-256 of the ruling file on disk now (None if unreadable)."""
    problems = []
    name = binding.get('launch_check_prerun')
    entries = [e for e in binding.get('covered_preruns') or [] if e.get('phase') == name]
    if len(entries) != 1:
        return ['workers ruling binding names launch_check_prerun %r with %d entries' % (name, len(entries))]
    e = entries[0]
    if (e.get('verdict') or {}).get('sha256') != shas.get('verdict'):
        problems.append('workers ruling names verdict %r, the given workers_verdict.json is %s' % ((e.get('verdict') or {}).get('sha256'), shas.get('verdict')))
    if (e.get('identity') or {}).get('sha256') != shas.get('identity'):
        problems.append('workers ruling names identity %r, the given identity.json is %s' % ((e.get('identity') or {}).get('sha256'), shas.get('identity')))
    if not e.get('run_id') or e.get('run_id') != verdict.get('run_id') or e.get('run_id') != identity.get('run_id'):
        problems.append('workers ruling names run_id %r; verdict %r, identity %r' % (e.get('run_id'), verdict.get('run_id'), identity.get('run_id')))
    if e.get('verdict_state') != verdict.get('state'):
        problems.append('workers ruling covers verdict state %r, the given verdict is %r' % (e.get('verdict_state'), verdict.get('state')))
    want = (binding.get('ruling') or {}).get('sha256')
    if not want or ruling_file_sha != want:
        problems.append('workers ruling file %s has SHA-256 %r on disk, the binding records %r' % (ruling_path(binding), ruling_file_sha, want))
    return problems


def check(identity, verdict, prerun_config, prerun_config_sha, prerun_job, launch_roots, launch_config, shas=None, prerun_code_sha=None,
          workers_ruling=None, ruling_file_sha=None):
    """Pure rule; returns (problems, allowed differences seen).  shas / prerun_code_sha: see provenance_problems (required).
    workers_ruling / ruling_file_sha: see workers_ruling_problems (r8; only consulted when the verdict is not workers4_confirmed)."""
    problems, allowed = [], []
    if shas is None or prerun_code_sha is None:
        problems.append('provenance inputs (file SHAs, bound prerun code SHA) not given')
    else:
        problems += provenance_problems(identity, verdict, prerun_job, shas, prerun_code_sha)
    launch_flat = flatten(launch_config, '', {})
    for path in ALLOWED_CONFIG_PATHS:  # r6: required on their own, whatever the prerun side holds
        if launch_flat.get(path) != FROZEN_MARK:
            problems.append('launch config %s is %r, not the start-made mark %s' % (path, launch_flat.get(path), FROZEN_MARK))
    if identity.get('state') != 'identity_passed':
        problems.append('prerun identity state %r, needed identity_passed' % (identity.get('state'),))
    if identity.get('config_sha256') != prerun_config_sha:
        problems.append('identity.json names config %r, the given config_v3.json is %s' % (identity.get('config_sha256'), prerun_config_sha))
    if verdict.get('state') != 'workers4_confirmed':
        if workers_ruling is None:
            problems.append('prerun workers verdict %r, needed workers4_confirmed or a bound workers ruling (--workers-ruling)' % (verdict.get('state'),))
        else:
            problems += workers_ruling_problems(verdict, identity, shas or {}, workers_ruling, ruling_file_sha)
            if not problems:
                allowed.append('workers verdict %r accepted through the bound user ruling' % (verdict.get('state'),))
    tested, launch = prerun_job.get('roots') or [], launch_roots.get('roots') or []
    if [r.get('root_id') for r in tested] != [r.get('root_id') for r in launch]:
        problems.append('roots differ in membership or order: tested %s, launch %s' % ([r.get('root_id') for r in tested], [r.get('root_id') for r in launch]))
    else:
        for t, l in zip(tested, launch):
            for path in diff_paths(t, l):
                if path == ALLOWED_ROOT_FIELD:
                    allowed.append('%s: %s' % (t['root_id'], path))
                else:
                    problems.append('%s: root field %s differs between the prerun and the launch' % (t['root_id'], path))
            if not SHA_RE.match(str((l.get('basis') or {}).get('sha256'))):
                problems.append('%s: the launch basis SHA %r is not a signed full SHA-256' % (l.get('root_id'), (l.get('basis') or {}).get('sha256')))
    for path in diff_paths(prerun_config, launch_config):
        if path in ALLOWED_CONFIG_PATHS:
            allowed.append('config %s' % path)  # the mark itself is required above
        else:
            problems.append('config %s differs between the prerun and the launch' % path)
    return problems, allowed


def main(argv=None):
    ap = argparse.ArgumentParser()
    for name in ('identity', 'verdict', 'prerun-config', 'prerun-job', 'launch-roots', 'launch-config'):
        ap.add_argument('--' + name, nargs=2, metavar=('PATH', 'SHA256'), required=True)
    ap.add_argument('--prerun-code-sha', required=True, help='SHA-256 of the job_prerun.py the prerun stdin bound')
    ap.add_argument('--workers-ruling', nargs=2, metavar=('PATH', 'SHA256'), default=None, help='WORKERS4_RULING_BINDING.json (r8)')
    ap.add_argument('--out', default=None)
    a = ap.parse_args(argv)
    try:
        docs = {k: load(*getattr(a, k.replace('-', '_'))) for k in ('identity', 'verdict', 'prerun-config', 'prerun-job', 'launch-roots', 'launch-config')}
    except (OSError, ValueError, InputError) as exc:
        print(json.dumps({'kind': 'input_error', 'reason': str(exc)}, ensure_ascii=False))
        return 3
    shas = {k: v[1] for k, v in docs.items()}
    binding, ruling_sha = None, None
    if a.workers_ruling:
        try:
            docs['workers-ruling'] = load(*a.workers_ruling)  # (doc, sha), as every other input
            binding = docs['workers-ruling'][0]
        except (OSError, ValueError, InputError) as exc:
            print(json.dumps({'kind': 'input_error', 'reason': str(exc)}, ensure_ascii=False))
            return 3
        try:
            ruling_sha = file_sha(ruling_path(binding))
        except OSError:
            ruling_sha = None
    problems, allowed = check(docs['identity'][0], docs['verdict'][0], docs['prerun-config'][0], docs['prerun-config'][1], docs['prerun-job'][0],
                              docs['launch-roots'][0], docs['launch-config'][0], shas, a.prerun_code_sha, binding, ruling_sha)
    result = {'schema': 'cl107-launch-vs-prerun-v1', 'passed': not problems, 'problems': problems, 'allowed_differences': allowed,
              'inputs': {k: {'path': getattr(a, k.replace('-', '_'))[0], 'sha256': v[1]} for k, v in docs.items()}, 'prerun_code_sha256': a.prerun_code_sha,
              'workers_ruling_file_sha256_on_disk': ruling_sha,
              'note': 'attach this result to the formal v3 approval material; a failure needs renewed assessment or a rerun of the affected test'}
    data = (json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
    if a.out:
        with open(a.out, 'xb') as fh:
            fh.write(data)
    sys.stdout.write(data.decode('utf-8'))
    return 0 if not problems else 1


if __name__ == '__main__':
    sys.exit(main())
```

#### B7. `cl107_formal_v3/WORKERS4_RULING_BINDING.json` (full text, SHA-256 5d81128bf69427b09fde80a546e13e0c44f926a21e7ef9c77d8bc5838e4dd7b8)

```json
{
 "covered_preruns": [
  {
   "config_sha256": "9b694320c18679ead8efd5100665a0bfde2dc7634e0d886bcbaab11e34925821",
   "identity": {
    "path": "cl107_formal_v3/evidence/prerun_status/read_01/attempt_01/files/90bb3eae32979244_identity.json",
    "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_prerun/prerun/identity.json",
    "sha256": "c118f8a7f227ff50d77df0ef09add1564ad649a2b233919d1704cd1603499885"
   },
   "identity_state": "identity_passed",
   "job_sha256": "e9dedfdf132c3c1bf7c123d1cabcbed3041cfbdba776006b570e0879120bfa67",
   "new_manifest_sha256": "3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e",
   "phase": "s01",
   "prerun_code_sha256": "52ff2d8cf7928845483b89c3f929ac0e69137f75fedaee828448f588bb4e7561",
   "read_report": {
    "path": "cl107_formal_v3/STATUS_READ_01_REPORT_PRERUN.md",
    "sha256": "c3df356b50e2f2eb5a4cecf42629ed5b24c322785aff3b5d84034ea0cfca1fe6"
   },
   "run_id": "93cb1d0971744869a24ca93d31f50263",
   "verdict": {
    "path": "cl107_formal_v3/evidence/prerun_status/read_01/attempt_01/files/89f2324f4c15be1c_workers_verdict.json",
    "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_prerun/prerun/workers_verdict.json",
    "sha256": "9d9802161066fc8e6ae88e5975a453ad3e2d34ec7dcca0561ffdce0a92585be7"
   },
   "verdict_reasons": [
    "workers 2: PSS sampling not valid (123 complete samples inside the timed interval, at least 124 needed (0 late))"
   ],
   "verdict_state": "inconclusive"
  },
  {
   "config_sha256": "9b694320c18679ead8efd5100665a0bfde2dc7634e0d886bcbaab11e34925821",
   "identity": {
    "path": "cl107_formal_v3/evidence/prerun_status_s02/read_01/attempt_01/files/30b54f6fd2e28fc3_identity.json",
    "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_prerun_s02/prerun/identity.json",
    "sha256": "e579f47df7ac77937e43a817ac1ab54ee42f85f74ec05a079cf637632d5d36b7"
   },
   "identity_state": "identity_passed",
   "job_sha256": "4273adf904e241b1f67f028bb679509d193ba27d0655370340ec071dddaa503e",
   "new_manifest_sha256": "3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e",
   "phase": "s02",
   "prerun_code_sha256": "2ace5fc2ed0a2dda2f50f491f4517e414b09798d60cc3189abf70fdc676ba038",
   "read_report": {
    "path": "cl107_formal_v3/STATUS_READ_01_REPORT_PRERUN_S02.md",
    "sha256": "12d01be03aef26908df88e1f6829d5ae95e3d5bbb5aadcbb6b7ded4ce0e52e69"
   },
   "run_id": "bb44015b22d041d88fe2e4db6d6ba855",
   "verdict": {
    "path": "cl107_formal_v3/evidence/prerun_status_s02/read_01/attempt_01/files/2d09428941a10f6b_workers_verdict.json",
    "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_prerun_s02/prerun/workers_verdict.json",
    "sha256": "f6c521b4d11c28cfc342d4bbb2323ebc0ec23e5ea10c349adcfc8c72f10bb8b3"
   },
   "verdict_reasons": [
    "workers 4: PSS sampling not valid (1 incomplete samples)"
   ],
   "verdict_state": "inconclusive"
  }
 ],
 "covers": "the inconclusive workers verdicts of prerun s01 and s02 only; identity, provenance, roots, config and frozen-mark checks stay in force",
 "launch_check_prerun": "s02",
 "launch_check_rule": "check_launch_vs_prerun.py accepts a verdict other than workers4_confirmed only with --workers-ruling: the entry named by launch_check_prerun must match the given verdict and identity files (SHA) and run_id, its verdict_state must equal the given verdict state, and the ruling file on disk must have ruling.sha256",
 "ruling": {
  "decided": "2026-11-08 11:04 +08:00",
  "path": "plan_2026-10-31_first_training/RULINGS_2026-11-08_1104_workers4.md",
  "sha256": "281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1",
  "user_words": "采用worker4吧，继续推进"
 },
 "schema": "cl107-workers4-ruling-binding-v1"
}
```

#### B8. `cl107_formal_v3/run_formal_v3.py` (full text, SHA-256 4699149ac6b976a89f05876abbd67e6cceffac84ac634b8ccd8c9ffee176d2db)

```python
# -*- coding: utf-8 -*-
"""CL107 formal run v3 (cl99_formal/run_formal.py with the ruled edits of make_run_formal_v3.py; ruling B.2 a), the start runner: one SSH that checks, deploys, starts the detached job and ends.  From run_t8.py.  Not approved:
only local development is (PROMPT_CL_v0_99_FORMAL_local_DRAFT.md); the server step needs its own approval, after the formal run application
writes every value in DECISIONS.  Until then this runner stops at the local check: no stdin can be made, and there is no stdin SHA to approve.
argv: run_formal.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own, which says nothing about the run; 6 no job was started; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing."""
import ast
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'cl98_server_test_d0_tools'))  # CL107: this copy lives in cl107_formal_v3
import runner_common_cl98 as C  # noqa: E402

APPROVAL_LINE = '批准 CL107：正式运行 v3 等卡脱离启动'  # CL107: the v2 line must not start v3
EXPECTED_STDIN_SHA = '726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf'  # CL107 part 2: formal v3 start stdin (signed addendum, all 20 roots)
PENDING = '__PENDING_DECISION__'
# Written by the formal run application, nowhere else (prompt sections 3.2, 3.4, 5).  No default; null is allowed where marked, as a written decision.
RULING_1758 = 'plan_2026-10-31_first_training/RULINGS_2026-11-03_1758_formal_values.md'  # 90d61588...d46d
DECISIONS = {
    'others_on_card_policy': 'continue_disclose',  # 17:58 point 3
    'run_wait_s': 1814400,              # 2026-11-04: check limit, not a forced end; nothing is signalled and the run may go on
    'load_num_workers': 4,              # 2026-11-07 10:16 user: 2 -> 4, measured by the CL107 prerun first
    'gpu_allocator_limit_mib': None,    # 17:58 point 3: F10 null
    'formal_stage_cap_bytes': 17179869184,  # 17:58 point 1: autobot_training, shared with the tests; room is the live ledger at the start
    'memory_constraint_f8_3': '无主机内存 cgroup 硬限，内存只作观测，OOM 或非零退出按失败处理',  # 17:58 point 3, recorded only
}
RUN_MODE = 'train'  # a resume is its own approval (F7): mode resume with PARENT written from the registered parent run
PARENT = None
SSH_TIMEOUT_S = 900
POLL_S = 1
WAIT_INTERVAL_S, WAIT_LIMIT_S = 1800, 86400  # as T8: the card wait; the limit counts waiting before the run, and DECISIONS['run_wait_s'] the run
SAMPLE_S = 5
SETTLE_S = 3
N_SAMPLES, BATCH, TARGET_EPOCHS = 705832, 128, 100
EXPECTED_STEPS, EXPECTED_TAIL = 5515, 40
TOOL_REL = 'cl98_server_test_d0_tools/cl99_formal'
SRC_REL = TOOL_REL + '/rev10/src'
TEMPLATE_REL = TOOL_REL + '/rev10/RUN_CONFIG_TEMPLATE_v2.json'
T8_REL = 'cl98_server_test_d0_tools/tpack_t8r2'
ROOTS_REL = 'cl107_formal_v3/T8_ROOTS_V3.json'  # CL107 ruling B.2 a; T8_ROOTS_FINAL.json stays as it is
ROOTS_SHA = '243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25'  # filled by make_run_formal_v3.py from the current table
ENTRIES_REL = 'cl98_server_test_d0_tools/tpack_t7r1/APPROVED_ENVIRONMENT_EXCEPTIONS.json'
ENTRIES_SHA = '6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0'
T1R2 = 'cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01'
FREEZE_REL = 'plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md'
FREEZE_SHA = 'ea217f1d46034db3407d9548f6585bebe639621eb64a4f283a37793e32a81416'
PLAN = 'plan_2026-10-31_first_training'
BINDINGS = (
    (FREEZE_REL, FREEZE_SHA),
    (ROOTS_REL, ROOTS_SHA),
    (ENTRIES_REL, ENTRIES_SHA),
    (T1R2 + '/files/t1_config.json', 'c37be1b446ab0e1ac03443e326cdd2945dc6283844ae4e5d68187b8b8d58728f'),
    (PLAN + '/PRETRAINING_DECISION_PACK_v6.md', '8f85178c5010a77652b6f910bba9d12834141c09ee0945ad9fe2e13ae49a60ae'),
    (PLAN + '/RULINGS_2026-11-02_1423_stop_F1facts.md', 'fbcf92157f1e0bcb4ad395111eef3ac17b3313aeb27c0a727b4ba45505dcd334'),
    (PLAN + '/RULINGS_2026-11-02_1410_decision_pack_v1.md', '9c4fc84cc090c74da2ae581ab2eb49cdbd9a2a87763ae7547bf4c0aa14ecfe8d'),
    (RULING_1758, '90d61588ef09f95fd1a9908c709f31ac6c10f7ede8da571dd655ddfd34f2d46d'),
    (PLAN + '/RULINGS_2026-11-02_0940_v0_revision.md', '3dc613374993d50bde6f4808a026bded67071642d4257ec19533d1b7b61d3e3a'),
    ('cl98_server_test_d0_tools/PROMPT_CL_v0_99_FORMAL_local_DRAFT.md', '789a5e25a9f51d40c56eba8d56749db738132e813be437d234e0ed423eae22e9'))
REV10_SHA = {'entry_budget.py': '54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf', 'entry_checkpoint.py': 'c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400', 'entry_config.py': '64a30feda386013f578d4cc7db5f25b2eacb790ede8699717bd9081865fdc55b', 'entry_determinism.py': '62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e', 'entry_env.py': '9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9', 'entry_launcher.py': 'efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884', 'entry_ledger.py': '5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c', 'entry_lr_adapter.py': 'eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0', 'entry_samples.py': '24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452', 'entry_stop.py': '6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9', 'entry_verification.py': '69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be', 'lineage_check.py': '71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66', 'train_entry.py': '4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329'}  # the rev10 import closure as delivered, written by make_final_sha.py
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
UR = P + '/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'unitraj_root': UR, 'deploy_dir': P + '/code/task_CL107_formal_v3',
         'write_domain': P + '/runtime/task_CL107_formal_v3', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock', 'cache_path': P + '/data'}
MIB, GIB = 1 << 20, 1 << 30
STAGE = 'autobot_training'
FOUR_TB_FLOOR = 4000000000000
DEPLOY_CEILING = 256 * MIB
GPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '0', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}
GPU_DEVICES = [0]
GPU_TARGET = {'index': 0, 'bus_id': '00000000:01:00.0', 'name': 'NVIDIA GeForce RTX 5090', 'visible': '0', 'order': 'PCI_BUS_ID', 'logical': 0, 'proc_root': '/proc', 'unattributed_mib': 1024}
MPS_NAME = 'nvidia-cuda-mps-server'
LOGIND = {'main': '/etc/systemd/logind.conf', 'dropin_dirs': ['/etc/systemd/logind.conf.d', '/run/systemd/logind.conf.d', '/usr/local/lib/systemd/logind.conf.d', '/usr/lib/systemd/logind.conf.d'], 'linger_dir': '/var/lib/systemd/linger'}
EXP_NAME = 'cl107-formal-v3-s20261006'  # ruling B.2
RUN_ID = 'formal-s20261006-v3'
# 17:58 point 2: 4 GiB per run, the 1,280 MiB log sub-reserve inside it, not on top.
RESERVATION = 4 * GIB
SUB_RESERVES = {'budget_save_hard_limit_bytes': 128 * MIB, 'budget_log_reserve_bytes': 1280 * MIB, 'budget_recovery_copy_reserve_bytes': 128 * MIB, 'budget_failure_retention_reserve_bytes': 64 * MIB, 'budget_verification_reserve_bytes': 16 * MIB}
def control_path_of(paths, run_id=RUN_ID):
    return paths['deploy_dir'] + '/control/' + run_id + '.stop_request.json'  # this run's own, outside the write domain and its root


CONTROL_PATH = control_path_of(PATHS)
F7 = ['有证据的基础设施中断', 'checkpoint 完整性故障', '与评分无关的入口／运行错误']
CAPS = {'other': 2 * MIB, 'file_list': 64 * MIB, 'run_output': 8 * MIB}
ALLOWED = (('import pickle', 1), ('class _KeysOnly(pickle.Unpickler):', 1), ('listed = sorted(os.listdir(directory))', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ("os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ("os.open(JOB_DIR + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ('os.mkdir(DDIR, 0o755)', 1), ('os.mkdir(WD, 0o755)', 1), ("os.mkdir(DDIR + '/' + name, 0o755)", 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0}
JOB_ALLOWED = (('for base, dirs, names in os.walk(output):', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ('os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1), ('os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1),
               ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
JOB_COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 3, 'should_stop': 0, 'stop_request': 0}
ENTRY_ROOTS = ('train_entry', 'entry_launcher')
JOB_ONLY = ('job_formal.py',)
RNG_SOURCES = ('python', 'numpy', 'torch', 'loader_generator', 'cuda')


def import_closure(src_dir):
    seen, todo = set(), list(ENTRY_ROOTS)
    while todo:
        name = todo.pop()
        path = Path(src_dir) / (name + '.py')
        if name in seen or not path.is_file():
            continue
        seen.add(name)
        for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
            if isinstance(node, ast.Import):
                todo += [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                todo.append(node.module)
    return sorted(n + '.py' for n in seen)


def file_spec(data):
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}


def deploy_files(src_dir, job_script):
    out = {name: file_spec((Path(src_dir) / name).read_bytes()) for name in import_closure(src_dir)}
    out['job_formal.py'] = file_spec(job_script)
    return out


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def decision_problems(decisions):
    problems = ['%s is not written by the formal application' % k for k, v in decisions.items() if v == PENDING]
    if decisions.get('others_on_card_policy') not in (PENDING, 'continue_disclose', 'mark_disturbed'):
        problems.append('others_on_card_policy %r' % (decisions.get('others_on_card_policy'),))
    for key in ('run_wait_s', 'formal_stage_cap_bytes'):
        if decisions.get(key) != PENDING and (type(decisions.get(key)) is not int or decisions[key] <= 0):
            problems.append('%s must be a positive int' % key)
    if decisions.get('load_num_workers') != PENDING and (type(decisions.get('load_num_workers')) is not int or decisions['load_num_workers'] < 0):
        problems.append('load_num_workers must be a nonnegative int')
    limit = decisions.get('gpu_allocator_limit_mib')
    if limit != PENDING and limit is not None and (type(limit) is not int or limit <= 0):
        problems.append('gpu_allocator_limit_mib must be null or a positive int')
    return problems


def run_row(paths, decisions, run_id=RUN_ID, control_path=None):
    control_path = control_path or control_path_of(paths, run_id)
    row = {'run_identity': run_id, 'output_dir': paths['write_domain'] + '/' + run_id, 'devices': list(GPU_DEVICES), 'budget_reservation_bytes': RESERVATION, 'controlled_stop': {'control_path': control_path},
           'load_num_workers': decisions['load_num_workers'], 'gpu_allocator_limit_mib': decisions['gpu_allocator_limit_mib'], 'seed': 20261006}
    row.update(SUB_RESERVES)
    return row


def application(paths, decisions, run_id=RUN_ID, control_path=None):
    """The machine part of the formal run application the entry binds by SHA; the human part is FORMAL_RUN_APPLICATION_DRAFT.md."""
    return {'schema': 'cl99-formal-run-application-v1', 'stage_name': STAGE, 'formal_stage_cap_bytes': decisions['formal_stage_cap_bytes'], 'runs': [run_row(paths, decisions, run_id, control_path)],
            'decisions': dict(decisions), 'preregistered_recovery_reasons': list(F7)}


def base_fields(t1_config, entries, deploy, decisions, paths=None):
    """Every field the run config takes from here, the T8 values except: run phase, the F fields, workers, allocator limit, and the budget candidates.  Identity, roots, the application, the control path and the reservation are filled by the job's rule; test_application and segment stay pending."""
    paths = paths or PATHS
    t1 = t1_config['fields']
    keep = {name: t1[name]['value'] for name in ('site_pth_bindings', 'bound_import_sha256', 'interpreter_path', 'unitraj_root', 'bound_source_sha256')}
    rules = paths['unitraj_root'] + '/unitraj/configs/'
    src = keep['bound_source_sha256']
    common = {'run_phase': 'formal', 'approved_environment_exceptions': entries, 'entry_code_sha256': {n: s['sha256'] for n, s in deploy.items() if n not in JOB_ONLY}, 'ledger_endpoint': {'kind': 'unix', 'path': paths['socket']},
              'accumulate_grad_batches': 1, 'seed': 20261006, 'first_seed_lineage_sha256': None, 'preregistered_recovery_reasons': list(F7), 'formal_stage_cap_bytes': decisions['formal_stage_cap_bytes'],
              'debug': False, 'strategy': 'auto', 'train_shuffle': False, 'drop_last': False, 'use_cache': True, 'cache_path': paths['cache_path'], 'write_domain': paths['write_domain'], 'load_num_workers': decisions['load_num_workers'], 'logger': 'none', 'profiler': 'none', 'precision': '32-true',
              'exp_name': EXP_NAME, 'float32_matmul_precision': 'medium', 'multistep_lr_adapter': 'drop_verbose_keyword_v1', 'gpu_allocator_limit_mib': decisions['gpu_allocator_limit_mib'], 'lr_scale_with_batch': False, 'learning_rate': 0.00075, 'upstream_config_yaml': {'path': rules + 'config.yaml', 'sha256': src['unitraj/configs/config.yaml']},
              'method_yaml': {'path': rules + 'method/autobot.yaml', 'sha256': src['unitraj/configs/method/autobot.yaml']}}
    common.update(SUB_RESERVES)
    common.update(keep)
    return common


def job_payload(paths, template, t1_config, entries, deploy, roots, decisions, wait=None, gpu_target=None, samples=N_SAMPLES, batch=BATCH, run_mode=RUN_MODE, parent=PARENT, run_id=RUN_ID, control_path=None):
    control_path = control_path or control_path_of(paths, run_id)
    wait = dict(wait or {'poll': POLL_S, 'interval': WAIT_INTERVAL_S, 'limit': WAIT_LIMIT_S, 'sample': SAMPLE_S})
    run = {'id': run_id, 'mode': run_mode, 'accelerator': 'gpu', 'reservation': RESERVATION, 'devices': list(GPU_DEVICES), 'env': dict(GPU_ENV), 'control_path': control_path}
    if run_mode == 'resume':
        ck = parent['checkpoint']
        run['resume_args'] = ['--resume-checkpoint', ck['path'], '--resume-sha256', ck['sha256'], '--resume-run-id', ck['run_id'], '--resume-root-id', parent['root_id']]
    return {'schema': 'cl99-formal-job-payload-v1', 'deploy_dir': paths['deploy_dir'], 'write_domain': paths['write_domain'], 'interpreter': paths['interpreter'], 'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': decisions['formal_stage_cap_bytes'], 'fixed_overhead_bytes': 0},
            'roots': list(roots), 'template': template, 'common': base_fields(t1_config, entries, deploy, decisions, paths), 'decisions': dict(decisions), 'parent': parent, 'target_epochs': TARGET_EPOCHS,
            'runs': [run], 'steps': [{'kind': 'run', 'id': run_id}], 'wait': wait, 'caps': dict(CAPS), 'samples': samples, 'batch': batch, 'gpu_target': dict(gpu_target or GPU_TARGET), 'mps_name': MPS_NAME, 'rng_sources': list(RNG_SOURCES)}


def make_payload(paths, template, t1_config, entries, src_dir, script_sha, job_script, roots, decisions, account=C.ACCOUNT, hostname=C.HOSTNAME, wait=None, gpu_target=None, logind=None, settle_s=SETTLE_S, samples=N_SAMPLES, batch=BATCH, floor=FOUR_TB_FLOOR, run_mode=RUN_MODE, parent=PARENT):
    deploy = deploy_files(src_dir, job_script)
    job_bytes = json_bytes(job_payload(paths, template, t1_config, entries, deploy, roots, decisions, wait, gpu_target, samples, batch, run_mode, parent))
    static = {'formal_application.json': (json_bytes(application(paths, decisions)), 'frozen/'), 'job_payload.json': (job_bytes, '')}
    static[ADDENDUM_NAME] = (signed_addendum(roots), 'frozen/')  # CL107 ruling B.2 a: the acceptance basis, written 0444 by the start
    return {'tool_version': C.TOOL_VERSION, 'gate': 'formal', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'interpreter': paths['interpreter'], 'project_root': paths['project_root'], 'remote_script_sha256': script_sha, 'deploy': {'dir': paths['deploy_dir'], 'files': deploy}, 'write_domain': paths['write_domain'],
            'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': decisions['formal_stage_cap_bytes'], 'fixed_overhead_bytes': 0, 'floor_bytes': floor, 'deploy_ceiling_bytes': DEPLOY_CEILING}, 'roots': list(roots), 'samples': samples, 'caps': dict(CAPS), 'gpu_target': dict(gpu_target or GPU_TARGET), 'logind': dict(logind or LOGIND), 'mps_name': MPS_NAME, 'settle_s': settle_s, 'job_payload_sha256': C.sha(job_bytes),
            'run_reservations': [{'id': RUN_ID, 'reservation': RESERVATION}], 'static': {k: dict(file_spec(v[0]), dir=v[1]) for k, v in static.items()}}


ADDENDUM_NAME = 'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'
ADDENDUM_LOCAL = HERE / ADDENDUM_NAME  # the user-signed copy; absent until it is signed


def signed_addendum(roots):
    """CL107: the signed addendum's bytes; every root's basis must name its deployed path and its SHA, or no payload is made."""
    data = ADDENDUM_LOCAL.read_bytes()
    want = {'path': PATHS['deploy_dir'] + '/frozen/' + ADDENDUM_NAME, 'sha256': C.sha(data)}
    bad = [r['root_id'] for r in roots if r.get('basis') != want]
    if bad:
        raise ValueError('acceptance basis is not the signed addendum %s for %s' % (want, bad))
    return data


def binding_checks(root, doc, decisions):
    import importlib.util
    spec = importlib.util.spec_from_file_location('run_t8_rules', root / T8_REL / 'run_t8.py')
    t8 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t8)
    problems = list(t8.roots_problems(doc)) + decision_problems(decisions)
    if sum(SUB_RESERVES[k] for k in SUB_RESERVES if k != 'budget_save_hard_limit_bytes') + 2 * SUB_RESERVES['budget_save_hard_limit_bytes'] > RESERVATION:
        problems.append('the reservation cannot hold the sub-reserves and a two-copy peak')
    if type(decisions.get('formal_stage_cap_bytes')) is int and RESERVATION > decisions['formal_stage_cap_bytes']:
        problems.append('the reservation is over the formal cap')
    if (GPU_ENV['CUDA_VISIBLE_DEVICES'], GPU_ENV['CUDA_DEVICE_ORDER'], GPU_DEVICES) != (GPU_TARGET['visible'], GPU_TARGET['order'], [GPU_TARGET['logical']]):
        problems.append('the gpu environment and the target card differ')
    if (N_SAMPLES // BATCH + 1, N_SAMPLES % BATCH) != (EXPECTED_STEPS, EXPECTED_TAIL):
        problems.append('N and the batch do not give the registered steps and tail')
    if RUN_MODE not in ('train', 'resume') or (RUN_MODE == 'resume') != (PARENT is not None):
        problems.append('a resume needs a registered parent and a train run none')
    if not CONTROL_PATH.startswith(PATHS['deploy_dir'] + '/control/') or CONTROL_PATH.startswith(PATHS['write_domain'] + '/'):
        problems.append('the control path is not this run\'s own, outside the write domain')
    src = root / SRC_REL
    closure = import_closure(src)
    if {n: C.sha((src / n).read_bytes()) for n in closure} != REV10_SHA:
        problems.append('the entry is not the rev10 delivered')
    job = (root / TOOL_REL / 'job_formal.py').read_bytes().decode('utf-8')
    scan = C.token_scan(job, JOB_ALLOWED, JOB_COUNTS, sql_statements=0, socket_send=True)
    problems += ['job script: %r' % (p,) for p in scan['problems']]
    problems += ['job script: identity written: %s' % h for h in C.identity_scan(job)]
    return problems, {'reservation_bytes': RESERVATION, 'deploy_files': closure, 'job_token_scan': scan, 'steps': EXPECTED_STEPS, 'tail': EXPECTED_TAIL}


def build_payload(root, script_sha):
    problems = decision_problems(DECISIONS)
    if problems:
        raise ValueError('the formal application has not written: %s' % '; '.join(problems))
    doc = json.loads((root / ROOTS_REL).read_bytes().decode('utf-8'))
    problems, extra = binding_checks(root, doc, DECISIONS)
    template = json.loads((root / TEMPLATE_REL).read_bytes().decode('utf-8'))
    t1_config = json.loads((root / T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
    entries = json.loads((root / ENTRIES_REL).read_bytes().decode('utf-8'))
    return make_payload(PATHS, template, t1_config, entries, root / SRC_REL, script_sha, (root / TOOL_REL / 'job_formal.py').read_bytes(), doc['roots'], DECISIONS), problems, extra


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': 'formal', 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'), 'precheck': [r for r in rows if r.get('section') == 'precheck'], 'logind': C.one(rows, 'logind'), 'card': C.one(rows, 'card'), 'frozen': C.one(rows, 'frozen'), 'frozen_roots': [r for r in rows if r.get('section') == 'frozen_root'],
               'job_started': C.one(rows, 'job_started'), 'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'whether a job was started: nothing about the run, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate('formal', APPROVAL_LINE, HERE.parent / TOOL_REL / 'remote_formal_start.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=True)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
```

#### B9. `cl107_formal_v3/T8_ROOTS_V3.json` (full text, SHA-256 243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25)

```json
{
 "basis_table": {
  "path": "cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json",
  "sha256": "8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67"
 },
 "equivalence_table": {
  "path": "cl107_formal_v3/EQUIVALENCE_TABLE.json",
  "sha256": "2e57cd44ec5094f799434932118caf3f5a0feb8787a7b61d69ee51df87986587"
 },
 "freeze_record": {
  "path": "plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md",
  "sha256": "ea217f1d46034db3407d9548f6585bebe639621eb64a4f283a37793e32a81416"
 },
 "n": 705832,
 "notice": "v3 roots: each new root replaces its v2 root one for one; v2 values per root under \"v2\"; COMMITTED is space only",
 "pair_ruling": "2026-11-07: (ledger COMMITTED, acceptance COMMITTED) for all 20 new roots; run_t8.py:191 unchanged",
 "pending_roots": [],
 "roots": [
  {
   "A": 15772,
   "H_rule": "H=S (v0.74)",
   "S": 15772,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0001",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full",
   "h_count": 15772,
   "key_pattern": "^train-s02-batch-0001_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "7d70c5130e75ba8dbed4fef8d9b1561837c769a21f3c573fe706e8811e65c742",
   "repack": {
    "committed_bytes": 10756526080,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/544f182b50202aef_train-s02-batch-0001-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0001-autobot-full.json",
      "sha256": "37af0fd9b1f389357380bab74bfaa8fed4de8c35afafaf6c79b094a3d52f1287"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/5e7668b89a8ae54a_train-s02-batch-0001-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0001-autobot-full.jsonl",
      "sha256": "3449f7b6b83bce1812eadc44d5618db0771731b8f496706093669ccdb328cfbf"
     }
    },
    "ledger_artifact_id": "38c461be8f734afea03d5d11f7b188cf"
   },
   "root_id": "train-s02-batch-0001-autobot-full",
   "token": "2ac9008374584d85a472e2d6ac06e1a3",
   "train_data_path": "data/train-s02-batch-0001-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "ACCEPTED",
    "artifact_sha256": "0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json",
     "sha256": "2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85"
    },
    "basis_kind": "acceptance record, PASS",
    "content_sha_label": "registered in the local ledger",
    "file_list_sha256": "29deab0ecae6e287a7e755a36b2402a776f9f59d2df618e2651dc6ad4d13cfdd",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full",
    "ledger_state": "CLOSED_RESIDUAL",
    "provenance_sha256": "7d70c5130e75ba8dbed4fef8d9b1561837c769a21f3c573fe706e8811e65c742",
    "token": "675f6a5dba724b13a7c382cb01884083",
    "train_data_path": "data/train-s02-batch-0001-autobot-full/h5"
   }
  },
  {
   "A": 37291,
   "H_rule": "H=S (v0.74)",
   "S": 37292,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0002",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full",
   "h_count": 37292,
   "key_pattern": "^train-s02-batch-0002_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "b4a8b70dd3a92130d6cdcdd32145969ecb15474ee4f10b09080dfde47af3e7ab",
   "repack": {
    "committed_bytes": 25432616960,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/61416f7b99a2dde0_train-s02-batch-0002-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0002-autobot-full.json",
      "sha256": "62bf401bbc6e987f8f31c9674e1ff4516d4f9f7ecf17bdd1b794144b72da1bb2"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/aacb9c61f3231e41_train-s02-batch-0002-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0002-autobot-full.jsonl",
      "sha256": "832e09f6ab863a54aaf7e982408c8026de81701070ae4241d023b06ed5335ab9"
     }
    },
    "ledger_artifact_id": "e724ea167c754cfaaf360b8f39f43d77"
   },
   "root_id": "train-s02-batch-0002-autobot-full",
   "token": "99af2a7d3dd0466b987a275402adbece",
   "train_data_path": "data/train-s02-batch-0002-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json",
     "sha256": "c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "330bfde26dee68a703bd873d3e5bc59c5f0eb802fa564542f23cea2741021a3e",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "b4a8b70dd3a92130d6cdcdd32145969ecb15474ee4f10b09080dfde47af3e7ab",
    "token": "5e3dbde305b14ebca3652c817aadcb1c",
    "train_data_path": "data/train-s02-batch-0002-autobot-full/h5"
   }
  },
  {
   "A": 37193,
   "H_rule": "H=S (v0.74)",
   "S": 37194,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0003",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2",
   "h_count": 37194,
   "key_pattern": "^train-s02-batch-0003_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "98d8165bb3644d720e3239a9981c5a6471117d0bae5bf7e5d147708d8e82cd2c",
   "repack": {
    "committed_bytes": 25365155840,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c5aeb8140ed377d4_train-s02-batch-0003-autobot-full-r2.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0003-autobot-full-r2.json",
      "sha256": "534712d4d4e9524d971710411b4712ec5e8a0abff0c40923edf9149042dd9f5b"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e5c817b0cefd5290_train-s02-batch-0003-autobot-full-r2.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0003-autobot-full-r2.jsonl",
      "sha256": "d1a7e07ffd18bb8052e4f2abc7945a9b2c470a81be6cf0faa4ac270e6a55961d"
     }
    },
    "ledger_artifact_id": "76472d646b864801bfa853daa8db5500"
   },
   "root_id": "train-s02-batch-0003-autobot-full-r2",
   "token": "05a65dd4366943bca270137d321d240b",
   "train_data_path": "data/train-s02-batch-0003-autobot-full-r2/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "1e9216e1487c7551180ddb7539a71a32d7e611b6ed4f504059b697e8c41ef725"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "76bf0bea0156d0f4fa9c857e07d325357c8ae7a17d34e6a5356c38d6089a2aee",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "98d8165bb3644d720e3239a9981c5a6471117d0bae5bf7e5d147708d8e82cd2c",
    "token": "0036955e581146be8aafd24fdc754831",
    "train_data_path": "data/train-s02-batch-0003-autobot-full-r2/h5"
   }
  },
  {
   "A": 33900,
   "H_rule": "H=S (v0.74)",
   "S": 33900,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0004",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full",
   "h_count": 33900,
   "key_pattern": "^train-s02-batch-0004_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "f8380d9a51be86c4d8aa4852a4671bd929a31ab56a9a20a01cd88b2a6ba5f9df",
   "repack": {
    "committed_bytes": 23117455360,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/1a05ac0bd280637a_train-s02-batch-0004-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0004-autobot-full.json",
      "sha256": "3e234dea4176e4f42beec87a59872a72ae81f8c304a8f4a45e81c4ffc4818020"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8ff066b12b326c52_train-s02-batch-0004-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0004-autobot-full.jsonl",
      "sha256": "af4896dd9bc4270ab0b3d2bd8b27b0487d07f600f795bfed7dce5c0088eba2dd"
     }
    },
    "ledger_artifact_id": "f78ba5584254467596347cc0cb9e8721"
   },
   "root_id": "train-s02-batch-0004-autobot-full",
   "token": "4ffcc40d9eb147b4a306641f88967b80",
   "train_data_path": "data/train-s02-batch-0004-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0004/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "6d53a70354c7d832ebf5d20e4b34c64fd96fdd3d490af7b0335b6b2e7c7249b8"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "74c39920fbc1aec37e3a8989761936429441b4d51774815399cebf5bdcec9f8e",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "f8380d9a51be86c4d8aa4852a4671bd929a31ab56a9a20a01cd88b2a6ba5f9df",
    "token": "f8a54212aa8648dfb508a644498c3ea8",
    "train_data_path": "data/train-s02-batch-0004-autobot-full/h5"
   }
  },
  {
   "A": 34286,
   "H_rule": "H=S (v0.74)",
   "S": 34287,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0005",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full",
   "h_count": 34287,
   "key_pattern": "^train-s02-batch-0005_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "d4a1f8d335e61c6c45234cf40950b009b0a15b9dd5715811c713befb3202d49f",
   "repack": {
    "committed_bytes": 23382786048,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c9fc6b98ecdc9e2c_train-s02-batch-0005-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0005-autobot-full.json",
      "sha256": "183d63547db80ff12a77733beba961c6fc3d66892401d4e1171a3838eceb6276"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/38cae7d305f1fd2a_train-s02-batch-0005-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0005-autobot-full.jsonl",
      "sha256": "411dfd1f3efcadfb8d6b22bfefc22bc2569b8958d88eb5916102aeb19e116fd1"
     }
    },
    "ledger_artifact_id": "3d8f55eb9e9a4aee9ad30a8d732e4602"
   },
   "root_id": "train-s02-batch-0005-autobot-full",
   "token": "ec9311159bdb4c3aa9d18e42659ed1b8",
   "train_data_path": "data/train-s02-batch-0005-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0005/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "1a7f76860482878b60eefd652e9c1b277e958869be30199df7e3c4d6e41fd2f4"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "0177b7dccd12524f5b4f99f9c12496bb6467b8152bda54b748d75ca6c997918e",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "d4a1f8d335e61c6c45234cf40950b009b0a15b9dd5715811c713befb3202d49f",
    "token": "302bfd89ec9e42c28bd9e2a0a7756247",
    "train_data_path": "data/train-s02-batch-0005-autobot-full/h5"
   }
  },
  {
   "A": 41600,
   "H_rule": "H=S (v0.74)",
   "S": 41600,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0006",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2",
   "h_count": 41600,
   "key_pattern": "^train-s02-batch-0006_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "f385d5e23c345b22aaf4da930d74d1d2eb3e629f1b1e8efb9a7921288aad363c",
   "repack": {
    "committed_bytes": 28371779584,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e6a29b6135e90b76_train-s02-batch-0006-autobot-full-r2.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0006-autobot-full-r2.json",
      "sha256": "782be089af50db49095074d7860002736acac80ffedf9d91652b2dde8ec843d3"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/25ece56d41cd3938_train-s02-batch-0006-autobot-full-r2.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0006-autobot-full-r2.jsonl",
      "sha256": "92fbe10f2637299f7f8329a3f3ccb9e3c49fbd1d9987fb374b71c78958d54312"
     }
    },
    "ledger_artifact_id": "a26b2c56a5ab43c78d2476b92514be99"
   },
   "root_id": "train-s02-batch-0006-autobot-full-r2",
   "token": "102dff4cc3c54804b47495b9b60324ef",
   "train_data_path": "data/train-s02-batch-0006-autobot-full-r2/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json",
     "sha256": "a4e760c57cc72e6af5a6453a2051ac8078cb50e94ee48b09f82d646d2dbf9172"
    },
    "basis_kind": "committed receipt in the supplement ledger",
    "content_sha_label": "registered in the local ledger",
    "file_list_sha256": "3c817b6f746e3f7ae34afa7c9fe8706fbe4d676523fa1148e4c2409139af19b4",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "f385d5e23c345b22aaf4da930d74d1d2eb3e629f1b1e8efb9a7921288aad363c",
    "token": "c8f9bda2e52743e59083faea2f10922b",
    "train_data_path": "data/train-s02-batch-0006-autobot-full-r2/h5"
   }
  },
  {
   "A": 38063,
   "H_rule": "H=S (v0.74)",
   "S": 38063,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0007",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full",
   "h_count": 38063,
   "key_pattern": "^train-s02-batch-0007_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "381b8502285ee427ac1625028d36e6c4ac362a8d6d0303952515c7ad02dc7ce8",
   "repack": {
    "committed_bytes": 25958170624,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/93b57b5e4a8b1686_train-s02-batch-0007-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0007-autobot-full.json",
      "sha256": "1ba0ae663f34b368ea9ff52f6b6b398f0c753c3ac9c924cd336140bac29d8475"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/4d4e9fd00f10aa07_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_pilot_s01/job/rows.jsonl",
      "sha256": "4eb77973f37f0669bb28d3dffac81a92329d716c56e5efdd52933c37b85cc3c2"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/dc0fbae2f89b23ab_train-s02-batch-0007-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0007-autobot-full.jsonl",
      "sha256": "a2fa9b5b76d8e812941288e7bbb2e37c598caf0a373dea62d50af57ca7a988d8"
     }
    },
    "ledger_artifact_id": "507669f9926d45b5b1c224bbf33d6279"
   },
   "root_id": "train-s02-batch-0007-autobot-full",
   "token": "922b677799dc4b92990259b9e6ba3d90",
   "train_data_path": "data/train-s02-batch-0007-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json",
     "sha256": "2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899"
    },
    "basis_kind": "committed receipt in the supplement ledger",
    "content_sha_label": "registered in the local ledger",
    "file_list_sha256": "49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "381b8502285ee427ac1625028d36e6c4ac362a8d6d0303952515c7ad02dc7ce8",
    "token": "12840f22610844b9badbc95aaf087d91",
    "train_data_path": "data/train-s02-batch-0007-autobot-full/h5"
   }
  },
  {
   "A": 33589,
   "H_rule": "H=S (v0.74)",
   "S": 33590,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0008",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full",
   "h_count": 33590,
   "key_pattern": "^train-s02-batch-0008_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "d56943a1a20d47eeae0d468b12bc44c43c87a115e42e204702c9b5539498ad75",
   "repack": {
    "committed_bytes": 22905294848,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e760b516b2a2d288_train-s02-batch-0008-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0008-autobot-full.json",
      "sha256": "75394c193a942e4535fdbc3f7197d0dfa1753df7dbd75bdda6d8fda9eed24b73"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ba7619e5f2fc6148_train-s02-batch-0008-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0008-autobot-full.jsonl",
      "sha256": "a072b95447426921a5b440f9b4d5cab72bb4116b14676bd7f7275a8febf0ddae"
     }
    },
    "ledger_artifact_id": "68bd31e30de34eed8d801648f2bb77fb"
   },
   "root_id": "train-s02-batch-0008-autobot-full",
   "token": "0568e34dccc444a6bde9912c217fd33e",
   "train_data_path": "data/train-s02-batch-0008-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "ACCEPTED",
    "artifact_sha256": "1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json",
     "sha256": "e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d"
    },
    "basis_kind": "acceptance record, PASS",
    "content_sha_label": "registered in the local ledger",
    "file_list_sha256": "8fd43d5523e986687188b2a57f837668a7b0e2687e387a5174dba4c250b49ace",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full",
    "ledger_state": "CLOSED_RESIDUAL",
    "provenance_sha256": "d56943a1a20d47eeae0d468b12bc44c43c87a115e42e204702c9b5539498ad75",
    "token": "b7e7505aaaf54087aa1aa77c625496bf",
    "train_data_path": "data/train-s02-batch-0008-autobot-full/h5"
   }
  },
  {
   "A": 35485,
   "H_rule": "H=S (v0.74)",
   "S": 35485,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0009",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full",
   "h_count": 35485,
   "key_pattern": "^train-s02-batch-0009_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "c4a26d476234cabefa7556f7792206bd193952dc3daea76ec74ac0d99c9080d0",
   "repack": {
    "committed_bytes": 24198602752,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/527c892d7d96a40f_train-s02-batch-0009-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0009-autobot-full.json",
      "sha256": "5caa779f2a1aeb54d8e842e9490c6ce1b0e2cd3fc54e125ead1bc536e817b33a"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ca766b113e48f52c_train-s02-batch-0009-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0009-autobot-full.jsonl",
      "sha256": "342123ca54e4a6f9eaf3eafa062a6417d81c5691b74c7cee39ce184380a83639"
     }
    },
    "ledger_artifact_id": "a52a069a4d264ab08936d9b42139603a"
   },
   "root_id": "train-s02-batch-0009-autobot-full",
   "token": "ceea42b74c474fcd8fa86a00e62bef1e",
   "train_data_path": "data/train-s02-batch-0009-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "6e573e21e984e525a9a123c819822dc6ed2f51bd77fb3529272f5182e0d769f3",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "c4a26d476234cabefa7556f7792206bd193952dc3daea76ec74ac0d99c9080d0",
    "token": "042bb61d2fa040a5b80f414a3c616fe0",
    "train_data_path": "data/train-s02-batch-0009-autobot-full/h5"
   }
  },
  {
   "A": 35179,
   "H_rule": "H=S (v0.74)",
   "S": 35179,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0010",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full",
   "h_count": 35179,
   "key_pattern": "^train-s02-batch-0010_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "11f29abbc11b618ead6c6341e47c14cd5313dcdf77d74ac1da8923d91e6e2c5c",
   "repack": {
    "committed_bytes": 23990845440,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f29cb0ab473006d2_train-s02-batch-0010-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0010-autobot-full.json",
      "sha256": "db53c700617b0949f3144ced272658bfef0663a47aab45dd1c5d073d5de45729"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f0b0dca1c0c0098e_train-s02-batch-0010-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0010-autobot-full.jsonl",
      "sha256": "46c6e31ec9039e1be8281d20d9eccb39a854f0c51f81cf544bde9aa038a2abed"
     }
    },
    "ledger_artifact_id": "68c469d8f2584f8496f27355c1b34e2f"
   },
   "root_id": "train-s02-batch-0010-autobot-full",
   "token": "e1b8c335cb0c4eea9c236b5cb1dae3e8",
   "train_data_path": "data/train-s02-batch-0010-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "30ea4b5258cff99a3cc05b9e08f3201c914ae18275008b9cb9bee9d39d23ecbd",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "11f29abbc11b618ead6c6341e47c14cd5313dcdf77d74ac1da8923d91e6e2c5c",
    "token": "e64828b75550468bb093560428bddd9b",
    "train_data_path": "data/train-s02-batch-0010-autobot-full/h5"
   }
  },
  {
   "A": 34902,
   "H_rule": "H=S (v0.74)",
   "S": 34902,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0011",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full",
   "h_count": 34902,
   "key_pattern": "^train-s02-batch-0011_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "8faa710fff678281ce8d81dcd09d70dd90af813f50f68f5e129205df38aab557",
   "repack": {
    "committed_bytes": 23800254464,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c73d51f36333cc85_train-s02-batch-0011-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0011-autobot-full.json",
      "sha256": "125d56fe849fc079e1b9ca8c05b048911f268b268d35e529d81e80c554aa34bd"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e0266450d82a41c9_train-s02-batch-0011-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0011-autobot-full.jsonl",
      "sha256": "2de5e072bcb8a69cd0318e0bdbc32896184ced3828657a8ee0ee1f74ca2bbdb6"
     }
    },
    "ledger_artifact_id": "6ed040b806114cf58acbea01901bdf3e"
   },
   "root_id": "train-s02-batch-0011-autobot-full",
   "token": "73b4be0e354443558009e67852d61d80",
   "train_data_path": "data/train-s02-batch-0011-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "ddac7e43fb828efc67a716b7a49272c1b84416a8b15318825bcf9d2c4572f9cd",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "8faa710fff678281ce8d81dcd09d70dd90af813f50f68f5e129205df38aab557",
    "token": "808f2a5cd6414e3e9007564e1751554d",
    "train_data_path": "data/train-s02-batch-0011-autobot-full/h5"
   }
  },
  {
   "A": 35005,
   "H_rule": "H=S (v0.74)",
   "S": 35005,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0012",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full",
   "h_count": 35005,
   "key_pattern": "^train-s02-batch-0012_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "9bf50cb73e180b1cc7e9b0a8d73f78c2d6d61e3dc917f7ede968249268860a95",
   "repack": {
    "committed_bytes": 23871201280,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/76c6d5198d346bac_train-s02-batch-0012-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0012-autobot-full.json",
      "sha256": "e0a29cc179b59896a8e1130bf4112fdeba22fc269b8ccfec28c2af304f4212c9"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/d9dab9ad65eb8ed6_train-s02-batch-0012-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0012-autobot-full.jsonl",
      "sha256": "4a8b4dab12076669b9033e8cb11d9571649252f7e2155df78e3c9bed91384044"
     }
    },
    "ledger_artifact_id": "88c563a23f6e42f3a78fe44a8af4c3c4"
   },
   "root_id": "train-s02-batch-0012-autobot-full",
   "token": "cf89fa6c5cf043b7b61c3760b276975a",
   "train_data_path": "data/train-s02-batch-0012-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "33e36b57facf3e9011a36a89634dfb937b84423ea82646c05b046057ec2bdf95",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "9bf50cb73e180b1cc7e9b0a8d73f78c2d6d61e3dc917f7ede968249268860a95",
    "token": "c9111d2465f944c785809d2706cbd8f6",
    "train_data_path": "data/train-s02-batch-0012-autobot-full/h5"
   }
  },
  {
   "A": 33946,
   "H_rule": "H=S (v0.74)",
   "S": 33947,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0013",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full",
   "h_count": 33947,
   "key_pattern": "^train-s02-batch-0013_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "fd2d78b55b6b99b72983d720fcecb6c7e303b340919895006b0ad9c65540cf00",
   "repack": {
    "committed_bytes": 23149350912,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/78e6dc1eae202474_train-s02-batch-0013-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0013-autobot-full.json",
      "sha256": "4f86092aa3482a68d3f1efa0a380c0f4cbde9a34c045ed2f3e539802c04b3f43"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/3479b7f81d47591c_train-s02-batch-0013-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0013-autobot-full.jsonl",
      "sha256": "261197c2ccb4a0f545712bc540f2c31a1b5fb0bc5364ee52643b1ffa250dce33"
     }
    },
    "ledger_artifact_id": "15eb1d56c350496bb48cefcbe5d74436"
   },
   "root_id": "train-s02-batch-0013-autobot-full",
   "token": "da1e0d18ea724ded83f462f0f488ee23",
   "train_data_path": "data/train-s02-batch-0013-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "c36c94281245abaf0c72dc9eefedfa2355707fc33ac7e74847fe6ebf1a58c927",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "fd2d78b55b6b99b72983d720fcecb6c7e303b340919895006b0ad9c65540cf00",
    "token": "af531d2c53d34bc090a8ff281031c1a0",
    "train_data_path": "data/train-s02-batch-0013-autobot-full/h5"
   }
  },
  {
   "A": 35426,
   "H_rule": "H=S (v0.74)",
   "S": 35426,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0014",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full",
   "h_count": 35426,
   "key_pattern": "^train-s02-batch-0014_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "62b134639b724e19e18784845e78f2af687a57f567267f8824e791eccbfe6d74",
   "repack": {
    "committed_bytes": 24158142464,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/b2a110504df5afdc_train-s02-batch-0014-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0014-autobot-full.json",
      "sha256": "e1e5fac82aa5be5d2375b1429dbb59c4b79aae9da2e0e9291a9d72951bb774a8"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/5a59d227c182b160_train-s02-batch-0014-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0014-autobot-full.jsonl",
      "sha256": "aae12d13da420093dc038b3535de4566365f8ddaff3c763944f0c6c438ecf9be"
     }
    },
    "ledger_artifact_id": "7d6def9bb77f452394a4ecef092a030b"
   },
   "root_id": "train-s02-batch-0014-autobot-full",
   "token": "708252d39eb143eeb6eae5ba54b477cb",
   "train_data_path": "data/train-s02-batch-0014-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "0e615704cd1c46a7f88f726aaf849077628577fa6cefed93e37fe7f82ea56dd8",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "62b134639b724e19e18784845e78f2af687a57f567267f8824e791eccbfe6d74",
    "token": "54d0f2e6740742678c759182d164d76e",
    "train_data_path": "data/train-s02-batch-0014-autobot-full/h5"
   }
  },
  {
   "A": 43764,
   "H_rule": "H=S (v0.74)",
   "S": 43764,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0015",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full",
   "h_count": 43764,
   "key_pattern": "^train-s02-batch-0015_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "41d370a166be50941c33c83fef3dae2ee22807605eb98ffa7cf3acd81e6597fa",
   "repack": {
    "committed_bytes": 29847076864,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/e5229adef56effd1_train-s02-batch-0015-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0015-autobot-full.json",
      "sha256": "9205caafdd8b36f159b17f080544d646bfbe5256b3d0eaa8280e6c5f17500aa7"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/443049e66a8936ca_train-s02-batch-0015-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0015-autobot-full.jsonl",
      "sha256": "bb6ff521ecc84480b1a089ade10c283c03c35ed3f3e5fc6dcaa620d4a192532a"
     }
    },
    "ledger_artifact_id": "c186858950a84941a37e0c6257091dbe"
   },
   "root_id": "train-s02-batch-0015-autobot-full",
   "token": "451f232756eb4769a7cdbc246183fa0b",
   "train_data_path": "data/train-s02-batch-0015-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "b9485ff81d8224a08dea2db65545391fc471918d927f5cc0dd6c936432d55e01",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "41d370a166be50941c33c83fef3dae2ee22807605eb98ffa7cf3acd81e6597fa",
    "token": "49b59e15c8c5428a885ce9fec6f75fe4",
    "train_data_path": "data/train-s02-batch-0015-autobot-full/h5"
   }
  },
  {
   "A": 31464,
   "H_rule": "H=S (v0.74)",
   "S": 31464,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0016",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full",
   "h_count": 31464,
   "key_pattern": "^train-s02-batch-0016_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "e46b992eb2f30c82c30c38e6fa7a5899fb3e423bf48dc2f0fa3e03075fcc4239",
   "repack": {
    "committed_bytes": 21455101952,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/22fc0f3718a4577b_train-s02-batch-0016-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0016-autobot-full.json",
      "sha256": "a0b641753dbb9f86c8814ca53f85959f320e82ee9f9b1526c641a2ddec2921ba"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/826b685d3c2dc133_train-s02-batch-0016-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0016-autobot-full.jsonl",
      "sha256": "d344752c1cfcac3ac05443d1a4f467a2a1d37b3d073a519ed2de65d67d20d81d"
     }
    },
    "ledger_artifact_id": "5dde4ce7d41f4b0fbb1839c3f1a98ceb"
   },
   "root_id": "train-s02-batch-0016-autobot-full",
   "token": "8ced0c5c3c6f4754a07a76da4658baf5",
   "train_data_path": "data/train-s02-batch-0016-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "3e9a3d41df876dfd80a1e81d1a912dbb3668f24a6808e6b7a99491ad54912947",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "e46b992eb2f30c82c30c38e6fa7a5899fb3e423bf48dc2f0fa3e03075fcc4239",
    "token": "644dd476104d4a52989b7910de3391cd",
    "train_data_path": "data/train-s02-batch-0016-autobot-full/h5"
   }
  },
  {
   "A": 42567,
   "H_rule": "H=S (v0.74)",
   "S": 42567,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0017",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full",
   "h_count": 42567,
   "key_pattern": "^train-s02-batch-0017_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "eed6476bc981efce1e551676d79e708871243c24fe11be6ab9f61c769ca004e1",
   "repack": {
    "committed_bytes": 29031796736,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/979697fee6117bdd_train-s02-batch-0017-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0017-autobot-full.json",
      "sha256": "006f32d8ceb687efb1f7977b5a416d114da7f19f4c067eb4d64f90ebbc341979"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "2e4d5141261b3fc9e8b2989c432edc14c340523b9a4912585b0ecdf3ae348c05"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/f01cc27c93f3997c_train-s02-batch-0017-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0017-autobot-full.jsonl",
      "sha256": "a20e519cc8c9b2fdbccbb1f8d4d23cb5734172ab34c59d8eaf4352286ad7e3a2"
     }
    },
    "ledger_artifact_id": "fca064ec80f442bc81104b62acc242f2"
   },
   "root_id": "train-s02-batch-0017-autobot-full",
   "token": "39fce0e7faea487fb90a38eea971dd2a",
   "train_data_path": "data/train-s02-batch-0017-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "e2b60303b9d5957a2ffe6d84d4ac07ad026dd4ba84a43c5af9d82f52bd4321c9",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "eed6476bc981efce1e551676d79e708871243c24fe11be6ab9f61c769ca004e1",
    "token": "3c48bef48ff145f2945d556939ef674b",
    "train_data_path": "data/train-s02-batch-0017-autobot-full/h5"
   }
  },
  {
   "A": 37754,
   "H_rule": "H=S (v0.74)",
   "S": 37754,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0018",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full",
   "h_count": 37754,
   "key_pattern": "^train-s02-batch-0018_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "9143e815302366d51fd3fd32eb2bd786e3dc5779fa79a04983ddb5560b9b4568",
   "repack": {
    "committed_bytes": 25748590592,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/2f524ce73bdd45f7_train-s02-batch-0018-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0018-autobot-full.json",
      "sha256": "f53ebc6ce6460705562e3c33a51c6dc301dafb2857d4081fa97beb018554fb29"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "2e4d5141261b3fc9e8b2989c432edc14c340523b9a4912585b0ecdf3ae348c05"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/fc97a7a43f7b6297_train-s02-batch-0018-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0018-autobot-full.jsonl",
      "sha256": "08760c4c800fc166a6ff3797bba62c4ea3257a5e06933426cdec0e3df0261d77"
     }
    },
    "ledger_artifact_id": "c7526d067fbe4c21962fc57ecb061e04"
   },
   "root_id": "train-s02-batch-0018-autobot-full",
   "token": "b9d20b25fab8427db55c908ec35764f7",
   "train_data_path": "data/train-s02-batch-0018-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "cd1b1f96b6b2a24f7dcd5700459e1e7f876c4f641a39fe47d78a578ebca4d8f6",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "9143e815302366d51fd3fd32eb2bd786e3dc5779fa79a04983ddb5560b9b4568",
    "token": "f1f06e51df35423592590990c87e6a79",
    "train_data_path": "data/train-s02-batch-0018-autobot-full/h5"
   }
  },
  {
   "A": 37184,
   "H_rule": "H=S (v0.74)",
   "S": 37185,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0019",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full",
   "h_count": 37185,
   "key_pattern": "^train-s02-batch-0019_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "5a3761b844ee95f30c40187c500909a260d93c02edf8df438597319e79f76a2f",
   "repack": {
    "committed_bytes": 25360031744,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/f4bc6522a6685ad8_train-s02-batch-0019-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0019-autobot-full.json",
      "sha256": "a59884788535e8a5c9f454d7ae53f0e4613aa7e6ebc9a1fcd655ef288a0d5457"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/629adefbc12f6d29_train-s02-batch-0019-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0019-autobot-full.jsonl",
      "sha256": "40f1e0782f4ce6c52b603059d697cae6acd62c0951744f55be98f6e209c58af7"
     }
    },
    "ledger_artifact_id": "6f6f3907f90b4f8f9ade0d84661f3f4a"
   },
   "root_id": "train-s02-batch-0019-autobot-full",
   "token": "1476bcbaa311449b8d349f057e9e8d35",
   "train_data_path": "data/train-s02-batch-0019-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "c73c499aef5304ec0a34e3fd671fdbd95e3fc9aa0e845a4453a613b1d7b012b8",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "5a3761b844ee95f30c40187c500909a260d93c02edf8df438597319e79f76a2f",
    "token": "4f3adddcd188461c85d48e6cb183c63a",
    "train_data_path": "data/train-s02-batch-0019-autobot-full/h5"
   }
  },
  {
   "A": 31456,
   "H_rule": "H=S (v0.74)",
   "S": 31456,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0020",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full",
   "h_count": 31456,
   "key_pattern": "^train-s02-batch-0020_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "79bb1eb1b32802333750029488d024d0630a69fa5a491b2a1d485547c731f708",
   "repack": {
    "committed_bytes": 21454852096,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/84be2510357ba6d7_train-s02-batch-0020-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0020-autobot-full.json",
      "sha256": "bf741b9b2c3d2dcbcfaeb77697cb6f0c06ae354cb09f0619590e8788cfba617d"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/49e257abc30273f3_train-s02-batch-0020-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0020-autobot-full.jsonl",
      "sha256": "209f759e495c83287989d6012f24acd0361bb067740eca7940c5c5cc047fc68f"
     }
    },
    "ledger_artifact_id": "e7b74c46fd2f421cbe702cc076d1cc9d"
   },
   "root_id": "train-s02-batch-0020-autobot-full",
   "token": "6d877bfd093f47759db94ebbde3fb2a9",
   "train_data_path": "data/train-s02-batch-0020-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "9f6414405cb9c23905b10b3951421c3042e021cdc45a49164d0e11fb6ec437ee",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "79bb1eb1b32802333750029488d024d0630a69fa5a491b2a1d485547c731f708",
    "token": "015b0a94d77f4d8ba169ef0a00304ff1",
    "train_data_path": "data/train-s02-batch-0020-autobot-full/h5"
   }
  }
 ],
 "schema": "cl98-t8-roots-v1",
 "signature_pending": false,
 "status": "FINAL_V3",
 "steps": 5515,
 "tail": 40,
 "v2_csha": {
  "judgement": {
   "path": "cl98_server_test_d0_tools/tpack_cshar1/evidence/csha_status/read_01/attempt_01/CSHA_STATUS_JUDGEMENT.json",
   "sha256": "c59d2bd43c5a7370cf310d60e137eeec63caabceb7e6429fbe50e4b7ac1550a6"
  },
  "results": {
   "path": "cl98_server_test_d0_tools/tpack_cshar1/evidence/csha_status/read_01/attempt_01/files/1ae8dbcca428bc1b_results.jsonl",
   "sha256": "459ad071749f8def6d3c9741c28e65711e874c59e8383ad466c0a992153986ee"
  }
 }
}
```

#### B10. `cl107_formal_v3/FORMAL_CONFIG_v3_DRAFT.json` (full text, SHA-256 b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d)

```json
{
 "fields": {
  "accelerator": {
   "affects_tests": [
    "test_trainer_kwargs_sanity_zero"
   ],
   "read_by": "train_entry.build_trainer_kwargs",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #4；上游 debug=False 时为 gpu",
   "stage_needed": "S",
   "value": "gpu"
  },
  "accumulate_grad_batches": {
   "affects_tests": [
    "test_segment_spec_refusals"
   ],
   "read_by": "train_entry.build_trainer_kwargs",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "RULINGS_2026-10-31_1338 第 13–14 行定第一组短段测试取 1；显式写入，不依赖 Lightning 缺省。值由测试申请写，segment 不为 1 即拒绝",
   "stage_needed": "L",
   "value": 1
  },
  "approved_environment_exceptions": {
   "affects_tests": [
    "test_empty_table_stops_every_issue"
   ],
   "read_by": "entry_env.evaluate_environment",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "CL94 rev2 用户 16:35 第 2 项：默认空表；条目逐项精确，实测后另批。空表时环境问题一律停",
   "stage_needed": "L",
   "value": [
    {
     "kind": "metadata_missing",
     "metadata_version": null,
     "module": "lightning_fabric",
     "real_path": "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/__init__.py",
     "sha256": "548300ef35a4c4cfde13441afe22592a90caf89bee6030595bc299d267916835",
     "version_attribute": "2.6.6"
    },
    {
     "kind": "version_attribute_missing",
     "metadata_version": "0.4.3",
     "module": "metadrive",
     "real_path": "/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py",
     "sha256": "ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524",
     "version_attribute": null
    },
    {
     "kind": "outside_purelib",
     "module": "metadrive",
     "real_path": "/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py",
     "sha256": "ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524"
    },
    {
     "kind": "version_attribute_missing",
     "metadata_version": "0.0.1",
     "module": "scenarionet",
     "real_path": "/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py",
     "sha256": "9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228",
     "version_attribute": null
    },
    {
     "kind": "outside_purelib",
     "module": "scenarionet",
     "real_path": "/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py",
     "sha256": "9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228"
    }
   ]
  },
  "approved_verification_rule_version": {
   "affects_tests": [
    "test_verification_rule_version_exact"
   ],
   "read_by": "entry_checkpoint.verify_parent_chain",
   "required_in_modes": [
    "resume"
   ],
   "source": "23:36：核验规则版本由批准写定，须与入口实现的版本精确一致",
   "stage_needed": "S",
   "value": "__PENDING_DECISION__"
  },
  "bound_import_sha256": {
   "affects_tests": [
    "test_import_report_sha_problem_stops"
   ],
   "read_by": "entry_env.import_report",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "13:20 第 1 点：关键文件 SHA，由 T0 读取后写定，缺口不在本地补值",
   "stage_needed": "S",
   "value": {
    "lightning_fabric/connector.py": "20029e057d725d42c0daf57ac16d7ac9c24c8a39f08cdeaa1f28a30817a6452d",
    "lightning_fabric/plugins/io/torch_io.py": "40c114cad1c1c829f51d4fff9626fb7777875bfc671dd64d1c17681acab9f45c",
    "lightning_fabric/plugins/precision/precision.py": "80c1b205dbdf888fa3ca6fd45dbb82f096165f91007efed8d2430651aa6897a6",
    "lightning_fabric/utilities/data.py": "7cb74d78e5ea1ae3753ce7d78f88a833d743dc67c5230f93a5c91753905ffcb9",
    "lightning_fabric/utilities/seed.py": "0e89e77a8f6a0e1718c84c417bfed22bb8932eb26d89165dd3bf9badb03dee00",
    "pytorch_lightning/callbacks/model_checkpoint.py": "1762212dfbbe68b67e8d0edc698441c31133d0eae7489518002c4a57416a6798",
    "pytorch_lightning/plugins/precision/precision.py": "9651372ff90383370474c5d0a8c3d0cbff7c19c7fb50608126e71da2cb731c70",
    "pytorch_lightning/strategies/single_device.py": "c5448852fb1f7db40b100f295cf55d7b9dbc4f2cfb445d1629f4d44a4be57c48",
    "pytorch_lightning/strategies/strategy.py": "15878959a9d552a5f15fe9ee0cba7ceac65bbf42ffdeef4bd2b6b42d848c1426",
    "pytorch_lightning/trainer/connectors/accelerator_connector.py": "ec39fac7ea9597a638d982123cdb442494866728b227ea91b70ce304712c702e",
    "pytorch_lightning/trainer/connectors/callback_connector.py": "e4f2e44de24ebd017a9ead8dd9c0ca33799d31ae7f8a6d4fb3359cbea888afeb",
    "pytorch_lightning/trainer/connectors/checkpoint_connector.py": "db5f27d87dca3a8db777dfb2ecfb4bce2e763128d6c53663a0916e92b6b76a80",
    "pytorch_lightning/utilities/data.py": "9da7c23ff296f47ffcce86698788414d3ed7176460beec1a802d38294af5ad39",
    "torch/optim/adam.py": "7e5c8482c91b88e355a8bdf1d4b1930e8d961fb99f00c2179946b164a03652b6",
    "torch/optim/lr_scheduler.py": "e5618b99182cb3fcbf6155e5b6f00fd471a0933272db098c375bdb90a64b2084",
    "torch/serialization.py": "ce5bc5ca6a8faa2b5aee2c72ff1f1d4b02c2a2d82e96886de74ae9fc436a7f67",
    "torch/utils/data/distributed.py": "95866f953c4d71f5b9cac5d6dafbea641c14de760cca69a2ddde39ff768d73b2",
    "torch/utils/data/sampler.py": "817f818a4897f0c12569aa88edb951c3d9912cc20b4a47d62bff3b70cadf1ac5"
   }
  },
  "bound_source_sha256": {
   "affects_tests": [
    "test_bound_source_mismatch_refused"
   ],
   "read_by": "train_entry.check_bound_sources",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待验证：服务器上的 SHA 只有 base_dataset 已绑定（c190bd89…），其余读取后填",
   "stage_needed": "S",
   "value": {
    "unitraj/configs/config.yaml": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b",
    "unitraj/configs/method/autobot.yaml": "df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82",
    "unitraj/datasets/__init__.py": "0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485",
    "unitraj/datasets/autobot_dataset.py": "620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41",
    "unitraj/datasets/base_dataset.py": "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3",
    "unitraj/datasets/common_utils.py": "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a",
    "unitraj/datasets/types.py": "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850",
    "unitraj/models/__init__.py": "b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120",
    "unitraj/models/autobot/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "unitraj/models/autobot/autobot.py": "ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431",
    "unitraj/models/base_model/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "unitraj/models/base_model/base_model.py": "86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65",
    "unitraj/train.py": "0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3",
    "unitraj/utils/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "unitraj/utils/utils.py": "a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a",
    "unitraj/utils/visualization.py": "55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80"
   }
  },
  "budget_failure_retention_reserve_bytes": {
   "affects_tests": [
    "test_failure_leftover_counted"
   ],
   "read_by": "entry_budget.BudgetLimits",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：失败留存预留",
   "stage_needed": "S",
   "value": 67108864
  },
  "budget_log_reserve_bytes": {
   "affects_tests": [
    "test_budget_reservation_short"
   ],
   "read_by": "entry_budget.BudgetLimits",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：日志预留",
   "stage_needed": "S",
   "value": 1342177280
  },
  "budget_recovery_copy_reserve_bytes": {
   "affects_tests": [
    "test_budget_reservation_short"
   ],
   "read_by": "entry_budget.BudgetLimits",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：last / 恢复副本预留",
   "stage_needed": "S",
   "value": 134217728
  },
  "budget_reservation_bytes": {
   "affects_tests": [
    "test_budget_reservation_short"
   ],
   "read_by": "entry_budget.BudgetLimits",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：输出预算（本任务不定值）",
   "stage_needed": "S",
   "value": 4294967296
  },
  "budget_save_hard_limit_bytes": {
   "affects_tests": [
    "test_bounded_writer_stops_mid_write"
   ],
   "read_by": "entry_budget.BoundedWriter",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：单次保存写入硬限（不得取一次实测值当上界；批准附言第 31 行）",
   "stage_needed": "S",
   "value": 134217728
  },
  "budget_verification_reserve_bytes": {
   "affects_tests": [
    "test_verification_reserve_charged"
   ],
   "read_by": "entry_budget.BudgetLimits",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "提示 §2「四项子预留」的第四项：核验记录（23:24 计入预占）；本任务不定值",
   "stage_needed": "S",
   "value": 16777216
  },
  "cache_path": {
   "affects_tests": [
    "test_shuffle_trace_real_base_dataset_line_528"
   ],
   "read_by": "base_dataset.py 第 48 行",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #9",
   "stage_needed": "S",
   "value": "/mnt/disk1/thsxw/unitraj_av2_v1/data"
  },
  "checkpoint_monitor": {
   "affects_tests": [
    "test_callback_monitor_none_saves_every_epoch"
   ],
   "read_by": "entry_checkpoint.build_publisher",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "RULINGS_2026-10-30_1357 第 14 行（monitor=None；保存参数服务器版本待核）",
   "stage_needed": "L",
   "value": null
  },
  "controlled_stop": {
   "affects_tests": [
    "test_request_present_at_start_refuses_the_start"
   ],
   "read_by": "entry_stop.check_at_start",
   "required_in_modes": [
    "formal-only"
   ],
   "source": "RULINGS_2026-11-02_1423 第一部分第 4 点：本次运行专用、预先绑定的停止请求路径，位于训练产物根之外；server_test 保持 pending",
   "stage_needed": "F",
   "value": {
    "control_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json"
   }
  },
  "coverage_declared": {
   "affects_tests": [
    "test_coverage_lists_uncovered"
   ],
   "read_by": "compare_runs.coverage_report",
   "required_in_modes": [
    "segment"
   ],
   "source": "待裁定：验收段预先列明的覆盖项（RULINGS_2026-10-30_1409 第 21 行；只 segment 模式）",
   "stage_needed": "S",
   "value": "__PENDING_DECISION__"
  },
  "debug": {
   "affects_tests": [
    "test_trainer_kwargs_sanity_zero"
   ],
   "read_by": "train_entry.resolve_model_config",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #4",
   "stage_needed": "S",
   "value": false
  },
  "devices": {
   "affects_tests": [
    "test_sampler_record_written"
   ],
   "read_by": "train_entry.build_trainer_kwargs；决定每卡 batch",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #5",
   "stage_needed": "S",
   "value": [
    0
   ]
  },
  "drop_last": {
   "affects_tests": [
    "test_reconcile_drop_last"
   ],
   "read_by": "train_entry.build_loader",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #25；上游 train.py 第 43 行为 False",
   "stage_needed": "S",
   "value": false
  },
  "entry_code_sha256": {
   "affects_tests": [
    "test_launcher_code_refused"
   ],
   "read_by": "entry_launcher.check_code",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "CL94 新增：测试代码目录内入口文件的 SHA，部署后由申请写定",
   "stage_needed": "S",
   "value": {
    "entry_budget.py": "54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf",
    "entry_checkpoint.py": "c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400",
    "entry_config.py": "64a30feda386013f578d4cc7db5f25b2eacb790ede8699717bd9081865fdc55b",
    "entry_determinism.py": "62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e",
    "entry_env.py": "9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9",
    "entry_launcher.py": "efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884",
    "entry_ledger.py": "5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c",
    "entry_lr_adapter.py": "eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0",
    "entry_samples.py": "24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452",
    "entry_stop.py": "6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9",
    "entry_verification.py": "69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be",
    "lineage_check.py": "71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66",
    "train_entry.py": "4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329"
   }
  },
  "exp_name": {
   "affects_tests": [
    "test_run_record_contents"
   ],
   "read_by": "train_entry.resolve_model_config",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #1",
   "stage_needed": "S",
   "value": "cl107-formal-v3-s20261006"
  },
  "first_seed_lineage_sha256": {
   "affects_tests": [
    "test_followup_seed_needs_first_seed_evidence"
   ],
   "read_by": "entry_config.check_seed",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "种子非 20261006 时必填：20261006 主链 RUN_LINEAGE 的 SHA；该种子本身填 null",
   "stage_needed": "F",
   "value": null
  },
  "float32_matmul_precision": {
   "affects_tests": [
    "test_run_record_contents"
   ],
   "read_by": "train_entry.run_inner",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #22；偏离 #9（上游 medium）",
   "stage_needed": "S",
   "value": "medium"
  },
  "formal_run_application": {
   "affects_tests": [
    "test_formal_without_application_refused"
   ],
   "read_by": "entry_ledger.load_formal_application",
   "required_in_modes": [
    "formal-only"
   ],
   "source": "CL v0.99 §1.1：正式运行申请（路径＋SHA）；未绑定则 formal 按 rev9 规则拒绝；server_test 保持 pending",
   "stage_needed": "F",
   "value": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/formal_application.json",
    "sha256": "739f46815d9b103d9957c7176c96667e7c5e588a757b8aa0453338fbb7f18246"
   }
  },
  "formal_stage_cap_bytes": {
   "affects_tests": [
    "test_formal_phase_refused",
    "test_formal_needs_every_f_field"
   ],
   "read_by": "entry_ledger.check_application（formal）",
   "required_in_modes": [
    "formal-only"
   ],
   "source": "13:38 第 9 行：正式训练额度等试跑取得实际体积后再定；rev10：formal 分支必填，须与正式申请和账本阶段额度一致（是否另设账本阶段待裁定）",
   "stage_needed": "F",
   "value": 17179869184
  },
  "frozen_h_manifest": {
   "affects_tests": [
    "test_membership_missing"
   ],
   "read_by": "entry_samples.check_membership",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：训练集冻结记录（TRAINING_SET_FREEZE 未冻结）",
   "stage_needed": "S/F",
   "value": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl",
    "sha256": "MADE_AT_START_FROM_THE_FILE_LISTS"
   }
  },
  "frozen_root_record": {
   "affects_tests": [
    "test_read_binding_refusals"
   ],
   "read_by": "entry_samples.check_read_binding",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "23:14 第 5 点：冻结记录的根清单、验收依据与 SHA；本地无真实记录",
   "stage_needed": "S/F",
   "value": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/frozen_roots.json",
    "sha256": "MADE_AT_START_FROM_THE_FILE_LISTS"
   }
  },
  "gpu_allocator_limit_mib": {
   "affects_tests": [
    "test_field_rule"
   ],
   "read_by": "train_entry.apply_gpu_allocator_limit",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "RULINGS_2026-11-01_1129 与 T4–T6 草稿第 5 项：PyTorch 分配器上限，4,096 MiB；不含 CUDA 上下文。cpu 上必须为 null，不生效",
   "stage_needed": "S",
   "value": null
  },
  "interpreter_path": {
   "affects_tests": [
    "test_launcher_interpreter_refusals"
   ],
   "read_by": "entry_launcher",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待核定：CL92 L5 观测值只是线索，由测试申请写定",
   "stage_needed": "S",
   "value": "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
  },
  "learning_rate": {
   "affects_tests": [
    "test_run_record_contents"
   ],
   "read_by": "train_entry.resolve_model_config",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #14（上游 0.00075）",
   "stage_needed": "S/F",
   "value": 0.00075
  },
  "ledger_endpoint": {
   "affects_tests": [
    "test_full_flow_on_real_ledger_semantics"
   ],
   "read_by": "entry_ledger.SocketRpc",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "CL94 新增：账本地址，部署后由测试申请写定",
   "stage_needed": "S",
   "value": {
    "kind": "unix",
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock"
   }
  },
  "load_num_workers": {
   "affects_tests": [
    "test_trainer_kwargs_sanity_zero"
   ],
   "read_by": "train_entry.build_loader",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #6",
   "stage_needed": "S",
   "value": 4
  },
  "logger": {
   "affects_tests": [
    "test_trainer_kwargs_sanity_zero"
   ],
   "read_by": "train_entry.build_trainer_kwargs",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #21（本实现只接受 none：Lightning 的 CSVLogger 不走受控写路径，不能满足 23:14 第 2 点；要日志器须另改）",
   "stage_needed": "S",
   "value": "none"
  },
  "lr_scale_with_batch": {
   "affects_tests": [
    "test_segment_spec_refusals"
   ],
   "read_by": "train_entry.resolve_model_config",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #14",
   "stage_needed": "S",
   "value": false
  },
  "max_epochs": {
   "affects_tests": [
    "test_max_epochs_must_be_100",
    "test_resolved_max_epochs_checked"
   ],
   "read_by": "train_entry.resolve_model_config",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "RULINGS_2026-10-28_1859.md 第 44 行（固定 100 epoch；上游抄录值，入口解析仍须核）",
   "stage_needed": "L",
   "value": 100
  },
  "method_yaml": {
   "affects_tests": [
    "test_config_sha_mismatch_refused"
   ],
   "read_by": "train_entry.resolve_model_config",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待验证：服务器路径未读；本地 CRLF 副本 86c649df… 不等于服务器字节",
   "stage_needed": "S",
   "value": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/autobot.yaml",
    "sha256": "df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82"
   }
  },
  "multistep_lr_adapter": {
   "affects_tests": [
    "test_multistep_adapter_other_than_none_rejected"
   ],
   "read_by": "entry_lr_adapter.install",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #23（附言 2875e012… 第 1 点裁定方案 A：drop_verbose_keyword_v1 只在 autobot 模块局部名称上删除 verbose；none 不适配，torch 2.11 上构造时报 TypeError）",
   "stage_needed": "S",
   "value": "drop_verbose_keyword_v1"
  },
  "num_sanity_val_steps": {
   "affects_tests": [
    "test_trainer_kwargs_sanity_zero"
   ],
   "read_by": "train_entry.build_trainer_kwargs",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "RULINGS_2026-10-30_1357 第 10 行",
   "stage_needed": "L",
   "value": 0
  },
  "output_dir": {
   "affects_tests": [
    "test_lineage_written_only_after_publish"
   ],
   "read_by": "train_entry（checkpoint、lineage、日志的根）",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #1",
   "stage_needed": "S",
   "value": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3"
  },
  "parent_roots": {
   "affects_tests": [
    "test_resume_new_root_cross_root_chain"
   ],
   "read_by": "lineage_check.load_bound_roots",
   "required_in_modes": [
    "resume"
   ],
   "source": "23:20 第 3 点：只读显式绑定的父根；由恢复申请写定",
   "stage_needed": "S",
   "value": "__PENDING_DECISION__"
  },
  "precision": {
   "affects_tests": [
    "test_run_record_contents"
   ],
   "read_by": "train_entry.build_trainer_kwargs",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #22",
   "stage_needed": "S",
   "value": "32-true"
  },
  "preregistered_recovery_reasons": {
   "affects_tests": [
    "test_leaf_change_with_registered_reason_ok",
    "test_formal_recovery_reasons_exact"
   ],
   "read_by": "lineage_check（首个 run_start 行写入）",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "F7（RULINGS_2026-11-02_0940、14:10 第 5 条）：三类有证据的恢复原因，formal 分支须逐字为 F7_RECOVERY_REASONS；server_test 保持 pending",
   "stage_needed": "F",
   "value": [
    "有证据的基础设施中断",
    "checkpoint 完整性故障",
    "与评分无关的入口／运行错误"
   ]
  },
  "profiler": {
   "affects_tests": [
    "test_trainer_kwargs_sanity_zero"
   ],
   "read_by": "train_entry.build_trainer_kwargs",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：入口偏离登记 #8（上游 simple）",
   "stage_needed": "S",
   "value": "none"
  },
  "remove_outliers": {
   "affects_tests": [
    "test_flow_no_val_dataset_no_val_loader"
   ],
   "read_by": "train_entry.resolve_model_config",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "协议 V1.2 第 60 行（明写进正式配置，不依赖缺省值）",
   "stage_needed": "L",
   "value": false
  },
  "required_process_env": {
   "affects_tests": [
    "test_required_env_mismatch_refused"
   ],
   "read_by": "entry_determinism.check_required_env",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待核：RULINGS_2026-10-30_1403 第 9 行；取值按服务器 torch / CUDA 版本文档核定",
   "stage_needed": "S",
   "value": {
    "CUBLAS_WORKSPACE_CONFIG": ":4096:8",
    "CUDA_DEVICE_ORDER": "PCI_BUS_ID",
    "CUDA_VISIBLE_DEVICES": "0",
    "PYTHONHASHSEED": "20261006"
   }
  },
  "run_identity": {
   "affects_tests": [
    "test_application_identity_refused"
   ],
   "read_by": "entry_ledger",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "CL94 新增：测试申请逐运行写定；一个身份 = 一个新根 = 一次预占",
   "stage_needed": "S",
   "value": "formal-s20261006-v3"
  },
  "run_phase": {
   "affects_tests": [
    "test_formal_phase_refused"
   ],
   "read_by": "entry_config.check_flow",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "CL94 新增：由测试申请写定；formal 一律拒绝（正式训练未获批准）",
   "stage_needed": "S",
   "value": "formal"
  },
  "seed": {
   "affects_tests": [
    "test_seed_outside_locked_set_rejected"
   ],
   "read_by": "train_entry.seed_all",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "本次运行指定：协议要求的三个锁定种子之一（顺序见 seed_policy）；运行前由批准写定",
   "stage_needed": "S/F",
   "value": 20261006
  },
  "seed_policy": {
   "affects_tests": [
    "test_followup_seed_needs_first_seed_evidence"
   ],
   "read_by": "entry_config.check_seed",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "RULINGS_2026-10-28_1859.md 第 45 行；批准附言第 22 行（不是批准现在训练）",
   "stage_needed": "L",
   "value": {
    "first": 20261006,
    "required_followups": [
     20261007,
     20261008
    ]
   }
  },
  "segment": {
   "affects_tests": [
    "test_two_independent_standin_runs_match"
   ],
   "read_by": "train_entry（segment）",
   "required_in_modes": [
    "segment"
   ],
   "source": "待裁定：固定短段的 epoch 数与样本集合（只 segment 模式）",
   "stage_needed": "S",
   "value": "__PENDING_DECISION__"
  },
  "site_pth_bindings": {
   "affects_tests": [
    "test_launcher_pth_refusals"
   ],
   "read_by": "entry_launcher.check_pth",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "RULINGS_2026-10-31_1338 第 11 行接受四个 .pth；purelib 与四个 SHA 由 T0 核定（CL92 L7–L10 只是线索）",
   "stage_needed": "S",
   "value": {
    "files": {
     "__editable__.metadrive_simulator-0.4.3.pth": "86a1330a188f0fd6b2e5dcbd22cf89f5ce51de77e8cbdcdeda20bed3f0079b97",
     "__editable__.scenarionet-0.0.1.pth": "95ac7af33b6c43de554f70b98cc78a02294eb8fdc58b6ddd542243b02e4cd138",
     "_cuda_bindings_redirector.pth": "28d86507e791da835cf8b9dd21fe98b579b77b3ca27e3ad27bae6239bc94f769",
     "distutils-precedence.pth": "2638ce9e2500e572a5e0de7faed6661eb569d1b696fcba07b0dd223da5f5d224"
    },
    "purelib": "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages"
   }
  },
  "stage_name": {
   "affects_tests": [
    "test_stage_fields_fixed"
   ],
   "read_by": "entry_ledger",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "RULINGS_2026-10-31_1338 第 6 行",
   "stage_needed": "L",
   "value": "autobot_training"
  },
  "stage_test_cap_bytes": {
   "affects_tests": [
    "test_stage_fields_fixed"
   ],
   "read_by": "entry_ledger",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "RULINGS_2026-10-31_1338 第 6–8 行；只用于测试阶段，不是体积估算，不承诺足够",
   "stage_needed": "L",
   "value": 17179869184
  },
  "strategy": {
   "affects_tests": [
    "test_sampler_record_written",
    "test_reconcile_distributed_padding"
   ],
   "read_by": "train_entry.build_trainer_kwargs",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #5（单卡 auto 还是上游 ddp；决定采样器与样本顺序）",
   "stage_needed": "S",
   "value": "auto"
  },
  "test_application": {
   "affects_tests": [
    "test_application_shared_cap"
   ],
   "read_by": "entry_ledger.check_application",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "CL94 新增：列清全部试跑预占的申请文件（13:38 第 8 行），按 SHA 绑定",
   "stage_needed": "S",
   "value": "__PENDING_DECISION__"
  },
  "train_batch_size": {
   "affects_tests": [
    "test_reconcile_drop_last"
   ],
   "read_by": "train_entry.resolve_model_config",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #15（试跑产出）",
   "stage_needed": "S/F",
   "value": 128
  },
  "train_roots": {
   "affects_tests": [
    "test_max_data_num_below_H_rejected",
    "test_membership_missing"
   ],
   "read_by": "entry_samples.check_membership；base_dataset.py 第 46–51 行",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #7、#10、#11（|H| 来自训练集冻结记录，未冻结）",
   "stage_needed": "S/F",
   "value": [
    {
     "artifact_sha256": "80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full",
     "h_count": 15772,
     "max_data_num": null,
     "root_id": "train-s02-batch-0001-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0001-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full",
     "h_count": 37292,
     "max_data_num": null,
     "root_id": "train-s02-batch-0002-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0002-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2",
     "h_count": 37194,
     "max_data_num": null,
     "root_id": "train-s02-batch-0003-autobot-full-r2",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0003-autobot-full-r2/h5_trainorder"
    },
    {
     "artifact_sha256": "012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full",
     "h_count": 33900,
     "max_data_num": null,
     "root_id": "train-s02-batch-0004-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0004-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full",
     "h_count": 34287,
     "max_data_num": null,
     "root_id": "train-s02-batch-0005-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0005-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2",
     "h_count": 41600,
     "max_data_num": null,
     "root_id": "train-s02-batch-0006-autobot-full-r2",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0006-autobot-full-r2/h5_trainorder"
    },
    {
     "artifact_sha256": "c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full",
     "h_count": 38063,
     "max_data_num": null,
     "root_id": "train-s02-batch-0007-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0007-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full",
     "h_count": 33590,
     "max_data_num": null,
     "root_id": "train-s02-batch-0008-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0008-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full",
     "h_count": 35485,
     "max_data_num": null,
     "root_id": "train-s02-batch-0009-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0009-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full",
     "h_count": 35179,
     "max_data_num": null,
     "root_id": "train-s02-batch-0010-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0010-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full",
     "h_count": 34902,
     "max_data_num": null,
     "root_id": "train-s02-batch-0011-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0011-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full",
     "h_count": 35005,
     "max_data_num": null,
     "root_id": "train-s02-batch-0012-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0012-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full",
     "h_count": 33947,
     "max_data_num": null,
     "root_id": "train-s02-batch-0013-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0013-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full",
     "h_count": 35426,
     "max_data_num": null,
     "root_id": "train-s02-batch-0014-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0014-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full",
     "h_count": 43764,
     "max_data_num": null,
     "root_id": "train-s02-batch-0015-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0015-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full",
     "h_count": 31464,
     "max_data_num": null,
     "root_id": "train-s02-batch-0016-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0016-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full",
     "h_count": 42567,
     "max_data_num": null,
     "root_id": "train-s02-batch-0017-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0017-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full",
     "h_count": 37754,
     "max_data_num": null,
     "root_id": "train-s02-batch-0018-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0018-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full",
     "h_count": 37185,
     "max_data_num": null,
     "root_id": "train-s02-batch-0019-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0019-autobot-full/h5_trainorder"
    },
    {
     "artifact_sha256": "4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544",
     "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full",
     "h_count": 31456,
     "max_data_num": null,
     "root_id": "train-s02-batch-0020-autobot-full",
     "starting_frame": 0,
     "train_data_path": "data/train-s02-batch-0020-autobot-full/h5_trainorder"
    }
   ]
  },
  "train_shuffle": {
   "affects_tests": [
    "test_sampler_record_written"
   ],
   "read_by": "train_entry.build_loader",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #5、#25；上游 train.py 第 42–44 行未传 shuffle",
   "stage_needed": "S",
   "value": false
  },
  "unitraj_root": {
   "affects_tests": [
    "test_run_record_contents"
   ],
   "read_by": "train_entry.load_runtime",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待验证：服务器环境只读读取",
   "stage_needed": "S",
   "value": "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
  },
  "upstream_config_yaml": {
   "affects_tests": [
    "test_config_sha_mismatch_refused"
   ],
   "read_by": "train_entry.resolve_model_config",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待验证：服务器路径未读；本地 CRLF 副本 78211573… 不等于服务器字节",
   "stage_needed": "S",
   "value": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml",
    "sha256": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b"
   }
  },
  "use_cache": {
   "affects_tests": [
    "test_shuffle_trace_real_base_dataset_line_528"
   ],
   "read_by": "base_dataset.py 第 52 行",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #12",
   "stage_needed": "S",
   "value": true
  },
  "verification_roots": {
   "affects_tests": [
    "test_revoked_parent_refuses_resume"
   ],
   "read_by": "entry_verification.load_records",
   "required_in_modes": [
    "resume"
   ],
   "source": "23:36：核验记录的读取根显式绑定；空表 = 尚无记录",
   "stage_needed": "S",
   "value": "__PENDING_DECISION__"
  },
  "write_domain": {
   "affects_tests": [
    "test_output_outside_write_domain_rejected"
   ],
   "read_by": "train_entry（output_dir 须在其内）",
   "required_in_modes": [
    "train",
    "resume",
    "segment",
    "test"
   ],
   "source": "待裁定：CONFIG_DECISIONS_PENDING #1",
   "stage_needed": "S",
   "value": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"
  }
 },
 "notice": "Generated by the approved rule for one formal run: approves nothing beyond its application; a resume needs its own.",
 "runtime_unverified": {
  "interpreter_path": "待验证：CL92 L5 观测 …/envs/unitraj_cu128/bin/python 3.10.22，实际启动方式由 T1 核",
  "landlock_abi": "服务器 Landlock ABI 4，来源为 10/30 两次运行时探测（CL87_REPORT.md 第 234、268 行；cl88_1_c2r_tools\\evidence\\polls\\poll_001.json）；服务器重启或更换内核后须重测",
  "lightning_version": "待验证：CL92 L12 元数据读到 pytorch-lightning 2.6.6，不等于实际导入版本",
  "precision_resolution": "待验证：只显式取值并登记解析结果，不推断 None 解析成什么；解析链证据由 T0 读取",
  "save_restore_interface": "待验证：部分文件只有 SHA，真实行为由 T2、T5 核"
 },
 "schema": "cl94-run-config-v2",
 "status": "CL99_FORMAL_RUN_CONFIG"
}
```

#### B11. `cl107_formal_v3/CONFIG_DIFF_v2_TO_v3.json` (full text, SHA-256 d2607af4d1d56ebb1385f679b23dd7934e894cbf063d7fd8517409e3b2bfdf44)

```json
{
 "differs": [
  {
   "path": "application.decisions.load_num_workers",
   "reason": "B.1: decisions.load_num_workers 2 -> 4",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "application.runs[0].controlled_stop.control_path",
   "reason": "B.1: run identity, paths, workers",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/control/formal-s20261006-main.stop_request.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json"
  },
  {
   "path": "application.runs[0].load_num_workers",
   "reason": "B.1: run identity, paths, workers",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "application.runs[0].output_dir",
   "reason": "B.1: run identity, paths, workers",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal/formal-s20261006-main",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3"
  },
  {
   "path": "application.runs[0].run_identity",
   "reason": "B.1: run identity, paths, workers",
   "v2": "formal-s20261006-main",
   "v3": "formal-s20261006-v3"
  },
  {
   "path": "config.controlled_stop.control_path",
   "reason": "B.1: new run identity and output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/control/formal-s20261006-main.stop_request.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json"
  },
  {
   "path": "config.exp_name",
   "reason": "B.2 ruling: exp_name cl107-formal-v3-s20261006",
   "v2": "cl99-formal-s20261006",
   "v3": "cl107-formal-v3-s20261006"
  },
  {
   "path": "config.formal_run_application.path",
   "reason": "B.1: derived from the new deploy dir",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/frozen/formal_application.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/formal_application.json"
  },
  {
   "path": "config.formal_run_application.sha256",
   "reason": "B.1: derived SHA of the changed application",
   "v2": "4e3e74bf7d75dcca5faa9d524a9d9d3c1667bb9807eef5568938e941e65a6971",
   "v3": "739f46815d9b103d9957c7176c96667e7c5e588a757b8aa0453338fbb7f18246"
  },
  {
   "path": "config.frozen_h_manifest.path",
   "reason": "B.1: derived from the new deploy dir",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/frozen/frozen_h_manifest.jsonl",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl"
  },
  {
   "path": "config.frozen_root_record.path",
   "reason": "B.1: derived from the new deploy dir",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/frozen/frozen_roots.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/frozen_roots.json"
  },
  {
   "path": "config.load_num_workers",
   "reason": "B.1: workers 2 -> 4 (user 11-07 10:16)",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "config.output_dir",
   "reason": "B.1: new run identity and output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal/formal-s20261006-main",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3"
  },
  {
   "path": "config.run_identity",
   "reason": "B.1: new run identity and output paths",
   "v2": "formal-s20261006-main",
   "v3": "formal-s20261006-v3"
  },
  {
   "path": "config.train_roots[0].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486",
   "v3": "80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6"
  },
  {
   "path": "config.train_roots[0].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full"
  },
  {
   "path": "config.train_roots[0].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0001-autobot-full/h5",
   "v3": "data/train-s02-batch-0001-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[10].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3",
   "v3": "1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31"
  },
  {
   "path": "config.train_roots[10].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full"
  },
  {
   "path": "config.train_roots[10].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0011-autobot-full/h5",
   "v3": "data/train-s02-batch-0011-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[11].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335",
   "v3": "9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46"
  },
  {
   "path": "config.train_roots[11].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full"
  },
  {
   "path": "config.train_roots[11].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0012-autobot-full/h5",
   "v3": "data/train-s02-batch-0012-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[12].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08",
   "v3": "d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd"
  },
  {
   "path": "config.train_roots[12].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full"
  },
  {
   "path": "config.train_roots[12].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0013-autobot-full/h5",
   "v3": "data/train-s02-batch-0013-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[13].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699",
   "v3": "2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49"
  },
  {
   "path": "config.train_roots[13].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full"
  },
  {
   "path": "config.train_roots[13].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0014-autobot-full/h5",
   "v3": "data/train-s02-batch-0014-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[14].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426",
   "v3": "7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc"
  },
  {
   "path": "config.train_roots[14].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full"
  },
  {
   "path": "config.train_roots[14].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0015-autobot-full/h5",
   "v3": "data/train-s02-batch-0015-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[15].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d",
   "v3": "02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e"
  },
  {
   "path": "config.train_roots[15].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full"
  },
  {
   "path": "config.train_roots[15].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0016-autobot-full/h5",
   "v3": "data/train-s02-batch-0016-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[16].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b",
   "v3": "c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13"
  },
  {
   "path": "config.train_roots[16].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full"
  },
  {
   "path": "config.train_roots[16].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0017-autobot-full/h5",
   "v3": "data/train-s02-batch-0017-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[17].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d",
   "v3": "6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0"
  },
  {
   "path": "config.train_roots[17].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full"
  },
  {
   "path": "config.train_roots[17].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0018-autobot-full/h5",
   "v3": "data/train-s02-batch-0018-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[18].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c",
   "v3": "98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50"
  },
  {
   "path": "config.train_roots[18].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full"
  },
  {
   "path": "config.train_roots[18].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0019-autobot-full/h5",
   "v3": "data/train-s02-batch-0019-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[19].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37",
   "v3": "4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544"
  },
  {
   "path": "config.train_roots[19].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full"
  },
  {
   "path": "config.train_roots[19].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0020-autobot-full/h5",
   "v3": "data/train-s02-batch-0020-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[1].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947",
   "v3": "72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae"
  },
  {
   "path": "config.train_roots[1].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full"
  },
  {
   "path": "config.train_roots[1].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0002-autobot-full/h5",
   "v3": "data/train-s02-batch-0002-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[2].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf",
   "v3": "2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5"
  },
  {
   "path": "config.train_roots[2].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2"
  },
  {
   "path": "config.train_roots[2].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0003-autobot-full-r2/h5",
   "v3": "data/train-s02-batch-0003-autobot-full-r2/h5_trainorder"
  },
  {
   "path": "config.train_roots[3].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8",
   "v3": "012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e"
  },
  {
   "path": "config.train_roots[3].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full"
  },
  {
   "path": "config.train_roots[3].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0004-autobot-full/h5",
   "v3": "data/train-s02-batch-0004-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[4].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d",
   "v3": "ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643"
  },
  {
   "path": "config.train_roots[4].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full"
  },
  {
   "path": "config.train_roots[4].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0005-autobot-full/h5",
   "v3": "data/train-s02-batch-0005-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[5].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f",
   "v3": "ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468"
  },
  {
   "path": "config.train_roots[5].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2"
  },
  {
   "path": "config.train_roots[5].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0006-autobot-full-r2/h5",
   "v3": "data/train-s02-batch-0006-autobot-full-r2/h5_trainorder"
  },
  {
   "path": "config.train_roots[6].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd",
   "v3": "c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af"
  },
  {
   "path": "config.train_roots[6].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full"
  },
  {
   "path": "config.train_roots[6].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0007-autobot-full/h5",
   "v3": "data/train-s02-batch-0007-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[7].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68",
   "v3": "2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22"
  },
  {
   "path": "config.train_roots[7].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full"
  },
  {
   "path": "config.train_roots[7].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0008-autobot-full/h5",
   "v3": "data/train-s02-batch-0008-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[8].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15",
   "v3": "285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e"
  },
  {
   "path": "config.train_roots[8].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full"
  },
  {
   "path": "config.train_roots[8].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0009-autobot-full/h5",
   "v3": "data/train-s02-batch-0009-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[9].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936",
   "v3": "f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129"
  },
  {
   "path": "config.train_roots[9].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full"
  },
  {
   "path": "config.train_roots[9].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0010-autobot-full/h5",
   "v3": "data/train-s02-batch-0010-autobot-full/h5_trainorder"
  },
  {
   "path": "config.write_domain",
   "reason": "B.1: new run identity and output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"
  },
  {
   "path": "payload.common.exp_name",
   "reason": "the same three as in the config",
   "v2": "cl99-formal-s20261006",
   "v3": "cl107-formal-v3-s20261006"
  },
  {
   "path": "payload.common.load_num_workers",
   "reason": "the same three as in the config",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "payload.common.write_domain",
   "reason": "the same three as in the config",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"
  },
  {
   "path": "payload.decisions.load_num_workers",
   "reason": "B.1: decisions.load_num_workers 2 -> 4",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "payload.deploy_dir",
   "reason": "B.1: new output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3"
  },
  {
   "path": "payload.runs[0].control_path",
   "reason": "B.1: run identity and its control path",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/control/formal-s20261006-main.stop_request.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json"
  },
  {
   "path": "payload.runs[0].id",
   "reason": "B.1: run identity and its control path",
   "v2": "formal-s20261006-main",
   "v3": "formal-s20261006-v3"
  },
  {
   "path": "payload.steps[0].id",
   "reason": "B.1: run identity",
   "v2": "formal-s20261006-main",
   "v3": "formal-s20261006-v3"
  },
  {
   "path": "payload.write_domain",
   "reason": "B.1: new output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"
  },
  {
   "path": "runner.APPROVAL_LINE",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "批准 CL v0.99：正式运行等卡脱离启动",
   "v3": "批准 CL107：正式运行 v3 等卡脱离启动"
  },
  {
   "path": "runner.BINDINGS[1].path",
   "reason": "B.2 a: the roots table path and SHA",
   "v2": "cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json",
   "v3": "cl107_formal_v3/T8_ROOTS_V3.json"
  },
  {
   "path": "runner.BINDINGS[1].sha256",
   "reason": "B.2 a: the roots table path and SHA",
   "v2": "8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67",
   "v3": "243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25"
  },
  {
   "path": "runner.CONTROL_PATH",
   "reason": "derived from the run identity and deploy dir",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/control/formal-s20261006-main.stop_request.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json"
  },
  {
   "path": "runner.DECISIONS.load_num_workers",
   "reason": "B.1: decisions.load_num_workers 2 -> 4",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "runner.EXPECTED_STDIN_SHA",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "91fcfb1f49a43fe131254f76ae60b9abf6760385acbde95c712401e3384cfdbd",
   "v3": "726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf"
  },
  {
   "path": "runner.EXP_NAME",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "cl99-formal-s20261006",
   "v3": "cl107-formal-v3-s20261006"
  },
  {
   "path": "runner.PATHS.deploy_dir",
   "reason": "B.1: new output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3"
  },
  {
   "path": "runner.PATHS.write_domain",
   "reason": "B.1: new output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"
  },
  {
   "path": "runner.ROOTS_REL",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json",
   "v3": "cl107_formal_v3/T8_ROOTS_V3.json"
  },
  {
   "path": "runner.ROOTS_SHA",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67",
   "v3": "243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25"
  },
  {
   "path": "runner.RUN_ID",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "formal-s20261006-main",
   "v3": "formal-s20261006-v3"
  }
 ],
 "frozen_sha_note": "frozen_h_manifest / frozen_root_record SHAs are generated at the start (a4); they will differ from v2 because rows carry the new artifact_sha256 and the record the new file_list SHAs and basis",
 "notice": "made by each runner's own rule; v3 is a draft and not freezable while roots are 待填 or the addendum is unsigned",
 "outside_allowed": [],
 "reproduction_check": {
  "v2_application_text_a4": "4e3e74bf7d75dcca5faa9d524a9d9d3c1667bb9807eef5568938e941e65a6971",
  "v2_formal_application_sha256": "4e3e74bf7d75dcca5faa9d524a9d9d3c1667bb9807eef5568938e941e65a6971",
  "v2_job_payload_sha256": "847e810e462870c06cabdd811b4337bffe6a1883fb849de03c611b373916d35f",
  "v2_job_payload_text_a4": "847e810e462870c06cabdd811b4337bffe6a1883fb849de03c611b373916d35f",
  "v2_reproduced": true
 },
 "roots_table": {
  "differs": [
   {
    "field": "acceptance_state",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "ACCEPTED",
    "v3": "COMMITTED"
   },
   {
    "field": "artifact_sha256",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486",
    "v3": "80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6"
   },
   {
    "field": "basis",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json",
     "sha256": "2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "acceptance record, PASS",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "registered in the local ledger",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "29deab0ecae6e287a7e755a36b2402a776f9f59d2df618e2651dc6ad4d13cfdd",
    "v3": "afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861"
   },
   {
    "field": "file_list_sha_label",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full"
   },
   {
    "field": "ledger_state",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "CLOSED_RESIDUAL",
    "v3": "COMMITTED"
   },
   {
    "field": "repack",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 10756526080,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/544f182b50202aef_train-s02-batch-0001-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0001-autobot-full.json",
       "sha256": "37af0fd9b1f389357380bab74bfaa8fed4de8c35afafaf6c79b094a3d52f1287"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/5e7668b89a8ae54a_train-s02-batch-0001-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0001-autobot-full.jsonl",
       "sha256": "3449f7b6b83bce1812eadc44d5618db0771731b8f496706093669ccdb328cfbf"
      }
     },
     "ledger_artifact_id": "38c461be8f734afea03d5d11f7b188cf"
    }
   },
   {
    "field": "token",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "675f6a5dba724b13a7c382cb01884083",
    "v3": "2ac9008374584d85a472e2d6ac06e1a3"
   },
   {
    "field": "train_data_path",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "data/train-s02-batch-0001-autobot-full/h5",
    "v3": "data/train-s02-batch-0001-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947",
    "v3": "72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae"
   },
   {
    "field": "basis",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json",
     "sha256": "c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "330bfde26dee68a703bd873d3e5bc59c5f0eb802fa564542f23cea2741021a3e",
    "v3": "ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95"
   },
   {
    "field": "file_list_sha_label",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full"
   },
   {
    "field": "repack",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 25432616960,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/61416f7b99a2dde0_train-s02-batch-0002-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0002-autobot-full.json",
       "sha256": "62bf401bbc6e987f8f31c9674e1ff4516d4f9f7ecf17bdd1b794144b72da1bb2"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/aacb9c61f3231e41_train-s02-batch-0002-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0002-autobot-full.jsonl",
       "sha256": "832e09f6ab863a54aaf7e982408c8026de81701070ae4241d023b06ed5335ab9"
      }
     },
     "ledger_artifact_id": "e724ea167c754cfaaf360b8f39f43d77"
    }
   },
   {
    "field": "token",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "5e3dbde305b14ebca3652c817aadcb1c",
    "v3": "99af2a7d3dd0466b987a275402adbece"
   },
   {
    "field": "train_data_path",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "data/train-s02-batch-0002-autobot-full/h5",
    "v3": "data/train-s02-batch-0002-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf",
    "v3": "2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5"
   },
   {
    "field": "basis",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "1e9216e1487c7551180ddb7539a71a32d7e611b6ed4f504059b697e8c41ef725"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "76bf0bea0156d0f4fa9c857e07d325357c8ae7a17d34e6a5356c38d6089a2aee",
    "v3": "417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e"
   },
   {
    "field": "file_list_sha_label",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2"
   },
   {
    "field": "repack",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 25365155840,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c5aeb8140ed377d4_train-s02-batch-0003-autobot-full-r2.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0003-autobot-full-r2.json",
       "sha256": "534712d4d4e9524d971710411b4712ec5e8a0abff0c40923edf9149042dd9f5b"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e5c817b0cefd5290_train-s02-batch-0003-autobot-full-r2.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0003-autobot-full-r2.jsonl",
       "sha256": "d1a7e07ffd18bb8052e4f2abc7945a9b2c470a81be6cf0faa4ac270e6a55961d"
      }
     },
     "ledger_artifact_id": "76472d646b864801bfa853daa8db5500"
    }
   },
   {
    "field": "token",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "0036955e581146be8aafd24fdc754831",
    "v3": "05a65dd4366943bca270137d321d240b"
   },
   {
    "field": "train_data_path",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "data/train-s02-batch-0003-autobot-full-r2/h5",
    "v3": "data/train-s02-batch-0003-autobot-full-r2/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8",
    "v3": "012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e"
   },
   {
    "field": "basis",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0004/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "6d53a70354c7d832ebf5d20e4b34c64fd96fdd3d490af7b0335b6b2e7c7249b8"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "74c39920fbc1aec37e3a8989761936429441b4d51774815399cebf5bdcec9f8e",
    "v3": "32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d"
   },
   {
    "field": "file_list_sha_label",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full"
   },
   {
    "field": "repack",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23117455360,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/1a05ac0bd280637a_train-s02-batch-0004-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0004-autobot-full.json",
       "sha256": "3e234dea4176e4f42beec87a59872a72ae81f8c304a8f4a45e81c4ffc4818020"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8ff066b12b326c52_train-s02-batch-0004-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0004-autobot-full.jsonl",
       "sha256": "af4896dd9bc4270ab0b3d2bd8b27b0487d07f600f795bfed7dce5c0088eba2dd"
      }
     },
     "ledger_artifact_id": "f78ba5584254467596347cc0cb9e8721"
    }
   },
   {
    "field": "token",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "f8a54212aa8648dfb508a644498c3ea8",
    "v3": "4ffcc40d9eb147b4a306641f88967b80"
   },
   {
    "field": "train_data_path",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "data/train-s02-batch-0004-autobot-full/h5",
    "v3": "data/train-s02-batch-0004-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d",
    "v3": "ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643"
   },
   {
    "field": "basis",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0005/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "1a7f76860482878b60eefd652e9c1b277e958869be30199df7e3c4d6e41fd2f4"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "0177b7dccd12524f5b4f99f9c12496bb6467b8152bda54b748d75ca6c997918e",
    "v3": "4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58"
   },
   {
    "field": "file_list_sha_label",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full"
   },
   {
    "field": "repack",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23382786048,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c9fc6b98ecdc9e2c_train-s02-batch-0005-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0005-autobot-full.json",
       "sha256": "183d63547db80ff12a77733beba961c6fc3d66892401d4e1171a3838eceb6276"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/38cae7d305f1fd2a_train-s02-batch-0005-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0005-autobot-full.jsonl",
       "sha256": "411dfd1f3efcadfb8d6b22bfefc22bc2569b8958d88eb5916102aeb19e116fd1"
      }
     },
     "ledger_artifact_id": "3d8f55eb9e9a4aee9ad30a8d732e4602"
    }
   },
   {
    "field": "token",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "302bfd89ec9e42c28bd9e2a0a7756247",
    "v3": "ec9311159bdb4c3aa9d18e42659ed1b8"
   },
   {
    "field": "train_data_path",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "data/train-s02-batch-0005-autobot-full/h5",
    "v3": "data/train-s02-batch-0005-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f",
    "v3": "ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468"
   },
   {
    "field": "basis",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json",
     "sha256": "a4e760c57cc72e6af5a6453a2051ac8078cb50e94ee48b09f82d646d2dbf9172"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "committed receipt in the supplement ledger",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "registered in the local ledger",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "3c817b6f746e3f7ae34afa7c9fe8706fbe4d676523fa1148e4c2409139af19b4",
    "v3": "d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980"
   },
   {
    "field": "file_list_sha_label",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2"
   },
   {
    "field": "repack",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 28371779584,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e6a29b6135e90b76_train-s02-batch-0006-autobot-full-r2.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0006-autobot-full-r2.json",
       "sha256": "782be089af50db49095074d7860002736acac80ffedf9d91652b2dde8ec843d3"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/25ece56d41cd3938_train-s02-batch-0006-autobot-full-r2.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0006-autobot-full-r2.jsonl",
       "sha256": "92fbe10f2637299f7f8329a3f3ccb9e3c49fbd1d9987fb374b71c78958d54312"
      }
     },
     "ledger_artifact_id": "a26b2c56a5ab43c78d2476b92514be99"
    }
   },
   {
    "field": "token",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "c8f9bda2e52743e59083faea2f10922b",
    "v3": "102dff4cc3c54804b47495b9b60324ef"
   },
   {
    "field": "train_data_path",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "data/train-s02-batch-0006-autobot-full-r2/h5",
    "v3": "data/train-s02-batch-0006-autobot-full-r2/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd",
    "v3": "c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af"
   },
   {
    "field": "basis",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json",
     "sha256": "2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "committed receipt in the supplement ledger",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "registered in the local ledger",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354",
    "v3": "de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770"
   },
   {
    "field": "file_list_sha_label",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full"
   },
   {
    "field": "repack",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 25958170624,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/93b57b5e4a8b1686_train-s02-batch-0007-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0007-autobot-full.json",
       "sha256": "1ba0ae663f34b368ea9ff52f6b6b398f0c753c3ac9c924cd336140bac29d8475"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/4d4e9fd00f10aa07_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_pilot_s01/job/rows.jsonl",
       "sha256": "4eb77973f37f0669bb28d3dffac81a92329d716c56e5efdd52933c37b85cc3c2"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/dc0fbae2f89b23ab_train-s02-batch-0007-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0007-autobot-full.jsonl",
       "sha256": "a2fa9b5b76d8e812941288e7bbb2e37c598caf0a373dea62d50af57ca7a988d8"
      }
     },
     "ledger_artifact_id": "507669f9926d45b5b1c224bbf33d6279"
    }
   },
   {
    "field": "token",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "12840f22610844b9badbc95aaf087d91",
    "v3": "922b677799dc4b92990259b9e6ba3d90"
   },
   {
    "field": "train_data_path",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "data/train-s02-batch-0007-autobot-full/h5",
    "v3": "data/train-s02-batch-0007-autobot-full/h5_trainorder"
   },
   {
    "field": "acceptance_state",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "ACCEPTED",
    "v3": "COMMITTED"
   },
   {
    "field": "artifact_sha256",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68",
    "v3": "2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22"
   },
   {
    "field": "basis",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json",
     "sha256": "e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "acceptance record, PASS",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "registered in the local ledger",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "8fd43d5523e986687188b2a57f837668a7b0e2687e387a5174dba4c250b49ace",
    "v3": "844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3"
   },
   {
    "field": "file_list_sha_label",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full"
   },
   {
    "field": "ledger_state",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "CLOSED_RESIDUAL",
    "v3": "COMMITTED"
   },
   {
    "field": "repack",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 22905294848,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e760b516b2a2d288_train-s02-batch-0008-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0008-autobot-full.json",
       "sha256": "75394c193a942e4535fdbc3f7197d0dfa1753df7dbd75bdda6d8fda9eed24b73"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ba7619e5f2fc6148_train-s02-batch-0008-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0008-autobot-full.jsonl",
       "sha256": "a072b95447426921a5b440f9b4d5cab72bb4116b14676bd7f7275a8febf0ddae"
      }
     },
     "ledger_artifact_id": "68bd31e30de34eed8d801648f2bb77fb"
    }
   },
   {
    "field": "token",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "b7e7505aaaf54087aa1aa77c625496bf",
    "v3": "0568e34dccc444a6bde9912c217fd33e"
   },
   {
    "field": "train_data_path",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "data/train-s02-batch-0008-autobot-full/h5",
    "v3": "data/train-s02-batch-0008-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15",
    "v3": "285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e"
   },
   {
    "field": "basis",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "6e573e21e984e525a9a123c819822dc6ed2f51bd77fb3529272f5182e0d769f3",
    "v3": "2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f"
   },
   {
    "field": "file_list_sha_label",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full"
   },
   {
    "field": "repack",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 24198602752,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/527c892d7d96a40f_train-s02-batch-0009-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0009-autobot-full.json",
       "sha256": "5caa779f2a1aeb54d8e842e9490c6ce1b0e2cd3fc54e125ead1bc536e817b33a"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ca766b113e48f52c_train-s02-batch-0009-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0009-autobot-full.jsonl",
       "sha256": "342123ca54e4a6f9eaf3eafa062a6417d81c5691b74c7cee39ce184380a83639"
      }
     },
     "ledger_artifact_id": "a52a069a4d264ab08936d9b42139603a"
    }
   },
   {
    "field": "token",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "042bb61d2fa040a5b80f414a3c616fe0",
    "v3": "ceea42b74c474fcd8fa86a00e62bef1e"
   },
   {
    "field": "train_data_path",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "data/train-s02-batch-0009-autobot-full/h5",
    "v3": "data/train-s02-batch-0009-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936",
    "v3": "f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129"
   },
   {
    "field": "basis",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "30ea4b5258cff99a3cc05b9e08f3201c914ae18275008b9cb9bee9d39d23ecbd",
    "v3": "2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785"
   },
   {
    "field": "file_list_sha_label",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full"
   },
   {
    "field": "repack",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23990845440,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f29cb0ab473006d2_train-s02-batch-0010-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0010-autobot-full.json",
       "sha256": "db53c700617b0949f3144ced272658bfef0663a47aab45dd1c5d073d5de45729"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f0b0dca1c0c0098e_train-s02-batch-0010-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0010-autobot-full.jsonl",
       "sha256": "46c6e31ec9039e1be8281d20d9eccb39a854f0c51f81cf544bde9aa038a2abed"
      }
     },
     "ledger_artifact_id": "68c469d8f2584f8496f27355c1b34e2f"
    }
   },
   {
    "field": "token",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "e64828b75550468bb093560428bddd9b",
    "v3": "e1b8c335cb0c4eea9c236b5cb1dae3e8"
   },
   {
    "field": "train_data_path",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "data/train-s02-batch-0010-autobot-full/h5",
    "v3": "data/train-s02-batch-0010-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3",
    "v3": "1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31"
   },
   {
    "field": "basis",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "ddac7e43fb828efc67a716b7a49272c1b84416a8b15318825bcf9d2c4572f9cd",
    "v3": "1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97"
   },
   {
    "field": "file_list_sha_label",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full"
   },
   {
    "field": "repack",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23800254464,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c73d51f36333cc85_train-s02-batch-0011-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0011-autobot-full.json",
       "sha256": "125d56fe849fc079e1b9ca8c05b048911f268b268d35e529d81e80c554aa34bd"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e0266450d82a41c9_train-s02-batch-0011-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0011-autobot-full.jsonl",
       "sha256": "2de5e072bcb8a69cd0318e0bdbc32896184ced3828657a8ee0ee1f74ca2bbdb6"
      }
     },
     "ledger_artifact_id": "6ed040b806114cf58acbea01901bdf3e"
    }
   },
   {
    "field": "token",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "808f2a5cd6414e3e9007564e1751554d",
    "v3": "73b4be0e354443558009e67852d61d80"
   },
   {
    "field": "train_data_path",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "data/train-s02-batch-0011-autobot-full/h5",
    "v3": "data/train-s02-batch-0011-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335",
    "v3": "9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46"
   },
   {
    "field": "basis",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "33e36b57facf3e9011a36a89634dfb937b84423ea82646c05b046057ec2bdf95",
    "v3": "b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c"
   },
   {
    "field": "file_list_sha_label",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full"
   },
   {
    "field": "repack",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23871201280,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/76c6d5198d346bac_train-s02-batch-0012-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0012-autobot-full.json",
       "sha256": "e0a29cc179b59896a8e1130bf4112fdeba22fc269b8ccfec28c2af304f4212c9"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/d9dab9ad65eb8ed6_train-s02-batch-0012-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0012-autobot-full.jsonl",
       "sha256": "4a8b4dab12076669b9033e8cb11d9571649252f7e2155df78e3c9bed91384044"
      }
     },
     "ledger_artifact_id": "88c563a23f6e42f3a78fe44a8af4c3c4"
    }
   },
   {
    "field": "token",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "c9111d2465f944c785809d2706cbd8f6",
    "v3": "cf89fa6c5cf043b7b61c3760b276975a"
   },
   {
    "field": "train_data_path",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "data/train-s02-batch-0012-autobot-full/h5",
    "v3": "data/train-s02-batch-0012-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08",
    "v3": "d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd"
   },
   {
    "field": "basis",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "c36c94281245abaf0c72dc9eefedfa2355707fc33ac7e74847fe6ebf1a58c927",
    "v3": "89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8"
   },
   {
    "field": "file_list_sha_label",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full"
   },
   {
    "field": "repack",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23149350912,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/78e6dc1eae202474_train-s02-batch-0013-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0013-autobot-full.json",
       "sha256": "4f86092aa3482a68d3f1efa0a380c0f4cbde9a34c045ed2f3e539802c04b3f43"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/3479b7f81d47591c_train-s02-batch-0013-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0013-autobot-full.jsonl",
       "sha256": "261197c2ccb4a0f545712bc540f2c31a1b5fb0bc5364ee52643b1ffa250dce33"
      }
     },
     "ledger_artifact_id": "15eb1d56c350496bb48cefcbe5d74436"
    }
   },
   {
    "field": "token",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "af531d2c53d34bc090a8ff281031c1a0",
    "v3": "da1e0d18ea724ded83f462f0f488ee23"
   },
   {
    "field": "train_data_path",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "data/train-s02-batch-0013-autobot-full/h5",
    "v3": "data/train-s02-batch-0013-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699",
    "v3": "2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49"
   },
   {
    "field": "basis",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "0e615704cd1c46a7f88f726aaf849077628577fa6cefed93e37fe7f82ea56dd8",
    "v3": "a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb"
   },
   {
    "field": "file_list_sha_label",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full"
   },
   {
    "field": "repack",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 24158142464,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/b2a110504df5afdc_train-s02-batch-0014-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0014-autobot-full.json",
       "sha256": "e1e5fac82aa5be5d2375b1429dbb59c4b79aae9da2e0e9291a9d72951bb774a8"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/5a59d227c182b160_train-s02-batch-0014-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0014-autobot-full.jsonl",
       "sha256": "aae12d13da420093dc038b3535de4566365f8ddaff3c763944f0c6c438ecf9be"
      }
     },
     "ledger_artifact_id": "7d6def9bb77f452394a4ecef092a030b"
    }
   },
   {
    "field": "token",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "54d0f2e6740742678c759182d164d76e",
    "v3": "708252d39eb143eeb6eae5ba54b477cb"
   },
   {
    "field": "train_data_path",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "data/train-s02-batch-0014-autobot-full/h5",
    "v3": "data/train-s02-batch-0014-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426",
    "v3": "7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc"
   },
   {
    "field": "basis",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "b9485ff81d8224a08dea2db65545391fc471918d927f5cc0dd6c936432d55e01",
    "v3": "6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc"
   },
   {
    "field": "file_list_sha_label",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full"
   },
   {
    "field": "repack",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 29847076864,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/e5229adef56effd1_train-s02-batch-0015-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0015-autobot-full.json",
       "sha256": "9205caafdd8b36f159b17f080544d646bfbe5256b3d0eaa8280e6c5f17500aa7"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/443049e66a8936ca_train-s02-batch-0015-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0015-autobot-full.jsonl",
       "sha256": "bb6ff521ecc84480b1a089ade10c283c03c35ed3f3e5fc6dcaa620d4a192532a"
      }
     },
     "ledger_artifact_id": "c186858950a84941a37e0c6257091dbe"
    }
   },
   {
    "field": "token",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "49b59e15c8c5428a885ce9fec6f75fe4",
    "v3": "451f232756eb4769a7cdbc246183fa0b"
   },
   {
    "field": "train_data_path",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "data/train-s02-batch-0015-autobot-full/h5",
    "v3": "data/train-s02-batch-0015-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d",
    "v3": "02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e"
   },
   {
    "field": "basis",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "3e9a3d41df876dfd80a1e81d1a912dbb3668f24a6808e6b7a99491ad54912947",
    "v3": "fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994"
   },
   {
    "field": "file_list_sha_label",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full"
   },
   {
    "field": "repack",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 21455101952,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/22fc0f3718a4577b_train-s02-batch-0016-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0016-autobot-full.json",
       "sha256": "a0b641753dbb9f86c8814ca53f85959f320e82ee9f9b1526c641a2ddec2921ba"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/826b685d3c2dc133_train-s02-batch-0016-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0016-autobot-full.jsonl",
       "sha256": "d344752c1cfcac3ac05443d1a4f467a2a1d37b3d073a519ed2de65d67d20d81d"
      }
     },
     "ledger_artifact_id": "5dde4ce7d41f4b0fbb1839c3f1a98ceb"
    }
   },
   {
    "field": "token",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "644dd476104d4a52989b7910de3391cd",
    "v3": "8ced0c5c3c6f4754a07a76da4658baf5"
   },
   {
    "field": "train_data_path",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "data/train-s02-batch-0016-autobot-full/h5",
    "v3": "data/train-s02-batch-0016-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b",
    "v3": "c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13"
   },
   {
    "field": "basis",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "e2b60303b9d5957a2ffe6d84d4ac07ad026dd4ba84a43c5af9d82f52bd4321c9",
    "v3": "1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c"
   },
   {
    "field": "file_list_sha_label",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full"
   },
   {
    "field": "repack",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 29031796736,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/979697fee6117bdd_train-s02-batch-0017-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0017-autobot-full.json",
       "sha256": "006f32d8ceb687efb1f7977b5a416d114da7f19f4c067eb4d64f90ebbc341979"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "2e4d5141261b3fc9e8b2989c432edc14c340523b9a4912585b0ecdf3ae348c05"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/f01cc27c93f3997c_train-s02-batch-0017-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0017-autobot-full.jsonl",
       "sha256": "a20e519cc8c9b2fdbccbb1f8d4d23cb5734172ab34c59d8eaf4352286ad7e3a2"
      }
     },
     "ledger_artifact_id": "fca064ec80f442bc81104b62acc242f2"
    }
   },
   {
    "field": "token",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "3c48bef48ff145f2945d556939ef674b",
    "v3": "39fce0e7faea487fb90a38eea971dd2a"
   },
   {
    "field": "train_data_path",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "data/train-s02-batch-0017-autobot-full/h5",
    "v3": "data/train-s02-batch-0017-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d",
    "v3": "6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0"
   },
   {
    "field": "basis",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "cd1b1f96b6b2a24f7dcd5700459e1e7f876c4f641a39fe47d78a578ebca4d8f6",
    "v3": "548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469"
   },
   {
    "field": "file_list_sha_label",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full"
   },
   {
    "field": "repack",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 25748590592,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/2f524ce73bdd45f7_train-s02-batch-0018-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0018-autobot-full.json",
       "sha256": "f53ebc6ce6460705562e3c33a51c6dc301dafb2857d4081fa97beb018554fb29"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "2e4d5141261b3fc9e8b2989c432edc14c340523b9a4912585b0ecdf3ae348c05"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/fc97a7a43f7b6297_train-s02-batch-0018-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0018-autobot-full.jsonl",
       "sha256": "08760c4c800fc166a6ff3797bba62c4ea3257a5e06933426cdec0e3df0261d77"
      }
     },
     "ledger_artifact_id": "c7526d067fbe4c21962fc57ecb061e04"
    }
   },
   {
    "field": "token",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "f1f06e51df35423592590990c87e6a79",
    "v3": "b9d20b25fab8427db55c908ec35764f7"
   },
   {
    "field": "train_data_path",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "data/train-s02-batch-0018-autobot-full/h5",
    "v3": "data/train-s02-batch-0018-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c",
    "v3": "98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50"
   },
   {
    "field": "basis",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "c73c499aef5304ec0a34e3fd671fdbd95e3fc9aa0e845a4453a613b1d7b012b8",
    "v3": "d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8"
   },
   {
    "field": "file_list_sha_label",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full"
   },
   {
    "field": "repack",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 25360031744,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/f4bc6522a6685ad8_train-s02-batch-0019-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0019-autobot-full.json",
       "sha256": "a59884788535e8a5c9f454d7ae53f0e4613aa7e6ebc9a1fcd655ef288a0d5457"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/629adefbc12f6d29_train-s02-batch-0019-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0019-autobot-full.jsonl",
       "sha256": "40f1e0782f4ce6c52b603059d697cae6acd62c0951744f55be98f6e209c58af7"
      }
     },
     "ledger_artifact_id": "6f6f3907f90b4f8f9ade0d84661f3f4a"
    }
   },
   {
    "field": "token",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "4f3adddcd188461c85d48e6cb183c63a",
    "v3": "1476bcbaa311449b8d349f057e9e8d35"
   },
   {
    "field": "train_data_path",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "data/train-s02-batch-0019-autobot-full/h5",
    "v3": "data/train-s02-batch-0019-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37",
    "v3": "4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544"
   },
   {
    "field": "basis",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    }
   },
   {
    "field": "basis_kind",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "9f6414405cb9c23905b10b3951421c3042e021cdc45a49164d0e11fb6ec437ee",
    "v3": "03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52"
   },
   {
    "field": "file_list_sha_label",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full"
   },
   {
    "field": "repack",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 21454852096,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/84be2510357ba6d7_train-s02-batch-0020-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0020-autobot-full.json",
       "sha256": "bf741b9b2c3d2dcbcfaeb77697cb6f0c06ae354cb09f0619590e8788cfba617d"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/49e257abc30273f3_train-s02-batch-0020-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0020-autobot-full.jsonl",
       "sha256": "209f759e495c83287989d6012f24acd0361bb067740eca7940c5c5cc047fc68f"
      }
     },
     "ledger_artifact_id": "e7b74c46fd2f421cbe702cc076d1cc9d"
    }
   },
   {
    "field": "token",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "015b0a94d77f4d8ba169ef0a00304ff1",
    "v3": "6d877bfd093f47759db94ebbde3fb2a9"
   },
   {
    "field": "train_data_path",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "data/train-s02-batch-0020-autobot-full/h5",
    "v3": "data/train-s02-batch-0020-autobot-full/h5_trainorder"
   }
  ],
  "fields_outside_the_ruled_list": [],
  "note": "token and ledger_state follow the new root (remote_formal_start.py:238-241 checks them against the live ledger with the new h5_dir); confirmed by the 2026-11-07 pair ruling; acceptance_state COMMITTED for all 20 (run_t8.py:191 unchanged)",
  "v2": {
   "path": "cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json",
   "sha256": "8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67"
  },
  "v3": {
   "path": "cl107_formal_v3/T8_ROOTS_V3.json",
   "sha256": "243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25"
  }
 },
 "same_count": 458,
 "same_paths": [
  "application.decisions.formal_stage_cap_bytes",
  "application.decisions.gpu_allocator_limit_mib",
  "application.decisions.memory_constraint_f8_3",
  "application.decisions.others_on_card_policy",
  "application.decisions.run_wait_s",
  "application.formal_stage_cap_bytes",
  "application.preregistered_recovery_reasons",
  "application.runs[0].budget_failure_retention_reserve_bytes",
  "application.runs[0].budget_log_reserve_bytes",
  "application.runs[0].budget_recovery_copy_reserve_bytes",
  "application.runs[0].budget_reservation_bytes",
  "application.runs[0].budget_save_hard_limit_bytes",
  "application.runs[0].budget_verification_reserve_bytes",
  "application.runs[0].devices",
  "application.runs[0].gpu_allocator_limit_mib",
  "application.runs[0].seed",
  "application.schema",
  "application.stage_name",
  "config.accelerator",
  "config.accumulate_grad_batches",
  "config.approved_environment_exceptions[0].kind",
  "config.approved_environment_exceptions[0].metadata_version",
  "config.approved_environment_exceptions[0].module",
  "config.approved_environment_exceptions[0].real_path",
  "config.approved_environment_exceptions[0].sha256",
  "config.approved_environment_exceptions[0].version_attribute",
  "config.approved_environment_exceptions[1].kind",
  "config.approved_environment_exceptions[1].metadata_version",
  "config.approved_environment_exceptions[1].module",
  "config.approved_environment_exceptions[1].real_path",
  "config.approved_environment_exceptions[1].sha256",
  "config.approved_environment_exceptions[1].version_attribute",
  "config.approved_environment_exceptions[2].kind",
  "config.approved_environment_exceptions[2].module",
  "config.approved_environment_exceptions[2].real_path",
  "config.approved_environment_exceptions[2].sha256",
  "config.approved_environment_exceptions[3].kind",
  "config.approved_environment_exceptions[3].metadata_version",
  "config.approved_environment_exceptions[3].module",
  "config.approved_environment_exceptions[3].real_path",
  "config.approved_environment_exceptions[3].sha256",
  "config.approved_environment_exceptions[3].version_attribute",
  "config.approved_environment_exceptions[4].kind",
  "config.approved_environment_exceptions[4].module",
  "config.approved_environment_exceptions[4].real_path",
  "config.approved_environment_exceptions[4].sha256",
  "config.approved_verification_rule_version",
  "config.bound_import_sha256.lightning_fabric/connector.py",
  "config.bound_import_sha256.lightning_fabric/plugins/io/torch_io.py",
  "config.bound_import_sha256.lightning_fabric/plugins/precision/precision.py",
  "config.bound_import_sha256.lightning_fabric/utilities/data.py",
  "config.bound_import_sha256.lightning_fabric/utilities/seed.py",
  "config.bound_import_sha256.pytorch_lightning/callbacks/model_checkpoint.py",
  "config.bound_import_sha256.pytorch_lightning/plugins/precision/precision.py",
  "config.bound_import_sha256.pytorch_lightning/strategies/single_device.py",
  "config.bound_import_sha256.pytorch_lightning/strategies/strategy.py",
  "config.bound_import_sha256.pytorch_lightning/trainer/connectors/accelerator_connector.py",
  "config.bound_import_sha256.pytorch_lightning/trainer/connectors/callback_connector.py",
  "config.bound_import_sha256.pytorch_lightning/trainer/connectors/checkpoint_connector.py",
  "config.bound_import_sha256.pytorch_lightning/utilities/data.py",
  "config.bound_import_sha256.torch/optim/adam.py",
  "config.bound_import_sha256.torch/optim/lr_scheduler.py",
  "config.bound_import_sha256.torch/serialization.py",
  "config.bound_import_sha256.torch/utils/data/distributed.py",
  "config.bound_import_sha256.torch/utils/data/sampler.py",
  "config.bound_source_sha256.unitraj/configs/config.yaml",
  "config.bound_source_sha256.unitraj/configs/method/autobot.yaml",
  "config.bound_source_sha256.unitraj/datasets/__init__.py",
  "config.bound_source_sha256.unitraj/datasets/autobot_dataset.py",
  "config.bound_source_sha256.unitraj/datasets/base_dataset.py",
  "config.bound_source_sha256.unitraj/datasets/common_utils.py",
  "config.bound_source_sha256.unitraj/datasets/types.py",
  "config.bound_source_sha256.unitraj/models/__init__.py",
  "config.bound_source_sha256.unitraj/models/autobot/__init__.py",
  "config.bound_source_sha256.unitraj/models/autobot/autobot.py",
  "config.bound_source_sha256.unitraj/models/base_model/__init__.py",
  "config.bound_source_sha256.unitraj/models/base_model/base_model.py",
  "config.bound_source_sha256.unitraj/train.py",
  "config.bound_source_sha256.unitraj/utils/__init__.py",
  "config.bound_source_sha256.unitraj/utils/utils.py",
  "config.bound_source_sha256.unitraj/utils/visualization.py",
  "config.budget_failure_retention_reserve_bytes",
  "config.budget_log_reserve_bytes",
  "config.budget_recovery_copy_reserve_bytes",
  "config.budget_reservation_bytes",
  "config.budget_save_hard_limit_bytes",
  "config.budget_verification_reserve_bytes",
  "config.cache_path",
  "config.checkpoint_monitor",
  "config.coverage_declared",
  "config.debug",
  "config.devices",
  "config.drop_last",
  "config.entry_code_sha256.entry_budget.py",
  "config.entry_code_sha256.entry_checkpoint.py",
  "config.entry_code_sha256.entry_config.py",
  "config.entry_code_sha256.entry_determinism.py",
  "config.entry_code_sha256.entry_env.py",
  "config.entry_code_sha256.entry_launcher.py",
  "config.entry_code_sha256.entry_ledger.py",
  "config.entry_code_sha256.entry_lr_adapter.py",
  "config.entry_code_sha256.entry_samples.py",
  "config.entry_code_sha256.entry_stop.py",
  "config.entry_code_sha256.entry_verification.py",
  "config.entry_code_sha256.lineage_check.py",
  "config.entry_code_sha256.train_entry.py",
  "config.first_seed_lineage_sha256",
  "config.float32_matmul_precision",
  "config.formal_stage_cap_bytes",
  "config.frozen_h_manifest.sha256",
  "config.frozen_root_record.sha256",
  "config.gpu_allocator_limit_mib",
  "config.interpreter_path",
  "config.learning_rate",
  "config.ledger_endpoint.kind",
  "config.ledger_endpoint.path",
  "config.logger",
  "config.lr_scale_with_batch",
  "config.max_epochs",
  "config.method_yaml.path",
  "config.method_yaml.sha256",
  "config.multistep_lr_adapter",
  "config.num_sanity_val_steps",
  "config.parent_roots",
  "config.precision",
  "config.preregistered_recovery_reasons",
  "config.profiler",
  "config.remove_outliers",
  "config.required_process_env.CUBLAS_WORKSPACE_CONFIG",
  "config.required_process_env.CUDA_DEVICE_ORDER",
  "config.required_process_env.CUDA_VISIBLE_DEVICES",
  "config.required_process_env.PYTHONHASHSEED",
  "config.run_phase",
  "config.seed",
  "config.seed_policy.first",
  "config.seed_policy.required_followups",
  "config.segment",
  "config.site_pth_bindings.files.__editable__.metadrive_simulator-0.4.3.pth",
  "config.site_pth_bindings.files.__editable__.scenarionet-0.0.1.pth",
  "config.site_pth_bindings.files._cuda_bindings_redirector.pth",
  "config.site_pth_bindings.files.distutils-precedence.pth",
  "config.site_pth_bindings.purelib",
  "config.stage_name",
  "config.stage_test_cap_bytes",
  "config.strategy",
  "config.test_application",
  "config.train_batch_size",
  "config.train_roots[0].h_count",
  "config.train_roots[0].max_data_num",
  "config.train_roots[0].root_id",
  "config.train_roots[0].starting_frame",
  "config.train_roots[10].h_count",
  "config.train_roots[10].max_data_num",
  "config.train_roots[10].root_id",
  "config.train_roots[10].starting_frame",
  "config.train_roots[11].h_count",
  "config.train_roots[11].max_data_num",
  "config.train_roots[11].root_id",
  "config.train_roots[11].starting_frame",
  "config.train_roots[12].h_count",
  "config.train_roots[12].max_data_num",
  "config.train_roots[12].root_id",
  "config.train_roots[12].starting_frame",
  "config.train_roots[13].h_count",
  "config.train_roots[13].max_data_num",
  "config.train_roots[13].root_id",
  "config.train_roots[13].starting_frame",
  "config.train_roots[14].h_count",
  "config.train_roots[14].max_data_num",
  "config.train_roots[14].root_id",
  "config.train_roots[14].starting_frame",
  "config.train_roots[15].h_count",
  "config.train_roots[15].max_data_num",
  "config.train_roots[15].root_id",
  "config.train_roots[15].starting_frame",
  "config.train_roots[16].h_count",
  "config.train_roots[16].max_data_num",
  "config.train_roots[16].root_id",
  "config.train_roots[16].starting_frame",
  "config.train_roots[17].h_count",
  "config.train_roots[17].max_data_num",
  "config.train_roots[17].root_id",
  "config.train_roots[17].starting_frame",
  "config.train_roots[18].h_count",
  "config.train_roots[18].max_data_num",
  "config.train_roots[18].root_id",
  "config.train_roots[18].starting_frame",
  "config.train_roots[19].h_count",
  "config.train_roots[19].max_data_num",
  "config.train_roots[19].root_id",
  "config.train_roots[19].starting_frame",
  "config.train_roots[1].h_count",
  "config.train_roots[1].max_data_num",
  "config.train_roots[1].root_id",
  "config.train_roots[1].starting_frame",
  "config.train_roots[2].h_count",
  "config.train_roots[2].max_data_num",
  "config.train_roots[2].root_id",
  "config.train_roots[2].starting_frame",
  "config.train_roots[3].h_count",
  "config.train_roots[3].max_data_num",
  "config.train_roots[3].root_id",
  "config.train_roots[3].starting_frame",
  "config.train_roots[4].h_count",
  "config.train_roots[4].max_data_num",
  "config.train_roots[4].root_id",
  "config.train_roots[4].starting_frame",
  "config.train_roots[5].h_count",
  "config.train_roots[5].max_data_num",
  "config.train_roots[5].root_id",
  "config.train_roots[5].starting_frame",
  "config.train_roots[6].h_count",
  "config.train_roots[6].max_data_num",
  "config.train_roots[6].root_id",
  "config.train_roots[6].starting_frame",
  "config.train_roots[7].h_count",
  "config.train_roots[7].max_data_num",
  "config.train_roots[7].root_id",
  "config.train_roots[7].starting_frame",
  "config.train_roots[8].h_count",
  "config.train_roots[8].max_data_num",
  "config.train_roots[8].root_id",
  "config.train_roots[8].starting_frame",
  "config.train_roots[9].h_count",
  "config.train_roots[9].max_data_num",
  "config.train_roots[9].root_id",
  "config.train_roots[9].starting_frame",
  "config.train_shuffle",
  "config.unitraj_root",
  "config.upstream_config_yaml.path",
  "config.upstream_config_yaml.sha256",
  "config.use_cache",
  "config.verification_roots",
  "payload.batch",
  "payload.caps.file_list",
  "payload.caps.other",
  "payload.caps.run_output",
  "payload.common.accumulate_grad_batches",
  "payload.common.approved_environment_exceptions[0].kind",
  "payload.common.approved_environment_exceptions[0].metadata_version",
  "payload.common.approved_environment_exceptions[0].module",
  "payload.common.approved_environment_exceptions[0].real_path",
  "payload.common.approved_environment_exceptions[0].sha256",
  "payload.common.approved_environment_exceptions[0].version_attribute",
  "payload.common.approved_environment_exceptions[1].kind",
  "payload.common.approved_environment_exceptions[1].metadata_version",
  "payload.common.approved_environment_exceptions[1].module",
  "payload.common.approved_environment_exceptions[1].real_path",
  "payload.common.approved_environment_exceptions[1].sha256",
  "payload.common.approved_environment_exceptions[1].version_attribute",
  "payload.common.approved_environment_exceptions[2].kind",
  "payload.common.approved_environment_exceptions[2].module",
  "payload.common.approved_environment_exceptions[2].real_path",
  "payload.common.approved_environment_exceptions[2].sha256",
  "payload.common.approved_environment_exceptions[3].kind",
  "payload.common.approved_environment_exceptions[3].metadata_version",
  "payload.common.approved_environment_exceptions[3].module",
  "payload.common.approved_environment_exceptions[3].real_path",
  "payload.common.approved_environment_exceptions[3].sha256",
  "payload.common.approved_environment_exceptions[3].version_attribute",
  "payload.common.approved_environment_exceptions[4].kind",
  "payload.common.approved_environment_exceptions[4].module",
  "payload.common.approved_environment_exceptions[4].real_path",
  "payload.common.approved_environment_exceptions[4].sha256",
  "payload.common.bound_import_sha256.lightning_fabric/connector.py",
  "payload.common.bound_import_sha256.lightning_fabric/plugins/io/torch_io.py",
  "payload.common.bound_import_sha256.lightning_fabric/plugins/precision/precision.py",
  "payload.common.bound_import_sha256.lightning_fabric/utilities/data.py",
  "payload.common.bound_import_sha256.lightning_fabric/utilities/seed.py",
  "payload.common.bound_import_sha256.pytorch_lightning/callbacks/model_checkpoint.py",
  "payload.common.bound_import_sha256.pytorch_lightning/plugins/precision/precision.py",
  "payload.common.bound_import_sha256.pytorch_lightning/strategies/single_device.py",
  "payload.common.bound_import_sha256.pytorch_lightning/strategies/strategy.py",
  "payload.common.bound_import_sha256.pytorch_lightning/trainer/connectors/accelerator_connector.py",
  "payload.common.bound_import_sha256.pytorch_lightning/trainer/connectors/callback_connector.py",
  "payload.common.bound_import_sha256.pytorch_lightning/trainer/connectors/checkpoint_connector.py",
  "payload.common.bound_import_sha256.pytorch_lightning/utilities/data.py",
  "payload.common.bound_import_sha256.torch/optim/adam.py",
  "payload.common.bound_import_sha256.torch/optim/lr_scheduler.py",
  "payload.common.bound_import_sha256.torch/serialization.py",
  "payload.common.bound_import_sha256.torch/utils/data/distributed.py",
  "payload.common.bound_import_sha256.torch/utils/data/sampler.py",
  "payload.common.bound_source_sha256.unitraj/configs/config.yaml",
  "payload.common.bound_source_sha256.unitraj/configs/method/autobot.yaml",
  "payload.common.bound_source_sha256.unitraj/datasets/__init__.py",
  "payload.common.bound_source_sha256.unitraj/datasets/autobot_dataset.py",
  "payload.common.bound_source_sha256.unitraj/datasets/base_dataset.py",
  "payload.common.bound_source_sha256.unitraj/datasets/common_utils.py",
  "payload.common.bound_source_sha256.unitraj/datasets/types.py",
  "payload.common.bound_source_sha256.unitraj/models/__init__.py",
  "payload.common.bound_source_sha256.unitraj/models/autobot/__init__.py",
  "payload.common.bound_source_sha256.unitraj/models/autobot/autobot.py",
  "payload.common.bound_source_sha256.unitraj/models/base_model/__init__.py",
  "payload.common.bound_source_sha256.unitraj/models/base_model/base_model.py",
  "payload.common.bound_source_sha256.unitraj/train.py",
  "payload.common.bound_source_sha256.unitraj/utils/__init__.py",
  "payload.common.bound_source_sha256.unitraj/utils/utils.py",
  "payload.common.bound_source_sha256.unitraj/utils/visualization.py",
  "payload.common.budget_failure_retention_reserve_bytes",
  "payload.common.budget_log_reserve_bytes",
  "payload.common.budget_recovery_copy_reserve_bytes",
  "payload.common.budget_save_hard_limit_bytes",
  "payload.common.budget_verification_reserve_bytes",
  "payload.common.cache_path",
  "payload.common.debug",
  "payload.common.drop_last",
  "payload.common.first_seed_lineage_sha256",
  "payload.common.float32_matmul_precision",
  "payload.common.formal_stage_cap_bytes",
  "payload.common.gpu_allocator_limit_mib",
  "payload.common.interpreter_path",
  "payload.common.learning_rate",
  "payload.common.ledger_endpoint.kind",
  "payload.common.ledger_endpoint.path",
  "payload.common.logger",
  "payload.common.lr_scale_with_batch",
  "payload.common.method_yaml.path",
  "payload.common.method_yaml.sha256",
  "payload.common.multistep_lr_adapter",
  "payload.common.precision",
  "payload.common.preregistered_recovery_reasons",
  "payload.common.profiler",
  "payload.common.run_phase",
  "payload.common.seed",
  "payload.common.site_pth_bindings.files.__editable__.metadrive_simulator-0.4.3.pth",
  "payload.common.site_pth_bindings.files.__editable__.scenarionet-0.0.1.pth",
  "payload.common.site_pth_bindings.files._cuda_bindings_redirector.pth",
  "payload.common.site_pth_bindings.files.distutils-precedence.pth",
  "payload.common.site_pth_bindings.purelib",
  "payload.common.strategy",
  "payload.common.train_shuffle",
  "payload.common.unitraj_root",
  "payload.common.upstream_config_yaml.path",
  "payload.common.upstream_config_yaml.sha256",
  "payload.common.use_cache",
  "payload.decisions.formal_stage_cap_bytes",
  "payload.decisions.gpu_allocator_limit_mib",
  "payload.decisions.memory_constraint_f8_3",
  "payload.decisions.others_on_card_policy",
  "payload.decisions.run_wait_s",
  "payload.entry_code_sha256.entry_budget.py",
  "payload.entry_code_sha256.entry_checkpoint.py",
  "payload.entry_code_sha256.entry_config.py",
  "payload.entry_code_sha256.entry_determinism.py",
  "payload.entry_code_sha256.entry_env.py",
  "payload.entry_code_sha256.entry_launcher.py",
  "payload.entry_code_sha256.entry_ledger.py",
  "payload.entry_code_sha256.entry_lr_adapter.py",
  "payload.entry_code_sha256.entry_samples.py",
  "payload.entry_code_sha256.entry_stop.py",
  "payload.entry_code_sha256.entry_verification.py",
  "payload.entry_code_sha256.lineage_check.py",
  "payload.entry_code_sha256.train_entry.py",
  "payload.gpu_target.bus_id",
  "payload.gpu_target.index",
  "payload.gpu_target.logical",
  "payload.gpu_target.name",
  "payload.gpu_target.order",
  "payload.gpu_target.proc_root",
  "payload.gpu_target.unattributed_mib",
  "payload.gpu_target.visible",
  "payload.interpreter",
  "payload.ledger.cap_bytes",
  "payload.ledger.fixed_overhead_bytes",
  "payload.ledger.socket",
  "payload.ledger.stage",
  "payload.mps_name",
  "payload.parent",
  "payload.rng_sources",
  "payload.runs[0].accelerator",
  "payload.runs[0].devices",
  "payload.runs[0].env.CUBLAS_WORKSPACE_CONFIG",
  "payload.runs[0].env.CUDA_DEVICE_ORDER",
  "payload.runs[0].env.CUDA_VISIBLE_DEVICES",
  "payload.runs[0].env.PYTHONHASHSEED",
  "payload.runs[0].mode",
  "payload.runs[0].reservation",
  "payload.samples",
  "payload.schema",
  "payload.steps[0].kind",
  "payload.target_epochs",
  "payload.wait.interval",
  "payload.wait.limit",
  "payload.wait.poll",
  "payload.wait.sample",
  "runner.BATCH",
  "runner.BINDINGS[0].path",
  "runner.BINDINGS[0].sha256",
  "runner.BINDINGS[2].path",
  "runner.BINDINGS[2].sha256",
  "runner.BINDINGS[3].path",
  "runner.BINDINGS[3].sha256",
  "runner.BINDINGS[4].path",
  "runner.BINDINGS[4].sha256",
  "runner.BINDINGS[5].path",
  "runner.BINDINGS[5].sha256",
  "runner.BINDINGS[6].path",
  "runner.BINDINGS[6].sha256",
  "runner.BINDINGS[7].path",
  "runner.BINDINGS[7].sha256",
  "runner.BINDINGS[8].path",
  "runner.BINDINGS[8].sha256",
  "runner.BINDINGS[9].path",
  "runner.BINDINGS[9].sha256",
  "runner.CAPS.file_list",
  "runner.CAPS.other",
  "runner.CAPS.run_output",
  "runner.DECISIONS.formal_stage_cap_bytes",
  "runner.DECISIONS.gpu_allocator_limit_mib",
  "runner.DECISIONS.memory_constraint_f8_3",
  "runner.DECISIONS.others_on_card_policy",
  "runner.DECISIONS.run_wait_s",
  "runner.GPU_ENV.CUBLAS_WORKSPACE_CONFIG",
  "runner.GPU_ENV.CUDA_DEVICE_ORDER",
  "runner.GPU_ENV.CUDA_VISIBLE_DEVICES",
  "runner.GPU_ENV.PYTHONHASHSEED",
  "runner.GPU_TARGET.bus_id",
  "runner.GPU_TARGET.index",
  "runner.GPU_TARGET.logical",
  "runner.GPU_TARGET.name",
  "runner.GPU_TARGET.order",
  "runner.GPU_TARGET.proc_root",
  "runner.GPU_TARGET.unattributed_mib",
  "runner.GPU_TARGET.visible",
  "runner.N_SAMPLES",
  "runner.PARENT",
  "runner.PATHS.cache_path",
  "runner.PATHS.interpreter",
  "runner.PATHS.project_root",
  "runner.PATHS.socket",
  "runner.PATHS.unitraj_root",
  "runner.RESERVATION",
  "runner.REV10_SHA.entry_budget.py",
  "runner.REV10_SHA.entry_checkpoint.py",
  "runner.REV10_SHA.entry_config.py",
  "runner.REV10_SHA.entry_determinism.py",
  "runner.REV10_SHA.entry_env.py",
  "runner.REV10_SHA.entry_launcher.py",
  "runner.REV10_SHA.entry_ledger.py",
  "runner.REV10_SHA.entry_lr_adapter.py",
  "runner.REV10_SHA.entry_samples.py",
  "runner.REV10_SHA.entry_stop.py",
  "runner.REV10_SHA.entry_verification.py",
  "runner.REV10_SHA.lineage_check.py",
  "runner.REV10_SHA.train_entry.py",
  "runner.RUN_MODE",
  "runner.SRC_REL",
  "runner.SSH_TIMEOUT_S",
  "runner.STAGE",
  "runner.SUB_RESERVES.budget_failure_retention_reserve_bytes",
  "runner.SUB_RESERVES.budget_log_reserve_bytes",
  "runner.SUB_RESERVES.budget_recovery_copy_reserve_bytes",
  "runner.SUB_RESERVES.budget_save_hard_limit_bytes",
  "runner.SUB_RESERVES.budget_verification_reserve_bytes",
  "runner.TARGET_EPOCHS",
  "runner.TEMPLATE_REL",
  "runner.TOOL_REL",
  "runner.WAIT"
 ],
 "schema": "cl107-config-diff-v2-to-v3-v1",
 "v3_freezable": true,
 "v3_pending_roots": []
}
```

#### B12. `cl107_formal_v3/DIFF_CL107_r8_part2.diff` (full text, SHA-256 4e6bd3920370100340b36c0409e972376295b2a6c80f29b3300dc0dd8929281e)

```diff
--- before/CONFIG_DIFF_v2_TO_v3.json
+++ part2/CONFIG_DIFF_v2_TO_v3.json
@@ -520,7 +520,7 @@
    "path": "runner.BINDINGS[1].sha256",
    "reason": "B.2 a: the roots table path and SHA",
    "v2": "8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67",
-   "v3": "2167f64ac4dd05f3af9f2a625a8a77cbf7d99973a35a8d031e39adc75530f15c"
+   "v3": "243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25"
   },
   {
    "path": "runner.CONTROL_PATH",
@@ -538,7 +538,7 @@
    "path": "runner.EXPECTED_STDIN_SHA",
    "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
    "v2": "91fcfb1f49a43fe131254f76ae60b9abf6760385acbde95c712401e3384cfdbd",
-   "v3": "PENDING"
+   "v3": "726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf"
   },
   {
    "path": "runner.EXP_NAME",
@@ -568,7 +568,7 @@
    "path": "runner.ROOTS_SHA",
    "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
    "v2": "8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67",
-   "v3": "2167f64ac4dd05f3af9f2a625a8a77cbf7d99973a35a8d031e39adc75530f15c"
+   "v3": "243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25"
   },
   {
    "path": "runner.RUN_ID",
@@ -613,7 +613,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -716,7 +716,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -812,7 +812,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -908,7 +908,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1004,7 +1004,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1100,7 +1100,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1196,7 +1196,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1299,7 +1299,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1402,7 +1402,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1498,7 +1498,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1594,7 +1594,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1690,7 +1690,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1786,7 +1786,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1882,7 +1882,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -1978,7 +1978,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -2074,7 +2074,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -2170,7 +2170,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -2266,7 +2266,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -2362,7 +2362,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -2458,7 +2458,7 @@
     },
     "v3": {
      "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+     "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
     }
    },
    {
@@ -2546,7 +2546,7 @@
   },
   "v3": {
    "path": "cl107_formal_v3/T8_ROOTS_V3.json",
-   "sha256": "2167f64ac4dd05f3af9f2a625a8a77cbf7d99973a35a8d031e39adc75530f15c"
+   "sha256": "243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25"
   }
  },
  "same_count": 458,
@@ -3011,6 +3011,6 @@
   "runner.WAIT"
  ],
  "schema": "cl107-config-diff-v2-to-v3-v1",
- "v3_freezable": false,
+ "v3_freezable": true,
  "v3_pending_roots": []
 }
--- before/DIFF_run_formal_v2_to_v3.diff
+++ part2/DIFF_run_formal_v2_to_v3.diff
@@ -37,7 +37,7 @@
 -ROOTS_REL = T8_REL + '/T8_ROOTS_FINAL.json'
 -ROOTS_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'  # T8 delivery, verified 340/340 (tpack_t8r2)
 +ROOTS_REL = 'cl107_formal_v3/T8_ROOTS_V3.json'  # CL107 ruling B.2 a; T8_ROOTS_FINAL.json stays as it is
-+ROOTS_SHA = '2167f64ac4dd05f3af9f2a625a8a77cbf7d99973a35a8d031e39adc75530f15c'  # filled by make_run_formal_v3.py from the current table
++ROOTS_SHA = '243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25'  # filled by make_run_formal_v3.py from the current table
  ENTRIES_REL = 'cl98_server_test_d0_tools/tpack_t7r1/APPROVED_ENVIRONMENT_EXCEPTIONS.json'
  ENTRIES_SHA = '6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0'
  T1R2 = 'cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01'
--- before/FORMAL_RUN_APPLICATION_v3_DRAFT.md
+++ part2/FORMAL_RUN_APPLICATION_v3.md
@@ -1,21 +1,26 @@
-# 正式运行申请 v3 草稿（2026-11-07，不可冻结，启动未授权）
+# 正式运行申请 v3（2026-11-08，待用户批准，启动未授权）
 
-本草稿申请一次 `formal-s20261006-v3` 首种子主运行：rev10 入口，`--mode train`，`run_phase=formal`，目标 100 epoch。
+本申请一次 `formal-s20261006-v3` 首种子主运行：rev10 入口，`--mode train`，`run_phase=formal`，目标 100 epoch。
 
 **这次是从头运行：**
 - `RUN_MODE="train"`，`PARENT=null`，不设 parent，不做 F8② 续跑；
 - 旧运行 `formal-s20261006-main` 的 checkpoint、运行目录和输出都不用于这次运行，也不触碰。
 
-**本草稿目前不可冻结，只剩一个原因：** 冻结等价补充还没有签字，20 根的 `basis` SHA 是占位值。这是唯一的占位。
+**状态：** 材料已齐，没有占位值，待用户批准。
+- 冻结等价补充已签字：`FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`，SHA `d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6`。它是在 v1.1（`8e2839f9…`）上只填写第 6 节签字表而成。
+- 20 根的 `basis.sha256` 已回填。
+- 启动 stdin 已生成。
+- 启动材料与预跑 s02 的核对已通过。
 
-20 根都已有证据：剩余阶段终态为 `completed_verified`，服务器时间 2026-11-07 21:14:59 CST。账本状态配对已于 2026-11-07 裁定，见第 (c) 节。在签字之前，`run_formal_v3.py` 在本地检查这一步就会拒绝，做不出 stdin，所以也没有可批准的 stdin SHA。
+20 根都已有证据：剩余阶段终态为 `completed_verified`，服务器时间 2026-11-07 21:14:59 CST。账本状态配对已于 2026-11-07 裁定，见第 (c) 节。
 
-本草稿沿用 v2（`cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`，`943b222c…`）的结构。下面只列与 v2 不同的地方；没有列出的字段，值都与 v2 相同。依据是 `CONFIG_DIFF_v2_TO_v3.json`：共 96 处不同，458 处相同，`outside_allowed` 为空。
+本申请沿用 v2（`cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`，`943b222c…`）的结构。下面只列与 v2 不同的地方；没有列出的字段，值都与 v2 相同。依据是 `CONFIG_DIFF_v2_TO_v3.json`（`d2607af4d1d56ebb1385f679b23dd7934e894cbf063d7fd8517409e3b2bfdf44`）：共 96 处不同，458 处相同，`outside_allowed` 为空。
 
 依据：
 - 裁定 `RULINGS_2026-11-06_1157_repack.md`（`cca4c203…`）；
-- 用户 11-07 10:16 的同意：workers 2 → 4，以预跑测量确认；
-- 用户本日对 B.2 的裁定：选 a；新根表、`run_formal.py` 的根表绑定、`exp_name`；运行名、部署目录、写入域全部新建。
+- 用户 11-07 10:16 的同意：workers 2 → 4，以预跑测量确认；两次预跑的 workers 判定都是 `inconclusive`，用户于 2026-11-08 11:04 裁定采用 workers 4（`RULINGS_2026-11-08_1104_workers4.md`，`281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1`；绑定 `WORKERS4_RULING_BINDING.json`，`5d81128b…`）；
+- 用户 11-07 对 B.2 的裁定：选 a；新根表、`run_formal.py` 的根表绑定、`exp_name`；运行名、部署目录、写入域全部新建；
+- 用户 2026-11-08 对顺序的裁定：三个种子统一采用顺序 A（`RULINGS_2026-11-08_1100_order_D1.md`，`a808ae18…`；偏离登记 `DEVIATION_TRAINING_ORDER_A.md`，`39b04247…`）。
 
 ## (a) 配置：与 v2 不同的全部字段
 
@@ -24,12 +29,12 @@
 | 字段 | v2 | v3 | 理由 |
 |---|---|---|---|
 | `run_identity` | `"formal-s20261006-main"` | `"formal-s20261006-v3"` | 新运行，不与旧运行冲突 |
-| `decisions.load_num_workers` | `2` | `4` | 用户 11-07 10:16 同意；以预跑判定 `workers4_confirmed` 为前提 |
+| `decisions.load_num_workers` | `2` | `4` | 用户 11-07 10:16 同意；预跑判定为 `inconclusive`，由 2026-11-08 11:04 裁定采用 |
 | `paths.deploy_dir` | `…/code/task_CL99_formal` | `…/code/task_CL107_formal_v3` | 新建 |
 | `paths.write_domain` | `…/runtime/task_CL99_formal` | `…/runtime/task_CL107_formal_v3` | 新建 |
 | 批准行 | `批准 CL v0.99：正式运行等卡脱离启动` | `批准 CL107：正式运行 v3 等卡脱离启动` | v2 的批准行不能启动 v3 |
-| 根表绑定 | `tpack_t8r2/T8_ROOTS_FINAL.json` `8b6c1a8a…` | `cl107_formal_v3/T8_ROOTS_V3.json` `2167f64a…`（本稿版本，签字后会变） | 裁定 B.2 a |
-| stdin SHA | `91fcfb1f…` | 暂无（`PENDING`） | 见上 |
+| 根表绑定 | `tpack_t8r2/T8_ROOTS_FINAL.json` `8b6c1a8a…` | `cl107_formal_v3/T8_ROOTS_V3.json` `243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25` | 裁定 B.2 a |
+| stdin SHA | `91fcfb1f…` | `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf` | 见 a4 |
 
 其余 a1 值都与 v2 相同：`target_epochs`、`samples`、`batch`、`expected_steps_per_epoch`、`expected_tail_samples`、`SSH_TIMEOUT_S`、`stage`、`reservation_bytes`、`deploy_ceiling_bytes`、`floor_bytes`、`account`、`hostname`、`rng_sources`、`decisions` 的其余 5 项、`paths` 的其余项、`wait.*`、`caps.*`、`gpu_target.*`、`logind.*`。
 
@@ -58,11 +63,11 @@
 - 全部 bound SHA 和环境例外；
 - 预算子预留。
 
-本草稿的完整 v3 配置是 `FORMAL_CONFIG_v3_DRAFT.json`（`b0822be1…`）。其中两项冻结 SHA 写的是标记 `MADE_AT_START_FROM_THE_FILE_LISTS`：这两个值按 a4 的规则在启动时生成，v2 申请同样没有预先填写，所以不是占位。
+完整 v3 配置是 `FORMAL_CONFIG_v3_DRAFT.json`（`b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d`）。文件名沿用生成脚本的写法；签字回填后重跑生成脚本，内容逐字节不变，因为 `basis` 不在入口配置里。其中两项冻结 SHA 写的是标记 `MADE_AT_START_FROM_THE_FILE_LISTS`：这两个值按 a4 的规则在启动时生成，v2 申请同样没有预先填写，所以不是占位。
 
 ### a3. 根表（新文件 `T8_ROOTS_V3.json`，旧表不动）
 
-每根写入以下内容：
+`T8_ROOTS_V3.json` 为 `243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25`，`status` 为 `FINAL_V3`，`pending_roots` 为 0。每根写入以下内容：
 
 | 字段 | v3 的值 |
 |---|---|
@@ -70,11 +75,11 @@
 | `artifact_sha256` | 新 `0.h5` 的 SHA |
 | `file_list_sha256` | 新 `file_list.pkl` 的 SHA |
 | `ledger_state` / `acceptance_state` | `COMMITTED` / `COMMITTED`，20 根一律如此（v2 普通根的约定；0001、0008 在 v2 中是 (CLOSED_RESIDUAL, ACCEPTED)，在 v3 中也改为这一组合） |
-| `basis` | `{path: P/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md, sha256: <签字后的 SHA>}`。签字前写占位值 `__CL107_PENDING_USER_SIGNATURE__` |
+| `basis` | `{path: P/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md, sha256: d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6}` |
 | `v2` | v2 的原值，原样保留 |
 | `repack` | 账本 `artifact_id` 和证据 |
 
-签字版的部署方式：由 v3 启动作为 static 文件写入 `frozen/`，权限 `0444`，与 `formal_application.json` 走同一机制（`remote_formal_start.py` 的 `write_read_back`）。`run_formal_v3.py` 的 `signed_addendum()` 还要求每根的 `basis` 都等于这个部署路径加上签字版的实际 SHA，否则不生成载荷。
+签字版的部署方式：由 v3 启动作为 static 文件写入 `frozen/`，权限 `0444`，与 `formal_application.json` 走同一机制（`remote_formal_start.py` 的 `write_read_back`）。`run_formal_v3.py` 的 `signed_addendum()` 还要求每根的 `basis` 都等于这个部署路径加上签字版的实际 SHA，否则不生成载荷；本次本地检查已生成载荷，说明 20 根全部满足。
 
 `token` 与 `ledger_state` 写的是新根在证据中的实际值：重排 token，状态 COMMITTED。启动的账本检查（`remote_formal_start.py:238–241`）会用新 `h5_dir` 去核对实时账本。这一写法已获用户确认。
 
@@ -85,48 +90,53 @@
 | 冻结清单的生成规则 | 不变，仍是 `remote_formal_start.py:493–529` 和 `637–639`，文件未改，0 行改动 |
 | 启动作业 `job_formal.py` | 不变，`de7f8d0d…` |
 | `formal_application.json` | SHA `739f4681…` |
-| stdin | 暂无 |
+| 启动 runner `run_formal_v3.py` | `4699149ac6b976a89f05876abbd67e6cceffac84ac634b8ccd8c9ffee176d2db`（检查逻辑未改；只把 `EXPECTED_STDIN_SHA` 从 `PENDING` 写成下面的值） |
+| stdin | `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf`，916,933 B。由 `runner_common_cl98.prepare` 在本地算出（不联网、不写文件）：绑定、token 扫描、identity 扫描、编译、载荷检查全部无问题。stdin 不含 runner 字节，写入 SHA 后重算结果相同 |
 
 ## (b) 披露：沿用 v2 的 1–9 条，以下几处补充或改变
 
-1. **数据：** 训练读取重排后的新根。等价的定义与不等价之处，见 `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md`：
+1. **数据：** 训练读取重排后的新根。等价的定义与不等价之处，见已签字的 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`（`d847c1c5…`）：
    - 组、键、dtype、shape、字节、根 attrs 和 `file_list.pkl` 的键顺序都相同；
    - 物理布局和整文件 SHA 不同；
    - 小数据集的存放位置有偏移，只报告。
 
    服务器的 HDF5 是 2.0.0，本机测试用的是 1.10.7。
-2. **workers：** v2 第 7 条（2、4、8 档之间分不出高下）仍然成立。改为 4 是用户的同意，并以预跑判定为前提。预跑的判定规则如下：
-   - 任一次测量开始计时时驻留比例 ≥ 10%，或样本数、顺序不符，判 `inconclusive`；
-   - 任一次的 PSS 采样记录无效，判 `inconclusive`。有效要同时满足：采样线程无异常、运行到 `stop()`、`incomplete == 0`；在 monotonic 计时区间 `[t0, t1]` 内结束的完整采样数 ≥ 3（r7：删除按区间长度推算的门槛），`join()` 期间才完成的不算；第一个在 `t0 + 2 × 间隔` 内开始，最后一个在 `t1 − 2 × 间隔` 之后结束；相邻间隔 ≤ `3 × 间隔`；采样器在 t0 之前启动（r5 复审 P3，r6 复审 v7 R2）。细则见 `PRERUN_REQUEST_DRAFT.md`；
-   - 两次测量都有效时，samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值进程树 PSS ≤ M，判 `workers4_confirmed`；
-   - 否则判 `workers4_not_confirmed`，停下等用户裁定，不自动退回 2。
-
-   测量顺序固定为先 2 后 4，所以存在顺序效应风险，见 `PRERUN_REQUEST_DRAFT.md`。
-3. **身份：** 启动前，预跑要确认 v3 配置读出的 705,832 行 `(root_id, h5_name, record_key)` 序列与旧 manifest `a5a28b88…` 逐行相同。
+2. **workers：** v2 第 7 条（2、4、8 档之间分不出高下）仍然成立。两次预跑的 workers 判定都是 `inconclusive`：
+   - s01 因 workers 2 的 PSS 完整采样数不足（123，旧门槛 124）；
+   - s02 因 workers 4 的 PSS 有 1 个不完整采样。
+   - s02 测得的吞吐为 workers 4 281.74 samples/s，workers 2 161.07 samples/s。
+   - workers 4 由用户 2026-11-08 11:04 裁定采用，不是预跑判定 `workers4_confirmed`。预跑测量顺序固定为先 2 后 4，存在顺序效应风险，见 `PRERUN_REQUEST_DRAFT.md`。
+3. **身份：** 两次预跑都确认 v3 配置读出的 705,832 行 `(root_id, h5_name, record_key)` 序列与旧 manifest `a5a28b88…` 逐行相同（`identity_passed`），新 manifest 均为 `3ffda6be…`。
    - **证明范围（复审 P1(2)）：** 预跑只证明数据集索引序列的身份，不重新哈希 H5。文件字节由正式入口核对，即 `entry_samples.check_read_binding` 实际哈希每个 `0.h5` 和 `file_list.pkl`。
-   - **loader 行为（复审 C1，r6 复审 v7 R3）：** 预跑记录 loader 的 sampler 类、`in_order`、torch 版本、dataset 类继承链和 collate 名，并对读取顺序作判定：只有 `train_shuffle is False`、sampler 为 `SequentialSampler`、batch_sampler 为 `BatchSampler`、`in_order` 为 `True`（或为 `None` 且 torch < 2.6）、没有 `worker_init_fn` 时，才写成 `identity_passed`；否则写成 `loader_order_unverified`。即使通过，也不能把它扩大为完整可复现性的证明。静态审计见 `SOURCE_AUDIT_C1_P1.md`。
+   - **loader 行为（复审 C1，r6 复审 v7 R3）：** 预跑记录并判定了 loader 的读取顺序：`train_shuffle is False`、`SequentialSampler`、`BatchSampler`、`in_order` 为 `True`、没有 `worker_init_fn`。即使通过，也不能把它扩大为完整可复现性的证明。静态审计见 `SOURCE_AUDIT_C1_P1.md`。
 4. **COMMITTED 只代表空间。** 新根在账本中是 COMMITTED。数据层面以签字后的等价补充为依据。
 5. **从头运行：** 不使用旧运行的任何 checkpoint，不设 parent，不做 F8② 续跑。
+6. **训练顺序：** 顺序 A（固定、按根分块、每个 epoch 相同），偏离登记与预先写定的诊断见 `DEVIATION_TRAINING_ORDER_A.md`（`39b04247…`）。
 
-## (c) 已裁定与仍待补齐
+## (c) 已裁定事项
 
-1. **账本状态与验收状态的配对（2026-11-07 已裁定）。** 20 个新根一律写 (ledger COMMITTED, acceptance COMMITTED)，`basis` 仍指向签字版冻结等价补充。`run_formal_v3.py` 的配对检查（`tpack_t8r2/run_t8.py:191`）不改。上一轮写 ACCEPTED，是审查方没有核对 v2 约定造成的：v2 中普通根是 (COMMITTED, COMMITTED)，ACCEPTED 只用于 CLOSED_RESIDUAL 经裁定接收的根。0001 和 0008 的原依据和说明写在冻结等价补充里：两根原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件。
+1. **账本状态与验收状态的配对（2026-11-07 已裁定）。** 20 个新根一律写 (ledger COMMITTED, acceptance COMMITTED)，`basis` 指向签字版冻结等价补充。`run_formal_v3.py` 的配对检查（`tpack_t8r2/run_t8.py:191`）不改。上一轮写 ACCEPTED，是审查方没有核对 v2 约定造成的：v2 中普通根是 (COMMITTED, COMMITTED)，ACCEPTED 只用于 CLOSED_RESIDUAL 经裁定接收的根。0001 和 0008 的原依据和说明写在冻结等价补充里：两根原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件。
 2. **`token` 和 `ledger_state` 写新根证据中的实际值（已确认）。**
-3. **仍待补齐：** 等价补充的签字（可签字版为 `FREEZE_EQUIVALENCE_ADDENDUM_v1_FOR_SIGNATURE.md`）；第二次预跑 s02 的 `workers4_confirmed`。顺序证据第 ③ 环已由第一次预跑 s01 给出 `identity_passed`（范围见补充 v1）；s02 会再核一遍身份，两次结果不同就停下。
+3. **等价补充已签字**（`d847c1c5…`）；**workers 4 已由用户裁定**（`281c3d77…`）；顺序证据第 ③ 环由 s01、s02 两次 `identity_passed` 给出，两次一致。
 
-## (d) 启动前必做步骤：核对启动材料与预跑（复审 P2）
+## (d) 启动前必做步骤：核对启动材料与预跑（复审 P2）——已完成
 
-申请正式 v3 启动之前，必须在本地运行 `check_launch_vs_prerun.py`，并把它的输出结果文件附在批准材料里。`run_formal_v3.py` 的检查逻辑不改，这一步在批准环节完成。
+`check_launch_vs_prerun.py`（`f15fe7570582a607fcdee761cff5d8adfdc4898f5d88296c57d49b82ab4ace3f`）已在本地运行，结果文件附在批准材料里：`LAUNCH_CHECK_VS_PRERUN_S02.json`（`a9ca005b1fe22a8fa60b2fcf9a7f8a6b909951a8a7179ff67a30f9ee0451cac9`），`passed: true`，`problems` 为空。`run_formal_v3.py` 的检查逻辑不改。
 
-- **输入：** 都是路径加 SHA，另加 `--prerun-code-sha`，即预跑 stdin 绑定的 `job_prerun.py` 的 SHA（r6 时为 `52ff2d8c…`）。
-  - 预跑结果：`identity.json`、`workers_verdict.json`、`config_v3.json`、`job.json`，取自预跑的状态读取；
-  - 启动材料：签字版 `T8_ROOTS_V3.json`，以及由 `make_config_diff_v3.py` 生成的 `FORMAL_CONFIG_v3_DRAFT.json`。
+- **输入（路径加 SHA）：**
+  - 预跑 s02 的结果：`identity.json` `e579f47d…`、`workers_verdict.json` `f6c521b4…`、`config_v3.json` `9b694320…`、`job.json` `4273adf9…`，取自 s02 状态读取 read_01；
+  - `--prerun-code-sha 2ace5fc2…`（s02 预跑 stdin 绑定的 `job_prerun.py`）；
+  - `--workers-ruling WORKERS4_RULING_BINDING.json 5d81128b…`；
+  - 启动材料：`T8_ROOTS_V3.json` `243a50ae…`、`FORMAL_CONFIG_v3_DRAFT.json` `b0822be1…`。
 - **通过条件：**
   0. 同一次预跑（r6，复审 v7 R4）：判定文件和 identity 都引用所给 `job.json` 的 SHA、所给 config 的 SHA、所绑定的 `prerun_code_sha256` 和同一个 `run_id`；判定文件的 `identity_sha256` 等于所给 `identity.json`；`job.json` 绑定的 `job_prerun.py` 也是这份；
   1. 身份核对通过：`identity_passed`，且它引用的配置 SHA 就是所给的 `config_v3.json`；
-  2. 预跑判定为 `workers4_confirmed`；
+  2. 预跑判定为 `workers4_confirmed`；或（r8）经 `--workers-ruling` 绑定的用户裁定：绑定中点名的预跑必须正是所给的判定文件、identity 文件和 `run_id`，判定状态一致，且磁盘上裁定文件的 SHA 等于绑定记录的值。本次走的是后一条；
   3. 启动根表与预跑实际读取的根表逐根相同，只允许每根 `basis.sha256` 不同，且启动一侧必须是签字后的完整 SHA；
   4. 启动配置与预跑解析的配置逐字段相同，只允许 `frozen_h_manifest.sha256` 和 `frozen_root_record.sha256` 不同，启动一侧这两项**必须**是 `MADE_AT_START_FROM_THE_FILE_LISTS` 标记（按 a4 在启动时生成），即使它们与预跑一侧相同也要单独检查。签字 SHA 的格式检查只核语法，签字版的实际绑定仍由 `run_formal_v3.py` 的 `signed_addendum()` 负责。
-- **其余任何差异都判失败，** 包括根、artifact 或 file_list 的 SHA、与顺序相关的配置、源码绑定、workers。失败时须重新评估，或重跑受影响的测试。
+- **其余任何差异都判失败，** 包括根、artifact 或 file_list 的 SHA、与顺序相关的配置、源码绑定、workers。
+- **本次的允许差异：** workers 判定经裁定放行；20 根的 `basis.sha256`；两项冻结 SHA 标记。
 
-门 3 待用户签定。服务器启动授权未授予。本草稿不申请启动。
+## (e) 批准
+
+门 3 待用户签定（`GATE3_SIGNOFF_RECORD_v3_DRAFT.md`）。本申请**待用户批准**，服务器启动授权未授予。批准时需给出批准行 `批准 CL107：正式运行 v3 等卡脱离启动`，并绑定 stdin `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf`。
--- before/GATE3_SIGNOFF_RECORD_v3_DRAFT.md
+++ part2/GATE3_SIGNOFF_RECORD_v3_DRAFT.md
@@ -6,9 +6,13 @@
 | 文件 | SHA-256 |
 |---|---|
 | `cl107_formal_v3/FORMAL_CONFIG_v3_DRAFT.json`（v3 入口配置，由原规则生成） | `b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d` |
-| `cl107_formal_v3/run_formal_v3.py`（启动 runner） | `ac7a8296bfbdf6f5b4d5b8d4f2fa2a687bd98ddb48682c3c7c6865366567a321` |
-| `cl107_formal_v3/CONFIG_DIFF_v2_TO_v3.json`（v2→v3 共 96 处差异，全部在允许范围内） | `ca5ac2d1fdef88faac8572aebd6f711dad97fce55c80912c49fa7b389a8c8fe0` |
-| `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3_DRAFT.md` | `7d0c90543a7949c8c5c96594ff5a898bf2c734fe2354e2e0ba94be6e64b83b34` |
+| `cl107_formal_v3/run_formal_v3.py`（启动 runner，`EXPECTED_STDIN_SHA` 已写入） | `4699149ac6b976a89f05876abbd67e6cceffac84ac634b8ccd8c9ffee176d2db` |
+| 正式 v3 启动 stdin（`runner_common_cl98.prepare` 本地算出，916,933 B） | `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf` |
+| `cl107_formal_v3/T8_ROOTS_V3.json`（根表，20 根 `basis` 已回填，`FINAL_V3`） | `243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25` |
+| `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`（已签字的冻结等价补充） | `d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6` |
+| `cl107_formal_v3/CONFIG_DIFF_v2_TO_v3.json`（v2→v3 共 96 处差异，全部在允许范围内） | `d2607af4d1d56ebb1385f679b23dd7934e894cbf063d7fd8517409e3b2bfdf44` |
+| `cl107_formal_v3/LAUNCH_CHECK_VS_PRERUN_S02.json`（启动材料与预跑 s02 的核对结果，`passed: true`） | `a9ca005b1fe22a8fa60b2fcf9a7f8a6b909951a8a7179ff67a30f9ee0451cac9` |
+| `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3.md`（正式申请 v3 终稿，待用户批准） | `1fae13dfe7469dc5964840cfe98c47df0536b3d889c0181c44a09ccd4c24148a` |
 | `cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`（v2 申请，下文简称「v2 申请」） | `943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3` |
 
 ## 1. 训练取值
@@ -29,7 +33,7 @@
 | 读取顺序 | `train_shuffle=false`，`drop_last=false`；顺序 A（固定、按根分块、每个 epoch 相同），manifest `3ffda6be…` | `RULINGS_2026-11-08_1100_order_D1.md`（`a808ae18…`）；`DEVIATION_TRAINING_ORDER_A.md`（`39b04247…`） |
 | 运行方式 | `strategy=auto`，单卡 `devices=[0]`，`accelerator=gpu` | v3 配置 |
 | `load_num_workers` | 4 | `RULINGS_2026-11-08_1104_workers4.md`（`281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1`）；`WORKERS4_RULING_BINDING.json` |
-| 数据 | 20 个重排后的新根，705,832 个样本；根表 `T8_ROOTS_V3.json`（当前为 `2167f64a…`，签字回填后会变） | 冻结等价补充 v1.1（待签字）；申请 v3 a3 |
+| 数据 | 20 个重排后的新根，705,832 个样本；根表 `T8_ROOTS_V3.json`（`243a50ae…`） | 冻结等价补充 v1 签字版（`d847c1c5…`）；申请 v3 a3 |
 | 运行身份与路径 | run `formal-s20261006-v3`，exp_name `cl107-formal-v3-s20261006`；部署目录 `…/code/task_CL107_formal_v3`，写入域 `…/runtime/task_CL107_formal_v3` | B.2 裁定；`run_formal_v3.py` |
 | 运行性质 | 从头运行，不设 parent，不做 F8② 续跑，不使用旧运行的 checkpoint | 申请 v3 开头 |
 
@@ -58,17 +62,17 @@
 | 偏离 | 内容 | 登记文件 |
 |---|---|---|
 | 顺序 A | 固定、按根分块、每个 epoch 相同的训练顺序，不同于上游单路径一次全局打乱 | `DEVIATION_TRAINING_ORDER_A.md`（`39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146`）；诊断的日期分段和诊断总体已选定 D-b + P-a（2026-11-08），见 `DEVIATION_TRAINING_ORDER_A.md` |
-| H5 重排及等价补充 | 20 个根按训练读取顺序重排；整文件 SHA 改变，内容等价 | `FREEZE_EQUIVALENCE_ADDENDUM_v1_1_FOR_SIGNATURE.md`（待签字） |
+| H5 重排及等价补充 | 20 个根按训练读取顺序重排；整文件 SHA 改变，内容等价 | `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`（`d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6`，已签字；签字对象为 v1.1 `8e2839f9…`） |
 | workers 4 裁定 | 两次预跑的 workers 判定都是 `inconclusive`，由用户裁定采用 workers 4 | `RULINGS_2026-11-08_1104_workers4.md`；`WORKERS4_RULING_BINDING.json` |
 | 单卡 `auto` | 上游 `train.py:58` 在非 debug 时用 `strategy="ddp"`（`0deb418f…`）；本次是单卡 `strategy=auto` | v3 配置；`DEVIATION_TRAINING_ORDER_A.md` 第 3 节 |
 
 ## 4. 启动前提（五项全部满足后才能申请启动）
 
-1. 冻结等价补充已签字，并以 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 的文件名存档；
-2. 20 根的 `basis.sha256` 已回填，并已重跑 `make_roots_v3.py`、`make_run_formal_v3.py`、`make_config_diff_v3.py`；
-3. `check_launch_vs_prerun.py` 已用 s02 的预跑文件、`WORKERS4_RULING_BINDING.json` 和最终的启动材料运行通过，输出附在批准材料里；
+1. 冻结等价补充已签字，并以 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 的文件名存档；（已满足，`d847c1c5…`）
+2. 20 根的 `basis.sha256` 已回填，并已重跑 `make_roots_v3.py`、`make_run_formal_v3.py`、`make_config_diff_v3.py`；（已满足，根表 `243a50ae…`，stdin `726d2f36…`）
+3. `check_launch_vs_prerun.py` 已用 s02 的预跑文件、`WORKERS4_RULING_BINDING.json` 和最终的启动材料运行通过，输出附在批准材料里；（已满足，`LAUNCH_CHECK_VS_PRERUN_S02.json` `a9ca005b…`）
 4. 门 3 已由用户签字（本记录）；
-5. 正式申请 v3 已获批准。
+5. 正式申请 v3（`FORMAL_RUN_APPLICATION_v3.md`，`1fae13df…`）已获批准。
 
 ## 5. 签字
 
--- before/LAUNCH_CHECK_VS_PRERUN_S02.json
+++ part2/LAUNCH_CHECK_VS_PRERUN_S02.json
@@ -0,0 +1,63 @@
+{
+ "allowed_differences": [
+  "workers verdict 'inconclusive' accepted through the bound user ruling",
+  "train-s02-batch-0001-autobot-full: basis.sha256",
+  "train-s02-batch-0002-autobot-full: basis.sha256",
+  "train-s02-batch-0003-autobot-full-r2: basis.sha256",
+  "train-s02-batch-0004-autobot-full: basis.sha256",
+  "train-s02-batch-0005-autobot-full: basis.sha256",
+  "train-s02-batch-0006-autobot-full-r2: basis.sha256",
+  "train-s02-batch-0007-autobot-full: basis.sha256",
+  "train-s02-batch-0008-autobot-full: basis.sha256",
+  "train-s02-batch-0009-autobot-full: basis.sha256",
+  "train-s02-batch-0010-autobot-full: basis.sha256",
+  "train-s02-batch-0011-autobot-full: basis.sha256",
+  "train-s02-batch-0012-autobot-full: basis.sha256",
+  "train-s02-batch-0013-autobot-full: basis.sha256",
+  "train-s02-batch-0014-autobot-full: basis.sha256",
+  "train-s02-batch-0015-autobot-full: basis.sha256",
+  "train-s02-batch-0016-autobot-full: basis.sha256",
+  "train-s02-batch-0017-autobot-full: basis.sha256",
+  "train-s02-batch-0018-autobot-full: basis.sha256",
+  "train-s02-batch-0019-autobot-full: basis.sha256",
+  "train-s02-batch-0020-autobot-full: basis.sha256",
+  "config fields.frozen_h_manifest.value.sha256",
+  "config fields.frozen_root_record.value.sha256"
+ ],
+ "inputs": {
+  "identity": {
+   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/30b54f6fd2e28fc3_identity.json",
+   "sha256": "e579f47df7ac77937e43a817ac1ab54ee42f85f74ec05a079cf637632d5d36b7"
+  },
+  "launch-config": {
+   "path": "FORMAL_CONFIG_v3_DRAFT.json",
+   "sha256": "b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d"
+  },
+  "launch-roots": {
+   "path": "T8_ROOTS_V3.json",
+   "sha256": "243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25"
+  },
+  "prerun-config": {
+   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/46179857f92813e0_config_v3.json",
+   "sha256": "9b694320c18679ead8efd5100665a0bfde2dc7634e0d886bcbaab11e34925821"
+  },
+  "prerun-job": {
+   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/c1435cc5fdae01b7_job.json",
+   "sha256": "4273adf904e241b1f67f028bb679509d193ba27d0655370340ec071dddaa503e"
+  },
+  "verdict": {
+   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/2d09428941a10f6b_workers_verdict.json",
+   "sha256": "f6c521b4d11c28cfc342d4bbb2323ebc0ec23e5ea10c349adcfc8c72f10bb8b3"
+  },
+  "workers-ruling": {
+   "path": "WORKERS4_RULING_BINDING.json",
+   "sha256": "5d81128bf69427b09fde80a546e13e0c44f926a21e7ef9c77d8bc5838e4dd7b8"
+  }
+ },
+ "note": "attach this result to the formal v3 approval material; a failure needs renewed assessment or a rerun of the affected test",
+ "passed": true,
+ "prerun_code_sha256": "2ace5fc2ed0a2dda2f50f491f4517e414b09798d60cc3189abf70fdc676ba038",
+ "problems": [],
+ "schema": "cl107-launch-vs-prerun-v1",
+ "workers_ruling_file_sha256_on_disk": "281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1"
+}
--- before/LAUNCH_CHECK_VS_PRERUN_S02_run1_SUPERSEDED.json
+++ part2/LAUNCH_CHECK_VS_PRERUN_S02_run1_SUPERSEDED.json
@@ -0,0 +1,63 @@
+{
+ "allowed_differences": [
+  "workers verdict 'inconclusive' accepted through the bound user ruling",
+  "train-s02-batch-0001-autobot-full: basis.sha256",
+  "train-s02-batch-0002-autobot-full: basis.sha256",
+  "train-s02-batch-0003-autobot-full-r2: basis.sha256",
+  "train-s02-batch-0004-autobot-full: basis.sha256",
+  "train-s02-batch-0005-autobot-full: basis.sha256",
+  "train-s02-batch-0006-autobot-full-r2: basis.sha256",
+  "train-s02-batch-0007-autobot-full: basis.sha256",
+  "train-s02-batch-0008-autobot-full: basis.sha256",
+  "train-s02-batch-0009-autobot-full: basis.sha256",
+  "train-s02-batch-0010-autobot-full: basis.sha256",
+  "train-s02-batch-0011-autobot-full: basis.sha256",
+  "train-s02-batch-0012-autobot-full: basis.sha256",
+  "train-s02-batch-0013-autobot-full: basis.sha256",
+  "train-s02-batch-0014-autobot-full: basis.sha256",
+  "train-s02-batch-0015-autobot-full: basis.sha256",
+  "train-s02-batch-0016-autobot-full: basis.sha256",
+  "train-s02-batch-0017-autobot-full: basis.sha256",
+  "train-s02-batch-0018-autobot-full: basis.sha256",
+  "train-s02-batch-0019-autobot-full: basis.sha256",
+  "train-s02-batch-0020-autobot-full: basis.sha256",
+  "config fields.frozen_h_manifest.value.sha256",
+  "config fields.frozen_root_record.value.sha256"
+ ],
+ "inputs": {
+  "identity": {
+   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/30b54f6fd2e28fc3_identity.json",
+   "sha256": "e579f47df7ac77937e43a817ac1ab54ee42f85f74ec05a079cf637632d5d36b7"
+  },
+  "launch-config": {
+   "path": "FORMAL_CONFIG_v3_DRAFT.json",
+   "sha256": "b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d"
+  },
+  "launch-roots": {
+   "path": "T8_ROOTS_V3.json",
+   "sha256": "243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25"
+  },
+  "prerun-config": {
+   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/46179857f92813e0_config_v3.json",
+   "sha256": "9b694320c18679ead8efd5100665a0bfde2dc7634e0d886bcbaab11e34925821"
+  },
+  "prerun-job": {
+   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/c1435cc5fdae01b7_job.json",
+   "sha256": "4273adf904e241b1f67f028bb679509d193ba27d0655370340ec071dddaa503e"
+  },
+  "verdict": {
+   "path": "evidence/prerun_status_s02/read_01/attempt_01/files/2d09428941a10f6b_workers_verdict.json",
+   "sha256": "f6c521b4d11c28cfc342d4bbb2323ebc0ec23e5ea10c349adcfc8c72f10bb8b3"
+  },
+  "workers-ruling": {
+   "path": "WORKERS4_RULING_BINDING.json",
+   "sha256": "d"
+  }
+ },
+ "note": "attach this result to the formal v3 approval material; a failure needs renewed assessment or a rerun of the affected test",
+ "passed": true,
+ "prerun_code_sha256": "2ace5fc2ed0a2dda2f50f491f4517e414b09798d60cc3189abf70fdc676ba038",
+ "problems": [],
+ "schema": "cl107-launch-vs-prerun-v1",
+ "workers_ruling_file_sha256_on_disk": "281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1"
+}
--- before/REPORT_CL107.md
+++ part2/REPORT_CL107.md
@@ -10,6 +10,61 @@
 `cl107_formal_v3\` 以外，没有任何文件比 PROMPT 新，也没有新的 `.pyc`。
 
 第一轮（A 段，并在 B.2 停下）的结果不变，见第 7 节。用户随后对 B.2 作出裁定：选 a；`exp_name` 改为 `cl107-formal-v3-s20261006`；运行名、部署目录、写入域全部新建。本轮据此完成 B 和 C，0013–0020 仍为待填。
+
+## R8 第二段（2026-11-08，签字后：回填、stdin、启动核对、申请终稿）
+
+只做了本地工作，没有连服务器，没有申请启动。rev10、`cl104_repack\`、`cl98_server_test_d0_tools\` 和预跑证据都没有改动；`run_formal_v3.py` 的检查逻辑也没有改。
+
+### 1. 签字版核对
+
+- `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` = `d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6`，一致；PROMPT `3f8744d3…` 一致。
+- 与 v1.1（`8e2839f9…`）逐行比较，差异全在第 6 节签字：
+  - 签字表三行已填写；
+  - 表后多了一个空行和一段「签字对象」说明，写明本文件是在 v1.1 上只填签字表而成。这段在签字表之外，但仍在第 6 节内。
+- **需要留意：** 签字表的「日期时间」一栏写的是 11:26，并注明取自签字消息的发送时间，因为用户原文此处为占位「HH:MM」，未填具体时刻。这个时刻不是用户亲自写的，我没有改动它。
+
+### 2. 回填与重跑
+
+| 步骤 | 结果 |
+|---|---|
+| `make_roots_v3.py` | `T8_ROOTS_V3.json` `2167f64a…` → `243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25`；`FINAL_V3`，`pending_roots` 0；20 根的 `basis` 都是 `{…/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md, d847c1c5…}` |
+| `make_run_formal_v3.py` | `run_formal_v3.py` 中的 `ROOTS_SHA` 改为新根表；`DIFF_run_formal_v2_to_v3.diff` → `1f151a85…` |
+| 写入 stdin | 照 v2 的 `cl99_formal/set_stdin_sha.py` 做法：用 `runner_common_cl98.prepare(run_formal_v3.GATE)` 在本地算出 stdin（不联网，不写文件），得到 `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf`，916,933 B；problems 为空，`decision_problems` 为空。写入 `EXPECTED_STDIN_SHA` 后重算，结果相同（stdin 不含 runner 字节）。`run_formal_v3.py` → `4699149ac6b976a89f05876abbd67e6cceffac84ac634b8ccd8c9ffee176d2db` |
+| `make_config_diff_v3.py` | 96 处不同，458 处相同，`outside_allowed` 为空，`v2_reproduced` 为 true，pending 0；`FORMAL_CONFIG_v3_DRAFT.json` 仍是 `b0822be1…`（`basis` 不在入口配置里）；`CONFIG_DIFF_v2_TO_v3.json` `ca5ac2d1…` → `d2607af4d1d56ebb1385f679b23dd7934e894cbf063d7fd8517409e3b2bfdf44`（runner 常量 `EXPECTED_STDIN_SHA`、`ROOTS_SHA` 变了，属于允许范围） |
+
+**注意：** 写入 stdin 用的辅助脚本放在 scratchpad，没有放进本目录。所以再跑一次 `make_run_formal_v3.py`，`EXPECTED_STDIN_SHA` 会回到 `PENDING`；`DIFF_run_formal_v2_to_v3.diff` 里这一行写的也是 `PENDING`。
+
+### 3. 启动核对
+
+`LAUNCH_CHECK_VS_PRERUN_S02.json` = `a9ca005b1fe22a8fa60b2fcf9a7f8a6b909951a8a7179ff67a30f9ee0451cac9`：`passed: true`，`problems` 为空。允许的差异有三类：workers 判定经裁定放行；20 根的 `basis.sha256`；两项冻结 SHA 标记。
+
+第一次运行同样判为通过，但输出里 `inputs.workers-ruling.sha256` 记成了 `"d"`。原因是 r8 我写的代码把 `load()` 返回的 SHA 字符串直接存进了 `docs`，取第 1 个字符时就只剩 `"d"`。这只是记录字段的错误：绑定文件的 SHA 已由 `load()` 核对过，判定逻辑本身没错。
+- 已修正为与其他输入一样存 `(doc, sha)`：`check_launch_vs_prerun.py` `2de90c22…` → `f15fe7570582a607fcdee761cff5d8adfdc4898f5d88296c57d49b82ab4ace3f`，只改了一行，拆成两行。
+- `--out` 不覆盖已有文件，所以第一次的输出改名为 `LAUNCH_CHECK_VS_PRERUN_S02_run1_SUPERSEDED.json`（`abf5a2ff…`）保留，然后重跑。两次输出只差这一个字段。
+- 现有测试没有覆盖 CLI 的输入记录，所以 39 项没能发现这个错误。没有新增测试。
+
+### 4. 门 3 记录与申请终稿
+
+- `GATE3_SIGNOFF_RECORD_v3_DRAFT.md` `4d10523f…` → `00048604586499af9e27bf61410137b9511854b6a08290a74bbf715e06ac3db1`：
+  - 依据表更新了 runner、`CONFIG_DIFF` 和申请；新增 stdin、根表、签字版、启动核对结果；
+  - 数据一行改为指向签字版；
+  - 偏离清单中「H5 重排」一行改为指向签字版；
+  - 启动前提 1–3 标为已满足；第 5 项指向申请终稿。
+  - 仍是草稿，签字栏空着。
+- `FORMAL_RUN_APPLICATION_v3.md`（新，终稿）= `1fae13dfe7469dc5964840cfe98c47df0536b3d889c0181c44a09ccd4c24148a`：
+  - 由草稿 `FORMAL_RUN_APPLICATION_v3_DRAFT.md`（`7d0c9054…`，保留未改）更新而成；
+  - 标题写明「待用户批准」；
+  - 写入签字版、根表、stdin、runner 和启动核对的 SHA；
+  - workers 改写为「预跑 `inconclusive`，由 1104 裁定采用」，身份改写为 s01、s02 两次 `identity_passed`；
+  - 新增披露第 6 条（顺序 A），新增 (e) 批准一节；
+  - (d) 通过条件 2 补入 `--workers-ruling` 这一条。
+- 草稿到终稿的 diff 见 `DIFF_CL107_r8_part2.diff`。
+
+### 5. 测试
+
+`test_results/WSL_TESTS_CL107_p2.txt`：`Ran 39 tests in 2.273s` / `OK`。
+
+**diff：** `DIFF_CL107_r8_part2.diff`，证据目录除外。其中 `FORMAL_RUN_APPLICATION_v3.md` 是相对草稿比较的。
 
 ## R8 第一段（2026-11-08，门 3 前的本地准备）以及补充 v1.1
 
--- before/T8_ROOTS_V3.json
+++ part2/T8_ROOTS_V3.json
@@ -24,7 +24,7 @@
    "artifact_sha256": "80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0001",
@@ -87,7 +87,7 @@
    "artifact_sha256": "72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0002",
@@ -150,7 +150,7 @@
    "artifact_sha256": "2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0003",
@@ -213,7 +213,7 @@
    "artifact_sha256": "012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0004",
@@ -276,7 +276,7 @@
    "artifact_sha256": "ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0005",
@@ -339,7 +339,7 @@
    "artifact_sha256": "ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0006",
@@ -402,7 +402,7 @@
    "artifact_sha256": "c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0007",
@@ -465,7 +465,7 @@
    "artifact_sha256": "2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0008",
@@ -528,7 +528,7 @@
    "artifact_sha256": "285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0009",
@@ -591,7 +591,7 @@
    "artifact_sha256": "f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0010",
@@ -654,7 +654,7 @@
    "artifact_sha256": "1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0011",
@@ -717,7 +717,7 @@
    "artifact_sha256": "9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0012",
@@ -780,7 +780,7 @@
    "artifact_sha256": "d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0013",
@@ -843,7 +843,7 @@
    "artifact_sha256": "2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0014",
@@ -906,7 +906,7 @@
    "artifact_sha256": "7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0015",
@@ -969,7 +969,7 @@
    "artifact_sha256": "02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0016",
@@ -1032,7 +1032,7 @@
    "artifact_sha256": "c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0017",
@@ -1095,7 +1095,7 @@
    "artifact_sha256": "6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0018",
@@ -1158,7 +1158,7 @@
    "artifact_sha256": "98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0019",
@@ -1221,7 +1221,7 @@
    "artifact_sha256": "4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
-    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
+    "sha256": "d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6"
    },
    "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
    "batch": "0020",
@@ -1278,8 +1278,8 @@
   }
  ],
  "schema": "cl98-t8-roots-v1",
- "signature_pending": true,
- "status": "DRAFT_NOT_FREEZABLE",
+ "signature_pending": false,
+ "status": "FINAL_V3",
  "steps": 5515,
  "tail": 40,
  "v2_csha": {
--- before/check_launch_vs_prerun.py
+++ part2/check_launch_vs_prerun.py
@@ -186,7 +186,8 @@
     binding, ruling_sha = None, None
     if a.workers_ruling:
         try:
-            binding, docs['workers-ruling'] = load(*a.workers_ruling)
+            docs['workers-ruling'] = load(*a.workers_ruling)  # (doc, sha), as every other input
+            binding = docs['workers-ruling'][0]
         except (OSError, ValueError, InputError) as exc:
             print(json.dumps({'kind': 'input_error', 'reason': str(exc)}, ensure_ascii=False))
             return 3
--- before/run_formal_v3.py
+++ part2/run_formal_v3.py
@@ -16,7 +16,7 @@
 import runner_common_cl98 as C  # noqa: E402
 
 APPROVAL_LINE = '批准 CL107：正式运行 v3 等卡脱离启动'  # CL107: the v2 line must not start v3
-EXPECTED_STDIN_SHA = 'PENDING'  # CL107: no stdin until T8_ROOTS_V3.json has every root and the signed addendum
+EXPECTED_STDIN_SHA = '726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf'  # CL107 part 2: formal v3 start stdin (signed addendum, all 20 roots)
 PENDING = '__PENDING_DECISION__'
 # Written by the formal run application, nowhere else (prompt sections 3.2, 3.4, 5).  No default; null is allowed where marked, as a written decision.
 RULING_1758 = 'plan_2026-10-31_first_training/RULINGS_2026-11-03_1758_formal_values.md'  # 90d61588...d46d
@@ -42,7 +42,7 @@
 TEMPLATE_REL = TOOL_REL + '/rev10/RUN_CONFIG_TEMPLATE_v2.json'
 T8_REL = 'cl98_server_test_d0_tools/tpack_t8r2'
 ROOTS_REL = 'cl107_formal_v3/T8_ROOTS_V3.json'  # CL107 ruling B.2 a; T8_ROOTS_FINAL.json stays as it is
-ROOTS_SHA = '2167f64ac4dd05f3af9f2a625a8a77cbf7d99973a35a8d031e39adc75530f15c'  # filled by make_run_formal_v3.py from the current table
+ROOTS_SHA = '243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25'  # filled by make_run_formal_v3.py from the current table
 ENTRIES_REL = 'cl98_server_test_d0_tools/tpack_t7r1/APPROVED_ENVIRONMENT_EXCEPTIONS.json'
 ENTRIES_SHA = '6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0'
 T1R2 = 'cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01'
--- before/test_results/WSL_TESTS_CL107_p2.txt
+++ part2/test_results/WSL_TESTS_CL107_p2.txt
@@ -0,0 +1,42 @@
+numpy 1.21.5 h5py 3.6.0 hdf5 1.10.7
+== part 2: all tests in test_cl107.py
+test_v3_diff_only_allowed_fields (tests.test_cl107.TestConfigV3Diff) ... ok
+test_artifact_sha_differs_fails (tests.test_cl107.TestLaunchVsPrerun) ... ok
+test_launch_frozen_field_not_mark_fails (tests.test_cl107.TestLaunchVsPrerun) ... ok
+test_only_allowed_differences_pass (tests.test_cl107.TestLaunchVsPrerun) ... ok
+test_prerun_inconclusive_fails (tests.test_cl107.TestLaunchVsPrerun) ... ok
+test_verdict_from_another_prerun_fails (tests.test_cl107.TestLaunchVsPrerun) ... ok
+test_workers_differ_fails (tests.test_cl107.TestLaunchVsPrerun) ... ok
+test_in_order_false_not_passed (tests.test_cl107.TestLoaderOrderGate) ... ok
+test_sampler_class_mismatch_not_passed (tests.test_cl107.TestLoaderOrderGate) ... ok
+test_fixture_evidence_makes_table (tests.test_cl107.TestMakeAddendum) ... ok
+test_old_sha_differs_from_v2_stops (tests.test_cl107.TestMakeAddendum) ... ok
+test_root_without_evidence_is_pending (tests.test_cl107.TestMakeAddendum) ... ok
+test_missing_row_mismatch (tests.test_cl107.TestPrerunIdentity) ... ok
+test_same_sequence_passes (tests.test_cl107.TestPrerunIdentity) ... ok
+test_swapped_rows_mismatch (tests.test_cl107.TestPrerunIdentity) ... ok
+test_first_sample_too_late_inconclusive (tests.test_cl107.TestPssCoverage) ... ok
+test_gap_too_large_inconclusive (tests.test_cl107.TestPssCoverage) ... ok
+test_regular_coverage_follows_the_old_rule (tests.test_cl107.TestPssCoverage) ... ok
+test_review_counterexample_ninth_completes_in_join (tests.test_cl107.TestPssCoverage) ... ok
+test_gap_three_and_a_half_invalid (tests.test_cl107.TestPssR7) ... ok
+test_only_two_samples_invalid (tests.test_cl107.TestPssR7) ... ok
+test_s01_workers2_record_is_valid (tests.test_cl107.TestPssR7) ... ok
+test_both_valid_four_slower_not_confirmed (tests.test_cl107.TestPssValidity) ... ok
+test_both_valid_rule_met_confirmed (tests.test_cl107.TestPssValidity) ... ok
+test_incomplete_inconclusive (tests.test_cl107.TestPssValidity) ... ok
+test_sampler_exception_inconclusive (tests.test_cl107.TestPssValidity) ... ok
+test_too_few_samples_inconclusive (tests.test_cl107.TestPssValidity) ... ok
+test_bound_ruling_passes (tests.test_cl107.TestWorkersRuling) ... ok
+test_no_ruling_inconclusive_fails (tests.test_cl107.TestWorkersRuling) ... ok
+test_ruling_file_changed_fails (tests.test_cl107.TestWorkersRuling) ... ok
+test_ruling_names_another_prerun_fails (tests.test_cl107.TestWorkersRuling) ... ok
+test_equal_is_confirmed (tests.test_cl107.TestWorkersVerdict) ... ok
+test_faster_but_over_m_not_confirmed (tests.test_cl107.TestWorkersVerdict) ... ok
+test_resident_at_limit_inconclusive (tests.test_cl107.TestWorkersVerdict) ... ok
+test_slower_not_confirmed (tests.test_cl107.TestWorkersVerdict) ... ok
+
+----------------------------------------------------------------------
+Ran 39 tests in 2.273s
+
+OK
```

#### B13. `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` lines 1-100 of 165 (file SHA-256 d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6)

Lines 1–100 are pasted: the body (sections 1–5) and section 6 (signature). Lines 101–165 (appendix A, the equivalence table) are not pasted. The forwarding agent checked that the text between `<!-- BEGIN EQUIVALENCE_TABLE.md (verbatim) -->` and `<!-- END EQUIVALENCE_TABLE.md -->` in appendix A is byte-identical to `cl107_formal_v3/EQUIVALENCE_TABLE.md` (SHA-256 b59616164d80bb85595788af531e7231df46fcf418de0a014bc174a42e4372a9, 27594 bytes).

```markdown
    1| # 冻结等价补充 v1（签字版，2026-11-08）
    2| 
    3| 本补充附于已签字的训练数据冻结记录 `plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md`（`ea217f1d46034db3407d9548f6585bebe639621eb64a4f283a37793e32a81416`）。它说明重排后的 20 个训练根与原冻结根之间的对应关系。
    4| 
    5| **经第 6 节签字后，本补充生效：** 在第 1 节所定义的「内容等价」范围内，接收第 4 节所列的 20 个新文件，作为对应原冻结根的训练输入。本补充不改变原冻结记录，也不改变原有的接收条件，不授权训练。签字后，本文以 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 的文件名保存；它的 SHA-256 回填到 `T8_ROOTS_V3.json` 每根的 `basis.sha256`。正式 v3 启动时，它以只读方式部署到 `P/code/task_CL107_formal_v3/frozen/`，路径和 SHA 都受绑定。
    6| 
    7| **依据：**
    8| - 裁定 `plan_2026-10-31_first_training/RULINGS_2026-11-06_1157_repack.md`（`cca4c20341a177d267362f0cacffa664644600b3c62d0a0ad312b73ed1edddd1`），以及用户 2026-11-07 对 B.2 和账本配对的裁定；
    9| - 正式申请 v2 `cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`（`943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3`）；
   10| - 重排工具 `cl104_repack/FINAL_SHA_CL104r2.txt`（`9834d1090d22b8e15d94e4e6571fdb3007a4866f19c05311b62275c9f2ce9dd5`）与 `cl104_repack/FINAL_SHA_CL106r2.txt`（`479f4f14435372a2f86338ae1071d42b3ad2f9cc219b181e4fac48d74ec8c89a`）；
   11| - 旧运行 `sample_manifest.jsonl`（`a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430`）。
   12| 
   13| ## 1. 等价的定义
   14| 
   15| 一个新根与对应的旧根「等价」，指下面四条同时成立：
   16| 
   17| 1. HDF5 组的集合与组名（键）相同。
   18| 2. 每个数据集的 dtype、shape 和数据字节都相同。比较的是逻辑值字节：定长类型比较数组的值，变长字符串比较带长度前缀的元素内容；比较对象不是 HDF5 的原始存储字节（堆或块的布局）。
   19| 3. 根组的 attrs 相同。
   20| 4. `file_list.pkl` 的键和键顺序相同。每行的 `h5_path` 为绝对路径，并解析（realpath）到对应的新 `0.h5`，即 `P/data/h5_trainorder/<root_id>/0.h5`；其他字段不变。
   21| 
   22| 这四条由 `verify_repack.py`（`9a38222fc54052925f5a2ae464a09d1dcdb91f7c262243107ee29bd0d40e6f12`）在服务器上逐根检查，结果写在 verify 输出的 `passed` 和 `problem_count` 中。`repack_h5.py`（`36560d152b3ca4362db97fda7747055abeb0a57d90b1c796e87079ba99e77aec`）只改写 `h5_path`，保留 `file_list.pkl` 的键、键顺序和其他字段。verify 核对的是 `h5_path` 解析后的目标，不核对路径的字面写法。
   23| 
   24| ## 2. 不等价之处
   25| 
   26| 1. **物理布局和整文件 SHA 不同。** 新 `0.h5` 按训练读取顺序重排，整文件字节和 SHA-256 都与旧文件不同，所以 `artifact_sha256` 有一张新旧映射表（第 4 节）。`file_list.pkl` 也因为 `h5_path` 改变而有新的 SHA。
   27| 2. **小数据集的存放位置有偏移。** 小于 2,048 B 的数据集由 HDF5 的小数据聚合器放置，可能离本样本的大数据有一段距离。偏移只报告（count、max、p99、median，单位 MiB），不作判定；它只是存放位置不同，数值没有差别。20 根中最大的 max 是 52.64 MiB（根 0006-r2）。
   28| 3. **HDF5 版本不同。** 服务器上重排和 verify 用的是 HDF5 2.0.0；本机测试用的是 HDF5 1.10.7，只覆盖逻辑，不能代替服务器上的结果。
   29| 
   30| ## 3. 账本口径
   31| 
   32| 账本中的 COMMITTED 只表示这块空间已结算，不表示数据已被接收。20 个新根在根表中一律是 (ledger COMMITTED, acceptance COMMITTED)。数据层面的接收以本补充为依据（`basis`）。
   33| 
   34| ## 4. 等价表
   35| 
   36| 逐根的等价表由 `make_addendum.py` 只从 `cl104_repack/evidence/` 下的状态读取证据生成：
   37| - 每个证据文件都先按 `FILE_NAME_MAP.json` 核对 SHA 和大小；
   38| - 每根都必须通过 `evidence_valid`；
   39| - 共享的 order-only 结果只核一次。
   40| 
   41| 表的内容逐字收录在本文附录 A，没有任何改动。
   42| 
   43| - `EQUIVALENCE_TABLE.md`：`b59616164d80bb85595788af531e7231df46fcf418de0a014bc174a42e4372a9`
   44| - `EQUIVALENCE_TABLE.json`：`2e57cd44ec5094f799434932118caf3f5a0feb8787a7b61d69ee51df87986587`
   45| 
   46| 20 根全部有证据，都满足：verify `passed=true`、`problem_count=0`、同输入 order-only `passed=true`（一次共享结果的副本）、`u_before_close = u_after_close`；committed 合计 481,355,632,640 B。
   47| 
   48| 每根的原依据（v2 根表 `T8_ROOTS_FINAL.json`，`8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67`，中该根的 basis）列在表的最后一列：18 根是 BATCH_RECEIPT 或 D_PARENT_RECEIPT，0001 和 0008 是 `ACCEPTANCE_*.json`。0001、0008 原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件。
   49| 
   50| ## 5. 剩余阶段终态与顺序证据
   51| 
   52| **剩余阶段终态：** `completed_verified`。服务器路径为 `P/code/task_CL106_repack_rest_s01/job/terminal.json`；本地证据为 `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/ee974d2665995e3d_terminal.json`（`28cf6e1207a0d6c1c7da2f4484a41e31ce117b00b821061887b7cad99751c99a`），服务器时间 2026-11-07 21:14:59 CST。
   53| 
   54| 顺序证据分三环。每一环只证明它那一栏写的范围。
   55| 
   56| | 环 | 内容 | 证据 | 范围 |
   57| |---|---|---|---|
   58| | ① 预检 `--order-only` | 2026-11-06 23:14:22 CST，剩余阶段预检时运行一次。只读原始的 `file_list`，按 seed 20261006 重放 705,832 行，与旧 manifest 对比，0 处不一致 | `order_only.jsonl` `5aa2b4b54a6b621d361b33bfddfae3cd2f29927fca5a45cd671376b444413543` | 只覆盖原始输入，不读任何新文件。各根 done 记录中的 `order_only_same_inputs` 都是这一次结果的副本 |
   59| | ② 各根 `verify --root` | 核对新 `file_list.pkl` 的键和键顺序与原来相同（`verify_repack.py` 第 160–161 行）。20 根都是 `passed=true`、`problem_count=0` | 各根的 verify 输出，见第 4 节 | 只核对 `file_list` 的键与键顺序，以及数据内容的等价，不经过正式训练的读取路径 |
   60| | ③ 正式读取路径上的序列身份 | 第一次预跑 s01：用 v3 配置和 rev10 读取路径构建数据集，生成 705,832 行，与旧 manifest 逐行比较 `(root_id, h5_name, record_key)`，0 处不一致，状态 `identity_passed` | 见下文 | 见下文 |
   61| 
   62| **第 ③ 环（第一次预跑 s01 的身份结果）：**
   63| 
   64| - **证据位置：** `cl107_formal_v3/evidence/prerun_status/read_01/attempt_01/files/`
   65|   - `identity.json`：`c118f8a7f227ff50d77df0ef09add1564ad649a2b233919d1704cd1603499885`
   66|   - `terminal.json`：`3cab5f399a099ec93edb7604e1c193bb65e2db60fad2ab571e3e2f56146959b6`
   67| - **结果：** 状态 `identity_passed`。新旧各 705,832 行，0 处不一致。
   68|   - 新 manifest：`3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e`
   69|   - 旧 manifest：`a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430`
   70| - **`loader_record` 五项判定全部通过**（torch 2.11.0+cu128）：
   71|   - sampler 为 `SequentialSampler`；
   72|   - batch_sampler 为 `BatchSampler`；
   73|   - `in_order` 为 True；
   74|   - `train_shuffle` 为 False；
   75|   - `worker_init_fn` 为 None。
   76| - **范围：** 这一环只证明「v3 配置下、按 rev10 读取路径构建的数据集索引序列」与旧运行一致，并且读取顺序设置满足上面五项。它有三个限定：
   77|   1. 预跑没有重新哈希 H5，文件字节由正式入口（`entry_samples.check_read_binding`）在训练开始时实际哈希核对；
   78|   2. 预跑省略了模型构建（`train_entry.py` 在装配数据之前先构建模型，见 `SOURCE_AUDIT_C1_P1.md` (i)）；
   79|   3. 它不证明完整训练过程的可复现性。
   80| - **s02 复核：** 第二次预跑 s02 已再核一遍身份：`cl107_formal_v3/evidence/prerun_status_s02/read_01/attempt_01/files/30b54f6fd2e28fc3_identity.json`，SHA-256 `e579f47df7ac77937e43a817ac1ab54ee42f85f74ec05a079cf637632d5d36b7`，状态 `identity_passed`，新旧各 705,832 行、0 处不一致；新 manifest 与 s01 相同，为 `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e`。两次结果一致。
   81| - **workers 判定：** 两次预跑的 workers 判定均为 `inconclusive`；workers 4 由用户 2026-11-08 11:04 裁定采用（`plan_2026-10-31_first_training/RULINGS_2026-11-08_1104_workers4.md`，`281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1`），与本环无关。
   82| 
   83| ## 6. 签字
   84| 
   85| **签字原文的效力：**
   86| 
   87| > 签字人在本补充第 1 节所定义的「内容等价」范围内，接收第 4 节等价表所列的 20 个新文件（新 `0.h5` 及其 `file_list.pkl`，以附录 A 表中的新 SHA-256 为准），作为对应原冻结根的训练输入。
   88| >
   89| > 原有的接收条件全部保留：各根的原依据见第 4 节；其中 0001、0008 原为 CLOSED_RESIDUAL 经裁定接收（残余接收），重排只改物理布局，不改变内容与接收条件。
   90| >
   91| > 第 5 节第 ③ 环按本文所写的范围记录在案，签字不扩大它的范围。本签字不授权训练；正式训练另需单独批准。
   92| 
   93| | 项 | 由用户填写 |
   94| |---|---|
   95| | 签字人 | 陸一銘 |
   96| | 日期时间（含时区） | 2026-11-08 11:26（UTC+08:00）。取自签字消息的发送时间；用户原文此处为占位「HH:MM」，未填具体时刻 |
   97| | 签字原文 | 签字人：陸一銘；日期时间：2026-11-08 HH:MM（UTC+08:00）；签字原文：本人已阅读冻结等价补充 v1.1（`FREEZE_EQUIVALENCE_ADDENDUM_v1_1_FOR_SIGNATURE.md`，SHA-256 `8e2839f9b1900d74cef4dc502e4bfc7a950d6988f14dfb76d202a32361eb1d9c`）全文，按第 6 节所述效力与范围签字。 |
   98| 
   99| 签字对象：`FREEZE_EQUIVALENCE_ADDENDUM_v1_1_FOR_SIGNATURE.md`（SHA-256 `8e2839f9b1900d74cef4dc502e4bfc7a950d6988f14dfb76d202a32361eb1d9c`）。本文件是在该文件的基础上只填写本签字表而成，其余字节与签字对象相同。
  100| 
```

#### B14a. `plan_2026-10-31_first_training/RULINGS_2026-11-08_1100_order_D1.md` (full text, SHA-256 a808ae189617fa7602243e065a4fb72665aa140fcc7b36ceee7a32b91fac9061)

```markdown
# 用户裁定原文：2026-11-08 11:00（UTC+08:00），训练样本顺序 D1

- 背景：训练样本顺序是「按 20 个根分块、每个 epoch 相同」（上游 train.py 第 42–44 行不打乱；base_dataset.py 第 528 行对每个路径各打乱一次）。跨家族咨询 CL110（`cl110_order_review\response_01\response.md`，`4a8520a5…`）推荐 M1（每个 epoch 按预先写定的种子打乱根的先后，根内顺序不变），并认为 A 可作后备。审查方 10:5x 回复倾向 A，提出 D1（三个种子统一 A 或统一 M1）和 D2（三个种子是否共用数据顺序种子，须在第二个种子开训前裁定）。
- 用户原文（逐字）：

关于D1裁定，我倾向于选A

- 效力：三个预测器种子统一采用 A（固定、按根分块、每个 epoch 相同的顺序），登记为对上游单路径全局一次打乱的偏离，并附逐根构成表（`cl110_order_review\ROOT_COMPOSITION.md`，`cfbc99b4…`）。D2 未裁定。
```

#### B14b. `plan_2026-10-31_first_training/RULINGS_2026-11-08_1104_workers4.md` (full text, SHA-256 281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1)

```markdown
# 用户裁定原文：2026-11-08 11:04（UTC+08:00），采用 workers 4

- 背景：两次预跑的 workers 判定都是 inconclusive，原因都在 PSS 采样记账规则上：
  - s01：workers 2 的 PSS 区间内只有 123 次，旧计数门槛要求 124 次；
  - s02：workers 4 的 PSS 有 1 次不完整采样。
- 四份吞吐记录（审查方 11:0x 在设备上核过）：
  - s01：w2 159.75 样本/s，PSS 峰值 1,393,605 KiB；w4 277.85 样本/s，峰值 1,673,822 KiB，**PSS 记录完全有效**；
  - s02：w2 161.07 样本/s，峰值 1,320,397 KiB；w4 281.74 样本/s，峰值 1,598,330 KiB。
  - M×2 约 58,072,280–58,215,416 KiB（即 M 约 27.7 GiB），四份峰值都约为 M 的 6%。
- 两次身份核对都是 `identity_passed`，新 manifest 都是 `3ffda6be…`。
- 证据：
  - `cl107_formal_v3\STATUS_READ_01_REPORT_PRERUN.md`（`c3df356b…`）
  - `cl107_formal_v3\STATUS_READ_01_REPORT_PRERUN_S02.md`（`12d01be0…`）
- 审查方建议：由用户依据 s01、s02 的合并证据直接裁定采用 workers 4；启动核对改为可以接受绑定了 SHA 的用户裁定文件，取代 `workers4_confirmed`；其他核对不变；不再改规则重跑。
- 用户原文（逐字）：

采用worker4吧，继续推进

- 效力：正式 v3 的 `load_num_workers=4` 以本裁定为依据。本裁定只覆盖 s01、s02 两次预跑 workers 判定中的 inconclusive；身份、配置、根表、来源链等核对照常执行。
```

#### B15. `cl86_training_gate_prep/RULINGS_2026-10-30_1357_training_config.md` (full text, SHA-256 23f4994a9b0f4316d55bdfe56ebad551a40bab6a35ef4579c93b853f91b68d10)

```markdown
# 用户裁定记录：训练配置五项（2026-10-30 13:57，UTC+08:00）

用途：CL v0.86 交付（`CL86_REPORT.md` 1e580994b6f63526719ddd9dcc8f9f773806aa9d8a831d60ec0c6d9538e8cf88）之后，用户对审查方 13:5x 列出的五项待裁定事项的裁定原文。供后续本地任务（v0.86 的「待核」填实、训练入口实现、配置清单审查）按本文件引用；本文件本身不是批准任何任务、冻结或训练放行。新形成记录的签署日期用实际日期，不倒签。

## 用户原文（逐字）

这几项现在可以定，不必等 C-2 恢复方案才能澄清；实际执行仍按你说的优先顺序。
1. A1：采用无验证训练，撤掉不必要的"开／关验证轨迹等价"要求。
你这一点成立。我之前把"事后评估口径一致"和"有无验证时训练轨迹相同"混在了一起，要求过强，已记下并纠正。
冻结的实现要求改为：训练期不构建或读取 dev loader，sanity validation 为 0，无依赖验证指标的训练调度、早停或模型选择；测试本方案自身的重复性与无 dev 依赖即可。不需要证明它复现上游带验证的训练轨迹。
dev 最优登记为"训练结束后，在预先规定的 checkpoint 集合上，用冻结评分器和冻结 dev 名单计算的补充结果"，不称为上游 monitor 会选中的 checkpoint。主检查点仍是最后 epoch。这不取消四道门或提前批准训练。
2. checkpoint：两处偏离同意登记。

* 每个完成的 epoch 保存 checkpoint，不按 dev 指标淘汰；monitor=None。具体保存参数须按绑定 Lightning 版本核实，不能只改 monitor 就认为实现完成。
* 禁止按 mtime 自动找文件续训。新训练显式 ckpt_path=None；恢复必须指定路径、SHA 和对应运行身份。
* 保留范围、恢复所需状态及空间预算须在训练前闭合。每 epoch 全存是今天明确同意的规则，不倒填成 10/28 的逐字裁定。

3. "不重排"的所指已经查到历史依据。
10/26 21:33:10 的最终方案明确写的是："撤回'距离＋ID破平、强制中心槽0'"，以及"swap只原位替换，不重新排序其他槽"。你在 21:33:39 回复"ok，那就这样子做"。因此，它针对的是 agent／槽位及 S0 输入基线，不是禁止训练样本顺序打乱。
来源消息：Sentinel_6f2036bccc288191a708f7ab1a6a6561；确认消息：Sentinel_faa39b83b0d4819199cbb73fa451e72a。
但你另一句"DataLoader 没传 shuffle，所以每个 epoch 顺序相同"仍不能成立。Lightning 在分布式策略下可能替换 sampler；须核最终 strategy、sampler、shuffle、set_epoch、drop_last 和种子，才能描述实际顺序。服务器版本尚未核出，先不作结论。[Lightning 官方说明](https://lightning.ai/docs/pytorch/2.0.5/api/lightning.pytorch.trainer.trainer.Trainer)
4. 同意把"不随机截掉冻结训练成员"写入冻结要求。
在当前按训练根截取的分支，max_data_num ≥ 该根 |H| 应落实；但这个不等式不能独自证明成员完整。还要核实际构建的数据集身份与获准 H 完整对应，无遗漏、重复或额外成员。
数据集成员和每 epoch 实际采样是两层：sampler、drop_last、分布式补齐造成的曝光变化另外登记。numpy 种子应在构建数据集前设定；只设一次种子也不能替代对加载调用次序的绑定。
5. 同意第 8 批 S 的来源写法。
取该批正式 ACCEPTANCE 记录中 expected_set_sha256 绑定的 ACCEPT_EXPECT expected_set.json；同时核 token、产物身份、规则版本和接受结果。按内容 SHA 定位，不按"最新文件"或目录猜测。它是已验收依据的取用，不是新造一套 S。
D2 的引用应改成对应补登记文件及第 217 行，并绑定文件 SHA；不改其完成时点的内容。
上条已逐字贴回 10/28 的原消息，足以补 #9、#10、A5、#21–#23，以及种子顺序和 100 epoch 的规则来源。原文日期准确到 18:59:18；新形成记录的签署日期仍用实际日期，不倒签。
其他配置项不在这条里一揽子批准，留到入口实现与配置清单一起审。第 9–20 批缺失的产物 SHA 随后续获批读取补齐，不为此单独开 SSH。

请注意，我的看法和裁定不一定对，如果你觉得不好，你也可以提出然后给一个更好的方法，你作为我的科研合伙人，你需要有独立思考的思辨性和批判性。

## 审查方附注（非用户原文；只作定位与落实；与上文冲突以上文为准）

- 审查方认错：13:5x 回复中「训练 DataLoader 没传 shuffle，每个 epoch 用同一（加载时打乱的）顺序」是把 `train.py` 的 DataLoader 参数当成了实际采样顺序；在 `strategy="ddp"` 等分布式策略下 Lightning 会替换 sampler（DistributedSampler 的 shuffle、set_epoch、drop_last 与补齐都改变顺序与曝光），服务器 Lightning 版本未核出，实际顺序不能描述。该句撤回；改为「实际顺序待按绑定版本核 strategy / sampler / shuffle / set_epoch / drop_last / 种子后登记」。
- 第 1 条落实位置：`config\RESOLVED_MODEL_CONFIG_v2_DRAFT.json` 与 `CONFIG_DECISIONS_PENDING.md` 中 A1 相关项改为「训练期不构建或读取 dev loader；`num_sanity_val_steps=0`；无依赖验证指标的调度、早停、模型选择；重复性与无 dev 依赖的测试另定判据」；`TRAIN_PY_VALIDATION_REVIEW.md` §3 的「开/关验证实测」改为非必需；dev 最优的登记措辞按用户原文；主检查点 = 最后 epoch 不变；四道门与训练放行不变。
- 第 2 条落实位置：入口偏离登记（`ENTRYPOINT_DEVIATION_REGISTER`）两条——(a) 每个完成的 epoch 保存、不按 dev 指标淘汰、`monitor=None`，保存参数按绑定 Lightning 版本核实后才算实现；(b) 不按 mtime 自动续训，新训练显式 `ckpt_path=None`，恢复须指定路径、SHA 与运行身份；保留范围、恢复所需状态、空间预算在训练前闭合（进账本）。
- 第 3 条：「读取时不重排」的所指按用户查到的 10/26 21:33:10 / 21:33:39 消息（Sentinel_6f2036bccc288191a708f7ab1a6a6561 / Sentinel_faa39b83b0d4819199cbb73fa451e72a）登记为 agent / 槽位与 S0 输入基线，不是训练样本顺序；`CONFIG_DECISIONS_PENDING.md` 6.2「B5 读取时不重排的含义」待核项据此关闭，样本顺序另列为「实际采样顺序待核」。
- 第 4 条落实位置：冻结记录 B 段新增要求——每个训练根 `max_data_num ≥ |H|`，并核实际构建的数据集身份与获准 H 完整对应（无遗漏、重复、额外成员）；「成员」与「每 epoch 曝光」分两层登记；numpy 种子在构建数据集前设定，并绑定加载调用次序。
- 第 5 条落实位置：7a 登记 C 段与 `SEVENA_REGISTRATION_v1_DRAFT.md`——第 8 批 S = 正式 ACCEPTANCE 记录中 `expected_set_sha256` 绑定的 ACCEPT_EXPECT `expected_set.json`，同时核 token、产物身份、规则版本、接受结果，按内容 SHA 定位；`STAT_GATE_RECORD_v1_DRAFT.md` D2 引用改为补登记文件及第 217 行并绑定文件 SHA，内容不改。
- 10/28 18:59:18 原消息：用户称「上条已逐字贴回」，但该消息未到达审查方所在的本对话（本对话中用户 13:45 与 13:57 之间没有其他消息）；审查方已请用户重贴或指明文件路径，收到后另存为 `RULINGS_2026-10-28_1859.md` 并核 SHA。
- 其他配置项不在本条批准；第 9–20 批产物 SHA 随后续获批读取补齐。
```

#### B16. `cl98_server_test_d0_tools/cl99_formal/job_formal.py` lines 1-13, 521-711, 753-799, 815-862, 872-948 of 984 (file SHA-256 de7f8d0d994365a58e3b57f2e07fb99f329feb7e0e685e7ecd3a49e27502de3e)

`job_formal.py` is the start job; B1 records it as unchanged, `de7f8d0d…`. Excerpted sections: module docstring (controlled stop, terminal states) 1–13; `environment_problem`, `epochs_of`, `step_problems`, `exposure_problems`, `identity_problems`, `event_problems` (including accepted controlled stops), `lineage_problems` (checkpoint lineage), `budget_problems`, `end_record_problems` 521–711; `seen_oom`, `TERMINAL_BY_RC`, `acceptance` 753–799; `parent_problems` (resume rules, F8(2)) 815–862; `do_run` (precheck of the stop path, exit-code mapping, acceptance call, end states) 872–948. 376 lines in total. Lines left out: 14–520 (imports, constants, helpers, card check, ledger, config, sampler, start/wait), 712–752 (`measure`, `affected_epochs`, `list_root`), 800–814 (`DECISIONS`, `decision_problems`), 863–871 (`present`), 949–984 (`finish`, `main`).

```python
    1| """CL v0.99 formal job: one formal run through the rev10 entry, train or (separately approved) resume flow, to 100 epochs or to an accepted
    2| controlled stop.  Deployed by remote_formal_start.py, started detached in its own session with stdin /dev/null, its stdout and stderr in
    3| the job directory; no SSH is attached.  The T8 wait-on-the-card and detached structure, unchanged where it can be.
    4| 
    5| Before anything: the written decisions of the formal application (no defaults here), the control path empty, and for a resume the parent
    6| check of F8(2) (parent config, run record, checkpoint and lineage bound by SHA to the registered parent run; same entry_code_sha256, else
    7| stop).  Only an idle card starts the run (path A).  Nothing is signalled, cleaned or restarted; a state not known never leads to a
    8| second start.  Someone else seen on the card during the run is recorded and placed in epochs; what that means is the written
    9| others_on_card_policy: continue_disclose ends completed with a timing disclosure, mark_disturbed ends stopped_disturbed.  Neither
   10| interrupts the run: this job has no way to, and writes no stop request.
   11| 
   12| After the run: checks from the run's own files, streamed, for its terminal state: finished (exit 0, 100 epochs) or controlled_stopped
   13| (exit 12).  Exit 11 and every other code are failures.  completed_* approves no evaluation, no resume and no further run."""
  ...
  521| def environment_problem(report):
  522|     """The run opens with the same table, as T2 did: every entry must match and there must be nothing new.  Without the run record the result is not known, and that is a stop too."""
  523|     try:
  524|         with open(report['run_dir'] + '/run_record.json', 'rb') as fh:
  525|             environment = json.loads(fh.read())['import_report']['environment']
  526|     except (OSError, TypeError, KeyError, ValueError) as exc:
  527|         return 'the run record does not show the table result: %r' % (exc,)
  528|     wanted = len(PAYLOAD['common']['approved_environment_exceptions'])
  529|     matched, unmatched, unused = environment.get('matched') or [], environment.get('unmatched') or [], environment.get('unused_approved_entries') or []
  530|     if len(matched) != wanted or unmatched or unused:
  531|         return 'environment table: %d of %d matched, %d unmatched, %d unused' % (len(matched), wanted, len(unmatched), len(unused))
  532|     return None
  533| 
  534| 
  535| def epochs_of(report):
  536|     """The epochs this run trained: after its origin, up to what it says it completed."""
  537|     first = (PAYLOAD['parent']['checkpoint']['epoch'] if PAYLOAD.get('parent') else 0) + 1
  538|     return first, report.get('completed_epochs')
  539| 
  540| 
  541| def step_problems(run_dir, first, last):
  542|     """Every step's loss finite, in order, the steps the bound list gives per epoch, and its one tail batch, epoch after epoch."""
  543|     problems = []
  544|     n, batch = PAYLOAD['samples'], PAYLOAD['batch']
  545|     per_epoch = math.ceil(n / batch)
  546|     tail = n % batch
  547|     want = iter([(e, b) for e in range(first, last + 1) for b in range(per_epoch)])
  548|     count = 0
  549|     for r in jsonl_rows(run_dir + '/step_log_rank0.jsonl'):
  550|         count += 1
  551|         if (r.get('epoch'), r.get('batch_idx')) != next(want, None):
  552|             problems.append('step row %d is epoch %r batch %r, out of order' % (count, r.get('epoch'), r.get('batch_idx')))
  553|             break
  554|         size = tail if (r['batch_idx'] == per_epoch - 1 and tail) else batch
  555|         if r.get('indices_count') != size:
  556|             problems.append('epoch %r batch %r: %r samples, the bound list gives %d' % (r['epoch'], r['batch_idx'], r.get('indices_count'), size))
  557|             break
  558|         try:
  559|             raw = bytes.fromhex(r['loss_hex'])  # the tensor's own bytes; its type sets the width
  560|             value = struct.unpack({4: '<f', 8: '<d'}[len(raw)], raw)[0]
  561|         except (KeyError, ValueError, struct.error) as exc:
  562|             problems.append('epoch %r batch %r: loss not read: %r' % (r.get('epoch'), r.get('batch_idx'), exc))
  563|             break
  564|         if not math.isfinite(value):
  565|             problems.append('epoch %r batch %r: loss is %r' % (r.get('epoch'), r.get('batch_idx'), value))
  566|             break
  567|     if not problems and count != per_epoch * (last - first + 1):
  568|         problems.append('%d step rows, %d epochs of %d steps expected' % (count, last - first + 1, per_epoch))
  569|     return problems
  570| 
  571| 
  572| def exposure_problems(run_dir, first, last):
  573|     """Every epoch: every sample exactly once and in the bound order, batch by batch the consecutive positions of the list, 0 to N-1; the global step running on from the origin."""
  574|     n, batch = PAYLOAD['samples'], PAYLOAD['batch']
  575|     per_epoch = math.ceil(n / batch)
  576|     problems, rows, step = [], 0, (first - 1) * per_epoch
  577|     expect = iter([(e, b) for e in range(first, last + 1) for b in range(per_epoch)])
  578|     for r in jsonl_rows(run_dir + '/exposure_rank0.jsonl'):
  579|         want = next(expect, None)
  580|         if want is None or (r.get('epoch'), r.get('batch_idx'), r.get('global_step'), r.get('rank')) != (want[0], want[1], step, 0):
  581|             problems.append('exposure row %d: %r, expected epoch/batch %r at step %d' % (rows, (r.get('epoch'), r.get('batch_idx'), r.get('global_step')), want, step))
  582|             break
  583|         lo = want[1] * batch
  584|         if r.get('indices') != list(range(lo, min(lo + batch, n))):
  585|             problems.append('epoch %d batch %d differs from the bound order' % want)
  586|             break
  587|         rows += 1
  588|         step += 1
  589|     if not problems and rows != per_epoch * (last - first + 1):
  590|         problems.append('%d exposure rows, %d expected' % (rows, per_epoch * (last - first + 1)))
  591|     return problems, {'rows': rows, 'epochs': [first, last], 'samples_exposed': rows and n * (last - first + 1)}
  592| 
  593| 
  594| def identity_problems(run_dir):
  595|     """Index to identity: the manifest the run wrote, in dataset order, against the frozen manifest, line for line as a set; each root's samples together, in root order, exactly its count."""
  596|     problems = []
  597|     with open(run_dir + '/sample_manifest.jsonl', 'rb') as fh:
  598|         lines = fh.read().splitlines()
  599|     with open(DDIR + '/frozen/frozen_h_manifest.jsonl', 'rb') as fh:
  600|         frozen = fh.read().splitlines()
  601|     if len(lines) != PAYLOAD['samples'] or len(frozen) != PAYLOAD['samples']:
  602|         problems.append('manifest %d lines, frozen %d, N %d' % (len(lines), len(frozen), PAYLOAD['samples']))
  603|     if sorted(lines) != sorted(frozen):
  604|         problems.append('the run manifest and the frozen manifest hold different identities')
  605|     if len(set(lines)) != len(lines):
  606|         problems.append('an identity repeats in the run manifest')
  607|     order, counts = [], {}
  608|     for line in lines:
  609|         root = json.loads(line)['root_id']
  610|         counts[root] = counts.get(root, 0) + 1
  611|         if not order or order[-1] != root:
  612|             order.append(root)
  613|     if order != [r['root_id'] for r in ROOTS]:
  614|         problems.append('the samples of each root are not together in root order')
  615|     if counts != {r['root_id']: r['h_count'] for r in ROOTS}:
  616|         problems.append('samples per root differ from the bound counts')
  617|     return problems, {'manifest_lines': len(lines), 'frozen_lines': len(frozen), 'manifest_sha256': hash_file(run_dir + '/sample_manifest.jsonl'), 'samples_per_root': counts}
  618| 
  619| 
  620| def event_problems(run_dir, batch, first, last, terminal):
  621|     """What the entry itself recorded: the loader it really used, the shuffle order bound call by call over the roots, the epochs it finished, the stop it accepted if any."""
  622|     events = jsonl_of(run_dir, 'run_events.jsonl')
  623|     by = {}
  624|     for e in events:
  625|         by.setdefault(e.get('kind'), []).append(e)
  626|     problems = []
  627|     sampler = (by.get('sampler_record') or [{}])[0]
  628|     if not str(sampler.get('sampler_class')).endswith('SequentialSampler') or sampler.get('batch_size') != batch or sampler.get('loader_drop_last') is not False or sampler.get('num_workers') != PAYLOAD['common']['load_num_workers']:
  629|         problems.append('the loader was not the bound one: %r' % (sampler,))
  630|     trace = (by.get('shuffle_trace') or [{}])[0]
  631|     calls = trace.get('calls') or []
  632|     if trace.get('problems') != [] or [c.get('length') for c in calls] != [r['h_count'] for r in ROOTS]:
  633|         problems.append('the shuffle trace does not cover the roots in order')
  634|     seeded = (by.get('seeded') or [{}])[0]
  635|     if not calls or seeded.get('seed') != PAYLOAD['common']['seed'] or seeded.get('numpy_state_sha256') != trace.get('numpy_state_before_build') or calls[0].get('state_before') != trace.get('numpy_state_before_build'):
  636|         problems.append('numpy randomness was consumed between the seed and the first shuffle')
  637|     built = (by.get('dataset_built') or [{}])[0]
  638|     if built.get('samples') != PAYLOAD['samples']:
  639|         problems.append('the dataset has %r samples' % (built.get('samples'),))
  640|     end = (by.get('run_end') or [{}])[0]
  641|     if end.get('completed_epochs') != last or end.get('saved_epochs') != list(range(first, last + 1)) or end.get('terminal_state') != terminal:
  642|         problems.append('the run ended at %r' % (end,))
  643|     accepted = by.get('controlled_stop_accepted') or []
  644|     if (terminal == 'controlled_stopped') != (len(accepted) == 1) or (accepted and accepted[0].get('epoch') != last):
  645|         problems.append('stop requests accepted: %r for terminal state %s' % ([a.get('epoch') for a in accepted], terminal))
  646|     if (by.get('trainer_resolved') or [{}])[0].get('problems') != []:
  647|         problems.append('the trainer differs from the application')
  648|     limits, peaks = by.get('gpu_allocator_limit') or [], by.get('gpu_memory_peak') or []
  649|     if bool(limits) != (PAYLOAD['common']['gpu_allocator_limit_mib'] is not None):
  650|         problems.append('allocator limit rows %r for the bound value %r' % (limits, PAYLOAD['common']['gpu_allocator_limit_mib']))
  651|     if len(peaks) != 1 or type(peaks[0].get('max_memory_allocated')) is not int or type(peaks[0].get('max_memory_reserved')) is not int:
  652|         problems.append('the run events do not show the memory peaks')
  653|     return problems, {'allocator_peaks': peaks, 'manifest_sha256': built.get('manifest_sha256'), 'calls': calls, 'stop_seen': by.get('controlled_stop_seen') or [], 'stop_accepted': accepted}
  654| 
  655| 
  656| def lineage_problems(report, manifest_sha, first, last):
  657|     """One run start, one completion line per epoch from the first to the last, each at its last step, chained, each file there with its SHA."""
  658|     rows = [json.loads(x) for x in open(report['lineage'], 'rb').read().splitlines() if x.strip()]
  659|     problems = []
  660|     per_epoch = math.ceil(PAYLOAD['samples'] / PAYLOAD['batch'])
  661|     starts = [r for r in rows if r.get('kind') == 'run_start']
  662|     done = [r for r in rows if r.get('kind') == 'checkpoint_complete']
  663|     origin = PAYLOAD['parent']['checkpoint'] if PAYLOAD.get('parent') else None
  664|     if len(starts) != 1 or starts[0].get('manifest_sha256') != manifest_sha or (starts[0].get('resume_origin') or {}).get('checkpoint_sha256') != (origin or {}).get('sha256'):
  665|         problems.append('the lineage run start differs')
  666|     if [(r.get('epoch'), r.get('global_step')) for r in done] != [(e, e * per_epoch) for e in range(first, last + 1)]:
  667|         problems.append('the completion lines are not one per epoch at its last step: %r' % ([(r.get('epoch'), r.get('global_step')) for r in done][:5],))
  668|         return problems, None, starts[0] if starts else None
  669|     prev = None
  670|     for row in done:
  671|         if (row.get('prev_same_branch') or {}).get('checkpoint_sha256') != prev:
  672|             problems.append('epoch %d is not chained to the one before' % row['epoch'])
  673|         if hash_file(row['checkpoint_path']) != row['checkpoint_sha256']:
  674|             problems.append('epoch %d: the checkpoint differs from its completion line' % row['epoch'])
  675|         prev = row['checkpoint_sha256']
  676|     last_row = done[-1] if done else None
  677|     if last_row and (report.get('last_complete_checkpoint') or {}).get('checkpoint_sha256') != last_row['checkpoint_sha256']:
  678|         problems.append('the report names another last complete checkpoint than the lineage')
  679|     return problems, last_row, starts[0] if starts else None
  680| 
  681| 
  682| def budget_problems(report, run, first, last):
  683|     """The budget log's own rows, and the settlement: billing, which is no acceptance of anything inside and, for a stopped run, no training completed."""
  684|     rows = jsonl_of(report['run_dir'], 'budget_log.jsonl')
  685|     problems = []
  686|     if [r for r in rows if r.get('event') in ('after_save', 'post_complete') and r.get('passed') is not True]:
  687|         problems.append('a budget row did not pass')
  688|     posted = sorted({r.get('epoch') for r in rows if r.get('event') == 'post_complete'})
  689|     if posted != list(range(first, last + 1)):
  690|         problems.append('post-completion budget rows for epochs %r' % (posted[:5],))
  691|     used = [r['used_allocated_bytes'] for r in rows if type(r.get('used_allocated_bytes')) is int]
  692|     if used and max(used) > run['reservation']:
  693|         problems.append('used %d over the reservation %d' % (max(used), run['reservation']))
  694|     settlement = report.get('settlement') or {}  # the ledger's commit answer: an artifact and its billed bytes; it names no state
  695|     if not settlement.get('artifact_id') or type(settlement.get('committed_bytes')) is not int or settlement['committed_bytes'] > run['reservation']:
  696|         problems.append('settlement is %r' % (report.get('settlement'),))
  697|     return problems, {'used_allocated_bytes_last': used[-1] if used else None, 'settlement': report.get('settlement')}
  698| 
  699| 
  700| def end_record_problems(report, terminal, first, last):
  701|     try:
  702|         with open(report['run_dir'] + '/run_end_record.json', 'rb') as fh:
  703|             record = json.loads(fh.read())
  704|     except (OSError, ValueError) as exc:
  705|         return ['no run end record: %r' % (exc,)], None
  706|     problems = []
  707|     if (record.get('terminal_state'), record.get('completed_epochs'), record.get('target_epochs'), record.get('start_epoch')) != (terminal, last, PAYLOAD['target_epochs'], first - 1):
  708|         problems.append('the end record says %r' % ({k: record.get(k) for k in ('terminal_state', 'completed_epochs', 'target_epochs', 'start_epoch')},))
  709|     return problems, record
  710| 
  711| 
  ...
  753| def seen_oom(output):
  754|     text = (output or b'').decode('utf-8', 'replace').lower()
  755|     return 'out of memory' in text or 'outofmemory' in text
  756| 
  757| 
  758| TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped'}  # rev10 exit codes; 11 (early return) and every other code are failures
  759| 
  760| 
  761| def acceptance(run, report, terminal):
  762|     """Everything the run's own files must show for its terminal state.  Each read that fails is a failed check, never a pass."""
  763|     why, record = [], {}
  764|     run_dir = report['run_dir']
  765|     first, last = epochs_of(report)
  766|     if type(last) is not int or last < first or (terminal == 'finished') != (last == PAYLOAD['target_epochs']):
  767|         return ['the report says %r completed epochs for %s' % (last, terminal)], {}, None, None
  768|     for name, fn in (('environment', lambda: ([p for p in [environment_problem(report)] if p], None)),
  769|                      ('steps', lambda: (step_problems(run_dir, first, last), None)),
  770|                      ('exposure', lambda: exposure_problems(run_dir, first, last)),
  771|                      ('identity', lambda: identity_problems(run_dir)),
  772|                      ('events', lambda: event_problems(run_dir, PAYLOAD['batch'], first, last, terminal)),
  773|                      ('budget', lambda: budget_problems(report, run, first, last)),
  774|                      ('end_record', lambda: end_record_problems(report, terminal, first, last))):
  775|         try:
  776|             problems, facts = fn()
  777|         except (OSError, TypeError, KeyError, ValueError, AttributeError, IndexError) as exc:
  778|             problems, facts = ['not read: %r' % (exc,)], None
  779|         why.extend('%s: %s' % (name, p) for p in problems)
  780|         record[name] = {'problems': problems, 'facts': facts}
  781|     try:
  782|         built = (record['events']['facts'] or {}).get('manifest_sha256')
  783|         if built != (record['identity']['facts'] or {}).get('manifest_sha256'):
  784|             why.append('identity: the manifest SHA in the events differs from the file')
  785|         problems, row, start = lineage_problems(report, built, first, last)
  786|     except (OSError, TypeError, KeyError, ValueError, AttributeError) as exc:
  787|         problems, row, start = ['not read: %r' % (exc,)], None, None
  788|     why.extend('lineage: %s' % p for p in problems)
  789|     record['lineage'] = {'problems': problems, 'last_checkpoint': row}
  790|     return why, record, row, start
  791| 
  792| 
  793| # ---------------------------------------------------------------- before the run: decisions and, for a resume, the parent (F8(2))
  794| 
  795| 
  796| DECISIONS = ('others_on_card_policy', 'run_wait_s', 'load_num_workers', 'gpu_allocator_limit_mib', 'formal_stage_cap_bytes', 'memory_constraint_f8_3')
  797| OTHERS_POLICIES = ('continue_disclose', 'mark_disturbed')
  798| 
  799| 
  ...
  815| def parent_problems(current_entry_sha):
  816|     """F8(2), before the card, the config and the reservation: the parent config is bound by the registered parent run, checkpoint and lineage, by SHA, and its entry_code_sha256 is the current one.  Anything missing stops; a cross-entry resume needs its own approval."""
  817|     parent = PAYLOAD.get('parent')
  818|     if not parent:
  819|         return ['a resume names no registered parent']
  820|     problems = []
  821|     for key in ('root_id', 'output_dir', 'lineage_sha256', 'config', 'run_record', 'checkpoint', 'config_fields'):
  822|         if not parent.get(key):
  823|             problems.append('parent %s is missing' % key)
  824|     if problems:
  825|         return problems
  826|     lineage_path = os.path.join(parent['output_dir'], 'RUN_LINEAGE.jsonl')
  827|     for path, want in ((lineage_path, parent['lineage_sha256']), (parent['config']['path'], parent['config']['sha256']), (parent['run_record']['path'], parent['run_record']['sha256']), (parent['checkpoint']['path'], parent['checkpoint']['sha256'])):
  828|         try:
  829|             check_components(path)
  830|             got = hash_file(path)
  831|         except (OSError, Refused) as exc:
  832|             problems.append('%s: not read: %r' % (path, exc))
  833|             continue
  834|         if got != want:
  835|             problems.append('%s: SHA %s, registered %s' % (path, got, want))
  836|     if problems:
  837|         return problems
  838|     rows = [json.loads(x) for x in open(lineage_path, 'rb').read().splitlines() if x.strip()]
  839|     ck = parent['checkpoint']
  840|     done = [r for r in rows if r.get('kind') == 'checkpoint_complete' and r.get('checkpoint_sha256') == ck['sha256']]
  841|     if len(done) != 1 or (done[0].get('checkpoint_path'), done[0].get('epoch'), done[0].get('run_id'), done[0].get('root_id')) != (ck['path'], ck['epoch'], ck['run_id'], parent['root_id']):
  842|         problems.append('the parent checkpoint is not once in the registered lineage with this path, epoch, run and root')
  843|     starts = [r for r in rows if r.get('kind') == 'run_start' and r.get('run_id') == ck['run_id']]
  844|     with open(parent['run_record']['path'], 'rb') as fh:
  845|         run_record = json.loads(fh.read())
  846|     with open(parent['config']['path'], 'rb') as fh:
  847|         config = json.loads(fh.read())
  848|     if run_record.get('config_file_sha256') != parent['config']['sha256']:
  849|         problems.append('the parent run record was made with another config')
  850|     if run_record.get('run_identity') != parent['root_id'] or os.path.dirname(parent['run_record']['path']) != os.path.join(parent['output_dir'], 'runs', ck['run_id']):
  851|         problems.append('the parent run record is not the record of that run')
  852|     if len(starts) != 1 or starts[0].get('binding_config_sha256') != run_record.get('binding_config_sha256'):
  853|         problems.append('the parent lineage start and its run record bind different configs')
  854|     parent_entry = ((config.get('fields') or {}).get('entry_code_sha256') or {}).get('value')
  855|     if parent_entry != current_entry_sha or (run_record.get('values') or {}).get('entry_code_sha256') != current_entry_sha:
  856|         problems.append('the parent ran other entry code: a cross-entry resume needs its own approval')
  857|     roots = parent['config_fields'].get('parent_roots') or []
  858|     if [(r.get('root_id'), r.get('path'), r.get('lineage_sha256')) for r in roots] != [(parent['root_id'], parent['output_dir'], parent['lineage_sha256'])]:
  859|         problems.append('the resume config binds another parent root than the registered one')
  860|     return problems
  861| 
  862| 
  ...
  872| def do_run(step, ctx):
  873|     run = RUNS_BY_ID[step['id']]
  874|     problems = decision_problems()
  875|     if run['mode'] == 'resume':
  876|         problems += parent_problems(PAYLOAD['common']['entry_code_sha256'])
  877|     if present(run['control_path']):
  878|         problems.append('a stop request is already at %s' % run['control_path'])
  879|     if problems:  # before the card, the config, the reservation and the root
  880|         ctx['end'] = {'state': 'stopped_precheck', 'reason': '; '.join(problems)[:1500], 'run': run['id']}
  881|         emit('step_result', id=step['id'], kind='run', ok=False, returncode=None, why=problems, not_started=True)
  882|         return False
  883|     check = wait_for_card(run, ctx)  # path A only: an idle card
  884|     if check is None:
  885|         emit('step_result', id=step['id'], kind='run', ok=False, returncode=None, why=[ctx['end']['reason']], wait_limit_passed=False, not_started=True, gpu_state=ctx['end']['reason'])
  886|         return False
  887|     try:
  888|         problems = ledger_problems(run)
  889|     except Exception as exc:
  890|         problems = ['the ledger did not answer: %r' % (exc,)]
  891|     if problems:
  892|         ctx['end'] = {'state': 'stopped_ledger', 'reason': '; '.join(problems)[:1500], 'run': run['id']}
  893|         emit('step_result', id=step['id'], kind='run', ok=False, returncode=None, why=problems, wait_limit_passed=False, not_started=True, gpu_state=check['state'], path=check['path'])
  894|         return False
  895|     doc = run_config(run, ctx)
  896|     data = config_bytes(doc)
  897|     path = DDIR + '/configs/' + run['id'] + '.json'
  898|     config_sha = write_read_back(path, data)
  899|     env = {k: v for k, v in os.environ.items() if k not in run['env']}  # as T8: the launcher sets the bound process environment itself
  900|     ctx['started'].append(run['id'])
  901|     sampler = Sampler(run['id'], check['card']['uuid'])
  902|     argv = [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py', '--mode', run['mode'], '--config', path, '--config-sha256', config_sha] + list(run.get('resume_args') or [])
  903|     pid, rc, output, clock = start_wait(run['id'], argv, env, PAYLOAD['decisions']['run_wait_s'], sampler)
  904|     report = report_of(output)
  905|     terminal = TERMINAL_BY_RC.get(rc)
  906|     why = []
  907|     if rc is None:
  908|         why.append('the run wait limit passed; the process is left as it is and may still be running; no second start')
  909|     elif terminal is None:
  910|         why.append('returned %r: a failure (11 is an early return without an effective stop request)' % (rc,))
  911|     elif report is None or report.get('status') != terminal:
  912|         why.append('returned %r with report status %r' % (rc, (report or {}).get('status')))
  913|     record, last_row, start = None, None, None
  914|     if terminal and report and report.get('status') == terminal:
  915|         more, record, last_row, start = acceptance(run, report, terminal)
  916|         why.extend(more)
  917|     output_dir = WD + '/' + run['id']
  918|     listing = list_root(output_dir) if os.path.isdir(output_dir) else []
  919|     time.sleep(PAYLOAD['wait']['sample'])  # a run that has just ended may still be listed for a moment
  920|     after = card_check(run, run_pid=pid)
  921|     emit('gpu_gate_after', after)
  922|     memory = sampler.record()
  923|     measured, windows = measure(report, listing, clock) if report and report.get('run_dir') else (None, {})
  924|     disturbed = bool(sampler.others_count) or bool(after['processes'] and after['state'] == 'occupied_wait')
  925|     affected = affected_epochs(sampler.others, windows) if disturbed else {}
  926|     err_text = None
  927|     if rc not in (0, 12):
  928|         EXTRA_READ.add(DDIR + '/logs/' + run['id'] + '.stderr')
  929|         err_text, _meta = bounded_read(DDIR + '/logs/' + run['id'] + '.stderr', CAPS['run_output'])
  930|     oom = rc not in (0, 12, None) and (seen_oom(output) or seen_oom(err_text))
  931|     ledger_after(run)
  932|     policy = PAYLOAD['decisions']['others_on_card_policy']
  933|     emit('step_result', {'id': step['id'], 'kind': 'run', 'ok': not why, 'returncode': rc, 'terminal_state': terminal, 'why': why, 'wait_limit_passed': rc is None, 'pid': pid, 'config_sha256': config_sha, 'path': check['path'], 'gpu_state': check['state'], 'batch': PAYLOAD['batch'],
  934|                          'acceptance': record, 'report_status': (report or {}).get('status'), 'completed_epochs': (report or {}).get('completed_epochs'), 'last_complete_checkpoint': (report or {}).get('last_complete_checkpoint'),
  935|                          'memory': memory, 'disturbed': disturbed, 'affected_epochs': affected, 'others_policy': policy, 'oom': oom, 'measured': measured, 'clock': clock, 'card_total_mib': check.get('total_mib')})
  936|     ctx['result'] = {'terminal_state': terminal, 'completed_epochs': (report or {}).get('completed_epochs'), 'last_complete_checkpoint': (report or {}).get('last_complete_checkpoint'), 'disturbed': disturbed, 'affected_epochs': affected, 'others_policy': policy}
  937|     if why:
  938|         ctx['end'] = {'state': 'run_wait_limit_passed' if rc is None else 'stopped_oom' if oom else 'run_failed' if terminal is None else 'stopped_step', 'reason': 'step %s: %s' % (step['id'], '; '.join(why)[:1200]), 'run': run['id']}
  939|         return False
  940|     if after['stops']:
  941|         ctx['end'] = {'state': 'stopped_card', 'reason': after['state'], 'run': run['id'], 'stops': after['stops']}
  942|         return False
  943|     if disturbed and policy == 'mark_disturbed':
  944|         ctx['end'] = {'state': 'stopped_disturbed', 'reason': 'run %s was seen sharing the card; by the written policy its readings are marked unknown; the run itself was not interrupted and its records stay' % run['id'], 'run': run['id']}
  945|         return False
  946|     return True
  947| 
  948| 
```

## C. Questions

> You are an independent reviewer from a different model family. Cite file + line for every finding; label [BLOCKER] (must fix before launch), [MAJOR], [MINOR]. Out of scope: re-arguing the user's rulings listed in section A; only implementation inconsistencies with them are in scope.
> L1. Consistency: does every value and every SHA agree across the application v3, the gate-3 record, the runner, the roots table, the entry config, the config diff and the launch-check output? List any mismatch.
> L2. Launch check: can the workers-ruling path accept anything it should not (a different prerun, a stale verdict, a changed ruling, a changed config/root/source binding)? Is the run1 superseded output and its one-field bug fully explained by the diff?
> L3. Reproducibility of the launch material: given that the stdin-writing helper is outside the delivered folder, is the binding of runner ↔ stdin still verifiable and sufficient? What minimal fix, if any, before launch?
> L4. Anything that could invalidate a multi-day run after the fact: checkpoint/lineage/budget handling, primary-checkpoint rule, controlled stop and resume rules, the pre-specified order-A diagnostics (timing, population, no post-hoc choice), and the acceptance checks the job will run at the end.
> L5. Is the signed addendum's signature record adequate (the signer's time field was a placeholder "HH:MM"; the reviewer recorded the message send time with a note)?
> End with: BLOCKERs (or "none"), then one paragraph: may the user sign gate 3 and approve the launch?
