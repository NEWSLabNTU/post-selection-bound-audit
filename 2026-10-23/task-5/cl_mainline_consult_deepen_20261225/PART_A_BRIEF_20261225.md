# Consultation packet: where an audit of hindsight agent selection stands, its weak points, and how to deepen it

Written 2026-12-25 (UTC+08:00) by the science session of the project. You are asked for an independent analysis from outside our model family. Please reason from the project as it actually stands (Parts A and B), not from a generic picture of trajectory prediction. We have no preferred answer to any question below. Disagreement, and proposals we have not thought of, are what we are asking for.

How this packet is built:

- Part A (this text) states the research question, the design, the readings obtained so far, what else exists, the known weak points and the questions. It is a transcription and summary written by us.
- Part B holds the source documents in full, each line prefixed by its original line number. Most are in Chinese. **Where Part A and a source in Part B disagree, the source governs; please tell us about any disagreement you find.**
- Server addresses, server paths and account names in the sources were replaced by placeholders. Nothing else was changed.
- Our own current interpretations appear in the sources (boards B2, B3, the one-page logic B1 and the ledger B8). They are working readings, some written after seeing results. Treat them as claims to test, not as conclusions.
- Section A9 lists directions that have been raised inside the project. It is placed after the questions on purpose. Please draft your answers to Q1–Q6 before you weigh A9.

## A1. Research question and where the project is

The owner's statement of the paper's core proposition (translated; original in B1 §1):

> Under a fixed budget of input agents, to what extent does the hindsight-optimal agent-selection upper bound in trajectory prediction reflect selection opportunity that is actually usable at decision time? Over five prediction models, the paper audits (1) how scene-specific the hindsight gain is, (2) how much an output correction can obtain under the same information, and (3) what extra value actually changing the input agents provides.

The intended paper is an **audit paper** for a top machine-learning venue (ICML 2027: abstract due 14 January 2027, full paper 22 January 2027; eight pages of main text). The owner ruled on 2026-12-11 that the one-forward output correction is the audit's positive conclusion and a baseline any selection method should be compared against; it is not a separate method paper. On 2026-12-23 the name of that arm was fixed as the "matched-prior one-forward correction".

Why the question matters to us: some recent work reports hindsight gains from choosing or removing input agents and reads them as potential for selection. Our literature check (B1 §1) read 13 trajectory-prediction papers, 4 of which report a positive hindsight gain; among 12 papers across fields that report positive gains, none corrects numerically for taking the maximum over many candidates. A closely related paper, as recorded in our notes, is "Beyond Accuracy" (Park et al., NeurIPS 2026): leave-one-out deletion on 32 slots with minADE6 over five models; it reports that features predict the magnitude but not the sign of a deletion's effect, and it ranks and scores on the same realised future. That paper is not in the packet. A dedicated novelty search in two rounds (B8, entries of 2026-12-24) found no paper in trajectory or motion prediction that compares choosing agents, neighbours or context with a direct output correction under the same information; the nearest precedents are in other fields and in driving planning. The contribution wording agreed for now: the matched-prior correction control and the audit procedure are "first, to our knowledge" within agent selection for trajectory prediction, with the boundary stated (B10; B8 entry of 2026-12-24 00:13).

What the owner asks of the next weeks, after an individual meeting with the supervising professor on 2026-12-23 (B9, B10): continue this project, and make the completed experiments deeper and finer, above all in the analysis and generalisation of the mechanism, or by making the comparison baselines stronger. The professor's remark that uneven results may come from the datasets (few aggressive scenes) was made while he was shown a comparison of N6 and S by scene complexity; it is recorded as hypothesis H11 in B8 and is untested.

## A2. Setting and definitions

