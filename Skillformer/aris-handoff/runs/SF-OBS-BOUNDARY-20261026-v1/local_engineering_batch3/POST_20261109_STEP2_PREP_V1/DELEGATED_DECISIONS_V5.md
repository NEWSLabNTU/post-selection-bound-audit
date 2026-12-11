# 用户授权 Claude 作出的 7 项决定（v5）

- **用户原话（2026-11-09 约 20:20 本地）：** "这七项要决定的事情，我授权由你来你结合fable和astra的建议来决定。继续推进。"
- **决定者：** Claude Opus 5.5。
- **v5 的修订：** 依据 Codex 第 5 轮复审第 4 项。D3 中 E-det 的放行条件改为与设计 v5 相同的唯一规则：同一墙钟窗口、重叠不少于 90%、证据缺失时只放行单条。v4（`41a25487…`）保留作为历史。
- **v4 的修订：** 依据 Codex 第 4 轮复审第 1 项。
  - D3 写明 U 的三条批准路径：
    - 正常路径：核对 U 是预算内**最小**的合格值；
    - 待裁定：要有逐项的裁定记录；
    - 无法确定：停下，因为要往前走就得修订预注册。
  - Q 第一段：只有 6 条都通过两段验收、并通过工程门槛，才走 Q-a；
  - 没有 OOM 或断连证据的其他失败，停下报告。
  v3（`7c450e2f…`）保留作为历史。
- **v3 的修订：** 依据 Codex 第 3 轮复审（gpt-6.1-sol）第 1–3 项。
  - D4 写全了三个判定分支，保留预注册第 553 行 limited_support 的全部条件；
  - D3 写明：
    - U 的批准来源；
    - 各类结果的处理口径；
    - Q 第一段出现混合结果时如何收尾；
    - 学习门适用于哪些 run；
    - E-det 的吞吐放行标准；
    - C10 的 checkpoint 分类。
- **历史版本：** v2（`bdd98c98…`）和 v1（`e9a5ccad…`）保留不动。D1、D2、D5、D6、D7 与 v2 相同，下文照录，便于单独阅读。

**依据文件**（转述与原文不一致时，以原文为准）：

| 文件 | SHA-256 |
|---|---|
| `CONSULT_FABLE_ATTEMPT1/RESPONSE_TEXT.md`（claude-fable-5-1） | `9ca4e4e75b6fb5ea49a74b02addc09e1bf5b43b4863309a2d7b4858822401bcb` |
| `CODEX_CONSULT_ATTEMPT1/RESPONSE_TEXT.md`（GPT-6-astra） | `b858801f63756bd912713ccdd2a2374ed4b0c87adf557d0c00ed85d6fd17e891` |
| 复审第 1、2、3 轮：`CODEX_REVIEW_ATTEMPT1/2/3/RESPONSE_TEXT.md` | 见本目录 |
| `SYNTHESIS_AND_PLAN_V1.md` | `37a7a57bcb34f901ec5da582658fa62cfdc39e8b9aa8698a6122b82f42a1908f` |
| 预注册 `config/preregistration.json` | `0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524` |

**原则：**
- 只在两份咨询的建议和登记规则允许的范围内选择，并选最保守的一项；
- 会减少既有义务、或触及合同核心的事项，不在授权之内；
- 本文件**不是**预注册写入。写入包要先经复审，再由用户确认一次。

## D1 L 分支（L 被选中时）的网格

- **网格：** 主两臂 [1e-5, 3e-5, 1e-4]；joint 1e-4。
- **回退：** 第 2 步改为 [3e-5, 1e-4]；回退本身不启用（用户 2026-11-03 的决定）。
- **A4：** 用 lr 1e-4。
- **被删点的依据：**
  - 删 3e-4 有直接证据（以 readback 为准）；
  - 删 1e-3 只是推断，在披露中单列。D2 约束对 1e-3 无法判断，作为风险披露，并由用户在写入时确认。
- **复现配置的偏离：** joint 的学习率从 3e-4 改为 1e-4，偏离了复现配置，要披露。
- **2a/2b：** 只在新网格内检验。

