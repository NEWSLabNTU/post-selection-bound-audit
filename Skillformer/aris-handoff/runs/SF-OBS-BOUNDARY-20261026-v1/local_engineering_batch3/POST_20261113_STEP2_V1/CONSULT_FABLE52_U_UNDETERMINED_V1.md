<!-- Consultation requested by the user 2026-11-13 ("可以，你可以问一下fable5.2怎么处理"), on U_UNDETERMINED. Sub-agent model: Claude Fable 5.2 (Agent tool model 'fable'); same-family (Anthropic) to the author Claude Opus 5.5; consultation only, not a review or an approval. Read-only; no server action. Verbatim final report below. -->

# Independent consultation (Fable 5.2, read-only): the undetermined training length U

**Recommendation in one line:** replace the single-run 1% window rule with a schedule-matched doubling test (complete OneCycle runs at 19,200 and 38,400 updates, both heads, seeds 1001-1003, same 1% number), with a fixed fallback of U = the user's pre-stated budget ceiling, so it cannot end undetermined again. Cost is about 22 GPU-hours on 241.

Scope: I read the contract (lines 8-60, 95-145), the preregistration U block (:385-409) and stage-2 rule (:647-665), AMENDMENT_REQUEST.md (840-865, 950-962, 1232-1246, tail), DD5 D2/D3 (50-101), design v5 (26-63), `formal_s6_train_v7.py` (110-131, grep), the official U output and its note, the six Q curves in `execution_policy.json`, and the 4-matters consultation (headings and matters 1-2 in full). I ran nothing on a server and changed no file. Not read: `CONSULT_FABLE_ATTEMPT1`, the Codex review text, the B/L curves. The LR-schedule fractions below are my own arithmetic from PyTorch OneCycleLR defaults, not a run.