- **Predictor.** A trained multi-modal trajectory predictor, frozen. Models: AutoBot, Wayformer, DenseTNT, MTR, NDPNet. Three training seeds per model. Datasets: WOMD (all five) and nuPlan (AutoBot, Wayformer, MTR). That gives 8 model–dataset cells. In both datasets the predicted agent is the recording vehicle itself.
- **Input budget.** The predictor sees a fixed number of surrounding agents (slots). An **action** edits that set: a *single swap* removes one context agent and inserts one outside candidate; a *deletion* removes one. The native input is S0.
- **Loss J.** Top-1 ADE over 3 s, in mm (the trajectory of the highest-probability mode). Improvements are positive. This is the only metric the main claims rest on.
- **Hindsight headroom H̄.** Mean over scenes of the best single-swap improvement when the action is chosen with the realised future.
- **Reference Δ.** 1% of the cell's native error.
- **C.** Out-of-fold calibration of the native output (fitted without the evaluation scene).
- **F0.** 36 decision-time features per scene: summaries of the input agents' histories and of the predictor's own native output (for example mode probabilities and where the Top-1 trajectory is at 1, 2 and 3 s). No map, no future. The 18 context columns are listed in B7.
- **One prior, eleven uses (B2 §3).** Within each model all arms share the same features, the same predicted residual and the same folds.
  - C(F0): add the predicted residual to the output. CG(F0): the same with a gate.
  - N1–N5: step-limited corrections. **N6**: the registered fixed-length correction (the matched-prior one-forward correction); N6-1se: N6 with a one-standard-error threshold; M1: N6's step length along the full predicted-residual direction.
  - **S**: the single-swap policy. It may only pick one of the displacements that swapping an agent in this scene actually produces, scored with the same prior. It needs extra forward passes for the menu.
  - S-donor: S choosing among displacements borrowed from another scene.
- **Registered estimands.** W4 = J(C) − J(N6), primary. W2 = J(N6) − J(S), key secondary. W1 = W2 + W4. Reading classes (labels 甲 A … 戊 E in the sources) and thresholds are in B6.
- **Donor placebo ratio.** Replace this scene's error by another scene's error, re-select the best action in hindsight, and divide the headroom so obtained by the true headroom.
- **T.** Share of the hindsight gain that remains when the winning action of one seed is applied under another seed of the same architecture.
- **Projection–sign analysis.** Definitions of D, g, B, L and K are in B5 (frozen addendum v0.10); please use that text and not a paraphrase of ours. It contains the bound g − B ≤ D ≤ g for every action. L is the registered primary statistic of that analysis; its registered tiers are 0.80 and 0.50.
- **Candidate-range table.** On scenes with at least 32 swap-in candidates: Del = best deletion in hindsight; U1 = average over candidate columns of the best swap-out in hindsight; U32 = best over 32 random candidates (100 draws); Uall = best over all candidates. "raw" keeps negative values; "abstain" clamps them at zero (the option of doing nothing).

## A3. Design rules common to all cells

- Endpoints and readings are registered before any evaluation label is read. Each seed's evaluation labels are read once. A further label access needs the owner's approval; computations on stored per-scene quantities and on stored predictions do not read labels again.
- Controls: donor placebo; search-matched noise perturbations; order controls; planted-signal positive controls.
- Sites of the projection–sign analysis are read separately and never pooled.
- WOMD cells use the same scenes and the same fold rule for every model (5,858 scenes).
- nuPlan cells are developed on a development set and confirmed once on a held-out set; the owner ruled on 2026-12-25 that every nuPlan cell, MTR included, is read on its held-out set.
- The registrations for the MTR and NDPNet WOMD reads are signed and cannot be edited. Analyses added after a read are reported as post hoc.

## A4. Readings so far

All values in mm unless marked. Bands are 95% scene-paired for WOMD; 98.75% day-level / cluster-level for nuPlan. Source: B2 §3–§4 unless stated.

**State of the eight cells on 2026-12-25.** Read: Wayformer WOMD, AutoBot WOMD, DenseTNT WOMD, AutoBot nuPlan held-out. NDPNet WOMD: the labels of the three seeds were read on 2026-12-24/25 and the joint tables are being assembled; no NDPNet value is known to us yet and none is in this packet. MTR WOMD: unread, first read not yet approved. Wayformer nuPlan held-out: unread, waiting for a GPU. MTR nuPlan: development stage; its held-out read comes after that. Our sealed forecasts for the NDPNet and MTR WOMD cells are in B2 §8.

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

