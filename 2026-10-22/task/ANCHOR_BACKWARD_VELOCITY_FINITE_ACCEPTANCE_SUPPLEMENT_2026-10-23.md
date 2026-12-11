# Finite acceptance supplement

Scope: the fixed 15 overlap scenes from the approved 30-scene backward-velocity trial; real UniTraj `AutoBotDataset` preprocessing, `only_train_on_ego=true`, VEHICLE-only config. This is not a full-dev or selector implementation test.

## Future perturbation

For each scene, ego positions strictly after the prediction anchor (frames 21+) were displaced by a fixed large vector and future backward velocities were recomputed without altering the already-materialized history. The target ID, candidate agent set, map payload and configuration were fixed. Across all 15 cases, these consumed history fields were bitwise/numerically unchanged: `obj_trajs`, `obj_trajs_mask`, `obj_trajs_pos`, and `obj_trajs_last_pos` (maximum difference 0).

This establishes the finite causal-history property for the real UniTraj history tensor in this configuration. It does not claim that multi-target `trajectory_filter` is future independent; that filter deliberately uses full-window validity and moving distance and is a supervision-eligibility mechanism, not a history feature. No separate selector implementation was connected in this harness, so selector-specific features remain untested.

An earlier diagnostic recomputed the entire velocity vector using synthetic summary `ts`; it produced small history differences because the production adapter used jittered SDK timestamps. That run is retained as a rejected harness variant and is not the reported acceptance result.

## Map containment

The model uses a 100 m target-centered square (`map_range=100`) from source maps cropped to a 500 m radius around the scenario map center. For all 15 ego targets, the conservative sufficient condition

`distance(target, source_center) + sqrt(2)*100 < 500`

held. Maximum observed target-to-source-center distance was 19.87498 m. All 15 therefore have their complete model-consumed square geometrically contained in the source crop. This does not establish comprehensive topology/semantic identity; source-ID/type tracing remains the intentionally limited next diagnostic.

Result SHA-256: `7c7db594f09100108fe46c4dd66f715e2c8157809eb8c9648d74a9db07767c8b`.
Harness SHA-256: `a4ddffd447cf928112ad203fe1fb2c4038abd96afeb6537101f382136c7b0ed1`.
