# Reviewer's judgement written before the CL638 survey answers (2026-11-23 23:11 UTC+08:00)

Kept apart from the packet folder; the packet and the user's message give only this file's SHA-256.

1. At least two published selection methods can be run as policies on frozen UniTraj AutoBot with effort of three days or less each: 0.60. Most likely: distance or approach-rate rules (Snapshot or ASPILin style) and Beyond Accuracy's deletion-sensitivity features.
2. Beyond Accuracy's released code can be used as a deletion policy without retraining the predictor: 0.50. Doubt: its features may be fitted on realised leave-one-out effects, which makes it a learned selector needing its own training split.
3. Super Agents (2604.03463) yields a decision-time policy for our setting with effort of a week or less: 0.35.
4. At least one non-UniTraj public checkpoint allows deletion-side replication (projection-sign statistic, bias profile) with effort of about a week or less: 0.45. Doubt: models without a fixed budget make deletion well defined but swap undefined; WOMD/AV2 adapters are the cost.
5. The survey finds a motion-prediction paper that corrects a hindsight selection gain for the maximum over candidates or uses placebo futures: 0.10 (CL473 found none among 13).
6. My leaning before the answers: add two or three published selectors as descriptive, pre-registered arms; add one non-UniTraj model for deletion-side statistics only; no new training-time method now. To be revisited in the staged discussion, not acted on before it.
