# Consultation packet: three predictors read so far in an audit of hindsight agent selection

Written 2026-12-23 (UTC+08:00) by the science session of the project. You are asked for an independent analysis from outside our model family. Please reason from the project as it actually stands (Parts A and B), not from a generic picture of trajectory prediction.

How this packet is built:

- Part A (this text) states the research question, the design, the readings obtained so far and the questions. It is a transcription and summary written by us.
- Part B holds the source documents in full, each line prefixed by its original line number. Most are in Chinese. **Where Part A and a source in Part B disagree, the source governs; please tell us about any disagreement you find.**
- Server paths in the sources were replaced by `[server path]`. Nothing else was changed.
- Our own current interpretations appear in the sources (boards B2, B3 and the one-page logic B1). They are working readings, some written after seeing results. Treat them as claims to test, not as conclusions.

## A1. Research question

The owner's statement of the paper's core proposition (translated; original in B1 §1 and quoted below):

> Under a fixed budget of input agents, to what extent does the hindsight-optimal agent-selection upper bound in trajectory prediction reflect selection opportunity that is actually usable at decision time? Over five prediction models, the paper audits (1) how scene-specific the hindsight gain is, (2) how much an output correction can obtain under the same information, and (3) what extra value actually changing the input agents provides.

The intended paper is an **audit paper** (target: ICML / NeurIPS), not a method paper. The owner ruled on 2026-12-11 that the one-forward output correction is the audit's positive conclusion and a baseline any selection method should be compared against; it is not proposed as a method contribution.

Why the question matters to us: some recent work reports hindsight gains from choosing or removing input agents and reads them as potential for selection. Our literature check (B1 §1) read 13 trajectory-prediction papers, 4 of which report a positive hindsight gain; among 12 papers across fields that report positive gains, none corrects numerically for taking the maximum over many candidates. A closely related paper, as recorded in our notes, is "Beyond Accuracy" (Park et al., NeurIPS 2026): leave-one-out deletion on 32 slots with minADE6 over five models; it reports that features predict the magnitude but not the sign of a deletion's effect, and it ranks and scores on the same realised future. That paper is not in the packet.

## A2. Setting and definitions

- **Predictor.** A trained multi-modal trajectory predictor, frozen. Models: AutoBot, Wayformer, DenseTNT, MTR, NDPNet. Three training seeds per model. Datasets: WOMD (all five) and nuPlan (AutoBot, Wayformer, MTR). That gives 8 model–dataset cells; 4 are read.
- **Input budget.** The predictor sees a fixed number of surrounding agents (slots). An **action** edits that set: a *single swap* removes one context agent and inserts one outside candidate; a *deletion* removes one. The native input is S0.
- **Loss J.** Top-1 ADE over 3 s, in mm (the trajectory of the highest-probability mode). Improvements are positive. This is the only metric the main claims rest on.
- **Hindsight headroom H̄.** Mean over scenes of the best single-swap improvement when the action is chosen with the realised future.
- **Reference Δ.** 1% of the cell's native error.
- **C.** Out-of-fold calibration of the native output (fitted without the evaluation scene).
- **F0.** 36 decision-time features per scene: summaries of the input agents' histories and of the predictor's own native output (for example mode probabilities and where the Top-1 trajectory is at 1, 2 and 3 s). No map, no future. The 18 context columns are listed in B7.
- **One prior, eleven uses (B2 §3).** Within each model all arms share the same features, the same predicted residual and the same folds.
  - C(F0): add the predicted residual to the output. CG(F0): the same with a gate.
  - N1–N5: step-limited corrections. **N6**: the registered fixed-length correction ("matched-prior one-forward correction"); N6-1se: N6 with a one-standard-error threshold; M1: N6's step length along the full predicted-residual direction.
  - **S**: the single-swap policy. It may only pick one of the displacements that swapping an agent in this scene actually produces, scored with the same prior. It needs extra forward passes for the menu.
  - S-donor: S choosing among displacements borrowed from another scene.
