# Report from recipient (b): partial, stopped at the section 4 stop condition

**Status.** I have no web access in this call, so no public source needed for A3, A4 or B was reachable. Everything below comes from the six local reports as pasted, cited as [C03]–[C08]. No seed identifier resolves to a different paper in those reports, but A is only partly answered and B is not answered.

## Step 0

- **Receipt.** No receipt and no digest reached me, so I could not check `RESULT: PASS`. Treat everything below as conditional on the bytes being the intended ones.
- **Section 2 against the local reports.** No line is contradicted. One line is in possible tension:
  - Section 2 says UniTraj AutoBot keeps 14 surrounding-agent slots.
  - [C03] (motion table, Park row) says Park et al. mask each valid surrounding agent under a "32-slot input cap" across five forecasters.
  - [C08] §3 says the Park models are "UniTraj's AutoBot/Wayformer", from the project page only; [C08] did not read the full text.
  - If Park ran UniTraj AutoBot with 32 slots, 14 is a configuration choice. The files do not settle this.
- **Consistent lines.** [C06] and [C07] agree with K=14, Top-1 ADE over 3 s, full nuPlan, compacted slots and beyond-truncation swaps. Nothing in the files speaks to "10% of WOMD", three seeds, or the Wayformer run.

## A. Seed identifiers

- **Matching (six).** 2604.03463, 2506.18291, 2409.01971, 2405.13152, 2104.09959 and 2610.22215 match author, title and topic in [C03], [C04] and [C06].
- **Park et al.** [C03] records it as "Beyond Accuracy: Auditing Agent-Removal Sensitivity in Motion Forecasting", NeurIPS 2026 Evaluations and Datasets. The title "Right Results, Wrong Reasons" appears in no file. No GitHub repository appears either, only the project page beyond-accuracy.github.io.
- **Zenodo 23266553.** Not verified by any round.
  - [C08] §2 (8 Nov) saw an embargoed software record with no files.
  - [C04] G1-01 and [C05] (17 Nov) could not reach the page or metadata.
  - [C06] #47 cites DOI 10.5281/zenodo.23266552; [C04] says the DOI is unverified. The embargo end date is in no file.
- **Venue notes.** [C06] treats "IROS 2026" for Jost et al. as a PDF self-claim and does not fix a publication year for ASPILin.

## Table A (from local reports only)

- Effort classes are my provisional estimates. They assume re-implementation from the paper description with no author code, because code availability is unknown.
- **A3 is empty for every row.** No file gives a repository URL, licence, commit date or weights for any method.
- Rows 9–13 are candidates from the local reports, not from a new search, and are in no order of merit.

