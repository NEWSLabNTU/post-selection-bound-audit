# UniTraj overlap attribution supplement

This follow-up keeps the same fixed 15 overlap cases, exact absolute anchors, old `starting_frame`, diagnostic ego-only configuration and predeclared `rtol=0, atol=1e-5`. It records difference indices rather than relying on flattened maxima.

## Time/window audit

Old absolute anchor indices were recovered from real `NuPlanScenario.get_time_point(i)` sequences. Old windows use `[anchor_index-20, anchor_index+60]`; new windows are the previously hash-verified 81-frame sequences with the same absolute anchor at frame 20. Thus both windows represent the same 81 timestamp identities. The old starting-frame range is 0–79. The earlier 30-sequence audit already established exact registered timestamp-sequence hashes and frame-20 identity for the new scenes.

## Future target difference is a terminal-velocity boundary effect

For all 15 cases, `center_gt_trajs` has exactly two elements beyond `1e-5`. Every maximum occurs at future index 59 (the last future frame), in component 2 or 3. Earlier future positions and velocities are within tolerance. This matches the installed ScenarioNet converter's velocity construction: velocity is the forward difference and the final scenario velocity is copied from the preceding value. The new 81-frame scene ends at `anchor+6s`, whereas the old scene continues, so only the terminal velocity convention differs.

Therefore the earlier statement “future target coordinates differ” was too broad. The refined result is: target future positions agree; the final-step velocity pair differs because one representation treats `anchor+6s` as a scenario boundary. This must be handled explicitly in any formal cache contract (for example by masking terminal velocity), not silently tuned in this audit.

## Agent tensors

`obj_trajs` and `obj_trajs_mask` remain exactly equal in all 15 cases under the real UniTraj preprocessing. The raw old/new track sets differ, but the configured 15-agent past tensor selected for the ego target is stable.

## Map tensors

One case has exact map-polylines equality at `1e-5`; 14 have sparse-to-material numeric differences. Difference counts range from 5 to 21,551 tensor elements, and one case has a map-mask mismatch. Maximum-difference indices vary widely rather than following a single coordinate component. The converter queries/crops map content around scenario iteration 0; old and new scenes have different iteration-0 centers, so their candidate map inventories and subsequent Top-K ordering need not match even after target-centered transformation. The processed tensors do not retain source polyline IDs, so this audit cannot distinguish pure reordering from changed candidate membership for every differing row. It therefore does not claim underlying shared-lane geometry changed; it establishes that the actual model input map tensor is generally not identical.

## Metadata contract

The failure at `trajectory_filter` is real, not a summary-loading omission: `BaseDataset.preprocess()` receives the loaded scenario payload and looks for payload metadata `tracks_to_predict`, otherwise calls `trajectory_filter`, which requires `object_summary`. The tested anchor payloads contain neither. ScenarioNet's external summary mapping only maps pickle names to directories and does not inject these fields into the loaded payload. Formal multi-target preprocessing therefore remains unpassed; the ego-only run is diagnostic only.

No source payload, summary, conversion output or formal configuration was modified.
