# CL638 feasibility survey: published agent-selection methods and non-UniTraj predictors in our audit setting

Tier 0 - if this is wrong we lose one survey round; recovered by asking again.
Action: read-only
Written 2026-11-23 23:11 (UTC+08:00) by the reviewer, under skills release `T5\cl635_skills_release_active`. Inputs: public papers and repositories, and the six local reports listed in section 5. Writes: one report file in a new folder you create under `D:\Codex\2026-10-23\task-5\` (name it in your reply). Downstream use: a design discussion held after the currently registered runs have reported; nothing is launched from this survey. Spend: none.

Recipients: (a) a Codex session; (b) a Claude Code session that sends sections 1-6 of this file unchanged to Fable 5.2 through the API and saves the raw answer. The two answers are produced independently; neither sees the other.

## 1 What this is for

We audit agent-input selection for a frozen trajectory predictor. We are deciding later whether to add (i) published selection methods as extra policies inside the audit and (ii) one predictor from outside the UniTraj code base. Before that discussion we need facts about what is feasible. This packet states no preference between outcomes; "not feasible" is as useful an answer as "feasible".

## 2 Our setting (from our own records; say so in your step 0 if a public source contradicts any line)

- Predictor: UniTraj AutoBot trained by us on full nuPlan (three seeds) and on 10% of WOMD (three seeds); UniTraj Wayformer on nuPlan is in preparation. The predictor is frozen at evaluation.
- Agent budget: UniTraj keeps a fixed number of surrounding-agent slots chosen by distance (AutoBot 14, Wayformer 31). Scenes usually contain more candidates than slots.
- Actions on one evaluation window: delete one slotted agent (slots compacted), or swap one slotted agent for one candidate beyond the truncation. Ego is the scored target; score is Top-1 ADE over +0.1 to +3.0 s (six-mode minimum also stored).
- A "policy" decides, from information available at decision time (history, map, the predictor's own outputs from extra forward passes if any), whether to act and which action to take. Its realised gain is compared with no action, with random actions, with deletion-only policies and with a direct correction of the output that uses the same information.
- Hindsight quantities (best action given the realised future) are computed for the same windows and are audited with placebo futures and noise controls.
- One frozen registration clause is relevant to question B: the choice of a third model is still open and must be locked before the AutoBot results on the held-out recordings are unblinded [C02].

## 3 Questions

**A. Published selection methods.** For each method in the seed list and for up to five more that you find and judge closer to our setting:
1. What it selects or re-weights (delete, keep-top-N, swap-in, soft weights), and at which stage (input truncation, inside the network, training-time only).
2. What it needs at decision time. State plainly if it needs the future, labels, a trained auxiliary model, gradients or attention weights of the predictor, or retraining of the predictor.
3. Public code and weights: URL, licence, last commit date, which datasets and predictors it supports.
4. What would have to be built to run it as a policy on a frozen UniTraj AutoBot with a fixed slot budget on nuPlan and on WOMD. Classify the effort: under one day, one to three days, about a week, more, or not applicable (say why).
5. Whether the paper reports a hindsight (oracle) gain, a realised gain, or both, and on what unit.

Seed list (verify each identifier; report any that is wrong): Beyond Accuracy / "Right Results, Wrong Reasons" (Park et al., NeurIPS 2026, with its GitHub repository); Super Agents and Confounders (arXiv 2604.03463); Selective Social-Interaction (arXiv 2506.18291); Snapshot (arXiv 2409.01971); ASPILin (arXiv 2405.13152); CBP (arXiv 2104.09959); FutureLift (arXiv 2610.22215, an output-refinement comparator rather than a selector); Zenodo record 23266553 (embargoed; report only what is public).

**B. Predictors outside UniTraj.** List public pretrained motion predictors (released checkpoints) on WOMD, Argoverse 2 or nuPlan whose data pipeline and training code are not UniTraj's. For each: input representation; whether it has a fixed agent budget or takes all agents; whether deleting one surrounding agent at inference is well defined without retraining; what is needed to obtain, per deletion, the change in the predicted trajectory and in Top-1 and six-mode error for a chosen target; effort class as in A4; licence.

**C. Precedents.** Any paper that (1) evaluates an input-selection method against a hindsight indicator corrected for taking the maximum over candidates, or with placebo futures; or (2) compares input selection with a direct output correction that uses the same decision-time information. Give the section and the number reported.

**D.** List facts you needed and did not have.

## 4 Scope and stop conditions

- Read and search only. Run no code, download no dataset or checkpoint, contact no server.
- Do not open any path under T5 other than the six files in section 5 and the folder you create.
- Every factual statement about a paper or repository carries its source (URL plus section, table or file). Mark anything recalled without a source as "unsourced".
- Do not rank the methods and do not recommend an experiment plan.
- Stop and report if a seed identifier resolves to a different paper, or if a source needed for A or B is not publicly accessible.
- Deliver one report (English, at most about 2,500 words plus one table for A and one for B) and the search log.

## 5 Local reports you may read (earlier literature rounds of this project)

- `T5\cl473_lit_oracle_headroom_usage\REPORT_CL473.md` [C03]
- `T5\cl241d_lit_round4_codex_gaps\REPORT_CL241D.md` [C04]
- `T5\cl241a_lit_round4_codex\REPORT_CL241A.md` [C05]
- `T5\cl112_lit_review\PAPER_CARDS.md` [C06]
- `T5\cl112_lit_review\CLAIM_OVERLAP_MATRIX.md` [C07]
- `T5\cl113_lit_crosscheck\CROSSCHECK_REPORT.md` [C08]

## 6 Step 0

Check that the receipt beside this file ends in `RESULT: PASS` and names the digest of the bytes you received. Then list any line of section 2 that a file in section 5 or a public source contradicts, with the file or URL.

The frozen registration quoted in section 2 is `T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` [C01]; you do not need to open it.

```claims
C01 | sha  | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 179 | contains "第三个模型的选择在 AutoBot dev 结果后决定"
C03 | sha  | T5\cl473_lit_oracle_headroom_usage\REPORT_CL473.md | e2c8ab67a04f5730520a3089479066f6a8185b6a64583604afb3a177a07197ac
C04 | sha  | T5\cl241d_lit_round4_codex_gaps\REPORT_CL241D.md | e7a19f4646fe841b03f59e9dffde961473f76693502f3c589a89a49f3761495d
C05 | sha  | T5\cl241a_lit_round4_codex\REPORT_CL241A.md | 8dfe390624676894e9e4885167789494254632e4cf08c45579e06b15420a3239
C06 | sha  | T5\cl112_lit_review\PAPER_CARDS.md | 1ae06796b2cd2e29f9e84537014be28915d4546f44817df6539a40f290b837be
C07 | sha  | T5\cl112_lit_review\CLAIM_OVERLAP_MATRIX.md | 15b7ba77a50b497ea0ee9e0fa8371cce44a19077c78226c5cf00cb4f0c3c0bb0
C08 | sha  | T5\cl113_lit_crosscheck\CROSSCHECK_REPORT.md | c79214adf2c7bfe9d8d4b449319aea06023a62c7f46c4f153612818647097a99
```