## D2 Q 分支（Q 被选中时）

- **网格：** 主两臂保留 [1e-4, 3e-4, 1e-3]，但先在 q=full 下试跑 1e-3（D3 的 Q 第一段）。按 D3 的规则判为 Q-b 时，网格改为 [3e-5, 1e-4, 3e-4]，回退第 2 步改为 [1e-4, 3e-4]。
- **出处：** 两份咨询都支持先试 1e-3；改用的备用网格来自 fable，是 Claude 综合后采纳的。
- **joint：** 3e-4 加 qk_rms。由此带来的身份变更需要**用户明确批准**。

## D3 工程覆盖批次 E

### 入口与 U 的批准来源（第 3 轮第 2 项）

- E 使用专用的工程入口（purpose `engineering_coverage_E`），不走 formal gate，也不要求 S6 冻结。
- E 的计划在开跑前登记，并由用户批准。计划必须引用下面三样东西，E 的 gate 逐一核对，缺任何一样或不一致就拒绝开跑：
  1. `compute_u_v2` 的输出（SHA），按它的状态分三条路径：
     - **`COMPUTED_PENDING_STAGE2_BUDGET`（正常路径）：** 用户的确认记录必须写明 stage-2 预算对应的 U 上限，以及具体的 U。gate 核对：U 等于 `qualifying_t_k` 中不超过该上限的**最小**值（登记原文："U is the smallest qualifying t_k within the stage-2 budget"）。预算内没有合格值时，拒绝开跑，停下报告。
     - **`PENDING_RULING_ON_UNDEFINED_RATIO`：** 用户的裁定记录（原话加 SHA）必须对每个 `undefined_t_k_pending_ruling` 逐一写明"按合格处理"或"按不合格处理"。gate 按裁定重算合格集合，再按正常路径核对 U 是否为预算内最小的合格值。缺任何一项裁定都拒绝。
     - **`U_UNDETERMINED`：** 没有任何合格的 t_k，按登记原文 U 就是无法确定（"if no t_k qualifies, U is undetermined"）。E **不能开跑**，停下报告。要往前走就得改变登记的 U 规则，这属于预注册修订，由用户另行决定，gate 里的裁定不能代替。
  2. 用户确认具体 U 和规模的记录（stage-2 规则要求的那一次确认）：原话、确认时间、SHA。
  3. 所选分支、每条 run 的 (q, head, lr, seed)、Q 的条件路径，以及本节规定的口径。
- E 结束、网格锁定之后，才生成预注册写入包。

### 内容

与 v2 相同：
- **L 路线：** 23 条，包括 ego_map 6、ego_only 6、joint 5、低端学习检查 4、full 参照 2。
- **Q 路线：** 第一段 6 条；第二段 Q-a 15 条，或 Q-b 21 条。

### E 专用口径

第 3.4 节保持不变；E 不引用第 3.4 节的 19,200 步。

1. **完成：** 跑满 U 步；V0 每 U/20 步评估一次；`total_steps=U`。
2. **数值门（所有 E run）：**
   - 全部有限：loss、预测、梯度元素、更新后的参数和 AdamW 状态、V0 预测；
   - 零清零；
   - 零 FP32 溢出回退。
3. **学习门（所有 E run，包括参照 run）：**
   - 末尾 5 个 V0 点的中位数优于第 0 步；
   - 从第 4 次定期评估（第 U/5 步）起，连续两个 V0 点都超过此前最佳的 3 倍，就算不通过。
4. **低端学习检查（只针对低端 run）：**
   - 末尾 5 点的中位数不超过参照 run 的 1.5 倍；参照 run 须同 q、同 head、同种子、同时程，学习率取网格上端，并且参照 run 本身要通过第 2、3 条；
   - 超过 1.5 倍即记为"明显学不起来"，停下报告。
