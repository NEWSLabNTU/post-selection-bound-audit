# CL159: independent cross-family review of the policy-stage registration draft v0.2

You are the reviewer. This is a document review, not an execution task. The draft was written by another AI model (the project's reviewer-side assistant); agreement with it is not expected. Your job is to find what is wrong, ambiguous, unverifiable or unfair in it before it is frozen. Write the review in English.

## 1. What you may read (and nothing else)

Verify each SHA-256 before reading. If any does not match, stop and report.

**A. The document under review**

| File | SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v0_2_DRAFT.md` | `92eee6d1e97a12ec2516d6061c70d3c607bb5e7f630c89a146a08b8b6c15df3a` |

**B. Binding upstream documents** (the draft must not contradict them)

| File | SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` |
| `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md` | `7f8aeb9bd1519902ea5d4b4f8ef50aab18bbf718db987b44a7fd5a20507448c5` |
| `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_02.md` | `ad6966a2ae49eb361e8337bb2922a3b31b9960b60e595b8013e57caff2993d78` |
| `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_03.md` | `ebd3ebacc8c15b4f418ac2288bebbc4a3a5708e79f819253c4d37818409ee39b` |
| `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` | `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583` |
| `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\STAT_INFERENCE_REGISTRATION_V1.md` | `a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca` |
| `D:\Codex\2026-10-23\task-5\plan_2026-10-31_first_training\F1_SPEC_v1.md` | `ece4f5c3ad3d80915e44f498bada5e1872fc3b500ce5ebddb3e7ffaef61fd9e0` |
| `D:\Codex\2026-10-23\task-5\cl70_stage2_protocol\STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md` | `63919e86d353643e068c37bd4b0a5892890331a50936ed382feedd30cdedd283` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\RULINGS_2026-11-13_1615_1722_policy_draft_items.md` | `bf0ca875055a1a98c6759b4bebcf4e56911f4ce00ab74ab28ec697b784133318` |

**C. Lineage the draft cites**

| File | SHA-256 |
|---|---|
| `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\policy_design\POLICY_INPUT_DATA_COST_MATRIX_CANDIDATE_V0_3_2026-10-24.md` | `036bb611d6ed80a2a2c98e2026d74e4038de1eacfa51e76dbc81776c326eded1` |
| `C:\Users\12254\Documents\Codex\q2_supplement_v3\Q2_core_lock.md` | `6fba36332c3dcc08807c0745d686f108320c820901650e5d1f2c3d489d6e200b` |
| `C:\Users\12254\Documents\Codex\q2_supplement_v3\implementation_v1\make_actions.py` | `ba70c2547a9f998117d025572fadd04eecf1b394137b7c4b4ce0ed27f938ce3c` |
| `C:\Users\12254\Documents\Codex\q2_supplement_v3\implementation_v1\train_select.py` | `9a20d4d2679c6135ad7b9512a81d260ba8d1a63d24c30fdb2bb33a4b379b1b7e` |
| `C:\Users\12254\Documents\Codex\q2_supplement_v3\implementation_v1\upstream\features.py` | `f34ca78667d2ab7ad9a08e4f7bec64a39e5b9cf5d09df855f44e753b951f7988` |

**D. Engineering evidence (label-free)**

| File | SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\REPORT_CL156.md` | `771d7d1c535dd9fa5541b7853a4358a3619a1e57f1aa157173c1b8268af5573e` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\policy_features.py` (candidate code written against draft v0.1; v0.2 removes three columns) | `978469e10b18181d1904381971a5a6e9acd83a5556d79c03597cbe5898f6e7a3` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\results\out\folds.csv` | `7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf` |

**E. Results the draft's author had already seen** (read these only to check the disclosure in section P0 of the draft; do not re-analyse them)

| File | SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl152_seed2_oracle_descriptives\REPORT_CL152.md` | `dafd75a5535648be0eb5f9871ffb3fbb3d3c6e927de3e6db7add677fd2ceeebd` |
| `D:\Codex\2026-10-23\task-5\cl155_seed2_posthoc_analyses\REPORT_CL155.md` | `1b710607672e920479a2f2bdd5637547f17d20bb4b91327fdd10fd7521c39a93` |
| `D:\Codex\2026-10-23\task-5\cl158_seed2_posthoc_round2\REPORT_CL158.md` | `1140f7df58da8850edbadf1522ad12e1694fdfb918f4d6b44c87966928ec16bb` |
| `D:\Codex\2026-10-23\task-5\cl157_external_view_seed2_posthoc\response_codex\response.md` | `431fae833cce56e9d6d73d559f8d48057e37557c3648fe98c06959c84990b708` |

Hard limits:
- Do not open, list or search any other file or directory on this machine. Do not read memory files, logs or journals. No network. No SSH. Do not touch any server.
- Do not read anything belonging to the confirmation or sealed splits.
- Do not write or run code. The only commands allowed are computing SHA-256 of the files above and reading them (including searching inside them).
- Do not modify any file. The only file you create is the review in section 4.
- If you believe a file outside the list is needed to settle a point, do not open it: name it in the review under "Needed but not read" and say what it would settle.

## 2. Context you need

- The study audits a frozen trajectory predictor (AutoBot, K = 14 input slots) on nuPlan: how much hindsight gain single-object swaps offer, and how much of it decision-time policies recover. The frozen amendment (B) fixes the estimands θ1–θ4, the margin Δ, the aggregation, the confirmatory policy set {S0, R_swap, H_cv, G_direct, P_del}, and the closed presentation rules. The draft under review must turn those into executable policy definitions, a training and threshold-selection procedure, and a list of what the development stage reports.
- Items marked **[提议]** in the draft are proposals awaiting the user's ruling. Items marked **[已裁定]** or **[已登记]** are settled; for those, check only that the draft states them faithfully and that the citation is correct.
- No policy has been fitted or evaluated. Two of three predictor seeds are still training. Policy runs start only after all three seeds are scored and Δ is fixed.

## 3. What to review (exactly these eight parts, in this order)

**R1. Fidelity to upstream.** For every statement the draft attributes to a registered or frozen source (section P1, and every "[已登记]" elsewhere), check it against that source. Report each mis-citation, each silent change of meaning, and each place where the draft is stricter or looser than the source without saying so.

**R2. Determinism.** For each policy (P4), the training procedure (P5), the selection procedure (P6), each reported quantity (P7) and each sort key (P8): could two careful implementers who never talk to each other produce identical outputs from the text alone? List every place where they could not. Check at least: ties; supports and denominators; ordering of candidates; random seeds; windows with no scoreable object; a policy that abstains everywhere; a fold with few or no days from a city layer; quantiles of small or empty score sets; the grid point ρ = 1.00; threshold comparison at equality; what "trained to 10,000 steps with snapshots" fixes and what it leaves open; standardisation of constant columns.

**R3. Leakage and validity of the nested procedure (P6).** Trace, for one held-out day, every quantity that reaches its action: model weights, standardiser, budget T*, threshold τ*. Does any of them depend on that day's labels? Is the "final policy" procedure the same procedure that the nested estimate evaluates? Is the positive-control rule in P7 well defined and is the quantity it uses the one the nested procedure produces?

**R4. Information boundary and code–text agreement.** Does any feature or rule in P3–P4 use information unavailable at decision time, or require a forward pass of the predictor? Compare `policy_features.py` with P3–P4 of the draft: list every mismatch other than the three columns v0.2 removes (length, width, ego valid-frame fraction).

**R5. Formulas.** Check the component formulas at the end of P4 (U, Del, F, F_excess, θ1–θ4, Del_rand) against `F1_SPEC_v1.md` §1 and `STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md` §5 and §7. State for each whether it is equivalent, and if not, where it differs.

**R6. The pending proposals.** For each row of the table in P11 whose status is "待裁定", give a verdict: AGREE, AGREE WITH CHANGE (state the change), or DISAGREE (state the alternative), with the reason in two or three sentences. In particular say whether any proposal gives one of H_cv, G_direct, P_del an advantage or handicap the others do not get.

**R7. Disclosure (P0).** Using the files in E only for this purpose: is there a result the author had seen that P0 does not disclose? Is there a design choice in the draft that plausibly depends on those results but is not listed in P0 item 4?

**R8. Anything else that should block freezing.** Only items not covered by R1–R7.

## 4. Output

Write one file: `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\REVIEW_CL159.md`.

Structure:
1. A header listing every file you read with the SHA-256 you computed.
2. Findings, numbered F1, F2, … Each finding has: severity (BLOCKER = must be fixed before freezing; SHOULD-FIX; OPTIONAL), the review part (R1–R8), the location in the draft (section and a short quote), the evidence (file and line or section), and a proposed replacement wording or rule. One finding per issue; merge duplicates.
3. The R6 verdict table.
4. "Needed but not read", if any.
5. A three-line summary: number of findings by severity, and whether you consider the draft freezable after the BLOCKERs are fixed.

Rules for the review itself:
- Quote the draft exactly when you criticise it. Do not paraphrase a rule and then criticise the paraphrase.
- Do not rewrite the draft. Do not propose new experiments, new policies or new analyses unless one is the only way to fix a BLOCKER, and then say so explicitly.
- Do not soften findings, and do not pad: if a part has no findings, write "No findings" for it.
- If you are unsure whether something is a defect, report it as SHOULD-FIX with the uncertainty stated, rather than omitting it.

After saving, reply in the chat with the SHA-256 of `REVIEW_CL159.md` and the three-line summary only.
