# Q2 P_swap component intervals (old dev80; descriptive)

The original frozen Q2 recording-bootstrap groups and all 10,000 stored index rows were reused. Each draw resamples recordings with replacement; every component and paired contrast uses the same index row. Intervals are 2.5/97.5 percentiles with the original linear-quantile rule. No new forward was run.

The frozen draw generator used `SeedSequence(20261015, spawn_key=(0, model_index, 0))` for the main population (`model_index=0/1` for SF/WF). The exact stored index files were reused rather than regenerated.

The recomputed U intervals reproduce the original Q2 intervals to at most `1.62e-7 m` (SF) and `3.09e-8 m` (WF), confirming the aggregation alignment.

|model / quantity|estimate, mm|95% descriptive interval, mm|
|---|---:|---:|
|SF U|-0.37|[-11.75, 8.50]|
|SF selected deletion Gdel|-0.84|[-5.45, 3.62]|
|SF gate-matched uniform deletion|-0.37|[-2.78, 2.40]|
|SF selected insertion F|0.47|[-11.90, 10.61]|
|SF uniform-incoming F|-3.14|[-12.51, 4.26]|
|SF F excess|3.62|[-0.89, 8.16]|
|SF Gdel minus uniform deletion|-0.47|[-4.80, 3.65]|
|SF matched delete-only minus P_swap|-0.47|[-10.61, 11.90]|
|SF independent P_del|2.42|[-2.47, 7.29]|
|SF Gdel minus P_del|-3.26|[-8.24, 1.53]|
|WF U|12.84|[-9.02, 39.00]|
|WF selected deletion Gdel|21.17|[6.87, 39.09]|
|WF gate-matched uniform deletion|7.19|[-0.07, 17.60]|
|WF selected insertion F|-8.33|[-25.96, 9.88]|
|WF uniform-incoming F|-13.60|[-25.73, -2.49]|
|WF F excess|5.27|[-4.76, 16.03]|
|WF Gdel minus uniform deletion|13.98|[5.58, 23.35]|
|WF matched delete-only minus P_swap|8.33|[-9.88, 25.96]|
|WF independent P_del|12.02|[-0.81, 28.61]|
|WF Gdel minus P_del|9.14|[1.33, 18.05]|

## Primary direct old-evidence contrast

The cleanest historical comparison is WF selected deletion minus uniform deletion under the **same P_swap gate and the same windows**: `13.98 mm`, descriptive 95% interval `[5.58, 23.35] mm`. This is the direct old-data evidence that the historical scorer selected outgoing agents better than random deletion. It is stronger and cleaner than `Gdel - P_del`, because the latter changes both the gate and the training objective.

By contrast, the insertion component remains unresolved: `F [-25.96, 9.88] mm` and `F excess [-4.76, 16.03] mm`. These intervals support neither beneficial nor harmful insertion and exclude neither direction at moderate magnitude. Thus the old data do not answer the retrieval-versus-filtering main question; they show that its insertion contrast is noisy. Future 7b power work must target `F excess` and matched delete-only minus swap, not only total U. Any proposal to raise the per-recording anchor cap must first check on development data whether additional within-recording anchors reduce the relevant uncertainty under the actual vehicle/date dependence; no independence-based square-root scaling is treated here as a validated power calculation.

These are descriptive old-dev80 intervals, not newly registered confirmatory inference. `Gdel - P_del` is paired on windows but compares different historical gates/training objectives; similar point action rates do not make the policies identical. The proposed "same P_swap scorer, delete only" variant was identified after inspecting these data. Its 21.17 mm old-data value is a real deletion-forward re-evaluation of the already chosen outgoing, but it is hypothesis-generating and must receive a pre-specified abstention calibration and independent evaluation before any performance claim.

The recording-equal action-rate estimates are SF `0.988956` and WF `0.986397`. The underlying unweighted seed-window decisions are SF `1,414 / 1,422 = 0.994374` and WF `1,355 / 1,377 = 0.984023`; these differ because the registered estimator weights recordings equally rather than individual windows. Both are reported to avoid treating the weighted rate as a raw numerator/denominator.

Two candidate implementations must remain separate: (1) a diagnostic gate-matched version that applies the already observed `P_swap` act/abstain decision and only omits insertion; and (2) a deployable delete-only policy with independently pre-specified development calibration. The latter still pays the swap scorer's feature/scoring cost, even if it saves the inserted-agent predictor input, and is not automatically cheaper than the independently trained `P_del` selector.

The three seeds share the same windows and recordings. Directional agreement across seeds is an implementation-stability observation, not three independent samples. SF is appropriately summarized as no signal in this exploration.

Machine-readable source: `Q2_PSWAP_COMPONENT_INTERVALS.json`; implementation: `compute_q2_component_intervals.py`.
