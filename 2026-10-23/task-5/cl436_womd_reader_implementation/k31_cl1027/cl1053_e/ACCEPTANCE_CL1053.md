# CL1053 pre-run acceptance: PC positive controls

Scope: use the unchanged CL1036 candidate's score_scene/fit/contrasts and nested CL298 scoring. 5,858 synthetic windows, physically valid K31 with L=1, one representative seed 20261006, primary geometry view, NDPNet native score fields. Four fresh processes; P1 has two amplitudes. This is a full-window, reduced menu-mix PC test, not the real-roster/three-seed joint/real menu-volume server test. No official data. Fixed folds are common.fold_of for synthetic scenario IDs. Within folds use speed groups 2 and 5 m/s, F0 context sign, membership and signed membership. Every case uses the same windows, native actions and noise for exact pairing. No external training table. BLAS and scoring single-threaded; wall time covers preparation, fit, summaries and negatives; peak is process peak working set.

## Registered construction

Seed 10532026 hashed with seed and scenario ID for an independent per-window generator. Noise is coordinate-wise uniform within 0.005 m; calibration offsets are 0.250 and 0.300 m along +x. P0 uses the offset only. P1a/b add sign(context[0]) times 0.50/1.00 m along +x (main stratum direction). P2 subset is context[1]>0, a paired positive/negative pair per eight windows within each fold. The seeded bit selects between legal Top-1 replacements at 1.76/1.84 m or their negative variants; never use realized gains to choose. All other windows use P0. Confidence band: registered scenario-equal PC draw seed 20261115, 20,000 draws, .025/.975 empirical quantiles, held-fold per-window W4/W2. A single-seed synthetic band is not a three-seed paper bound.

Pass P0 only if W4 lower <=0; P1 both lower W4 >0 and mean W2 <=0, with amplitude monotonic W4. Since A2 must actively reject both opposite signs, a zero P1 W2 fails A2 even if the P1 scientific bound is met. P2 requires W2 lower >0. Report each oracle ratio without a threshold; numerator = reader arm total gain from S0 (N6 for P0/P1; S for P2), denominator = independent mean ADE gain from substituting the noiseless planted path for S0, holding noisy synthetic target fixed. This measures total recovered gain including the known stratum bias, not incremental W4/W2. If denominator is zero report NA; no clipping.

|ID|Pre-run expected source and positive|One-field failure and audit|
|---|---|---|
|A1|CL1053 A1 / contract W4; P1 positive after fitting|Swap C-eval/N6 at reader contrasts; reverse W4, P1 rejected; report P0/P2 as well|
|A2|CL1053 A2 / W2; P1 negative, P2 positive|Swap S/N6 at contrasts; reverse both; report P0 diagnostic|
|A3|CL1053 A3, cite prior CL1036 raw line 65 for window-level guard|Negate aggregate arm arguments on same windows; independent sign/value check rejects; don't treat old per-window assertion alone as aggregate coverage|
|A4|CL1053 A4 / CL298 selected outer correction; unchanged prediction reproduces W4 per window|Only negate selected applied N6 correction, without changing choice/gate or refitting (a retrained model might abstain/relearn). P1 reversal must be negative; P0/P2 diagnostic|
|A5|CL1053 A5 / contract 44; eligibility audited at actual correction table call|One disallowed outer-fold scenario in one admitted mask rejected before fitting|
|A6|CL1053 A6 / CL245 total_with_action; keep nonzero C-eval in abstention|Zero that window only; reject|
|A7|CL1053 A7 / contract 46; choose first tied true swap even with S0 better|Change legality bit for S0; reject when it wins|
|A8|Existing CL1036 run1_raw.txt lines 64,71,78; verify_scene rejects each switched seed's numerical signature|Do not duplicate existing mutation; its scope is fixture cross-seed identity, not a cryptographic test on real files|
|Path audit|Zero attempted real/protected opens, synthetic stdout only|Open a fictitious denied pathname; audit hook rejects before IO|

Stop immediately on a failed registered condition. If the construction fails, retain the first raw output and propose a new construction without changing the condition. Record actual machine and thread count. Official inference, GPU, access or data are out of scope.

Check scripts (SHA-256 before any run):
- generate.py e2cb5fe9e072e016b1fb248e9f2239b4a672bbefa7be76e629dc98e433ae6b5f
- check.py 32472498250a7f0a2c7c2e41481197182c3e0a2843cb2ecc1ac4263a16d907fe
