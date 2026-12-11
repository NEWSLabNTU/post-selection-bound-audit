# Excerpt of AMENDMENT_REQUEST.md for amendment v6.2 review (verbatim sections; 2026-11-15)

## 2026-11-13 — 修订 v6.1：U 的确定方法改为"完整调度加倍检验"（用户已决定；方法复审 PASS）

- **状态：** v6.1。第 1 轮复审（Codex，CODEX_REVIEW_ATTEMPT6，用户转交）为 BLOCK，2 项阻断：①校准 run 放进 E 名单，与"先批准 U 才能开始 E"以及"E 产物不进入 U"冲突；②第 8 条说 g、G"只报告、不进判定"，与第 5 条矛盾。本版修正这两项，并吸收非阻断意见（门槛语义按诊断实现精确写出、配对的前提、失败分类、暴露声明的措辞）。第 1 轮送审的原文保存在 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/AMENDMENT_V6_ENTRY_EXCERPT_V1.md` 与复审输入中。
- **第 2 轮复审：** Codex（CODEX_REVIEW_ATTEMPT7，用户转交，跨家族）PASS，无阻断。复审时本文件 SHA-256 为 `2a2b8140ea66f110714e8635aa55ded77edee2748605e1af836eec73fdbb2de2`（摘录 `POST_20261113_STEP2_V1/AMENDMENT_V6_ENTRY_EXCERPT_V2.md`）。批准范围只是方法文本，不含实现、计算出的 U 或执行。实现阶段的非阻断提醒记在 `POST_20261110_SITE241_V1/WORK_LOG_241_V1.md`。
- **背景：** 按登记规则（preregistration.json `updates_U`），复审通过的 compute_u_v3 正式输出 U_UNDETERMINED（`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/U_RULE_APPLICATION_V3_20261113.json`，SHA-256 `b580466d52b8d01cacd2899a89a62f6bd75821982db4e13a123fd926ad1834ae`）：五个候选 t_k 中每个都至少有一条 run 在 0.75 t_k 到 t_k 的改进 ≥1%（19,200 处 qout1001 8.15%、qraw1001 6.33%）。按 DD5 D3，只能由用户决定预注册修订。该输出原样保留，不重新解释。
- **为什么换方法：** 登记规则在同一条 total_steps=19,200 的 OneCycle run 内比较前缀段（各 t_k 窗口分别处在预热、峰值和退火段），不能衡量"一条完整调度到 t 的 run 是否已训练充分"；正式 run 用 total_steps=U。依据与讨论：fable 5.2 咨询 `POST_20261113_STEP2_V1/CONSULT_FABLE52_U_UNDETERMINED_V1.md`，Codex 咨询（用户转交）`CONSULT_CODEX_U_UNDETERMINED_V1.md`，Claude 综合建议 `U_METHOD_RECOMMENDATION_V1.md`（SHA-256 `70a3996b50f38a296c8b44abb08654450e7ada4849eabf36e5eb6b86616e16a4`）。
- **用户原话**（2026-11-13T13:51:50Z，台北时间 21:51，应用记录时间，回应"Adopt the doubling test with U_max = 38,400?"）："Adopt, U_max 38,400"。
- **性质：** 看过 V0 诊断曲线之后、读取确证集 B 之前的修订。按本项目的执行记录，B 与测试集都未被读取，执行策略中 formal_test_unlock 仍为 false；这个开关本身不是"从未读取"的独立审计。

### 规则（在任何 38,400 步 run 开跑前写定）
1. **U_max = 38,400**（用户的预算上限）。可选的 U 只有 19,200 和 38,400。
2. **H 端（复用）：** 候选 Q 六条被接受的诊断尝试——qraw1001（原批次，243，v5.4 认证完成）、qraw1002（a4_dr_qraw1002_k2）、qraw1003、qout1001、qout1002、qout1003（241 重跑）。它们都是 total_steps=19,200 的完整调度。A4 复用由 seed 1001 扩展到种子 1002、1003，仅用于本规则。
3. **2H 端（6 条校准 run，属于下文"U 前校准批次"）：** 候选 Q（6 个主场景 encoder 自注意力的 QK RMS 归一化）、q=full、codec-1、D0 训练 / V0 评估、OneCycleLR max_lr=3e-4（其余为 PyTorch 默认值）、total_steps=38,400、从初始化开始（不续跑）、V0 每 1,920 步一次（共 20 次）加第 0 步评估、raw_waypoint 和 output_only_frozen_D、种子 1001/1002/1003，种子流与 H 端相同。
   - 配对：同一种子下，初始化与 D0 批次顺序与总步数无关；配对 run 只差 OneCycle 的学习率与 β1（动量）轨迹，以及 GPU 非确定性。批次复审核对每对 run 的 D0 角色字节、codec-1、模型配置、训练数值实现与相关软件版本一致；如有差异如实披露。配对只用来降低噪声，不是规则成立的前提。
4. **指标：** m = 一条完整 run 的 20 次计划评估（不含第 0 步）中最低的 V0 ADE（正式选 checkpoint 所用的量；并列时取最早的一次，只影响报告的步数）。
5. **判定（g 与 G 只通过本条的固定公式进入判定）：** 对每个臂 h、每个种子 s：g_hs = (m_hs(19,200) − m_hs(38,400)) / m_hs(19,200)；G_h = 三个种子 g_hs 的中位数。
   - G_raw < 0.01 且 G_out < 0.01（严格小于）→ U = 19,200；
   - 否则 → U = 38,400，标注"取预算上限 U_max；未证明已到平台"。
   - g 为负（加长变差）照常计入中位数。
   - 任一 m(19,200) = 0 → 停下报告。
   - 措辞：U = 19,200 只表示满足本条声明的准则，不证明整个网格都已训练充分；中位数小于 1% 也不约束每个种子的增益。
6. **2H run 的门槛（诊断门槛函数按长度换算）：** 数值门——跑完 38,400 步；loss、预测、梯度、参数与 Adam 状态全部有限；零清零、零 FP32 溢出回退。学习门——20 个计划点构成完整、有序、有限的网格；最后 5 个计划点的中位数低于第 0 步 V0；退化警报：存在两个相邻的计划点，二者都严格晚于第 7,680 步（= 38,400/5，即这一对的第一个点最早在第 9,600 步），且二者都严格高于"这一对之前各计划点（不含第 0 步）中最低 V0"的 3 倍，即为不通过。这与诊断批次的实现（formal_s6_diag_record_v1 的门槛函数，alarm_after=3,840）语义相同，只换算长度；不沿用 E 门槛"含 U/5 那一点"的写法。
7. **失败处理（保留 DD5 对各类结果的区分）：**
   - 被接受的数值失败，或不过第 6 条门槛 → 停下报告，不给出 U；这是 Q 在 38,400 步上的稳定性发现，由用户决定后续。
   - 有证据的基础设施失败（OOM 或断连，其证据定义须在本批次开跑前由用户定下）→ 按登记规则重试一次；再失败则停下报告。
   - 未开始训练（NOT_STARTED）→ 不算失败也不算重试，经批准后重新排队。
   - 时限、配置错误、证据缺失或不完整（按规定重读一次之后）、UNKNOWN、传输失败及其他 OTHER → 停下报告；这些不记为 Q 的数值不稳定。
8. **只作报告、不进入判定：** 各 run 最低点所在步数；两个长度下两臂的 V0 差值；其余诊断统计。（g 与 G 同时报告，但只经第 5 条公式进入判定。）
9. **规则不得依赖：** 两臂差值及其符号；哪一臂起约束作用；任何减少观测条件或 B 的结果；挑选种子或另换 checkpoint；因结果而重试；读到 2H 结果后调整阈值或 U_max。
10. **披露：** 原规则、其正式输出及失败原因；本修订的结构理由；决定时已看过的全部内容（B/L/Q 诊断候选的 18 条 V0 曲线，包括 19,200 时 output_only 在三个种子上都低于 raw；这里的"诊断候选 B"与确证集 B 是两回事）；A4 复用扩展到种子 1002/1003；H 端跨站点（qraw1001 在 243）；只在 full、3e-4 上校准是局限；若取 U_max，如实标注。

### U 前校准批次（与批次 E 的关系）
- 这 6 条 2H run 是一个**单独批准的 U 前校准批次**，不是批次 E 的一部分，也不是 E 证据。它可以使用第 2 步新执行链的基础设施（训练器、运行入口、调度器、读回与证据验收），但按本修订的规则判定，不受 E 名单、E 计划、E 门槛与 Q 网格锁定规则约束。
- **明确例外：** FORMAL_GRID_CHAIN_DESIGN_V5 §2.1 排除 E 产物进入 U；本批次不是 E，它被接受的证据**被明确允许**作为本修订 U 规则的输入，而且只用于此。
- **与修订 v5 §5.3 的关系：** v5 §5.3 规定"U 只由这一交接产生"。本修订下改为：H 端仍只经交接（及 compute_u_v3 的已复审核验路径）取得；2H 端取自本校准批次被接受的证据；U 由新版 U 工具按第 4–6 条计算。compute_u_v2 的结果仍只作参考记录。
- 本批次的产物只作校准：不成为训练产物，不进入正式学习率选择，不参与 B 评分，不替代任何 E 行或正式网格 run。
- **E 不变：** U 按本修订确定并经用户批准之后，批次 E 才开始（DD5 D3 不变）；E 的全部 run（包括 Q 第一段 1e-3 与 Q-a/Q-b 锁定）在选定的 U 下进行。若 U = 19,200，这 6 条 38,400 步的 run 不满足 E 的统一长度要求，也不被当作 E 证据。
- 执行：串行；本批次的规格、每个服务器动作单独批准；估计约 22 GPU 小时。开跑前须定下 OOM 证据定义（见第 7 条）。

### 工具
- 新版 U 工具（单独复审）：H 端沿用 compute_u_v3 的已复审核验路径读取六条被接受尝试；2H 端读取本校准批次的已接受证据；按第 4–6 条计算 m、g、G、门槛与 U；输出确定、可复现。U 批准检查增加对应路径；E 计划引用其输出。
- 预注册的 `updates_U` 文本与最终 U 在第 2 步预注册写入包中写入，由用户确认一次。

### 不变
研究合同、确证性假设、数据角色、测试划分与 B 的访问规则、所有臂共用同一个 U、E 与正式网格的其他规则、重试规则；四件待定事项（Q 下 joint 的身份、OOM 证据定义、并行数、Q-b 切换的保护）仍待用户决定。本修订的方法批准不授权任何训练，也不替代规模确认与执行批准。

## 2026-11-13 — 用户决定：基础设施失败中 OOM 的证据定义（两层）

- **用户原话**（2026-11-13T14:07:08Z，台北时间 22:07，应用记录时间，回应"Adopt the two-tier OOM definition (tier A auto-retry, tier B your ruling)?"）："Adopt two tiers"。
- **依据：** fable 5.2 咨询（`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CONSULT_FABLE52_4MATTERS_V1.md` 第 2 项），Codex 咨询的提醒（`CONSULT_CODEX_U_UNDETERMINED_V1.md`：仅凭错误名称不能证明外部挤占）；实现在 `POST_20261110_FORMAL_CHAIN_V1/failure_kind_v1.py`。
- **A 层（登记重试规则中的 OOM，自动重试一次）：** 异常类型链含 `torch.OutOfMemoryError` 且信息以 "CUDA out of memory" 开头；或异常类型链含 `MemoryError`。
- **B 层（类内存错误，停下报告，由用户裁定）：** 预先列出——首个类型为 RuntimeError 且信息以 "CUDA error: out of memory" 开头；信息含 CUBLAS_STATUS_ALLOC_FAILED、CUDNN_STATUS_ALLOC_FAILED 或 CUDNN_STATUS_NOT_ENOUGH_WORKSPACE；`torch.OutOfMemoryError` 但信息不以标准前缀开头；有证据的内核 OOM 终止；输出目录建立前的 OOM。用户只依据预先列出的证据（异常类型与信息、退出状态、显存快照）裁定是否算登记的 OOM，不看 V0 曲线、所属臂或学习率；裁定为是，则消耗同一次重试。
- **两层共同：** 都不算数值不稳定，都不触发 Q-b；每次使用（哪条 run、什么证据、谁裁定）都披露；失败时记录完整错误信息与显存快照。
- **适用范围：** 第 2 步起的 U 前校准批次、批次 E、正式网格。登记重试文本（"1, infrastructure failures only (OOM, disconnect), never because of results"）不变，本决定是它的操作定义，在预注册写入包中写入。

## 2026-11-15 — 用户决定：校准批次 1 中 output_only 三条的时限处理（选方案 1；修订 v6.2 草案待复审）

- **背景：**
  - 校准批次 1（a4_s2u_ce286e9e_b1）的第一段读回 r1 与 C7 证据读回 e1 都已 PASS。
  - ucal_raw_1001–1003 为 CAL_PASS。
  - ucal_out_1001 在第 30,321 步（共 38,400 步）撞上单条 5 小时上限。失败记录为 "training time budget exceeded"（OTHER / time_or_authorization_limit，pre_step_check），分类为 STOP_REPORT，原因 TIME_LIMIT，不判数值失稳。
  - 批次随即暂停，ucal_out_1002、1003 未开始（REQUEUE_UNDER_APPROVAL）。
  - 按修订 v6.1 第 7 条，时限属于"停下报告"，compute_u_v4 给出 STOPPED_REPORT，没有 U；登记重试只覆盖 OOM 与断连。
  - 按 5 小时跑到 30,321 步的速度估算，跑满 38,400 步约需 6.3 小时，超过用户定的单条上限 6 小时。
- **向用户提出的三个方案：**
  - ① 把时限当作基础设施问题，给 output_only 三条足够跑完的时限并重跑（对这三条放宽 6 小时上限）；
  - ② 保留 6 小时上限，设法让 output_only 跑快；
  - ③ 接受 STOPPED_REPORT，改用别的方式定 U。
  Claude 倾向方案 1。
- **用户原话**（2026-11-15，台北时间约 10:30，回应上述三个方案）："方案1"。
- **决定时已看到的内容：**
  - 六条的第一段状态；
  - ucal_out_1001 的失败记录（类别、种类、步数）；
  - raw 三条的门槛结果，包括最后 5 个计划点 V0 的中位数 0.337 / 0.352 / 0.378（38,400 步一侧的 raw 值）。
  没有看 ucal_out_1001 的 V0 曲线：前缀曲线已取回本地，但未打开。确证集 B 与测试集都未读取。
- **依据与先例：** 2026-11-10 的诊断批次时限例外（方案 2，v5）。当时用户授权 Claude 自行判断这类时限问题。
- **下一步：**
  - 修订 v6.2 草案 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/AMENDMENT_V62_TIMELIMIT_DRAFT_V1.md` 先送 Codex 方法复审；
  - 通过后实现。需要改代码，单独设计、单独复审；
  - 每个服务器动作仍单独批准。
  在此之前，三条 output_only 都不重排。
