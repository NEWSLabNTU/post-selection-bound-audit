# Fixed 15-overlap UniTraj comparison

## Scope and method

The old ScenarioNet scene for each fixed overlap anchor was reconstructed with the installed NuPlan API. Its exact absolute anchor index was recovered, and old `starting_frame` was set to `anchor_index - 20`; the new 81-frame scene used `starting_frame=0`. All old windows therefore place the same registered absolute anchor at UniTraj frame 20. Old starting-frame values ranged from 0 to 79.

The normal approved AutoBot configuration (`only_train_on_ego=false`) failed before comparison because these anchor scenes lack both `tracks_to_predict` and `object_summary`; the real `BaseDataset.preprocess()` consequently raises `KeyError: object_summary` in `trajectory_filter`. Nothing was filled in or synthesized.

To isolate geometric compatibility, a second run was declared **diagnostic ego-only** before viewing its numerical results. It changed only `only_train_on_ego=true`, used the same real `AutoBotDataset` preprocessing, and compared the single common center identity `ego` in all 15 cases. Float comparison used fixed `rtol=0`, `atol=1e-5`; masks and identities used exact equality. The on-disk UniTraj repository was not modified. Namespace package paths bypassed unrelated eager model registration, but every called dataset/preprocessing function came from the real vendored source.

## Results

- 15/15 cases had the common center identity `ego`.
- `obj_trajs` and `obj_trajs_mask`: 15/15 equal at the fixed rule.
- `center_gt_trajs_mask`: 15/15 exactly equal.
- `center_gt_trajs`: 0/15 within `1e-5`; maximum absolute difference 0.3069084.
- `center_gt_trajs_src` (world/source representation): 0/15 within `1e-5`; maximum absolute difference 34.83704. This is not itself a target-centered equivalence metric.
- `map_polylines`: 1/15 within `1e-5`; maximum absolute difference 199.84135.
- `map_polylines_mask`: 14/15 exactly equal.
- Old and new raw track sets differ in every case (for example, first case 147 vs 94 tracks), although the selected/padded 15-agent history tensor was identical in all cases.

Conclusion: exact anchor alignment does **not** make the old and new downstream records fully equivalent. Past-agent inputs and validity masks are stable in this diagnostic, but future target coordinates and especially map tensors differ. This is evidence against silently reusing old scenes as an equivalent substitute for anchor-centered scenes. It does not authorize a protocol change and does not establish formal multi-target compatibility, which remains blocked by the missing selection metadata.

## Trial category coverage and preserved failures

Among the 30 fixed trial scenes, 15/30 are missing-goal stress selections and 18/30 carry the DB first/last-scene diagnostic label (`edge_scene`; 15 stress plus 3 overlap). Empty-route and route-`None` candidates were absent and remain untested.

Preserved smoke history:

1. fixed 8.0-second duration omitted a jittered endpoint in one case, while exact 100000-us gap equality rejected benign microsecond jitter;
2. actual-time endpoint guard fixed sequence identity, then an incorrect map root stopped conversion;
3. actual map root exposed that the DB source-map identifier had been passed as package version;
4. package version was fixed, then DB `location` was incorrectly used as NuPlan map name;
5. installed semantics passed 2/2, followed by 30/30 full trial success.

No failed attempt published a scenario pickle. These were explicit installed-API binding corrections; selected anchors never changed.