S is above all ten direct corrections at Wayformer and AutoBot and below all ten at DenseTNT. The registered comparator N6 is not the largest of the ten at any of the three: the largest is CG(F0) at Wayformer and DenseTNT and M1 at AutoBot.

**Quantities that repeat across the four cells.**

| Quantity | Wayformer WOMD | AutoBot WOMD | DenseTNT WOMD | AutoBot nuPlan held-out |
|---|---|---|---|---|
| H̄ | 44.172 | 75.106 | 36.660 | 64.377 |
| H̄ as share of native error | 16.3% | 19.8% | 7.3% | 20.2% |
| Donor placebo ratio | .732 | .791 | .788 [.761, .817] | .771 |
| T | .108 | .414 | .167 | not available |

Native error is about 270.2 (Wayformer), 378.9 (AutoBot) and 502.8 (DenseTNT) on WOMD.

**DenseTNT specifics (B2 §5).** At DenseTNT, calibration plus C(F0) improves on the native output by 52.335, more than the hindsight single-swap headroom 36.660; the three seeds agree in sign. Releasing the step cap (N2 → CG(F0)) adds 42.833 at DenseTNT, 4.615 at AutoBot and 0.157 at Wayformer. B2 §5 offers an account formed after seeing this reading: the improvement of C(F0) as a share of native error is 0.34% (Wayformer), 2.33% (AutoBot) and 9.73% (DenseTNT), while S / C(F0) is 2.219, 1.878 and 0.171. The DenseTNT positive control was accepted under a one-off exception by the owner and is not certified (B2 §6). We found no comparison of this DenseTNT checkpoint's WOMD error with published numbers.

**Projection–sign.** AutoBot WOMD (site S1): L = 0.893, top tier; detail including the split by whether the best mode switched is in B8 (ledger entry dated 2026-12-11 14:04). DenseTNT WOMD (site S6, read 2026-12-23): L = 0.872 with band 0.866 to 0.878, top tier; K = 0.910 with band 0.906 to 0.914 (B4). The S6 product available to us has no per-seed values, no switch split and no donor contrast yet. S1 and S6 use the same evaluation scenes. AutoBot nuPlan held-out: see B8.

**Candidate-range table (B3 §5.1, B4 §四, B11).** Wayformer and DenseTNT have 1,121 eligible scenes, AutoBot 2,046. Pooled points with pooled 95% bands for AutoBot and Wayformer (B11; the band holds the three trained seeds fixed and resamples scenes); DenseTNT row: means of the three per-seed points (B4).

| Model, variant | U1 − Del | U32 − U1 | Uall − U32 | Uall − Del |
|---|---|---|---|---|
| Wayformer, raw | −0.225 [−0.600, 0.166] | 22.114 [20.157, 24.230] | 7.316 [6.246, 8.454] | 29.205 [26.431, 32.116] |
| AutoBot, raw | −1.084 [−1.525, −0.611] | 33.422 [30.866, 36.037] | 9.828 [8.566, 11.205] | 42.166 [38.623, 45.858] |
| DenseTNT, raw | −0.028 | 17.288 | 6.672 | 23.933 |
| Wayformer, abstain | 0.167 [−0.198, 0.547] | 21.709 [19.752, 23.801] | 7.316 [6.246, 8.454] | 29.192 [26.416, 32.093] |
| AutoBot, abstain | −0.285 [−0.725, 0.157] | 32.576 [30.028, 35.168] | 9.828 [8.566, 11.205] | 42.119 [38.579, 45.807] |
| DenseTNT, abstain | 0.133 | 17.063 | 6.672 | 23.868 |

For DenseTNT all six per-seed bands of U1 − Del contain zero and all per-seed bands of the two widening steps lie above zero (B4). The three Wayformer per-seed points of Uall − Del run from 24.676 to 34.450, wider than the pooled band (B11).

## A5. What else exists (pointers into Part B)

Much mechanism work was done earlier on AutoBot nuPlan (development set) and partly on AutoBot WOMD and the nuPlan held-out set. It is recorded hypothesis by hypothesis in B8 (lines 1–352). Please read those sections before proposing an analysis, so that a proposal is not one already made. In brief:

- H1: whether extra forward passes carry realisable information beyond the native output's own modes. H2: whether selection beats a same-information correction through its gate or through its action structure. H3: mode switching. H4: hindsight headroom as an indicator of decision-time value (placebo future; includes the multi-object extension). H5/H6: a speed-layer bias of the predictor and how much of the realisable gain is its correction. H7–H9: untested variants. H10: the direction prior with swaps as a bounded actuator, the origin of the S versus N6 comparison, with all dated write-backs.
- Noise controls, AutoBot WOMD (B8, entry of 2026-12-20 14:38): for a search-matched perturbation the registered ratio ρ is 0.063 / 0.178 / 0.543 / 1.194 at amplitudes 0.1 / 0.3 / 1 / 3 m (N1) and 0.095 / 0.268 / 0.789 / 1.626 (N1b); the entry gives the definition and the related readings.
- Multi-object swaps, AutoBot (B8, entries of 2026-12-20 16:27 and 17:03): the part of the hindsight headroom that a donor error does not reproduce, H − H′, is 14.30 at k = 1 on the development set and grows by 0.94 / 1.00 / 0.52 at k = 2 / 3 / 5; on WOMD it is 15.89 and grows by 0.79 / 0.90 / 1.74. The realised S_k − S is within that small range in both.
- Where the arms act (B8, entries of 2026-12-20 15:46 to 17:03): observations and withdrawn hypotheses about the gates of S and N6 on the held-out set, including that S acts mostly in scenes with a large native error while N6's gate is nearly unrelated to it.
- Held-out strata (B8, entry of 2026-12-23 18:48): on AutoBot nuPlan held-out, by ego speed in three bands (1639, 1190 and 1988 scenes), C − native is 0.384, 10.302 and 27.388; the same entry gives the bands for N6 − C and S − N6 and the splits by prediction difficulty and crowding. Points only, one cell.
- On the nuPlan held-out set with minADE@6 instead of Top-1 ADE, the three-system point of N6 minus calibration is −2.071 (B1 §4). The main results are therefore limited to 3 s Top-1 ADE.
- A first-round learned selector on AutoBot nuPlan held-out gave four endpoints with three-system means −0.271, −0.236, −0.095, −0.134, zero inside the bands (B1 §2).

In progress, all without labels: (i) a "response table" per WOMD model from the stored predictions: per scene, how many swap actions leave the Top-1 output bit-identical to the native one or to the same-slot deletion, the number of distinct outputs, and the displacement of each action's Top-1 output from the native one (mean over 30 frames, mm) with its per-scene maximum; (ii) a dynamic-range table of the evaluation scenes of both datasets (ego speed, acceleration and yaw-rate peaks in the history, distance to the nearest agent, number of agents); (iii) after the remaining reads, one table per WOMD cell of W4 and W2 by ego speed band.

## A6. What can be computed without a new label access

- Every model has stored predictions for the native input and for every single-swap and deletion action on every evaluation scene (three seeds). Anything that depends only on predictions can be computed freely.
- Per-seed private records hold per-scene values that were computed with labels at the one registered read. For DenseTNT these include the value of every arm and the error of every action (B2 §8). For NDPNet the per-scene records hold, among others, the error of every action and the Top-1 and minADE6 errors (from our reading of the reader code; we have not listed every stored field). For MTR the program will store per-scene arm gains, S's choice and three decision scalars: N6's decision score, the norm of the predicted residual and the norm of S's chosen displacement. For AutoBot and Wayformer on WOMD we have not verified whether per-scene arm values and per-action errors were kept; pooled summaries exist.
- Per-frame error vectors are not stored in any cell as far as we know. An analysis that needs the direction of the error frame by frame, beyond the stored scalar g, needs a new label access.
- Compute is limited to a few shared GPUs; label-free tables over stored predictions take hours, a new training takes days.

## A7. Weak points we already know of

Raised by the owner:

- Our cross-model statements compare raw numbers between models without controlling anything; they are not like-for-like comparisons.
- "About 70% of the hindsight headroom comes from removing one agent" is known from prior work and is not a finding of ours.
- Three trained DenseTNT seeds cannot all be called under-trained; the high native error needs a better account than that.
- Earlier boards read as a pile of numbers; every analysis must serve the three questions in A1.
- A result that is incomplete across models reads as an admission that the paper is lightweight; what is valuable must be obtained for all five models.

Raised by us or by earlier outside opinions:

- The sign of W2 is not consistent across architectures (positive, undetermined, negative on WOMD), so the paper has no single sentence on question (3) that holds for every model.
- The account in B2 §5 (a bounded actuator helps when the predicted residual is weak and costs when it is strong) rests on three points and was formed after seeing the DenseTNT reading.
- The registered comparator N6 is one of ten corrections that share the prior and is not the best of them in any WOMD cell; at DenseTNT the unrestricted correction is about four times N6. A reader can ask which correction is the fair comparator, and equally whether S is a fair representative of selection (it is one construction; an earlier learned selector gave nothing).
- The donor placebo ratio and T describe the hindsight headroom but do not say what it is made of. By our own reading of a synthetic example on 2026-12-11 (B8, H4 write-backs), one minus the placebo ratio is not an upper bound on what is realisable at decision time.
- T ranges from .108 to .414 across the read cells and we have no account of the difference.
- The main claims hold for one metric, 3 s Top-1 ADE; on nuPlan held-out the sign of N6 minus calibration flips under minADE@6.
- The predicted agent is the recording vehicle in both datasets; the evaluation scenes may be dynamically mild (H11), and no stratified reading exists on WOMD.
- Only single swaps are compared in every model; multi-object swaps were run on AutoBot only.
- The DenseTNT positive control is not certified.
- Group-meeting comments (2026-11-23): the mechanisms were all found in models from one code family and may be properties of that family; a comparison with other papers' selection methods inside our setting is missing.

## A8. Questions

Please answer each one. Separate what the packet establishes, what you infer, and what you cannot judge from the packet. Where you disagree with a reading in B1–B3 or B8, name the sentence and say which step does not hold.

1. **The three questions.** For each of the three questions in A1, what do the four read cells support, and what do they not support? Is the proposed abstract sentence in B2 §6 a fair statement of the evidence? If not, write the sentence you would defend.
2. **What the hindsight headroom is.** Give your own account of what produces H̄, the donor placebo ratio, T and the growth of the upper bound with the number of candidates, as far as the packet allows. List the explanations you consider live, and for each the single observation that would best separate it from the others, and whether that observation can be computed under A6 without a new label access.
3. **The DenseTNT reversal.** List the explanations you consider live for W2 < 0 at DenseTNT together with C(F0) exceeding H̄. For each, name the single observation that would best separate it from the others, say whether it can be computed under A6, and say how each outcome would change a sentence of the paper.
4. **Comparison baselines.** Is the registered pair (N6 against S, both against C) an adequate comparison for question (3)? What would a demanding reviewer require of the correction side and of the selection side before accepting a statement about "selection versus correction under the same prior"? Define any comparator you propose concretely enough to run, and say whether it can be built from stored quantities.
5. **Deepening the completed experiments.** Propose the analyses or experiments you would add to make the completed cells deeper, in mechanism or in the strength of the comparison. Rank them by expected value for the paper. For each: the sentence of the paper it serves; the rival explanations it separates; what each plausible outcome would let the paper write; what it needs (stored predictions, stored per-scene values, a new label access, new training); its main pitfall (an identity, a selection effect, circular use of the realised future). Say what you would not do.
6. **Cross-model statements and dataset mildness.** Which cross-model statements in B2 and B3 are legitimate as they stand, which need a control or a normalisation, and which should be dropped? How would you test H11, and what would you require before writing that a result is limited by the benchmark?
7. **The directions in A9.** Now read A9. For each item: what it would establish if it came out each way; any flaw you see (an algebraic identity, a guaranteed relation, a selection effect, a confound between models); whether one of your own proposals in Q5 subsumes or replaces it; keep, modify or drop. Say whether reading A9 changed any of your earlier answers. If none of A9 is worth doing, say so.
8. **The unread cells.** Within the signed registrations, which outcomes of the NDPNet and MTR WOMD reads would change the abstract? Is there any descriptive quantity that should be exported at the MTR read because it cannot be recovered afterwards?
9. **Weakest points.** As a reviewer at a top machine-learning venue, name the three objections most likely to sink the paper as it stands, and for each the cheapest piece of evidence that would answer it.
10. **Anything else.** Any finding in the tables that we have not read correctly or have not noticed, and which facts you needed and did not find in the packet.