Paths are relative to `D:\Codex\Skillformer\aris-handoff\`. "batch3" = `runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3`.

---

## Q1. Is it U_UNDETERMINED, and is the OneCycle point right?

**Facts**
- Rule text: `config\preregistration.json:403` (`updates_U`). A t_k qualifies only if both A4 runs improve by less than 1% from 0.75 t_k to t_k; "if no t_k qualifies, U is undetermined".
- Official output: `batch3\POST_20261113_STEP2_V1\U_RULE_APPLICATION_V3_20261113.json`, keys `candidates`, `qualifying_t_k: []`, `status: U_UNDETERMINED`. I recomputed the five ratios from the ADE values stored there and they match your brief.
- The trainer passes only `max_lr` and `total_steps` to OneCycleLR (`batch3\POST_20261110_FORMAL_CHAIN_V1\formal_s6_train_v7.py:130`); no `pct_start`, `div_factor` or `three_phase` appears in that folder's code. So PyTorch defaults apply: 30% warm-up, cosine anneal, start at max/25, end near zero.
- The calibration runs used `total_steps=19200` (AMENDMENT_REQUEST.md:846).

**The windows the rule tests, as fractions of peak LR (my arithmetic):**

| t_k | Window (fraction of H) | LR over the window | What the window measures |
|---|---|---|---|
| 3,840 | 0.15 to 0.20 | about 0.52 rising to 0.76 | warm-up |
| 7,680 | 0.30 to 0.40 | 1.00 to 0.95 | peak LR |
| 11,520 | 0.45 to 0.60 | 0.89 to 0.61 | early anneal |
| 15,360 | 0.60 to 0.80 | 0.61 to 0.19 | mid anneal |
| 19,200 | 0.75 to 1.00 | 0.28 to about 0 | final anneal |

**Judgment**
- Yes, U_UNDETERMINED is the correct reading. The one sub-1% entry (qraw1001 at 15,360, -3.3%) is noise; the other run fails there.
- Your structural point is right, and I would put it more strongly. The rule has a construct problem at every candidate:
  - For t_k < H, the prefix is a mid-schedule state. A formal run of length t_k would have completed its anneal, so the prefix does not describe it.
  - For t_k = H, the window is the final anneal, where the loss falls because the LR falls. The three output_only curves show this: nearly all of the last-quarter gain sits in evaluations 15 to 18, and 18 to 20 are flat (qout1001 0.306 / 0.303 / 0.302; qout1003 0.274 / 0.274 / 0.274). That flatness is LR near zero; it does not show convergence.
- So the rule is internally inconsistent with `total_steps = U`: it is a plateau test for a constant-LR curve applied to a OneCycle run. Passing would not have shown that U was enough, and failing does not show that 19,200 is too short.
- There is a second defect: the raw curves are too noisy for a 1% two-point test. Adjacent raw evaluations move by 5-35% mid-run and still 4-10% late (qraw1002 evaluations 14-16: 0.303 / 0.355 / 0.345; qraw1003 evaluations 14-15: 0.425 / 0.315). Raw even moves 6% between evaluations 18 and 19 (qraw1002 0.318 to 0.338) where the LR is about 1% of peak. That is odd and worth a separate look; I did not investigate it.

**Confidence:** high. It would drop only if the installed PyTorch has non-default OneCycle behaviour, which is a one-line check on the server.

---

## Q2. Recommended amendment

**Critique of the listed options**
- **a (H' = 38,400, same rule):** not recommended as written. The rule would again test the final anneal at t_k = H' and mid-schedule prefixes below it. It will most likely fail again, or pass through raw noise. It costs about 7.4 h and resolves nothing.
- **b (U = 19,200, disclosed):** acceptable only as a budget decision, not as a calibration result. Its weakness is in Q4: you have already seen that at 19,200 the V0 head difference at q=full has the predicted sign.
- **c (loosen to 2%):** illegitimate, and it would not even work. The smallest pair at 19,200 is 8.1% / 6.3%, so no threshold below about 8.2% qualifies anything.
- **d (stop):** not needed. Contract line 15 lets unfilled numeric parameters be set from V0, throughput and budget before the first B read.

**Recommended: a schedule-matched doubling test with a fixed budget fallback.** Operational form:

1. **User fixes U_max first**, as the stage-2 budget statement the registered rule already refers to ("within the stage-2 budget"). I suggest 38,400. Estimated cost at about 2.9 updates/s, serial:

   | | U = 19,200 | U = 38,400 |
   |---|---|---|
   | One run | about 1.8 h | about 3.7 h |
   | Batch E (21-27 runs) | 38-50 h | 77-99 h |
   | Formal grid (72 runs, excluding codec-2) | about 132 h (5.5 days) | about 264 h (11 days) |

   If the user will not pay for 38,400 under any outcome, skip the test: U = 19,200 as a declared budget choice (option b, honestly labelled).

2. **Runs.** Candidate Q, q=full, LR 3e-4, both heads, seeds 1001/1002/1003, complete runs with `total_steps = T`, V0 every T/20, exactly as a formal run.
   - T = 19,200: the six accepted Q diagnostic runs already are such runs. Reuse them.
   - T = 38,400: six new runs, about 22 GPU-hours.

3. **Metric.** m(T, head, seed) = lowest V0 ADE over the 20 scheduled evaluations. This is the formal checkpoint-selection quantity, with the same number of evaluations at both lengths.

4. **Rule.** g(head, seed) = (m(T) - m(2T)) / m(T). T = 19,200 qualifies if, for each head separately, the median of g over the three seeds is below 0.01. Keeping the registered 1% avoids choosing a new number after seeing data.
   - Qualifies: U = 19,200.
   - Does not qualify: U = 38,400 = U_max, recorded as "budget-limited; plateau not demonstrated", with the per-head g values reported. No further doubling unless the user set U_max = 76,800 in step 1.
   - This always ends in a U, so the amendment cannot return U_UNDETERMINED a second time.

5. **Failures, fixed in advance.**
   - Evidenced infrastructure failure: one retry, as registered.
   - Accepted numeric failure, or failure of the §3.4 gates (AMENDMENT_REQUEST.md:850-858), in any 38,400 run: stop and report. Candidate Q passed its screen only at 19,200, so a failure at 38,400 is a stability finding about Q at that horizon, not a U result.

6. **Tooling.** A new separately reviewed U tool and a new path in `u_approval_check_v1`, since the three existing paths are keyed to the old statuses (DD5:64-66). This must land before the E batch inventory is frozen.

**Cheaper variant:** seed 1001 only (two new runs, about 7.4 h). This stays inside the registered A4 reuse (AMENDMENT_REQUEST.md:958) and needs no extension to seeds 1002/1003. I prefer three seeds: seed-to-seed spread of the final value is about 4% for raw and 10% for output_only, so a single-seed 1% test is close to a coin flip.

**Risks and disclosure**
- Reusing the 1002/1003 runs requires an explicit amendment line, because they were launched with "不进入 U" (AMENDMENT_REQUEST.md:847) and `eligible_for_u=false`.
- The T leg mixes sites (qraw1001 on 243, the rest on 241). This is already disclosed in the U output; carry it forward.
- With three seeds and a 1% threshold, "does not qualify" is the likelier outcome, so the user should approve the test expecting an 11-day grid.

**Confidence:** medium-high on the design; medium on three seeds versus one. I would change my mind if the user caps U at 19,200 (then no test), or if E-det later certifies two lanes (then the test costs half the wall-clock).

---

## Q3. Making it a legitimate pre-specified amendment

**Facts**
- DD5:66 says U_UNDETERMINED can only be resolved by a preregistration amendment decided by the user.
- Contract line 15: the basis for such parameters must not be B metrics, B futures or successful historical subsets.
- Contract line 17: a change after seeing B must be marked exploratory. B has not been seen, so this stays a pre-test amendment.

**Recommendation**
- Write the amendment (runs, metric, threshold, fallback, failure handling, U_max) with the user's verbatim decision and a SHA **before** any 38,400 run starts. The decisive quantity, m(38,400), is then unseen when the rule is frozen.
- **Disclose:**
  - the original rule, its verbatim result, and that it failed before the amendment was written;
  - the structural reason (Q1 table);
  - everything seen at decision time: all 18 B/L/Q diagnostic curves on V0, including that at 19,200 output_only ended below raw in all three Q seeds (final 0.302 / 0.287 / 0.274 against 0.324 / 0.326 / 0.338);
  - that the T leg reuses seen runs and that reuse was extended to seeds 1002/1003;
  - that no B or test data was read;
  - if the fallback fires, that U is budget-limited.
- **The rule must not depend on:**
  - the head difference or its sign at any length;
  - which head is binding;
  - any reduced-q result or any B quantity;
  - a chosen subset of seeds, or a checkpoint other than the mechanical minimum;
  - a retry motivated by a result;
  - a threshold or U_max adjusted after the 38,400 runs are read.

**Judgment:** this is honest but not pristine. A reader can still say the replacement rule was designed knowing the 19,200 curves. Three things answer that: the new rule's outcome is unknown when frozen, its threshold is the registered one, and its failure direction is more training, which no one can call a shortcut.

**Confidence:** high.

---

## Q4. Interaction with C1 and fairness between arms

**Facts**
- C1: Δ_q = ADE(output_only) - ADE(raw) on B; predicted Δ_full < 0 and Δ_q > 0 at reduced q (contract lines 26-30).
- Falsification rule 2: a reversal removed by reasonable registered output_only tuning cannot be kept (contract line 133).
- Training length is part of the registered budget for each arm (contract line 114).
- V0, q=full, 19,200: output_only starts far ahead (update 960: 0.64-1.16 against about 2.3 for raw) and ends ahead. Mid-run the order is mixed (evaluation 12: 0.372 against 0.318 for seed 1001; 0.336 against 0.355 for seed 1002).

**Judgment**
- U does interact with C1, because C1 is about the sign of Δ and the two heads learn at different speeds.
  - The frozen decoder gives output_only a head start, so short training pushes Δ negative at every q. That helps the Δ_full < 0 half and hurts the reversal half.
  - Longer training lets raw catch up and pushes Δ positive at every q, with the opposite effect on the two halves.
  - Separately, output_only is still descending smoothly late in the schedule. If it is the undertrained arm at reduced q, a reversal there could be a training-length artifact, which is exactly what falsification rule 2 guards against.
- So no U favours the whole predicted pattern, but U can move either sign. The defensible position is a U at which both heads are near plateau, shown per head. The doubling test delivers that.
- The specific risk in option b: Δ_full < 0 on V0 at 19,200 has already been seen. Picking 19,200 by discretion after that is a forking path, even if innocent. A mechanical rule fixed before the 38,400 runs removes it.
- If the V0 head order at q=full changes between 19,200 and 38,400, that is a finding to preserve and report. It must not feed back into U.
- Limits that remain and should be stated: U is calibrated at q=full and LR 3e-4 only, and it is applied to all q and all grid LRs.

**Optional proposal (user decision, not automatic):** report the per-head doubling gain beside the C1 result, and flag any |Δ_q| smaller than the between-head difference in doubling gain as sensitive to training length. This is a reporting item; it changes no hypothesis.

**Confidence:** medium. The direction-of-bias reasoning is inference from six V0 curves at one q. Reduced-q curves would change it, and none exist yet.

---

## Q5. Consequences for batch E, the Q-a/Q-b lock, and the earlier four matters

**Facts**
- E runs to U with `total_steps=U` and V0 every U/20; the learning gate starts at U/5 (DD5:81, :88; design v5:53).
- E-det is fixed at 960 updates (design v5:26).
- Q stage 1 trials 1e-3 at q=full; any accepted stability failure sends the grid to Q-b (DD5:53, :100-101).

**Judgment**
- **Batch E.** Its design is unchanged, but its cost scales with U (table in Q2), and its 72 h window should be recomputed for the chosen U. E cannot be planned before U is fixed.
- **Q-a/Q-b lock.** It must be run at the final U. Warm-up and time near peak LR scale with U, so stability at 1e-3 over 19,200 says little about 38,400. Do not lock from any 19,200 evidence if U becomes 38,400.
- **Candidate Q itself.** Its screen was passed at 19,200 only. The six 38,400 calibration runs double as the missing coverage at 3e-4, which is one more reason to run all three seeds.
- **E-det.** Unaffected in design. Its throughput figure feeds the stage-2 estimate, which the user must confirm once (`preregistration.json:660`). Present both U values there.
- **Four matters.**
  - Matter 1 (joint): unchanged; the optional joint parity runs double in cost at 38,400.
  - Matter 2 (OOM tiers): unchanged; longer runs raise exposure to shared-GPU memory events, so tier B matters more.
  - Matter 3 (parallelism): if E-det releases two lanes, the 11-day grid halves; this becomes worth more at 38,400.
  - Matter 4 (Q-b protection): unchanged in form; apply it at the final U.
  - Cross-cutting concern 1 (no Q evidence at 1e-4): still open, and each added coverage run now costs up to 3.7 h.

**Confidence:** high on the dependencies, medium on the cost figures (they assume 2.9 updates/s holds under co-sharing).

---

## 中文摘要

1. **结论认定：** 按登记原文，结果确实是 U_UNDETERMINED。OneCycle 的结构问题成立，而且比作者说的更重：trainer 只传 `max_lr` 和 `total_steps`，用的是 PyTorch 默认值（30% 预热、余弦退火）。t_k < H 的前缀处在调度中段，不代表一条长度为 t_k 的正式 run；t_k = H 的窗口正好是最后退火段，下降来自学习率降到零。所以这条规则与正式 run 的 `total_steps=U` 不自洽，通过或不通过都说明不了 U 是否足够。另外 raw 曲线相邻两点波动 4%–10%（中段更大），1% 的两点比较基本是噪声。

2. **建议的修订：调度匹配的"加倍检验"，带固定兜底。**
   - 用户先定预算上限 U_max（建议 38,400）。
   - 候选 Q、q=full、3e-4、两臂、种子 1001–1003，完整跑 `total_steps=T`。T=19,200 复用已有六条 Q 诊断 run；T=38,400 新跑六条，约 22 GPU 小时（只用种子 1001 则两条、约 7.4 小时，但单种子噪声大，我倾向三种子）。
   - 指标取 20 次评估中的最低 V0 ADE；g = (m(T) − m(2T)) / m(T)。两臂各自的三种子中位数都小于 1% 则 U=19,200；否则 U=38,400，注明"受预算限制，未证明平台"。这样不会再出现无法确定。
   - 38,400 的 run 出现数值失败或不过 §3.4 门槛：停下报告。
   - 选项 a 照搬原规则会重蹈覆辙；选项 c 既不正当也无效（放宽到约 8.2% 以下都没有合格值）；选项 b 只能作为预算决定，不能当校准结果。

3. **正当性：** 在任何 38,400 run 开跑前写定规则、用户原话和 SHA。披露原规则及其失败、结构原因、当时已看过的全部 18 条 V0 诊断曲线（包括 19,200 时 output_only 在三个种子上都低于 raw）、复用范围扩到 1002/1003、未读 B。规则不得依赖 head 差值及其符号、哪一臂起约束作用、任何减少观测条件或 B 的结果、挑选的种子或 checkpoint、因结果而重试、事后调整阈值或 U_max。

4. **与 C1 的关系：** U 会影响 Δ 的符号。冻结 decoder 让 output_only 起步快，训练短会把各 q 的 Δ 推向负；训练长则 raw 追上，推向正。没有哪个 U 同时有利于预测的两半，但都可能改变符号，所以要用"两臂都接近平台"的 U。选项 b 的具体风险是：19,200 时 q=full 的 V0 差值已经呈预测方向，事后凭判断选它是一条分叉路径。

5. **对 E 等的影响：** E 的设计不变，成本随 U 翻倍（38,400 时 E 约 77–99 小时，正式网格约 11 天，19,200 时约 5.5 天）；Q-a/Q-b 必须在最终 U 下判定；候选 Q 只在 19,200 通过筛选，六条 38,400 校准 run 正好补上这一覆盖；stage-2 的规模确认要同时给出两个 U 的估算。四项旧事项的结论不变，只是成本和共卡内存风险随 U 增大。

未读或未核实：`CONSULT_FABLE_ATTEMPT1`、Codex 复审原文、B/L 曲线；学习率比例是我按 PyTorch 默认值手算的，未在服务器上核对。