- **Registered estimands.** W4 = J(C) − J(N6), primary. W2 = J(N6) − J(S), key secondary. W1 = W2 + W4. Reading classes (labels 甲 A … 戊 E in the sources) and thresholds are in B6.
- **Donor placebo ratio.** Replace this scene's error by another scene's error, re-select the best action in hindsight, and divide the headroom so obtained by the true headroom.
- **T.** Share of the hindsight gain that remains when the winning action of one seed is applied under another seed.
- **Projection–sign analysis.** Definitions of D, g, B, L and K are in B5 (frozen addendum v0.10); please use that text and not a paraphrase of ours. L is the registered primary statistic of that analysis; its registered tiers are 0.80 and 0.50.
- **Candidate-range table.** On scenes with at least 32 swap-in candidates: Del = best deletion in hindsight; U1 = average over candidate columns of the best swap-out in hindsight; U32 = best over 32 random candidates (100 draws); Uall = best over all candidates. "raw" keeps negative values; "abstain" clamps them at zero (the option of doing nothing).

## A3. Design rules common to all cells

- Endpoints and readings are registered before any evaluation label is read. Each seed's evaluation labels are read once.
- Controls: donor placebo; search-matched noise perturbations; order controls; planted-signal positive controls.
- Sites of the projection–sign analysis are read separately and never pooled.
- WOMD cells use the same scenes and the same fold rule for every model (5,858 scenes).

## A4. Readings so far

All values in mm unless marked. Bands are 95% scene-paired for WOMD; 98.75% day-level / cluster-level for nuPlan. Source: B2 §3–§4 unless stated.

**Main table.**

| Comparison | Wayformer WOMD | AutoBot WOMD | DenseTNT WOMD | AutoBot nuPlan held-out |
|---|---|---|---|---|
| Δ | 2.702 | 3.789 | 5.028 | 3.185 |
| B: C vs native | 2.088 | 6.536 | 3.391 [2.706, 4.089] | 14.264 |
| **W4**: N6 vs C | 0.588 [0.203, 0.962] | 15.406 [13.006, 17.788] | 12.100 [10.467, 13.758] | 2.530 [0.396, 4.664] / [0.738, 4.322] |
| **W2**: S vs N6 | 1.445 [0.828, 2.086] | 1.209 [−0.574, 3.071] | −3.739 [−5.182, −2.301] | 3.794 [1.981, 5.608] / [1.755, 5.834] |
| W1: S vs C | 2.033 [1.245, 2.831] | 16.615 [14.385, 18.889] | 8.361 [6.966, 9.794] | 6.324 [3.972, 8.676] / [3.286, 9.361] |

DenseTNT per seed: W4 12.492 / 11.731 / 12.078; W2 −3.645 / −4.405 / −3.167; W1 8.847 / 7.326 / 8.911.

**Every arm against C, WOMD (pooled points and bands).**

| Arm | Wayformer | AutoBot | DenseTNT |
|---|---|---|---|
| S | 2.033 [1.245, 2.831] | 16.615 [14.385, 18.889] | 8.361 [6.966, 9.794] |
| CG(F0) | 1.050 [0.575, 1.519] | 14.305 [11.119, 17.249] | 52.753 [43.805, 62.428] |
| C(F0) | 0.916 [0.612, 1.219] | 8.846 [6.924, 10.760] | 48.944 [39.881, 58.703] |
| M1 | 0.786 [0.416, 1.149] | 15.926 [13.540, 18.282] | 12.936 [11.261, 14.631] |
| N6 | 0.588 [0.203, 0.962] | 15.406 [13.006, 17.788] | 12.100 [10.467, 13.758] |
| N6-1se | 0.464 [0.158, 0.763] | 14.889 [12.726, 17.025] | 11.525 [9.990, 13.099] |
| N5 | 0.875 [0.466, 1.276] | 9.437 [8.221, 10.631] | 11.030 [9.978, 12.064] |
| N1 | 0.890 [0.462, 1.309] | 9.687 [8.451, 10.906] | 9.920 [8.886, 10.950] |
| N2 | 0.893 [0.465, 1.310] | 9.690 [8.454, 10.909] | 9.920 [8.886, 10.950] |
| N3 | 0.883 [0.457, 1.298] | 9.623 [8.390, 10.835] | 9.888 [8.853, 10.916] |
| N4 | 0.876 [0.449, 1.293] | 9.675 [8.432, 10.900] | 9.806 [8.772, 10.832] |
| S-donor | 0.533 | 9.943 | 5.735 |