| # | Method | Selects, and at which stage | Needs at decision time | Build on frozen AutoBot; effort (provisional) | Gain reported, and unit |
|---|---|---|---|---|---|
| 1 | Park et al. [C03] | Audit, not a selector. Masks each agent once, ranks signed ΔminADE₆, removes the bottom five together. Input side. | The future, for its ranking. Control rankings use distance or attention (predictor internals). | Not applicable as a policy. [C08] §3 says its single-deletion Δ is your hindsight deletion term. Five-agent removal is outside your one-action set. | Hindsight only. Bottom five: −0.087 to −0.151 m (AV2), −0.041 to −0.086 m (Waymo). MTR random five: +0.017/+0.016 m. Per focal-vehicle case ([C03], Tables 3–5). |
| 2 | Super Agents, 2604.03463 [C03; C06 #22] | Keeps agents with negative Shapley contribution to NLL. A separate CIB module sits inside the network. | The future (Shapley, §III-A). CIB needs retraining. Shapley was run only on scenes with ≤24 agents. | Not applicable: hindsight or retraining. | Hindsight: QEANet minADE@10 1.053→0.961; MTR 0.700→0.695 (Table III). CIB numbers are not in the files. |
| 3 | Selective Social-Interaction, 2506.18291 [C05 D3-1; C06 #18] | Learned importance per neighbour, threshold 0.5, variable number deleted. Input side. Estimator trained after the predictor; freezing not stated. | History and 2D boxes. A trained auxiliary model. Training passes gradients through the predictor (Gumbel-Softmax). | Train an estimator through frozen AutoBot, plus a rule reducing multi-delete to one deletion. About a week or more. | Both. Oracle single deletion: ADE 0.376→0.314 (Table 2). Learned: 0.376→0.377, −8.1% FLOPs (Table 1). Action sets differ. Per test scene. |
| 4 | Snapshot, 2409.01971 [C06 #12] | Keeps 7 neighbours by collision risk instead of distance. Input truncation. | Current relative positions and velocities only. | Risk score over slotted and beyond-truncation candidates, plus a rule mapping a re-ranked set to one delete or swap. One to three days. | Realised only: ADE/FDE 0.565/1.246→0.548/1.196 (Table 3), top-1 output. No oracle. |
| 5 | ASPILin, 2405.13152 [C03; C06 #11] | Up to four lane-role neighbours per history step, physical weights. Trained with the predictor. | Lane assignment and an auxiliary lane predictor. | Lane roles on nuPlan/WOMD maps, a lane predictor, and a mapping from four roles to 14 slots. More than a week; arguably not applicable as published. | Indirect hindsight (true future lanes): minADE₆ 0.069→0.065 on INTERACTION (Table V). Realised lane roles against nearest four (Table III): numbers not in the files. |
| 6 | CBP, 2104.09959 [C06 #2] | Keeps top-N agents by mutual information between conditional and marginal predictions. Input pruning, no retraining per subset. | No future, but a conditional predictor. | A conditional model would have to be trained. More; not applicable on a marginal frozen AutoBot alone. | Realised: MI beats proximity for N≤4, proximity better for larger N (Fig. 5a). No hindsight selection. |
| 7 | FutureLift, 2610.22215v2 [C04 G3-01] | Not a selector. Additive residual on proposal coordinates and logits; backbone frozen. | Proposals, logits, history, map. A refiner trained per backbone (40 epochs, ground truth). | Train a refiner on AutoBot proposals for nuPlan and WOMD. More than a week without code. | Realised: QCNet minADE₆/minFDE₆ 0.729/1.304→0.593/1.124 (Table 1, AV2 validation). |
| 8 | Zenodo 23266553 [C08; C04] | Abstract level only: frozen predictor, bounded K, distilled selector against proximity, selection after encoding. Attributing this to 23266553 rather than 23137015 is my reading of [C08] §3. | Unknown. | Not applicable: nothing public to run. | None verified. |
| 9 | Hazard et al., 2204.09121 [C06 #5] | Ranks neighbours by attention-contribution norm; deletes rank 1, 2 or 3. LaneGCN on nuPlan. | Predictor attention internals. No future. | Extract comparable contributions from AutoBot. One to three days. | Correlations only: 0.477 with output change, 0.228 with error change (Table 1). |
| 10 | RDAR, 2509.19789 [C06 #19] | Learned top-k mask on a frozen driving policy. | Current scene. A scorer trained by RL in a simulator loop. | Not applicable as published: the reward is closed-loop driving. | Realised: collision rate at k=10 is 0.77%, closest-k 1.34%, random-k 12.5%, full scene 0.68%. |
| 11 | KnowMTP, CVPR Findings 2026 [C06 #41] | Top-K (5 or 10) by history-embedding and safety-metric similarity. WOMD and nuPlan. Host model retrained. | History only. | The combination rule for the two filters is unclear in [C06]. Not classed. | Realised: MTR minADE 1.4211→1.2120, MR 0.3111→0.3156 (Table 2). |
| 12 | SRA, 2611.10506 [C05 D3-5] | Fixed five neighbours by learned ranking instead of predicted-future distance. | The host's predicted futures and uncertainty. Host co-trained or partly frozen. | Not classed. | Realised: MID 0.963/1.367→0.957/1.346, best-of-20 (Table 4, NBA). |
| 13 | IMPACT, 2504.09103 [C06 #16] | Top-24 agents by predicted intention and occupancy, in the decoder. Jointly trained on WOMD. | A model trained with the selection. | Not applicable on a frozen predictor. | Realised: minADE 0.5718→0.5652 (Table 3); compared models differ in size. |

[C05] §3(a) states that no verified paper combined a frozen trajectory predictor, a fixed slot budget and a learned selector realising a same-pool oracle gain.

## B. Predictors outside UniTraj: not answered

The local reports name non-UniTraj predictors only as backbones in other papers. They carry no information on checkpoints, licences, agent budgets or deletion semantics. The rows below are recall, to be verified before use.

| Predictor | In the local reports | Recalled, unsourced | Budget, deletion, effort, licence |
|---|---|---|---|
| QCNet (AV2) | Backbone in [C04] G3-01 and [C05] D4-1 | Unsourced: the official repository releases an AV2 checkpoint; input is a radius graph over all agents, with no fixed slot count. | Not established. |
| Forecast-MAE (AV2) | Not mentioned | Unsourced: AV2 checkpoints released. | Not established. |
| MTR, EDA, BeTop (WOMD) | Used in Jost et al. [C06 #22] | Unsourced: the official MTR repository does not release WOMD weights, citing dataset terms. If so, a public WOMD checkpoint may not exist for this family. | Not established. |
| GameFormer, LaneGCN (nuPlan) | [C06] #20, #41, #5 | Nothing I can state reliably. | Not established. |

The clause [C02] ties the third-model choice to the AutoBot unblinding. This gap therefore sits in front of that lock.

## C. Precedents

**(1) Input selection against a max-corrected hindsight indicator, or placebo futures: none in the files.**
- [C03] ("Who corrects the maximum?") finds 0 of 12 positive input-selection papers apply a numerical correction, and 0 of 4 in motion forecasting.
- Park et al. is rated partial: random five, a 1/6 chance-ordering reference, no placebo future.
- Analogues outside input selection:
  - **Romano et al., 2608.18931** (generated answers). Appendix F noise correction: corrected oracle 0.574 at N=1 and 0.663 at N=16 (Table 19). Fusion captures 0.396 of the corrected headroom ([C04] G2-01, Table 26).
  - **H. Gao et al., 2610.37196** (robot actions). Single-continuation gain +10.2 points against held-out +0.9, ratio 0.086 ([C03], §5.1). [C05] D5-1 cites a held-out/single ratio of 0.134 [0.024, 0.260] from Table 2 and a column-wise permutation null in Appendix C. I cannot reconcile the two ratios from the files.
  - **Tibshirani and Tibshirani 2009.** Minimum CV error 4.7%, adjusted 7.4%, test 8.0% ([C03], §1).
  - **Jethani et al. 2023.** Label-leakage critique with a label-distribution-preserving rerun (§6.3, Fig. 3), no numerical correction ([C03]).

**(2) Input selection against a direct output correction on the same decision-time information: none in the files.**
- The output-refinement cards [C04] G3-01 to G3-04 include no input-selection arm.
- SmartRefine ([C05] D4-1) combines context retrieval and refinement and does not compare them.
- The earlier rounds did not search for this comparison specifically, so absence here is weak evidence.

## D. Facts needed and not available

1. The receipt and digest.
2. Every repository fact for A3: URL, licence, last commit, supported datasets and predictors.
3. Park et al. full text: model list, slot configuration, repository, and the "Right Results, Wrong Reasons" title.
4. The Zenodo 23266553 embargo date and current page state.
5. The rule for mapping a set-valued or multi-delete selector onto your single-action set. Rows 3, 4, 5 and 11 depend on it.
6. Whether a policy may include an auxiliary model trained on development recordings, and with what budget.
7. Whether AutoBot attention weights are retrievable from your frozen checkpoints (row 9).
8. The unblinding date behind [C02].

## Search log

- No queries run and no server contacted.
- Read: the six files of section 5 as pasted.
- No path under T5 opened; no folder created.
- Receipt not received.
- Stop condition triggered: public sources for A3, A4 and B were not accessible in this call.