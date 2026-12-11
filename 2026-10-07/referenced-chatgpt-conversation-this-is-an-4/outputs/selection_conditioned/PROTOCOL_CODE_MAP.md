# Protocol-to-code review

| Requirement | Code | Evidence |
|---|---|---|
| Original184D/14321-param MLP/SiLU | core imports frozen SceneBatch/ranker; policy uses original build184 | tests replays600 B decisions; original source/input hashes |
| Only action weighting differs | weights.distribution; worker.train | exact .5uniform+.5nearTop/random; unchanged positive class weight from ALL training actions |
| Scene equal, no empty-list NaN | worker weight_tensor, original old.weight | test gradient identity includes empty scene; finite loss asserted |
| B training scores exclude target scene | worker.side_channel | per-scene policy train/step-selection IDs and score SHA; audit checks subsets/exclusions |
| Motion donor isolation for B20 | policy.halves/donors/feature_paths | donor10 train/predict disjoint; additional policy feature provenance |
| Calibration scene absent from checkpoint choice | choose filtered holdout l excludingk | allowed selection IDs and selected checkpoint curves |
| R0 unchanged | tests and calibrate/report | all model scores replayed; thresholds and1800 B/R0/control decisions exact |
| No future GT at feature inference | original frozen motion.predict / feature functions; dev_frontend | pretrained donor IDs and immutable184D caches; acquisition present reads past/current only |
| Independent calibration rules, outer not tuned | calibrate; report applies rules | thresholds committed before outer fits/labels; main actual coverage not rematched |
| Veto only, sameK/native ordering | report.derive; dev_gpu adapter.ordered_ranks | rejected indexNone+native TopK; accepted originalB action/subset |
| New data separate | dev_acquisition and dev_gpu | development vs reserved record manifests; main worker reads old gain/input root only |
| Ade harm, no safety guarantee | PROTOCOL/DIAGNOSTIC_PLAN/report | no collision/planning risk claim |

R0's previously selected train domain and checkpoints are reused, rather than retrained with a subtly changed reduction. New B20 is fixed100 and has no validation-based checkpoint choice; it is a smaller-data policy proxy. This limitation is included in reporting. The objective comparison cannot uniquely identify covariate shift as the sole mechanism. Independent positive-scene scarcity is audited before interpretation.

Postfit-only audits (no model/threshold changes): `support_audit.py` uses identical cross-fitted B policies to count independent selected-dangerous scenes and effective loss mass for all arms; `diagnostics.py` separates all-action fitting and selected-Top1 generalization; `supplement.py` computes scene bootstrap uncertainty and descriptive raw-logit curves; `development_audit.py` verifies fresh-parent exclusions, partial labels and GPU baseline/same-K checks. Their source hashes are recorded separately in `POSTFIT_REGISTRATION.json`. New development eligibility and the 15 original frozen policies were committed before querying new gains, in `development/plan.json` and acquisition source manifests.

Calibration count arithmetic correction: the actual registered loops produce240 calibration risk fits, not120, and660 total new risk fits. `audit_repair.py` preserves all original checks and source hashes, correcting only this expected count; see `PROTOCOL_ARITHMETIC_CORRECTION.md`. `interpretation.py` records inner activation constraints and identical-decision/false-veto evidence without modifying any rules.