5. **结果分类**（只在两段验收都完成之后才做，见设计 v4 的 C7）：
   - **经验收的失败：** readback 验收为 FAILED，并且失败证据有效、`failure_class=NUMERIC`；或者 COMPLETE，但没通过第 2–4 条。
   - **NOT_STARTED_GPU / NOT_STARTED_DEADLINE：** 没有训练过，不算重试。在新的动作中以原身份重新排入（每个动作仍要批准）。
   - **UNKNOWN：** 先用 readback 的终态和占用证据把它确认下来，在此之前不为它开任何新动作。确认为 FAILED 且证据有效的，按经验收的失败处理；确认不了的，停下报告。
   - **有证据的基础设施失败（OOM、断连，`failure_class=OTHER` 加相应证据）：** 按已登记的规则重试一次（"1, infrastructure failures only (OOM, disconnect), never because of results"）。
   - **其他 OTHER 失败**（配置、I/O 等，没有 OOM 或断连证据）：不符合重试条件，也不是稳定性失败。停下报告，由用户决定。
   - **readback 传输失败：** 不是 run 的失败。重新执行 readback 即可，不重跑 run。
6. **Q 第一段之后**（只看两段验收都已完成的结果）：
   - **走 Q-b：** 只要有一条经验收的稳定性失败。具体包括：`FAILED_ACCEPTED` 且 `failure_class=NUMERIC`；或者 `COMPLETE_ACCEPTED` 但没通过第 2–3 条（例如末尾中位数不优于第 0 步，或触发恶化警报）。其他 run 不必等，状态如实记录。
   - **走 Q-a：** 只有 6 条全部 `COMPLETE_ACCEPTED`，**并且**全部通过第 2–3 条。
   - **其余情形**（没有经验收的稳定性失败，但有 run 不是"已验收且通过"，例如 NOT_STARTED、UNKNOWN、OTHER 失败、证据不完整）：先按第 5 条中登记规则允许的方式收尾——重新排入、确认终态、对有证据的 OOM 或断连重试一次、重新 readback，收尾后再判。凡是这些规则收不了尾的（例如没有 OOM 或断连证据的 OTHER 失败，或重新 readback 后证据仍不完整），停下报告，由用户决定。
   - 网格由 `lock_q_grid_v1` 机械锁定；第二段是单独批准的动作。
7. **除 Q 第一段外，任何经验收的失败：** 停下报告，不自动调参。

### 附带的两项检查

- **E-det（并行确定性与吞吐）。以下是唯一的放行规则，与 `FORMAL_GRID_CHAIN_DESIGN_V5.md` 第二节第 4 条完全一致：**
  - **配置：** 同一配置跑 3 条，每条 960 步，开着记录器：两条同时准入，一条单独跑。只有两段验收都通过的 run 才计入。
  - **计时：** trainer v7 写入 `training_started_at_utc` 和 `training_finished_at_utc`，计时从第 0 步评估之后开始，到 finalization 之前结束。
  - **吞吐：**
    - 单独那条：960 / (结束 − 开始)；
    - 并行的一对：1,920 / (较晚的结束 − 较早的开始)，即用同一个墙钟窗口，不把两条各自的速率相加。
  - **重叠：** 两条训练区间的交集，至少占每一条自身训练时长的 90%。
  - **放行 2 条并行，三项须同时满足：**
    - (a) 三条的 loss 与实际 lr 序列逐位相同，最终 checkpoint 的 SHA 也相同；
    - (b) 并行一对的吞吐不低于单独那条的 1.2 倍；
    - (c) 重叠达标。
  - **只放行单条的情形：** 任一项不满足，或者时间戳缺失、重叠无法证实，正式批次都只用 1 条。不逐位一致时，登记为"种子级可复现"。
  - **示例：**
    - 单跑 100 s；并行两条同时开始，分别用了 100 s 和 240 s：这一对为 8 步/秒，不放行。
    - 单跑 100 s；并行两条各 120 s、错开 20 s：共同窗口约 13.7 步/秒，但重叠只有 83.3%，不放行。
  - **披露：** 测量只做一次，会受共卡负载影响，结果要披露。
  - **产物：** `DETERMINISM_REPORT.json`。
