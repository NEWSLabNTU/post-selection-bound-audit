# CL v0.80 报告：串行运行期间的本地准备

状态：**DRAFT_NOT_FROZEN**（本报告及其列出的全部生成文件）。时间均为本机时间（2026-10-28）。

## 0. 绑定、范围与执行解释

**绑定**（三份均已核，SHA 与派发消息完全相同）

| 文件 | SHA-256 |
|---|---|
| `cl76_supplement_6_7\PROMPT_CL_v0_76_2_supplement_batches_6_7.md`（v0.76.2） | `c045bb80d7750cf3296aecc10622430d1214962c43421e13c736e1792b4abf86` |
| `cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md`（v0.79.1） | `cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6` |
| `cl80_local_prep\PROMPT_CL_v0_80_local_preparation.md`（v0.80） | `555db555713bf8b39e11ba9ada0174b3329bced34cbcccbafe52506b161caa44` |

**本会话做了什么、没做什么**
- 只在本地工作：没有连接服务器，没有运行 GPU 作业，没有启动云端合成，没有冻结任何配置。
- 阶段 C 的只读轮询与逐批报告由 CL63 会话负责，本会话没有执行。
  - 观测：期间 `cl75_driver_v4\stage_c\evidence\polls\` 新增了 `poll_007.json`、`poll_008.json`，这是该会话写入的。
- `cl75_driver_v4\` 与 `stage_b*` 未被本会话改动：
  - 开工时对 `cl75_driver_v4\` 下 114 个文件做了 SHA 基线，收尾复核时 114 个文件逐字节不变，也没有生成 `__pycache__`；
  - 唯一的新增就是上面两个轮询文件。
- `cl68_training_gates\` 中的两份 v0.68 原文件未改动：
  - `REGISTRATION_DRAFT_2_2_AND_CLARIFICATIONS_v0_68.md`：`9bb67d25…`；
  - `TRAINING_CONFIG_FREEZE_SPEC_v0_68_DRAFT.md`：`2c0da0f7…`。
- 读取过的外部只读来源：NewsLab 目录、`D:\RTX5090\S2B_logs\`、6 个本地真实场景。这些来源都没有被写入；凡导入其中代码的测试都用 `python -B`，Task A `__pycache__` 的修改时间仍为 2026-10-23。

**执行解释的落实**
- **P5 的源码核对**：结果与登记的候选池定义**一致**（§5.1），没有出现需要以源码覆盖研究定义的情形。若不一致，会按派发要求报告差异并把定义标为待裁定。
- **所需真实场景**：只用已有的本地副本，即 6 个 mini 导出场景。没有为补齐材料连接服务器。
- **真实 checker 小夹具**：未完成，原因是本机没有 h5py。所以 P1 的证据**尚未覆盖完整真实调用链中的真实 H5 读取**；替身测试不写成端到端通过（§1.3）。
- **P3 的 YAML 抄录**：只是**配置来源草稿**，不等于运行入口最终解析配置已核验。每项 `final_resolved_value` 都是"待核"。

---

## 1. P1：CL v0.76.2 阶段 A

详细报告见 `cl76_supplement_6_7\STAGE_A_REPORT.md`（`3977a22a04db44b55e969fe92dbdeb0eda0829de7f4c8415676f02fe5ae963a6`）。阶段 B 未做。

### 1.1 文件与 SHA

| 文件 | SHA-256 |
|---|---|
| `cl76_supplement_6_7\supplement_committed.py` | `f7b0efb9ddc98b4b7e9109e99c4a3baf43816f048a52957de2a96de70febd610` |
| `cl76_supplement_6_7\local_ledgers_supplement.py` | `e7d111b5af435233e151e080dbad8e1bb534f322fb259f9e422d73dd33417366` |
| `cl76_supplement_6_7\config\SUPPLEMENT_CONFIG_v1.json` | `81332d9c14c3bd275cf0386e0c6f69c8184a895c292ba965a6a68b651ae580fd` |
| `cl76_supplement_6_7\config\build_supplement_config.py` | `1f28af4a4cd806a1c1894404ca23c5747269e8d1224dcb8b844862a8598c31cf` |
| 部署集暂存 `cl76_supplement_6_7\deploy\task_CL76_supplement_v1\` | 16 个文件：15 个与 v4 部署集 SHA 相同，外加 `supplement_committed.py` `f7b0efb9…` |
| 测试脚本与证据 | 见 STAGE_A_REPORT §1 |

**配置派生**：由 `0fb017ff…` 派生，只改 `schema`、`code_dir`、`code_sha256`，新增 `supplement` 段；其余 35 个键逐键相同。

### 1.2 测试结果

| 测试 | 结果 |
|---|---|
| 流程测试 | 10/10 PASS，含混合错误八例均为 BLOCKED，且第 7 批不启动 |
| 第一层拒绝三例 | 均不进外壳 |
| `identity_after ≠ identity_before` | 无任何带 `result` 的记录 |
| 第一层核对代码 | 与 v4 续跑检查第 968–990 行逐行相同 |
| 静态检查 | 无账本写调用，无破坏性调用 |
| WSL Landlock | PASS：六种写入均被拒，只能写 `supplement/<token>/run-*` |
| checker 非成功路径 (i)(ii)(iii′) | 三项 PASS |
| 本机登记簿 | PASS |

### 1.3 证据覆盖范围的限制（如实）

- **(ii)**：用的是 checker 替身。
- **(iii′)**：用的是真实 checker（`dee55254`）+ **h5py 替身**。本机没有 h5py，所以真实 H5 读取未覆盖。
- **(iii)**（真实小 H5 夹具）：**未完成**。
- 外壳的 systemd scope 只在服务器上存在，未覆盖。
- 端到端的真实调用链只能由阶段 B 实跑证实。

---

## 2. P2：v0.68.1 两稿与勘误衔接记录草稿

### 2.1 文件与 SHA

| 文件 | SHA-256 |
|---|---|
| `cl68_training_gates\REGISTRATION_DRAFT_v0_68_1.md` | `4f13fa5c359b94b1edb22266d1567b21f54bb783c392d1e07a23603e755bdbcc` |
| `cl68_training_gates\TRAINING_CONFIG_FREEZE_SPEC_v0_68_1_DRAFT.md` | `8fec7d4ce44d40dd8468542ce2797f469615cb3136084f6d382f8967f1da2ff1` |
| `cl68_training_gates\ERRATA_BRIDGING_RECORD_v0_68_1_DRAFT.md` | `2985a425f520bb313d972512c3a54238ed1ecee347c287ea786e6627f1faa914` |

两稿末尾各附逐条改动对照表（旧文 → 新文 → 依据）。

### 2.2 衔接记录的绑定与授权链（已核）

**绑定**：两份勘误原件 `542c2110…`、`59779de2…`；修订 v0.74 = `H5_CONTRACT_REVISION_v0_74_APPROVED.md`（修订版 12:00，`b1022060…`）与增补 13:05（`c9c6e58e…`）。

**授权链**

| 环节 | 文件与 SHA | 状态原文 | 日期 |
|---|---|---|---|
| s* 决定 | `task_E\v0_7\DECISION_RECORD.md`，`7237dede…` | "已选择并固定 `s*=2 秒`；仅记录决定，不授权正式转换。" | 文内无日期，**未找到** |
| 10/24 转换批准 | 计划 `MACHINE_PLAN_V0_27.json` `29da9469…`（计划内 `relocations` 绑定 `355221cd…`）；执行批准 `task_D_v0_28_production_launch_batch2\bindings\PRODUCTION_APPROVAL.json` `09d2d5b4…` | `"approved": true`，`full_h5: false` | 文件内无日期；v0.28 REPORT 第 108 行记 `2026-10-24 16:59:34 +08` |
| H5 合同 | `PROMPT_CL_v0_61.md` `c5c97cf2…`；`PROMPT_CL_v0_62_stage1.md` `15a36756…` | v0.61："本提示只授权阶段 0"；v0.62："授权的生产操作只有一项：第 6 批一次全量 H5 写入" | 2026-10-27 |
| H5 合同执行报告 | 阶段 0 / 1 / 1r2 报告 `b0df6bc3…` / `be06ed07…` / `88cc3190…` | 阶段 0 "各项均已通过"；阶段 1 "HELD_CLOSED"；阶段 1r2 "COMMITTED" | — |

### 2.3 条件句二的核对结果（只登记，不下结论；行号见衔接记录 §3）

| 条件 | 结果 |
|---|---|
| 步长为 2 的倍数且同相位 | **成立** |
| 缓存逐名义点保留映射、资格与身份 | **成立** |
| 按名义时间筛选 | **成立** |
| 筛选前是否存在跨点去重 | **存在**（scan v1_0_1 第 140、160–161、176 行） |
| 该去重是否丢失候选信息 | **未丢失**：`HALF_US` = 25,000 µs，两个相邻 2 秒点不可能映射到同一 actual；全量 `stride_counts.json` 中八个步长均无 `DUPLICATE_IDENTITY` |
| 各候选筛选后独立 Cap500 | **成立** |
| 各候选筛选后独立去重 | **不成立（字面）**：没有单独的去重步骤；唯一性继承自 2 秒层 |

---

## 3. P3：配置来源抄录与登记文件草稿

### 3.1 文件与 SHA

| 文件 | SHA-256 |
|---|---|
| `cl80_local_prep\RESOLVED_MODEL_CONFIG_DRAFT.json` | `6e5e4a6686df8befa90e9657a7a0df9861dca36f1eefe30344ef1d4b857fdfee` |
| `cl80_local_prep\REPO_LOCK_DRAFT.json` | `37a1354365c3430763b1ca5c2943424f108824e4a04a800ae677fa3d6271fcc5` |
| `cl80_local_prep\CHECKPOINT_AND_OUTPUT_RULES_DRAFT.md` | `a02ad5f3a10030dc956714bce50d491dcb2a5feb62ae29cf0d97a8330a0cd91f` |
| `cl80_local_prep\ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md` | `180a388a6b952b9659e48c9788a476a76f0516db508b9ab790d106095c6cff08` |
| `cl80_local_prep\p3_tools\build_p3_drafts.py`（两个 JSON 的生成器；行号与 SHA 由文件现算，不凭记忆） | `d7e9e2f0ab13a24ef1bc33aa8ea66fcd9bc9eea3026f239f4f22f47361ff5403` |

### 3.2 来源

**UniTraj dea7c744 的两个 YAML 与 `train.py`**
- 取自 `writer_adapter_2026-10-22\vendor\UniTraj` 的本地副本（CRLF）：`config.yaml` `78211573…`、`autobot.yaml` `86c649df…`、`train.py` `1e1cdb74…`。
- 这三个 SHA 与 native_h5_baseline `EXECUTION_PLAN.md` 第 47–49 行的登记相同。
- 这份副本属于 dea7c744 的依据：
  - Gate F 审计第 12 行；
  - Task E v0_10 `SOURCE_REVIEW.json` 登记的上游 LF 版 `base_dataset.py` 为 `dbb15c61…`，副本 `base_dataset.py` 规范化为 LF 后的 SHA 正好是 `dbb15c61…`。

**抄录结果**
- **协议要求**：past_len 21、future_len 60、max_num_agents 15、max_num_roads 256、max_points_per_lane 20，均与上游默认值相同；`remove_outliers=False` 是上游 YAML **没有的键**。
- **待试跑**：`train_batch_size`、`eval_batch_size`。
- **待裁定**：`seed`（上游 42）、`load_num_workers`、`load_data_workers`。
- **偏离-待裁定**：`debug`、`exp_name`、数据与缓存路径、`ckpt_path`、`use_cache`，以及 `train.py` 的 checkpoint 回调与 ddp 策略。
- **上游默认**：`max_epochs: 100`（autobot.yaml 第 15 行），以及其余各项。

**REPO_LOCK**
- 三个 commit：UniTraj `dea7c744…`、ScenarioNet `d4acdb5f…`、MetaDrive `fe54b033…`。
- 本地补丁：只有 worker patch `2464fb2d…`。补丁后的 `base_dataset.py` 为 LF `c190bd89…`，内容层只有第 65–67 行这一处不同。
- 观测：补丁的 hunk 头写 `-55`，实际改动在第 65 行。
- Task C 适配器登记的偏差，以及 `production_entry` 的 `target_filtering`，均已列入。
- archive 下 5 个旧 patch 是否仍在生产链中生效：**无法判断**，未作猜测。

### 3.3 S2B 证据与需实现证据的项

- 偏离登记的内容只取自 S2B mini 报告（`06bb09df…`）第 674–690 行的差异表，以及零访问证据（第 34、137–139、175–177、186、217–219 行）。
- 正式入口上的对应证据写"待补"。
- SIGTERM 保存、GPU 外壳、输出预算、恢复测试四项标"需实现证据"。

---

## 4. P4：参照与评分器实现草稿

### 4.1 文件与 SHA

| 文件 | SHA-256 |
|---|---|
| `cl80_local_prep\reference_predictors.py` | `4441d055f30db5bf096fd0981544ed3b5fd0962bbeba51c07058acdf5fdd6d79` |
| `cl80_local_prep\ego_scorer.py` | `af461db3629af4558a4db719f7d113ff830cdf5963032adf5512721531c8c145` |
| `cl80_local_prep\tests\test_p4_reference_and_scorer.py` | `67aaa7b9748a5005208cefb007daa5e01898d5b6cae605f023752f9568aac66c` |
| `cl80_local_prep\evidence\test_p4_reference_and_scorer.out.json` | `69044d4b15e2364325edb5cb2918b52ac9e7cb696b8d0a5cb3349b33194a9320` |

不读真实 H5；不实现训练；评分器的权威掩码来自真实的 `eligibility_v1_0_1.ego_evaluation_eligibility`（`0de57301…`，只读导入）。

### 4.2 手算单测：12/12 PASS

**参照（reference_predictors）**

| 用例 | 手算值与结果 |
|---|---|
| 单位核对 | DT 0.1 s；最后评分时刻 3.0 s；位置单位为米 |
| 直线 CV | 10 m/s 下，3 s 终点为 30 m |
| 圆弧 ω=+0.3、s0=5 m/s、t=3 s | 用独立的弦长公式手算：终点 (13.055448, 6.306501)；ω=−0.1 的终点为 (14.776010, −2.233176)；四个转弯模态的 3 s 弧长均为 15 m |
| 减速模态 | 停止时刻为 s0/2 = 2.5 s；d(1 s) = 4 m；d(2.5 s) = 6.25 m = s0²/4，停后保持 |
| s0 = 0 | 六个模态都等于 p0，并单独计数 |
| 锚点前一帧无效 | 取 (17, 18) 这对帧，登记时间差 0.2 s |
| 没有任何连续有效帧对 | 不可用，并计数 |
| 锚点帧本身无效 | 不可用，单独计数（§4 未定义此情形，待裁定） |

**评分器（ego_scorer）**

| 用例 | 手算值与结果 |
|---|---|
| 指标 | 全有效 / 部分有效的 ADE；末帧无效时 FDE 取第 28 帧；Top-1 并列时取最小模态索引 |
| 权威掩码 | 末帧无效时掩码之和为 29；与 H5 掩码第 29 帧不一致 → `ScoringStopped`，不产出聚合 |
| 覆盖缺口 | 名单 3 条、H5 只有 2 条 → 报告缺口 1 条，名单不变 |
| 参照不可用 | 只在可用子集上配对；报告排除的 recording `r9` 与 day `d2` |
| 聚合 | 两日，其中一日两个 recording：协议值 3.0；对照的逐窗口直接平均为 2.333，recording 等权为 4.0；评分器端到端值 1.25（逐窗口直接平均为 1.375） |

---

## 5. P5：CL v0.78 逐窗计数工具

### 5.1 按 `base_dataset.py`（c190bd89）第 600–624 行的源码核对（结果写入报告；与登记定义**一致**，未以源码覆盖研究定义）

| 核对点 | 源码 | 结果 |
|---|---|---|
| `valid_past_mask` 的构造 | 第 601 行 `np.logical_not(obj_trajs_past[:, :, -1].sum(axis=-1) == 0)`：历史窗内至少一帧有效。`obj_trajs_past = obj_trajs_full[:, :current_time_index + 1]`（第 364 行），`current_time_index = past_len − 1 = 20`（第 315 行），即 21 帧含锚点。这个掩码是场景级的（没有中心维） | 与"历史窗（21 帧含锚点）内至少一帧有效"一致 |
| 对象范围 | 第 174–193 行把场景中**全部 track（不分类型）**放入 `track_infos` | 与"非目标对象"（未限类型）一致 |
| 中心是否计入 | 中心必须在锚点有效（第 660–662 行），因此在 `valid_past_mask` 内；它在锚点处距离为 0，排序后占第 0 槽 | N = 有效历史对象数 − 1 |
| 当前帧无效者 | 第 623 行把其距离置为 1e10：排在最后，**不删除** | 仍是候选；工具单独计数 |
| 同场景各目标的 N 是否相同 | 因第 601 行的掩码是场景级的，同场景各目标的 N 相同 | 6 个真实场景上实测也成立 |
| 边缘情形（观测） | `np.argsort` 不是稳定排序。若另一对象与中心在锚点重合（距离也为 0），中心不保证占第 0 槽 | 不影响 N 的计数 |

### 5.2 文件与 SHA

| 文件 | SHA-256 |
|---|---|
| `cl80_local_prep\cl78_window_counts.py` | `affe4af46e2c44640578907a873f76b183d6ae70d964adb17e19ff8a6b739b01` |
| `cl80_local_prep\tests\test_p5_window_counts.py` | `92e17466835176e819dbc0d43aff80ac67f0e11457936d826f6f65c3591e95b5` |
| `cl80_local_prep\tests\unitraj_reference_counts.py` | `42cd3e856db058bd32d3fba8c7e22878784078761c780a65b50266d9746f2ce4` |
| `cl80_local_prep\evidence\test_p5_window_counts.out.json` | `b54919c89578e84cf25cb5cddb2a78c6050c8c798f6a8097b6c515fbee47d069` |

工具输出 `window_manifest_<总体>.csv`（列与模板 `f4f7f0f5…` 完全相同）与 `window_details_<总体>.csv`，并调用原样的 `seven_a_tools.py`（`b895a371…`）汇总。

### 5.3 测试：4/4 PASS

**真实场景对照真实 UniTraj**
- 场景：6 个本地真实场景，按 v0.75 演练方式补到 81 帧（只在末尾补，历史第 0–20 帧都是原始数据）。
- S 取真实 UniTraj preprocess 的输出：共 56 个窗口，各场景的中心数为 11 / 1 / 17 / 12 / 1 / 14。
- 56 个窗口的 N 全部等于"第 601 行的计数 − 1"；各场景 N 为 82 / 4 / 30 / 58 / 1 / 59。
- 56 个窗口的输出占用槽位数全部等于 min(N + 1, 15)。
- 当前帧无效的候选合计 328 个；一条 S 目标被设为未被 H 覆盖，标记正确。
- seven_a 汇总：

| 模型 | K | 合法窗 | 动作总数 |
|---|---|---|---|
| AutoBot | 14 | 54 | 30,492 |
| Wayformer | 31 | 37 | 39,587 |

**手算夹具**

| 情形 | N 或计数 |
|---|---|
| 两个目标，各自的候选是另一目标、只第 0 帧有效的车（锚点无效）、锚点有效的行人、只第 10 帧有效的车（锚点无效）；只在未来有效的车不计入 | N 均为 4，当前帧无效候选 2 |
| 拥挤场景 | N = 20：AutoBot L = 6、A = 84；Wayformer L = 0 |
| 51 帧场景 | 按 preprocess 方式在前面补帧：历史窗全为补帧，N = 0，并标记 `scene_padded` 与 `target_without_valid_history` |

**dev 两个总体**
- 未绑定 dev H5 身份集时，`dev_h5_ego` 不枚举，并注明原因。
- 绑定后：`dev_h5_ego` 2 窗、`dev_all_scoring_ego` 3 窗；AutoBot A 分别为 56 / 84。

**拒绝与只读**
- 以下四种不符都被拒绝：expected_set SHA、manifest 与 expected_set 不符、模板 SHA、场景 SHA。
- 场景文件的 SHA 与修改时间前后不变；6 个真实源场景同样不变。

**未做**：服务器扫描另批（阶段 C 退出后）。第 6、7 批的 S 待 v0.76.2 阶段 B 的 `expected_set.json`。

---

## 6. 未决项清单（每条均为待裁定）

| # | 包 | 未决项 | 状态 |
|---|---|---|---|
| 1 | P1 | 补证配置顶层 `status` 沿用 `BOUND_FOR_STAGE_B`（v0.76.2 只许改三键），与 v0.80 的 DRAFT_NOT_FROZEN 规则冲突；实际状态见 `supplement.status` | 待裁定 |
| 2 | P1 | `S_minus_H` 明细中 S 侧 `moving_distance` 留空：原样的 `expected_set.py` 不输出 | 待裁定 |
| 3 | P1 | 第一层是否加入进程引用检查（accept_residual 在进外壳前有，本工具没有） | 待裁定 |
| 4 | P1 | 与 B-3 实现的差异第 5–10 条（命名、无 `--ruling`、进程引用检查位置、多加的核对、(c7) 失败不写记录、登记簿另立文件） | 待裁定 |
| 5 | P1 | 真实 H5 小夹具 (iii) 未完成；真实 H5 读取由阶段 B 覆盖，还是另行处理 | 待裁定 |
| 6 | P2 | 登记稿 v0.68.1 的 E 项：A1–A5、B1–B4、C1–C3、D1–D3 | 待裁定（用户批准） |
| 7 | P2 | A5 实现路径：(ii′) dev 专用登记例外，或 (i) 显式修订评估总体；等 dev 的 FILTER_CONFIRMED 清单 | 待裁定 |
| 8 | P2 | 冻结规格 v0.68.1 §7 的五项 | 待裁定（用户签） |
| 9 | P2 | 衔接记录批准后另存并自计 SHA；条件句二的等价性（"筛选后独立去重"字面不成立）由审查方判断 | 待裁定 |
| 10 | P2 | s* 决定记录没有文内日期，时间登记如何处理 | 待裁定 |
| 11 | P3 | `RESOLVED_MODEL_CONFIG_DRAFT.json` 中全部"偏离-待裁定"项：exp_name、ckpt_path、seed、debug、load_num_workers、train / val 数据路径、cache_path、max_data_num、starting_frame、use_cache、load_data_workers、checkpoint 回调、strategy / devices；train / eval batch 待试跑 | 待裁定 / 待试跑 |
| 12 | P3 | 运行入口最终解析配置未核验（入口尚未实现）；Trainer `precision` 与 Lightning 版本待核 | 待核 |
| 13 | P3 | 服务器上 LF 版 YAML 的 SHA 未登记（本地只有 CRLF 副本，另附规范化为 LF 后的现算值） | 待裁定（是否以服务器读回为准） |
| 14 | P3 | archive 下 5 个旧 patch 是否仍在生产链中生效 | 无法判断，待裁定 |
| 15 | P3 | checkpoint 规则：RNG 范围、恢复 hash 的组成、输出预算数值、cgroup 内存上限；SIGTERM / GPU 外壳 / 输出预算 / 恢复测试四项需实现证据 | 待裁定 / 需实现证据 |
| 16 | P3 | 入口偏离登记第 1–14 条；正式入口上的零访问证据 | 待裁定 / 待补 |
| 17 | P4 | 锚点帧无效时的 CV 处理（§4 未定义；实现按不可用并单独计数） | 待裁定 |
| 18 | P4 | 最低可用性门使用参照可用子集还是全名单 | 待裁定 |
| 19 | P4 | 真实 H5 字段（`obj_trajs` 槽 0 的历史等）到评分器输入的映射未实现；bootstrap 未运行（`day_rows()` 已备好输入） | 待裁定 |
| 20 | P4 | 参照定义的最终冻结：审查手算测试后再冻结 | 待裁定 |
| 21 | P5 | `eligible` 列一律为 1（取 S 成员资格）；7a 的其他"历史 / 监督完整性规则"在 v0.79.1 §6 中没有给出 | 待裁定 |
| 22 | P5 | `city` 来源本地未找到，工具填 `UNRESOLVED` 并计数 | 待补 / 待裁定 |
| 23 | P5 | `window_id` 格式 `recording|ts|track`；`starting_frame` 取 0（生产读配置 `c9986209…` 在本工具中未核） | 待裁定 / 待核 |
| 24 | P5 | 服务器扫描（阶段 C 退出后）；第 6、7 批的 S 来源待 v0.76.2 阶段 B | 另批 |

## 7. 未找到项清单

| # | 项 |
|---|---|
| 1 | s* 决定记录 `DECISION_RECORD.md` / `.json` 的文内日期 |
| 2 | s* 决定记录内对 manifest `355221cd…` 的直接引用 |
| 3 | v0.28 执行批准 `PRODUCTION_APPROVAL.json` 的文内日期（只有 REPORT 第 108 行的证据快照时刻） |
| 4 | `H5_EXECUTION_CONTRACT_v0_61_DRAFT.md` 与 `STAGE1_REPORT.md` 的文首日期 |
| 5 | ScenarioNet `utils.py` `70a31a49…`（v0.68 A1 引用）在本机的同 SHA 文件 |
| 6 | 服务器 LF 版 `config.yaml` / `autobot.yaml` 的登记 SHA |
| 7 | ScenarioNet、MetaDrive 树上登记过的本地 patch |
| 8 | optimizer 的 betas / weight_decay、warmup：`autobot.yaml` 中没有，模型代码本次未读 |
| 9 | S2B `stub_modules.py` 的完整 SHA：报告只给出截断值 `7d40f07f…cd20` |
| 10 | 7a 窗口的 `city` 属性来源（本地） |
| 11 | 本机 h5py（任何本地 Python 中都没有），因此无法构造真实 H5 夹具 |
| 12 | 第 8–20、2–5、1 批与 dev 的 `expected_set.json`：在服务器上，阶段 C 产出，本机无副本 |

## 8. 写入范围

本会话新建或写入的文件（全部为新文件，没有覆盖任何既有文件）：

| 位置 | 内容 |
|---|---|
| `cl76_supplement_6_7\` | `supplement_committed.py`、`local_ledgers_supplement.py`、`STAGE_A_REPORT.md`、`config\`、`deploy\`、`tests\`、`evidence\` |
| `cl68_training_gates\` | 三个 `*_v0_68_1*` 文件 |
| `cl80_local_prep\` | 本报告与上列各文件，以及 `p3_tools\`、`tests\`、`evidence\` |
| 临时目录 | 测试临时目录（系统 temp，已清理）；WSL `/var/tmp/cl76_landlock`（测试后已删除） |

---

**交付后停。**