## A9. Directions raised inside the project (read after drafting Q1–Q6)

None of these has been run. The order carries no ranking, and inclusion is not endorsement; the owner has not chosen among them.

- **A. Response magnitude and the hindsight headroom.** For any action, the improvement in J cannot exceed the mean distance between the action's Top-1 output and the native Top-1 output, so a scene's hindsight headroom is bounded by the largest displacement any action produces in that scene; this bound needs no label. To first order the improvement is the projection g of B5. The direction: relate the per-scene hindsight headroom to label-free properties of the set of displacements the model produces (the response table of A5), within each model and across models, and ask how much of H̄ and of its difference between models is accounted for by the size of the model's response.
- **B. Cross-architecture transfer of hindsight winners.** For models that see the same scenes with the same slot lists, apply the action that wins in hindsight under one architecture to another architecture and measure the share of the gain that remains, next to the within-architecture cross-seed T. Premise not verified: that the action keys of different models refer to the same physical agents.
- **C. Within-model stratification of W2.** At NDPNet and MTR, where per-scene decision scalars are kept, stratify per-scene W2 by the magnitude of N6's decision score or of the predicted residual, as a within-model test of the account in B2 §5. Not available for the three cells already read.
- **D. Nested envelopes as comparators.** Replace the single registered correction by the arm chosen per fold, out of fold, among the ten corrections that share the prior; treat the selection side in the same way; report the contrast of the two envelopes.
- **E. Dynamic-range table and stratified readings (H11).** Use the label-free range table to set strata of ego dynamics, then report W4 and W2 per stratum in every WOMD cell.
- **F. Noise-amplitude curves for the remaining models**, as done for AutoBot.
- **G. Other papers' selection rules inside our setting** as comparators, for example bottom-k deletion as in "Beyond Accuracy" or subset construction as in "Super Agents" (group-meeting suggestion of 2026-11-23).
- **H. A method of our own derived from the findings** (group-meeting suggestion; optional).
- **I. Non-ego prediction targets** (deferred since November).
- **J. Retraining with a larger agent budget** as a comparator (pending since November).

## A10. What Part B contains

- B1: one-page research logic (Chinese), 2026-12-22.
- B2: mainline board no. 5, after DenseTNT (Chinese), 2026-12-22.
- B3: mainline board no. 4, five models and eight cells (Chinese), 2026-12-22. Its statements on which cells are read are superseded by A4.
- B4: internal supplement with the DenseTNT S6 reading and the DenseTNT row of the candidate-range table (Chinese), 2026-12-23.
- B5: projection–sign confirmatory addendum v0.10 (definitions and registered readings).
- B6: WOMD analysis contract R3, frozen (governs the DenseTNT and NDPNet WOMD analyses; arms, estimands, reading classes).
- B7: check record on N6's robustness figures and the definition of the 18 context columns of F0 (Chinese), 2026-12-23.
- B8: snapshot of the hypothesis ledger, 2026-12-25: usage rules, overview, hypotheses H1–H10 with dated write-backs, and dated entries of 2026-12-20, 12-23 and 12-24 (Chinese).
- B9: the owner's account of the professor's feedback, 2026-12-23 (Chinese).
- B10: the owner's clarification of that feedback and his view on the contribution wording, 2026-12-24 (Chinese).
- B11: pooled bands of the candidate-range table for AutoBot and Wayformer (Chinese), 2026-12-23.

Not included: per-scene files, labels, the registration pages for MTR and NDPNet, the Wayformer and MTR replication plans, earlier boards no. 1–3, the paper-writing memo, the related-work survey and the novelty-search reports. Tell us if any of these would have changed your answer.