S is above all ten direct corrections at Wayformer and AutoBot and below all ten at DenseTNT.

**Quantities that repeat across the four cells.**

| Quantity | Wayformer WOMD | AutoBot WOMD | DenseTNT WOMD | AutoBot nuPlan held-out |
|---|---|---|---|---|
| H̄ | 44.172 | 75.106 | 36.660 | 64.377 |
| H̄ as share of native error | 16.3% | 19.8% | 7.3% | 20.2% |
| Donor placebo ratio | .732 | .791 | .788 [.761, .817] | .771 |
| T | .108 | .414 | .167 | not available |

Native error is about 270.2 (Wayformer), 378.9 (AutoBot) and 502.8 (DenseTNT) on WOMD.

**DenseTNT specifics (B2 §5).** At DenseTNT, calibration plus C(F0) improves on the native output by 52.335, more than the hindsight single-swap headroom 36.660; the three seeds agree in sign. Releasing the step cap (N2 → CG(F0)) adds 42.833 at DenseTNT, 4.615 at AutoBot and 0.157 at Wayformer. The DenseTNT positive control was accepted under a one-off exception by the owner and is not certified (B2 §6). We found no comparison of this DenseTNT checkpoint's WOMD error with published numbers.

**Projection–sign.** AutoBot WOMD (site S1): L = 0.893, top tier; detail including the split by whether the best mode switched is in B8 (ledger entry dated 2026-12-11 14:04). DenseTNT WOMD (site S6, read 2026-12-23): L = 0.872 with band 0.866 to 0.878, top tier; K = 0.910 with band 0.906 to 0.914 (B4). The S6 product available to us has no per-seed values, no switch split and no donor contrast yet. S1 and S6 use the same evaluation scenes. AutoBot nuPlan held-out: see B8.

**Candidate-range table (B3 §5.1 and B4 §四).** Means of the three per-seed points. Wayformer and DenseTNT have 1,121 eligible scenes, AutoBot 2,046. Per-seed bands exist; no pooled band has been computed for any of the three models.

| Model, variant | U1 − Del | U32 − U1 | Uall − U32 | Uall − Del |
|---|---|---|---|---|
| Wayformer, raw | −0.225 | 22.114 | 7.316 | 29.205 |
| AutoBot, raw | −1.084 | 33.422 | 9.828 | 42.166 |
| DenseTNT, raw | −0.028 | 17.288 | 6.672 | 23.933 |
| Wayformer, abstain | 0.167 | 21.709 | 7.316 | 29.192 |
| AutoBot, abstain | −0.285 | 32.576 | 9.828 | 42.119 |
| DenseTNT, abstain | 0.133 | 17.063 | 6.672 | 23.868 |

For DenseTNT all six per-seed bands of U1 − Del contain zero and all per-seed bands of the two widening steps lie above zero (B4).

**Other facts you should know.**

- On the nuPlan held-out set with minADE@6 instead of Top-1 ADE, the three-system point of N6 minus calibration is −2.071 (B1 §4). The main results are therefore limited to 3 s Top-1 ADE.
- A first-round learned selector on AutoBot nuPlan held-out gave four endpoints with three-system means −0.271, −0.236, −0.095, −0.134, zero inside the bands (B1 §2).
- Development-set history of the direction-prior idea, including earlier outside opinions, is in B8 (section H10).
- Unread cells: MTR WOMD and NDPNet WOMD (registrations signed 2026-12-23, first reads not yet approved); Wayformer nuPlan held-out; MTR nuPlan. Our sealed forecasts for the two WOMD cells are in B2 §8.

