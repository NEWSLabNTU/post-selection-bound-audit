SHA-256 verified. I would resolve the following before freezing the [registration](D:/Codex/2026-10-23/task-5/cl209_womd_registration_cross_review/REGISTRATION_v0_2_for_review.md).

1. **MUST-FIX before freeze — Define the absolute-effect statistic explicitly.**

   **Problem:** §4.8 promotes “绝对效应的配对概率,” but inherited CL197 §3.E compares **unselected > selected** on the removal side and then says to replace effects with absolute values. Applied literally, a positive removal-side result means unselected objects have larger magnitudes; additionally, the supplied text does not specify the centering/reference for absolute additive components.

   **Consequence:** The two sides could support opposite interpretations of “selected objects have larger effects.” Absolute component magnitudes also depend on the additive parameterization, even when fitted predictions are identical.

   **Minimal fix:** Specify the reference explicitly—for example, row and column means minus the grand mean—and define the absolute statistic on **both** sides as \(P(|e_{\text{selected}}|>|e_{\text{unselected}}|)\), with half credit for ties. Describe this as enrichment in absolute deviations of additive components, with the chosen reference stated.

2. **MUST-FIX before freeze — Separate exploratory status from co-primary measures and inherited signal grades.**

   **Problem:** §4.8 requires “全部统计与信号等级” while making signed and absolute measures “主量有两个，并列.” The inherited positive-grade rule excludes the mixed beneficial/harmful pattern that the absolute statistic is intended to capture; the probe rules also explicitly reserve those thresholds for internal decisions.

   **Consequence:** The same result could qualify as magnitude enrichment yet be disqualified by the inherited grading rule. “Co-primary” could also obscure the probe’s decision that the label comparison remains exploratory.

   **Minimal fix:** Add: “The label comparison remains exploratory; co-primary denotes equal reporting priority within that analysis. Probe signal grades remain internal descriptors and do not determine paper conclusions.” Either omit grades for the absolute statistic or freeze a separate, explicitly magnitude-oriented rule without the signed-effect veto.

3. **MUST-FIX before freeze — State the actual limits of cross-dataset comparability.**

   **Problem:** §2.1 says “与 nuPlan 正式训练完全相同的做法,” and §3 retains 100 epochs, although WOMD has approximately one-quarter as many target samples. Moreover, §4 uses scene weighting while the supplied background specifies vehicle-day weighting for nuPlan.

   **Consequence:** Equal epochs do not mean equal optimizer-update budgets, and the reported means describe differently weighted populations. Differences in E, H, or H/E cannot be attributed specifically to dataset identity; sample-count disclosure alone does not resolve this.

   **Minimal fix:** Replace the equivalence claim with: “The target-expansion procedure and specified hyperparameters are shared; training exposure, temporal sampling, target multiplicity, and evaluation weighting differ. Cross-dataset results are descriptive replications, not controlled estimates of a dataset effect.” Report actual retained samples and optimizer updates alongside the existing training-budget disclosure. No matched-budget experiment is necessary for that narrower claim.

4. **MUST-FIX before freeze — Define both populations after preprocessing selection.**

   **Problem:** §2.1 permits known training exceptions with “不设比例线,” while §2.2 excludes failed evaluation windows. Supplement 03’s assertion that exclusion precedes prediction and is therefore “与结果无关” does not establish statistical independence from difficulty, density, or label composition.

   **Consequence:** Evaluation estimates concern processable windows; training produces a model fitted to processable scenes and eligible targets. Neither exception specificity nor a failure rate below 1% makes either retained population representative of the original population.

   **Minimal fix:** State: “Training and evaluation populations are conditional on the frozen eligibility and preprocessing-success rules; exclusions may be informative, and results are not extrapolated to excluded scenes.” Report original and retained scene counts, training-target counts, and evaluation exclusions by reason. Define the evaluation 1% denominator using the formal sample before these exclusions, rather than inheriting the probe’s fixed count. A new training exclusion cap is unnecessary for this conditional claim.

5. **MUST-FIX before freeze — Bound what the oracle quantities establish.**

   **Problem:** §4.3 specifies H as “仅替换，含不动作,” and §4.6 includes the order control. However, the inherited rules describe H as an upper bound for “任何选择规则”; the actual action domain contains only one replacement, including compaction and insertion into the last occupied slot.

   **Consequence:** H cannot upper-bound arbitrary K-agent selection involving multiple replacements. Nor does a positive H by itself isolate the benefit of changing agent identity from the accompanying slot changes.

   **Minimal fix:** Add: “H is the hindsight upper bound for the registered single-swap operator from S0, including its slot transformations; it is not an upper bound for arbitrary fixed-budget selectors. Selection-specific interpretations will explicitly account for the registered order-control results.” The existing control suffices; no additional experiment is required.

6. **MUST-FIX before freeze — Resolve failed-seed handling for cross-seed conclusions.**

   **Problem:** §4.2 says failed seeds’ error quantities are “只存档、不解读,” but §4.7 unconditionally lists all three seed pairs.

   **Consequence:** The registration leaves open whether pairs involving failed seeds are interpreted, or whether favorable surviving seeds are presented as evidence of three-seed replication.

   **Minimal fix:** Add: “Report the baseline comparison and gate status for every registered seed. Interpret error-derived cross-seed analyses only for pairs whose members both pass; identify unavailable pairs explicitly. Any replication statement must state how many of the three registered seeds passed.” Retain all failed-seed results in the archive as already planned.

7. **OPTIONAL — Clarify what the bootstrap intervals cover.**

   **Problem:** §4 specifies “按场景重抽 2,000 次,” with shared resampling indices across seeds. These intervals condition on the trained checkpoints and do not incorporate training-run uncertainty; scene resampling also does not account for dependence between scenes if such dependence exists.

   **Consequence:** Readers could interpret narrow intervals as uncertainty over retraining or a broader sampling population.

   **Minimal fix:** Add: “Intervals describe scene-resampling uncertainty conditional on the three fitted checkpoints and the stated sampling assumptions; they do not quantify uncertainty over training seeds.” Do not use three seeds to imply a precisely estimated distribution over training runs.

8. **OPTIONAL — Make the remaining decision chronology explicit.**

   **Problem:** §0 says seed count was chosen “依据研究设计，不依据探路结果,” but does not plainly say that the decision occurred after probe results were available. §7 documents the skip-rule amendment without clearly distinguishing its pilot-based motivation from prediction-error-informed choices.

   **Consequence:** A reader may confuse a design-based rationale with a decision made before exposure to results.

   **Minimal fix:** Add: “Three seeds were selected after probe results were available, to match nuPlan and permit cross-seed analyses; this was not a pre-probe commitment. The training exception policy was informed by the preprocessing pilot.” The existing §4.8 disclosure of the absolute statistic’s timing is adequate.

Probe/formal separation: I found no additional concrete leakage route established by the supplied files; the disjoint evaluation shards and delayed evaluation-truth use provide a reasonable separation for the stated exploratory replication.

**Would I freeze after these MUST-FIX items are addressed? Yes—because the resulting registration would support a clearly bounded descriptive replication without requiring additional experiments.**
