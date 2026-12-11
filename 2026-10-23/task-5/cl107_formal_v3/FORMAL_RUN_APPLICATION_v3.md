# 正式运行申请 v3（2026-11-08，待用户批准，启动未授权）

本申请一次 `formal-s20261006-v3` 首种子主运行：rev10 入口，`--mode train`，`run_phase=formal`，目标 100 epoch。

**这次是从头运行：**
- `RUN_MODE="train"`，`PARENT=null`，不设 parent，不做 F8② 续跑；
- 旧运行 `formal-s20261006-main` 的 checkpoint、运行目录和输出都不用于这次运行，也不触碰。

**状态：** 本次 formal/train 所需取值已齐；其他模式与分支的模板占位保留。入口配置中仍有 6 个字段为 `__PENDING_DECISION__`，按 rev10 `entry_config.py`（`64a30fed…`）的规则：
- `approved_verification_rule_version`、`parent_roots`、`verification_roots` 只用于 resume（第 213–215 行）；
- `segment`、`coverage_declared` 只用于 segment 模式（第 296–299 行）；
- `test_application` 在 formal 分支按规则保持 pending，由正式申请代替（第 416–418 行），这是 formal 与非 formal 之间的例外。

本申请待用户批准。
- 冻结等价补充已签字：`FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`，SHA `d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6`。签字对象是 v1.1（`8e2839f9…`）。签字件与 v1.1 的实际差异以旁注 `SIGNED_ADDENDUM_PROVENANCE_NOTE.md`（`f7657627edcac08e7a3bb4253b6840d96ce68789e2e59df86f2d8a073f20e1ad`）为准：第 6 节签字表三行已填写，表后新增一段说明，其余字节相同。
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
   - **退出与受控停止：** 受控停止是「非零即失败」的唯一例外：退出码 12，且状态、完成 epoch、停止事件、checkpoint、lineage、预算核对全部通过（`cl99_formal/job_formal.py` `de7f8d0d…` 第 758 行 `TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped'}`，核对见同文件 `acceptance()`）。受控停止不等于完成 100 epoch，不提供主检查点，也不授权续训。`run_formal_v3.py` 第 29 行记录的内存策略字符串仍写「非零退出按失败处理」，是沿用的历史记录，未改写；以本说明为准。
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

## (e) 执行义务（运行期间）

1. **顺序核对（第 1、2 个 epoch 完成后执行）：**
   - 把实际运行的「索引 → 身份」manifest 与预先登记的 `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e` 逐行比对，必须一致；
   - 两个 epoch 的曝光行（`exposure_rank0.jsonl`）按这一映射核对，必须一致；只核对两个 epoch 都包含索引 0…N−1 不够；
   - 记录 Trainer 实际使用的 sampler。
2. **随机状态核对：** 核对运行事件中，设种子之后（`seeded` 事件的 `numpy_state_sha256`）与建数据集之前（`shuffle_trace` 的 `numpy_state_before_build`，以及第一次 shuffle 的 `state_before`）的 NumPy 状态相等（`job_formal.py` 第 635–636 行在收尾验收时也查这一项）。预跑省略了模型构建，所以预跑不能代替这项核对。
3. **不一致即停下报告：** 以上任一项不一致，立即停下并报告，不自行处理，不替换顺序，也不更换检查点。

依据：CL111 复审 `cl111_launch_review/response_01/response.md`（`57a331733b8eaeae84c9d219388e7f043934a0d0b7780061e1dcc76ec7b64e6a`）L4。收尾验收的 `identity_problems()` 和 `exposure_problems()` 只确认成员和顺序遍历，不把本次数据集的行顺序与 `3ffda6be…` 比对，所以上面第 1 项是独立的义务，不会被收尾验收代为完成。

## (f) 批准

门 3 待用户签定（`GATE3_SIGNOFF_RECORD_v3_DRAFT.md`）。本申请**待用户批准**，服务器启动授权未授予。批准时需给出批准行 `批准 CL107：正式运行 v3 等卡脱离启动`，并绑定 stdin `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf`。