## A5. Criticisms already raised inside the project

- The owner: our cross-model statements compare raw numbers between models without controlling anything; they are not like-for-like comparisons.
- The owner: "about 70% of the hindsight headroom comes from removing one agent" is known from prior work and is not a finding of ours.
- The owner: three trained DenseTNT seeds cannot all be called under-trained; the high native error needs a better account than that.
- The owner: earlier boards read as a pile of numbers; every analysis must serve the three questions in A1.
- Ours: the explanation in B2 §5 (a bounded actuator helps when the predicted residual is weak and costs when it is strong) rests on three points and was formed after seeing the DenseTNT reading.

## A6. Questions

Please answer each one. Separate what the packet establishes, what you infer, and what you cannot judge from the packet. Where you disagree with a reading in B1–B3, name the sentence and say which step does not hold.

1. **The three questions.** For each of the three questions in A1, what do the four read cells support, and what do they not support? Is the proposed abstract sentence in B2 §6 a fair statement of the evidence? If not, write the sentence you would defend.
2. **The DenseTNT reversal.** List the explanations you consider live for W2 < 0 at DenseTNT together with C(F0) exceeding H̄. For each, name the single observation that would best separate it from the others, say whether that observation can be computed from stored predictions and per-scene arm values without reading labels again, and say how each outcome would change a sentence of the paper.
3. **Projection–sign at S1 and S6.** What do two top-tier values of L on the same evaluation scenes establish, and what do they not? How should this analysis be related, if at all, to W2 and to the paper's first question? What would you require before the S6 row is printed next to S1?
4. **Bands for the candidate-range table.** The table currently carries per-seed bands and three-seed means of points. If a pooled three-seed band is wanted for all models, how should it be constructed given three seeds, a shared ordered scene roster, and per-scene values that already contain Monte-Carlo draws (U32)? What should not be claimed from such a band?
5. **Cross-model statements.** Given the owner's criticism, which cross-model statements in B2 and B3 are legitimate as they stand, which need a control or a normalisation, and which should be dropped? If you propose a control, define it concretely enough to run.
6. **The two unread WOMD cells.** Registrations for MTR and NDPNet are signed and cannot be edited. Within that limit, which outcomes of those two reads would change the abstract, and is there any descriptive quantity that should be exported in the same read because it cannot be recovered afterwards?
7. **Weakest points.** As a reviewer at a top machine-learning venue, name the three objections most likely to sink the paper as it stands, and for each the cheapest piece of evidence that would answer it.
8. **Anything else.** Any finding in the tables that we have not read correctly or have not noticed, any analysis you would add or drop, and which facts you needed and did not find in the packet.

## A7. What Part B contains

- B1: one-page research logic (Chinese), 2026-12-22.
- B2: mainline board no. 5, after DenseTNT (Chinese), 2026-12-22.
- B3: mainline board no. 4, five models and eight cells (Chinese), 2026-12-22.
- B4: internal supplement with the DenseTNT S6 reading and the DenseTNT row of the candidate-range table (Chinese), 2026-12-23.
- B5: projection–sign confirmatory addendum v0.10 (definitions and registered readings).
- B6: WOMD analysis contract R3, frozen (governs the DenseTNT and NDPNet WOMD analyses; arms, estimands, reading classes).
- B7: check record on N6's robustness figures and the definition of the 18 context columns of F0 (Chinese), 2026-12-23.
- B8: snapshot of the hypothesis ledger: overview, section H4 and section H10 with its dated write-backs (Chinese).

Not included: per-scene files, labels, the registration pages for MTR and NDPNet, the Wayformer and MTR replication plans, earlier boards no. 1–3, and the related-work survey. Tell us if any of these would have changed your answer.
