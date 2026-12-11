# Anchor-scene acceptance revision audit

Status: source audit and finite 15-overlap test complete; no formal conversion, training, population change, or full-run restart.

## Summary contract

The deployed bounded integration SHA-256 is `40d3e028d6577fff113f789ad72d1992cd2d98207f3972ba92832ee0fbd3c1fd`. Lines 45–63 convert each scenario, reject duplicate export identities, call `ScenarioDescription.update_summaries(value)` at line 59, materialize, and sanity-check before writing. The anchor trial harness omitted this call. The installed MetaDrive implementation (SHA-256 `f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf`) computes `object_summary` for every track and `number_summary` in-place.

A finite test applied this exact call to old and new payload copies before real UniTraj multi-target preprocessing. All 15 cases ran. Old scenes selected 165 targets, new 81-frame scenes selected 125, with 89 shared target identities. Thus the earlier “missing metadata blocks formal loader” result was a trial-tool omission, not a formal-writer defect. The differing target sets are real window-dependent `trajectory_filter` results and must not be forced to match old scenes.

UniTraj `trajectory_filter` (`base_dataset.py`, deployed SHA-256 `dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907`, lines 991–1031) reads summary type, full-scene `valid_length/track_length`, full-scene `moving_distance`, current-frame validity, and future validity. It accepts vehicle/pedestrian/cyclist; requires valid ratio ≥0.5; rejects vehicles moving <2 m; and requires validity at the model current index. It also inspects the future mask through the whole configured future window, although the computed first-zero index is presently unused by active rejection code. This is training-target selection, not automatically the registered source-population or ego-qualification rule. The exact anchor-window population definition therefore still needs explicit scientific approval.

## Velocity and 82-frame proposal

ScenarioNet ego velocity is computed at converter lines 467–470 as `(position[t+1]-position[t])/0.1`; only the final scene frame copies the preceding velocity. Hence the current frame at index 20 uses position at index 21 (`t+0.1s`). The model's 21-frame history tensor therefore contains a current-frame velocity derived from one future position relative to the prediction anchor. This is a concrete information-path property, not merely a disclaimer; it may affect both frozen predictions and swap gains.

An 82-frame conversion would give frame 80 a forward velocity using the extra `+6.1s` frame. UniTraj preprocessing lines 158–185 slices only `past_len+future_len=81` frames, so the 82nd state would not enter model tensors directly. However, `SD.update_summaries` would summarize all 82 frames before slicing, and `trajectory_filter` uses full-scene valid ratio and moving distance. Consequently 82 frames can change target eligibility even if the loader returns 81 frames. Recommended acceptance: treat the 82nd frame solely as a derivative guard, compute/attach target summaries against the registered 81-frame window, and test that retained target IDs are invariant. This is a proposed contract requiring approval, not an implemented population rule.

## Map acceptance

ScenarioNet extracts source map objects within 500 m of scenario iteration 0 and creates a union boundary over intersection and roadblock polygons. UniTraj then transforms points to each target frame, clips by an axis-aligned `map_range=100` around configured offset `[30,0]`, splits valid segments, and selects the 256 polylines with smallest mean point distance (base_dataset.py lines 708–803). A 500 m source crop geometrically contains the 100 m target box only when the target-centered box plus target displacement from scenario iteration 0 remains within that radius; this must be checked per target rather than assumed globally.

Recommended finite acceptance records source IDs externally, verifies every model-valid point is backed by the same semantic feature and topology metadata, checks the crop-containment inequality, and compares processed target-frame tensors. Bidirectional nearest-point distance is useful geometry diagnostics but cannot alone establish identity, connectivity, traffic semantics, ordering, or model-input validity.

## Minimal next approval

Approve or revise two scientific definitions: (1) whether `trajectory_filter` on the registered 81-frame anchor window defines the formal multi-target population, distinct from source/ego eligibility; and (2) whether `+6.1s` is permitted only as a derivative guard with summaries recomputed on the registered 81 frames. No formal dataset should be regenerated before those decisions.
