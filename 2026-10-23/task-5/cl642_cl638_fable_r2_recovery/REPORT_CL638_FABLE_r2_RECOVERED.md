# REPORT_CL638 — Feasibility survey: selection methods and outside predictors

Recipient (b). Search closed 23 November 2026, about 16:10 UTC. Read and search only: no repository code was run and no dataset or checkpoint was downloaded. The search and fetch tools are called through a Python wrapper; that is the only code executed.

Source keys in square brackets resolve to URLs in the list at the end. "Local" means one of the six files in packet section 5; statements carrying only a local key were not re-checked against the public source in this round. Effort classes are my estimates from the components described; nothing was tested.

## Step 0

**Receipt.** I cannot open local paths. The covering message states that `CLAIMS_PACKET_CL638_FEASIBILITY_SURVEY_r2.txt` ends in `RESULT: PASS` and names digest `0834bb9291c914435455209a5c46d582fb2a021bc37745c41000e781544fcbc9`. I took that as stated and did not hash the bytes I received.

**Stop conditions.** None of the eight seed identifiers resolves to a different paper. Four sources were not accessible to me (listed under "Access failures"). The packet itself asks for a description of an embargoed record, so I applied "stop and report" to the affected item and continued with the rest. If you meant a stop of the whole survey, treat everything after this section as unrequested.

**Section 2 against the local files and public sources.** I found no line that is contradicted. Three points need a check on your side:

1. *Slot counts (AutoBot 14, Wayformer 31).* The UniTraj configuration files could not be opened (the fetch tool refuses GitHub file pages), so the counts are unverified against the repository. From memory, the defaults are 15 and 32 slots including the target (unsourced). The data card for Park et al. describes each scored agent by its "position of the agent in UniTraj's 32-slot input, which is sorted by distance to the focal agent" and lists slots 1–31 for all five models, AutoBot included [HF]. That supports the distance ordering and the Wayformer figure. It also means their public AutoBot scores were produced at 31 surrounding slots, not 14.
2. *nuPlan as a prediction dataset.* The UniTraj paper says nuPlan has no official training/validation split for prediction and uses it only for cross-city studies [UT, experimental-setup paragraph]. This does not contradict your records; it explains why no public nuPlan prediction checkpoint turned up in B.
3. *[C02].* The clause is quoted but its file was not in my packet, so it is unchecked.

**Seed identifiers.**