- **E-nf（V0 非有限预测检查，C10）：** 按 checkpoint 的类型分开统计：
  - COMPLETE 且已通过两段验收的 run：评估它的最佳 checkpoint（产品）；
  - 失败但前缀有效的 run：评估前缀 checkpoint，标为 `CALIBRATION_PREFIX_ONLY`，只作诊断；
  - 没有 checkpoint 的 run（第一次评估之前就失败，或未开始）：列为"无法评估"。
  - 产物：`NONFINITE_V0_REPORT.json`，内容包括每类的条数和比例，以及无法评估的清单。比例大于 0 就报告用户。
- **成本：** E-det 与 E-nf 各按 1 小时 GPU 计（估算工具 v4 单列这两项，实测之后替换）。

## D4 选择、必需作业与判定口径（第 3 轮第 1 项）

**选择：**
- 某个学习率有种子失败，就没有登记意义上的均值，不能被正式选中；
- 不用幸存种子的均值，不用惩罚值，不补种子；
- 均值并列时取较低的学习率。

**重跑：**
- 训练结果性质的失败不重跑；
- 已登记的基础设施重试（OOM、断连，限一次）照旧适用；
- NOT_STARTED、UNKNOWN、传输失败的处理同 D3 第 5 条。

**必需作业：** 全部 72 条正式 run，加 codec-2 训练。

**判定**（按预注册第 552–555 行原文，三个分支都写全）：
1. **`limited_support`：** 只有当原文的全部条件成立时才判，即"both intervals in the predicted direction, all-seeds sign agreement, codec-2 sign agreement, and the D2 sensitivity rules satisfied"，**并且**没有缺失的必需作业。完整性状态 `MISSING_REQUIRED_JOBS` 只阻止这一分支。
2. **`not_supported`：** 判定所需的对象全部依法取得，并且满足原文条件"either interval entirely in the opposite direction, or rule 2a with an opposite interval"。别处有作业缺失，不抹掉这一反证。
3. **`indeterminate`：** 其余一切情形（原文："everything else, including intervals crossing 0, seed disagreement, non-finite predictions above 1%, or failed required jobs"）。

**D2 的四种情形：**
- **缺证据：** 只阻止 limited_support，不算通过；
- **2a 点估计 ≤ 0：** 阻止 limited_support；
- **2a 区间完全低于 0：** 判 not_supported；
- **2b：** 要有两个**同一数值**的学习率，在 full 和 ego_only 上都满足点估计反转。

**失败后暂停：** 正式 run 出现经验收的数值失败后，暂停尚未启动的作业，报告用户。

## D5 诊断记录器

- 正式 run 和批次 E 都开着记录器；
- 曲线与记录取回本地并校验；
- 保留每个学习率的最佳 V0 checkpoint 引用；
- 不删除远端数据；
- 不把"记录器写满"改登记为基础设施事件；
- 320 MiB 是记录器的整体峰值配额。

## D6 分批、顺序与并行

- **顺序：** E → E-det、E-nf → 锁定网格 → 写入包 → codec-2 训练 → full → ego_only → ego_map → codec-2 output_only。
- **批内顺序：** 学习率从高到低，同一种子的两臂相邻，joint 放在最后。
- **并行：** E 最多 2 条。正式批次只有在 E-det 按 D3 放行后才用 2 条，否则用 1 条。
- **由用户决定：** 规模确认；每一批、每一个服务器动作的批准。

## D7 根因分析（只读，范围已收窄）

- **授权范围内：** 已经取回本地的证据；以及服务器上我们自己 run 的诊断记录与失败记录，只读。
- **需要另行批准：** 读取快照、读取原始 D0、在服务器上重放或做计算。

## 仍属于用户的事项

- 预注册写入的确认；
- Q 下 joint 的身份变更；
- 具体 U、规模的确认，以及必要时的 U 裁定；
- E 的计划与上限，以及其后每个动作；
- 任何删除；
- B；
- 另一主线；
- D7 范围之外的读取或计算。
