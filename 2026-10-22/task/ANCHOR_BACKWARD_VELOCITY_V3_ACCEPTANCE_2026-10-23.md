# V3 finite acceptance: production adapter causality and all-VEHICLE map containment

Scope: fixed 15 overlap scenes from the approved 30-scene trial. This is a finite engineering acceptance, not full-dev population registration.

## Corrected causality regression

The test reconstructed each scenario's complete 81-frame absolute timestamp sequence through the real NuPlan SDK. After perturbing ego positions strictly after frame 20, it invoked the complete production `apply_backward_ego_velocity()` over all frames with those real timestamps, then ran the real UniTraj AutoBot preprocessing with fixed ego target, agent candidates, map payload and config.

All 15/15 cases had zero difference in every checked history field: `obj_trajs`, `obj_trajs_mask`, `obj_trajs_pos`, and `obj_trajs_last_pos`. This supersedes V2's weaker construction. It does not claim that multi-target supervision `trajectory_filter` is future-independent, nor does it test a selector-specific feature implementation that is not connected here.

## All eligible VEHICLE target map containment

Using the same formal `SD.update_summaries` and VEHICLE-only config, the 15 scenes yielded 125 training targets. For each target, the test used its actual world position and heading and transformed all four corners of the actual model crop (`x in [-70,130]`, `y in [-100,100]`, incorporating `center_offset_of_map=[30,0]`) into world coordinates. All 125/125 crop rectangles were contained within the 500 m source-map radius. The maximum corner distance was 237.831942 m.

This is a geometric containment result. It is not comprehensive semantic/topological equivalence; limited source-ID/type tracing remains separate and non-blocking.

## Integrity

- V3 result: `a71cf9411d7aed4e97c64cd43b72786d645f5af442a8c21ab1924e240d2170a4`
- SDK timestamps: `ee066fe945327c14fa0695d3002a4a486602e3ff84d24863fb87dcddd5a7bb7d`
- V3 harness: `6f476c29ed2287a842819f17be5704a5ea880307285bbf4022609d26ce2c7a31`
- Production adapter candidate: `d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7`
- SDK-time extractor: `353c7a467e183978df6374f7b179f1e9418a2f45ecb2fcf9585de458d1562657`

No full conversion, cache generation, training, GPU work, or protocol modification was performed.