- **Beyond Accuracy / "Right Results, Wrong Reasons":** One work under two titles, as far as I can tell. The published title is *Beyond Accuracy: Auditing Agent-Removal Sensitivity in Motion Forecasting*, Park, Park, Kim, Kim, Hwang, NeurIPS 2026 E&D track [BA]. An older search snippet of a co-author page lists *Right Results, Wrong Reasons: Auditing Behavioral Reliance in Motion Forecasting* with the same five authors as "under review" [KK1]; the lab page now shows the new title [KK2]. No page states the rename; I infer it. Repository exists [BAG].
- **arXiv 2604.03463:** Correct: Jost et al., v2 dated 2026-10-23 [SA].
- **arXiv 2506.18291:** Correct: Urano, Taketsugu, Ukita, v1 [SS].
- **arXiv 2409.01971:** Correct: Uhlemann et al., v2 [SN].
- **arXiv 2405.13152:** Correct: Huang et al., v5 [AS].
- **arXiv 2104.09959:** Correct: Tolstaya et al., v2 [CBP].
- **arXiv 2610.22215:** Correct: Grimm and Zöllner, FutureLift; an arXiv listing carries the comment that it is accepted for WACV 2027 [FL, FLL].
- **Zenodo 23266553:** Correct title; v1, published 2026-10-09, software, MIT licence, files embargoed until 2027-10-09. The record page gives DOI 10.5281/zenodo.23266553 [Z1]; the CL112 card gives …552 (Local CL112 #47).

## A. Published selection methods

Table A covers the eight seeds and four additions (E1–E4). The local files hold further candidates (IMPACT, CRiTIC, PSN Game, Lusvarghi et al.); I judged them further from your setting (selection trained into the network, or planner and simulation targets) and did not add a fifth. The sibling Zenodo record 23137015 would have qualified, but its page is not accessible (search snippet only [Z2]).

**Table A**

| Method | A1 What it selects, and where | A2 Needs at decision time | A3 Code and weights | A4 To run as a policy on frozen UniTraj AutoBot (effort: my estimate) | A5 Gain reported |
| --- | --- | --- | --- | --- | --- |
| **Beyond Accuracy** (Park et al.) | Selects nothing. An audit: one slotted agent at a time is masked in place (coordinates zeroed, valid flag off, no compaction) on frozen models, and the signed change in minADE6 is recorded [BA, "LOO Reliance Audit"]. A validation step removes the top, a random, or the bottom five [BA, "Validated before use"]. | The realised future, for the score. Its two comparison rankings need less: distance needs nothing; attention needs the predictor's attention weights. | [BAG]: AGPLv3; 1 commit, date not readable; snapshot fetched 2026-10-20. Built on UniTraj. AV2 and WOMD v1.1 validation. AutoBot, Wayformer, MTR, plus DeMo and Forecast-MAE ported into UniTraj. Checkpoints announced, not yet released [BAG README]. Per-scene scores public: AV2 22,979 scenes, WOMD 44,058 scenes with the SDC as target, non-commercial licences [HF]. | The audit itself: not applicable (needs the future). Attention-rank or distance-rank deletion: the repository lists an attention extraction script [BAG README table, F3 row]. To build: port to your slot count and nuPlan cache, replace in-place masking by deletion with compaction. **1–3 days.** AGPL terms apply to derived code. No nuPlan support. | Hindsight only, on groups: bottom-five removal lowers minADE6 by 0.087–0.151 m (AV2) and 0.041–0.086 m (Waymo) (Local CL473, Tables 3–5 of the supplied PDF; not re-checked, paper not reachable). The project page gives ordering rates only: 67% / 63% against a chance rate of 1/6 [BA]. No realised gain. |
| **Super Agents and Confounders** (Jost et al.) | (i) Hindsight: keeps the agents whose Shapley contribution to NLL is helpful and drops the rest, at the input. (ii) Conditional Information Bottleneck: learned compression of agent features inside the network [SA abstract; SAH §III]. | (i) The future (the paper calls the analysis post hoc and dependent on ground truth [SAH; §III-A per Local CL112 #22]) and many forward passes for sampled permutations. (ii) Retraining of the predictor with the bottleneck [SA abstract]. | None located: no repository link in the arXiv HTML [SAH]; one search. Datasets and models per Local CL473: nuScenes (Q-EANet, LAformer), WOMD (MTR, EDA, BeTop). | (i) Not applicable as a policy. It could be added as a further hindsight quantity: sampled Shapley over 14 slots, many passes per window, **1–3 days**. (ii) Not applicable: the predictor is no longer frozen. | Hindsight, per target: Q-EANet minADE10 1.053 → 0.961 m on nuScenes (Local CL473, Table I / §V). Realised for the bottleneck: reported as narrowing the gap to the hindsight subset, on scenes with at most 24 agents [SAH Table III caption]. |
| **Selective Social-Interaction** (Urano et al.) | Hard keep/drop per neighbour from a learned importance score (threshold 0.5, variable count), at the predictor input (Local CL241A D3-1, §3.3–3.4). | History and 2D boxes. A trained auxiliary estimator. Its training needs labels and gradients through the predictor (Gumbel-Softmax). Whether predictor weights stay fixed in that stage is not stated (Local CL112 #18). | None located: no repository link in the arXiv HTML [SSH]; one search. JRDB, Social-Transmotion. | Re-implement the estimator on UniTraj agent tensors; train it through frozen AutoBot with a relaxed mask (AutoBot's validity mask is boolean); convert the threshold rule into "at most one deletion". No swap-in exists in the method. **About a week.** | Both, per test scene on JRDB, on different action sets: best single deletion ADE 0.376 → 0.314 (Table 2); learned selector 0.377 (Table 1) (Local CL473). |
| **Snapshot** (Uhlemann et al.) | Keep-top-7 neighbours by collision risk instead of distance, when the input is built (Local CL112 #12, §3.3). | Current positions and velocities only. No auxiliary model, no future. The predictor in the paper was trained with that input. | [SNG]: Apache-2.0; 8 commits; README dates the release 2025-01-15; weights in the repository; Argoverse 2-derived pedestrian benchmark. | Re-implement the risk score for UniTraj candidates, including those beyond the truncation; define the mapping to one swap (highest-risk outsider for lowest-risk slotted agent) or one deletion. **1–3 days.** | Realised only, single-output: ADE/FDE 0.565/1.246 → 0.548/1.196 m on the authors' test split (Local CL473, Table 3). |
| **ASPILin** (Huang et al.) | Up to four agents by lane role at each history step (rule-based keep-top-N), with physical coefficients replacing attention scores (soft weights) inside the authors' CVAE [AS abstract; Local CL112 #11]. | Lane assignment and predicted future lanes from a trained auxiliary lane predictor. The predictor is trained with the selection. | None located: no repository link in the arXiv HTML [ASH]; one search. INTERACTION, highD, CitySim (Local CL112 #11). | In its own form not applicable (four agents, trained in). As a swap rule: lane-role assignment on nuPlan and WOMD maps plus a lane predictor. **About a week.** | Realised: lane roles against nearest four (Table III). Hindsight proxy: predicted against raw future lanes, minADE6 0.069 vs 0.065 m on INTERACTION (Local CL473, Table V). |
| **CBP** (Tolstaya et al.) | Keep-top-N agents by a mutual-information interactivity score, compared with proximity, at the input context (Local CL112 #2, §V-F). | A conditional behaviour-prediction model (trained auxiliary). No future at decision time (Local CL112 #2, §V-E). | None located (one search; absence unsourced). Mostly private data (Local CL112 #2). | Needs a conditional predictor for nuPlan and WOMD; AutoBot is not conditional, so an auxiliary model must be trained for each dataset. **More.** | Realised only: top-N by the score beats proximity up to N = 4 and loses beyond, as relative error with SEM (Local CL473, Fig. 5a). |
| **FutureLift** (Grimm, Zöllner) | Not a selector. Residual corrections to the coordinates and scores of a frozen backbone's proposals [FL abstract; FLH §3.1]. | A refiner trained per backbone on labels, including a QCNet scene encoder trained inside the refiner; proposals, history, map. No predictor gradients (stop-gradient interface) [FLH §3]. | None located: no repository link or release statement in the arXiv HTML [FLH]. AV2 and WOMD. | Full re-implementation and training on nuPlan and WOMD for AutoBot proposals. **More.** | Realised: AV2 validation, QCNet proposals, minADE6/minFDE6 0.729/1.304 → 0.593/1.124 m (Local CL241D G3-01, Table 1 of v2). |
| **Zenodo 23266553** (Yang) | Keep-top-K by a 16,832-parameter scorer distilled from a frozen forecaster's leave-one-agent-out *output* change. Selection sits after candidate encoding and before aggregation [Z1 description]. | Teacher: extra forward passes offline; the description mentions output change, not error. Student: frozen embeddings and pairwise kinematics. No predictor retraining [Z1]. | Files embargoed to 2027-10-09; MIT; NGSIM US-101, inD, rounD [Z1]. | No code to reuse. AutoBot has no per-candidate encode-then-aggregate stage, so selection would move to the input truncation. Teacher from per-deletion outputs, then a small scorer. **About a week.** | Realised: against lane-aware selection, ADE lower by 0.079 m (max-pooling) and 0.401 m (attention pooling) over three seeds; negligible on inD and rounD. An exhaustive subset analysis on 946 scenes per seed is mentioned without a number [Z1]. |
| **E1 RDAR** (Bosio et al., arXiv 2509.19789) | Top-k masking of the input of a frozen driving policy by a learned per-agent relevance score (Local CL112 #19, §3). | Current scene and history. Scorer trained by reinforcement learning in a closed-loop simulator. | None located (one search). Private data (Local CL112 #19). | In its own form not applicable (closed-loop reward, planner). An open-loop variant is a new training set-up. **More.** | Realised only, closed loop at k = 10: collision rate 0.77% against 1.34% closest-k, 12.5% random-k, 0.68% unfiltered (Local CL112 #19). |
| **E2 Hazard et al.** (arXiv 2204.09121) | Ranks agents by attention contribution in a LaneGCN trained on nuPlan and deletes the top one to three (Local CL112 #5, §4.2). | Attention weights of the predictor. No training, no future. | None located (not searched separately; unsourced). | Shares the attention extraction of the first row. **1–3 days.** | No error gain reported; correlations of the ranking with output change (0.477) and with error change (0.228) (Local CL112 #5, Table 1). |
| **E3 KnowMTP** (CVPR Findings 2026) | Keep-top-K by similarity of history embeddings and of safety metrics, before the model (Local CL112 #41, §4.2–4.3). | History only. The four host predictors are retrained with the filter (Local CL112 #41, §4.4). | Not located (one search). WOMD and nuPlan; GameFormer, MTR, BeTop, EDA. | Paper protocol not applicable (retraining). The safety-metric ranking alone as a swap rule: **1–3 days.** | Realised only: MTR minADE 1.4211 → 1.2120 with a slightly worse miss rate (Local CL112 #41, Table 2). |
| **E4 CausalAgents labels** (Roelofs et al.) | Deletes all agents that human annotators marked non-causal (Local CL112 #6, §3.3). | Labels made by annotators who saw the clip; not decision-time information. | [CA]: Apache-2.0; labels for WOMD. A parser for UniTraj is in [BAG]. | WOMD validation only, as a label-based reference: **under one day to 1–3 days**. nuPlan: not applicable (no labels). | Mostly unsigned sensitivity; MultiPath++ minADE 0.376 → 0.395 m when non-causal agents are removed (Local CL473, Table 2). |

Two facts cut across the rows. Only Snapshot ships both code and weights; Beyond Accuracy ships code but not yet weights. And no method defines a swap from beyond the truncation: every one either deletes, re-ranks a whole set, or re-weights, so a mapping to your two actions has to be designed for each.

## B. Predictors outside UniTraj with released checkpoints

**Table B**

| Predictor | Dataset and checkpoint | Input representation | Agent budget | Is single-agent deletion defined without retraining? | Needed for per-deletion change in trajectory, Top-1 and six-mode error | Effort (my estimate) | Licence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **QCNet** | AV2; checkpoint linked in README, announced 2023-07-04 [QC] | Graph of agents and map polylines; the README training command sets agent–agent and polyline–agent radii of 50 m [QC] | No count cap stated; radius-limited edges [QC]. "Takes all agents" is unsourced. | In principle yes, by dropping the node before the graph is built (unsourced: not confirmed in code) | A wrapper that re-runs the forward pass on N+1 modified scenes; six modes with probabilities are output, so both errors follow [QC results table] | 1–3 days | Apache-2.0 [QC] |
| **Forecast-MAE** | AV2; checkpoints linked in README [FM] | Agent-centric; agents and lane segments within 150 m of the focal agent [FMP] | Radius; no count cap stated (unsourced) | Probably, through the padding mask (unsourced) | As above | 1–3 days | No licence file on the repository front page [FM] |
| **DeMo** | AV2; two checkpoints linked in README; repository now under another organisation [DM] | Not read; recalled as derived from the Forecast-MAE pipeline (unsourced) | Unsourced | Unsourced | As above | 1–3 days | No licence file on the front page [DM] |
| **HPTR** | AV2 checkpoint as a W&B artifact; WOMD weights withheld, citing Waymo's terms [HP] | Heterogeneous polylines (repository title) [HP]; relative pose encoding recalled (unsourced) | Recalled as fixed caps on targets, other agents and map polylines (unsourced) | Unsourced | As above, plus the authors' packing step | 1–3 days | Licence file present, type not read [HP] |
| **PlanTF** | nuPlan; checkpoint "state6+SDE" linked in README [PT] | An ego planner: current ego state only (no ego history) with state dropout, plus agent histories and map [PTP §III, Table I] | Unsourced | Unsourced | nuPlan-devkit feature builder instead of ScenarioNet; mapping of the plan to +0.1 to +3.0 s; mode count unsourced | About a week | No licence file on the front page [PT] |
| **PLUTO** | nuPlan; checkpoint linked in README [PL] | Ego planner by the same first author; details not read (unsourced) | Unsourced | Unsourced | As PlanTF | About a week | No licence file on the front page [PL] |
| **Diffusion Planner** | nuPlan; checkpoint on Hugging Face [DP] | Generates the ego plan jointly with neighbour predictions [DPP method section]; 32 neighbouring vehicles, 21 past steps, 70 lanes [DPP Table 5] | Fixed count: 32 neighbouring vehicles in the input [DPP Table 5]; "nearest" is used in the text for the predicted set | Likely by emptying a slot (unsourced) | As PlanTF; sampling-based output, so a six-mode error is not native (unsourced) | About a week | No licence file on the front page [DP] |
| **Snapshot** | AV2-derived pedestrian benchmark; weights in repository [SNG] | Target pedestrian plus seven neighbours (Local CL112 #12) | Fixed: 7 | Likely (unsourced) | Target is a pedestrian, single output only | 1–3 days | Apache-2.0 [SNG] |

**WOMD.** I found no public non-UniTraj checkpoint. MTR, EDA and BeTop publish code and result tables without a checkpoint link on their front pages [MTR, EDA, BT]. HPTR and the KIT future-motion repository say they cannot share Waymo-trained weights; SMART cites the WOMD participation agreement and promises a model not trained on Waymo data instead [HP, KIT, SM]. Waymo's current terms contain a clause that permits non-commercial publication of trained weights with a notice [WT, "Sharing", item 3]. I do not know when that clause appeared relative to those READMEs.

**nuPlan.** Only planners turned up. They score the ego, which matches your target, but the released PlanTF checkpoint takes no ego history.

**Argoverse 2.** Checkpoints exist, but the benchmark's scored target is the focal agent, not the ego: the Beyond Accuracy data card uses the dataset's focal agent on AV2 and the SDC on Waymo [HF].

## C. Precedents

**(1) Input selection against a corrected hindsight indicator, or with placebo futures.**

- *Motion forecasting:* none found. The closest remains Park et al., rated a partial control in CL473 (random five and alternative rankings, all scored against the same future); I could not re-check the paper.
- *Placebo futures:* none found in any field.
- *New in this round, outside motion:* "From Complementarity to Selectability" (Sustainability 18(21), 10735, November 2026) [SU]. The selection is which of two retrieval stores feeds a generator, on 100 questions. §4.7 and Table 5: the oracle is cross-fitted (chosen on one run, scored on another, six ordered pairs of three runs); this cut the apparent headroom by 14%, to 0.1067 in correctness, and the deployed hybrid realised under 1% of it. §4.7.2 adds a random-grouping control: with items assigned to 10, 25 or 50 arbitrary groups, the same fold-wise rule showed optimism of 0.0320, 0.0427 and 0.0747 with negative out-of-fold gains, against 0.0000 for the real category rule, which recovered 0.0467 (44% of the cross-fitted headroom).
- *Adjacent, not input selection:* H. Gao et al. (action candidates; +10.2 points single-continuation against +0.9 held-out, §5.1) and Romano et al. (generated answers; corrected-oracle capture 0.396, Appendix J) are already in Local CL473 and CL241D. Guo and Liu, arXiv 2610.10368, abstract only: for per-item choice among 32 layer programs, input-blind control programs gave 10.2–11.8 and 15.6–19.4 points of oracle headroom, above the real programs' 9.0 and 10.1 [GL].

**(2) Input selection compared with a direct output correction using the same decision-time information.** None found. Urano et al. compare their selector only with the unmodified predictor (Local CL241A D3-1). FutureLift and SmartRefine correct outputs without an input-selection arm (Local CL241D G3-01, Local CL241A D4-1). Two search hits were screened out: a segmentation paper that frames output selection as output correction [HY, snippet only] and a nowcasting paper that selects context for a residual corrector [CC, snippet only]; neither has both arms.

## D. Facts needed and not had

1. UniTraj's per-method slot counts and truncation code, from the repository itself.
2. The full text of Park et al.: Tables 3–5, Appendix E.2, and whether their AutoBot was trained at 32 slots or only evaluated there.
3. When the Beyond Accuracy checkpoints will be released.
4. Last commit dates for every repository (commit pages are blocked for the fetch tool).
5. The files of Zenodo 23266553 and the page of 23137015.
6. Whether code exists for Super Agents, Selective Social-Interaction, ASPILin, CBP, FutureLift, RDAR and KnowMTP. One search each found none; that is not proof of absence.
7. Licence terms for Forecast-MAE, DeMo, PlanTF, PLUTO and Diffusion Planner. No licence file shows on their front pages; file listings were not readable.
8. For every row of Table B: agent caps, padding behaviour, output horizon and mode count as implemented. These need the code read, which this round could not do.
9. On your side: whether candidates beyond the truncation are cached for both datasets; whether stored forward passes include attention weights; whether a third model must be evaluated on the same held-out recordings (which rules out AV2-only checkpoints); the text of clause [C02].
10. The date on which Waymo's weight-publication clause took effect.

## Access failures

- **Park et al., full paper:** Project page says the paper link is coming; OpenReview returned a browser-verification page [OR] — A5 for row 1 rests on Local CL473
- **Zenodo 23266553 files:** Embargoed to 2027-10-09 [Z1] — Description only
- **Zenodo 23137015:** Fetch refused as not accessible; a search snippet exists [Z2] — Not used
- **GitHub file, tree and commit pages:** Refused by the fetch tool — No config values, no commit dates
- **arXiv 2610.10368 HTML:** Rate-limited on every attempt — Abstract only

## Sources

- [BA] https://beyond-accuracy.github.io/
- [BAG] https://github.com/beyond-accuracy/beyond-accuracy
- [HF] https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores
- [OR] https://openreview.net/forum?id=7axaNwvSMD
- [KK1] https://dehsurc.github.io/ (search snippet)
- [KK2] https://ircv.hanyang.ac.kr/team/kyungmin-kim
- [UT] https://arxiv.org/html/2403.15098v2
- [SA] https://arxiv.org/abs/2604.03463 · [SAH] https://arxiv.org/html/2604.03463
- [SS] https://arxiv.org/abs/2506.18291 · [SSH] https://arxiv.org/html/2506.18291
- [SN] https://arxiv.org/abs/2409.01971 · [SNG] https://github.com/TUMFTM/Snapshot
- [AS] https://arxiv.org/abs/2405.13152 · [ASH] https://arxiv.org/html/2405.13152
- [CBP] https://arxiv.org/abs/2104.09959
- [FL] https://arxiv.org/abs/2610.22215 (search result) · [FLH] https://arxiv.org/html/2610.22215 · [FLL] https://arxiv.org/list/cs.CV/recent?skip=479&show=100 (search snippet)
- [Z1] https://zenodo.org/records/23266553 · [Z2] https://zenodo.org/records/23137015
- [CA] https://github.com/google-research/causal-agents (search snippet)
- [QC] https://github.com/ZikangZhou/QCNet
- [FM] https://github.com/jchengai/forecast-mae · [FMP] https://arxiv.org/pdf/2308.09882 (search snippet)
- [DM] https://github.com/fudan-zvg/DeMo
- [HP] https://github.com/zhejz/HPTR
- [PT] https://github.com/jchengai/planTF · [PTP] https://arxiv.org/html/2309.10443
- [PL] https://github.com/jchengai/pluto
- [DP] https://github.com/ZhengYinan-AIR/Diffusion-Planner · [DPP] https://arxiv.org/html/2501.15564
- [MTR] https://github.com/sshaoshuai/MTR · [EDA] https://github.com/Longzhong-Lin/EDA · [BT] https://github.com/OpenDriveLab/BeTop
- [SM] https://github.com/rainmaker22/SMART · [KIT] https://github.com/KIT-MRT/future-motion
- [WT] https://waymo.com/open/terms/
- [SU] https://doi.org/10.3390/su182110735
- [GL] https://arxiv.org/abs/2610.10368 (search result, abstract)
- [HY] https://arxiv.org/html/2609.20283 · [CC] https://arxiv.org/html/2611.22178
