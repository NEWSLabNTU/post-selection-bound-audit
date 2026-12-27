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

# Part B. Source documents in full

Each line is prefixed by its original line number. Server addresses, server paths and account names were replaced by [server address], [server path] and [account]; nothing else was changed.

## B1: T5/cl_mainline_logic_20261222/RESEARCH_LOGIC_ONEPAGE_20261222.md
sha256 of the original file: f3139a367526a0f8726a37db70f75bbbd25b87e27d1aba8b4ad115c5c4c3b515; 103 lines.

~~~~text
0001| # 课题逻辑一页：问题、假设、设计、证据、结论
0002| 
0003| Tier 1 - 若这条逻辑链有误，面谈汇报和后两个模型的读法会跟着错。可从所列原件重写。
0004| Action: none
0005| 
0006| 2026 年 12 月 22 日，台北。Claude 对话写给负责人，供 12 月 23 日与施教授面谈前自用。只整理已有裁定和已读结果，没有新读数，没有连服务器。含 DenseTNT 内部数值，同级保护。改善为正，单位 mm。〔[N01]〕
0007| 
0008| ## 1　课题是什么
0009| 
0010| 负责人定的核心命题：预测器固定、输入对象的数目固定时，看过真实未来再挑对象能把误差降下多少，这个事后上界在多大程度上代表决策时真正用得上的选择机会。〔[C01]〕
0011| 
0012| 为什么值得问。已有工作拿这种事后收益说明“挑对输入对象有潜力”。文献核查读了 13 篇轨迹预测论文，其中 4 篇报告了正的事后收益，该行是竖线分隔的表格行，两个数由我另用脚本核对。各领域合计 12 篇报告正收益的论文里，没有一篇对“从许多候选里取最大”做数值校正。如果上界主要来自“用未来去挑”，照着它去造选择器就是把方向看错了。〔[C02][C03]〕
0013| 
0014| ## 2　三个问题，各自的假设、检验和现状
0015| 
0016| 工作主线是 12 月 7 日负责人同意的一句话：事后挑输入得到的空间，主要来自用已实现的未来去挑；决策时拿得到的那部分，大体能被同样信息下对输出的一次修正取得。下表把它拆成三个可以各自被推翻的假设。〔[N02]〕
0017| 
0018| |问题|假设|用什么检验|什么观测会改变写法|已读四格的现状|
0019| |---|---|---|---|---|
0020| |一、事后上界有多少是这一幕的真实未来所特有的|上界不小，但把本窗误差换成别的窗的误差再挑一次，仍留下大半|供体安慰剂比。另有删除效应符号的投影与符号分析，登记站点|新格的供体比明显离开已见范围|上界占原生误差 7.3% 到 20.2%，供体比 .732 到 .791，四格同向。AutoBot WOMD 登记站点 L 为 0.893，达到 0.80 线〔[C04][C18][C05][C19][C06][C07]〕|
0021| |二、决策时不换对象，对输出做一次修正能拿到多少|同一先验下的一次修正优于校准|W4，即 N6 相对校准，主终点|任一新格 W4 的带跨零|四格下端都高于零。点值相差很大：0.588、15.406、12.100、2.530〔[C08][C20][C21][C22][C12]〕|
0022| |三、真去换对象，比这一次修正还多多少|增量小，低于原生误差的 1%|W2，即 S 相对 N6，关键次要终点。两臂同先验、同折|任一新格 W2 的上端达到本格参照|三个 WOMD 模型一正、一未定、一负，上端都低于各自参照。nuPlan 留出为正，点值 3.794 高于参照 3.185，带跨参照〔[C09][C23][C24][C25][C10][C26][C13]〕|
0023| 
0024| 第三问的另一条证据：第一轮学出来的选择器在 AutoBot nuPlan 留出上，四个终点的三系统均值为 −0.271、−0.236、−0.095、−0.134，零在带内。〔[C11]〕
0025| 
0026| ## 3　实验设计的共同部分
0027| 
0028| - 5 个模型、2 个数据集、共 8 格，每个模型 3 颗种子。AutoBot、Wayformer、MTR 两个数据集都做，DenseTNT 与 NDPNet 只做 WOMD。〔[C14][N03]〕
0029| - 每个模型内部，各臂共用同一份特征、同一份预测残差、同一套折分。所以 W2 比的是“把同一个先验用来换对象”和“把它直接加到输出上”。
0030| - 终点和读法在读真值之前登记，每颗种子的评估真值只读一次。
0031| - 对照有四类：供体安慰剂、等搜索次数的噪声扰动、次序对照、植入信号的正控。
0032| 
0033| ## 4　现在能下的结论
0034| 
0035| 已读 4 格，涉及 3 个模型。
0036| 
0037| 1. 事后上界不小，但大半不依赖这一幕的真实未来。它本身不能当作选择有价值的证据。
0038| 2. 不换对象，同样信息下的一次修正在四格都有正收益。它是任何选择方法都应当先比过的基线。
0039| 3. 换对象相对这一次修正的增量没有稳定方向。Wayformer 为正，AutoBot 在 WOMD 未定、在 nuPlan 留出为正，DenseTNT 为负。
0040| 
0041| 不能说的：五个模型的普遍规律；直接修正总是更好；上界是假的；其他误差指标也如此。留出集上换成 minADE@6，N6 相对校准的三系统点值是 −2.071，所以主结果目前只限三秒首选轨迹的平均位移误差。〔[C15]〕
0042| 
0043| 论文的两条贡献按 12 月 7 日的裁定：一是诊断，用安慰剂未来校准事后上界，加上 D ≤ g 这条界；二是把一次修正立为同信息基线。〔[N02]〕
0044| 
0045| ## 5　剩下两个模型回答什么
0046| 
0047| MTR 和 NDPNet 不带来新问题，只回答上表三行在第四、第五个模型上是否重复。结果怎样落到论文句子上，现在就写定。
0048| 
0049| |读数|若如此，论文写|若不然，论文写|
0050| |---|---|---|
0051| |供体比|仍在已见范围：五个模型上事后上界大半不特定于真实未来|按模型报告，主句只覆盖支持它的格|
0052| |W4|下端高于零：一次修正在五个模型上都是有效基线|方向句只限已支持的格，反例单列〔[C16]〕|
0053| |W2|上端低于本格参照：已测 WOMD 模型的额外增量都低于 1%|撤下“都低于”的全称句，按模型报告〔[C13]〕|
0054| |W2 的符号|现在是一正、一未定、一负。再来两个，决定正文写“方向随模型而变”还是“个别模型例外”|同左|
0055| 
0056| 所以这两套检查点的用处是确定的：它们决定摘要里能不能写“五个模型”。首读前要做的只有一件，把上表用到的字段在同一次读取里导出齐。
0057| 
0058| ## 6　要如实告诉施教授的弱点
0059| 
0060| - DenseTNT 的原生误差约 502.8，另两个模型是 270.2 和 378.9。它与公开成绩的比对没有查到。它的正控是按单次例外接受的。负的 W2 出在这一格，审稿人会先问这个。〔[C17]〕
0061| - nuPlan 留出目前只有 AutoBot 一格。
0062| - 主结果限于一个误差指标。
0063| - MTR 的 nuPlan 两颗种子还在训练。
0064| 
0065| ## 7　面谈时的顺序建议
0066| 
0067| 1. 一句话课题，加第 1 节的理由。
0068| 2. 第 2 节的三问表。第三问那一行要明说是“换对象对一次修正，谁更好”的直接对比，12 月 7 日组会上这一行没有被认出来。〔[N02]〕
0069| 3. 第 4 节三条结论和两条贡献。
0070| 4. 第 6 节的弱点，以及剩下两个模型何时读完。
0071| 5. 请他定的事：投稿目标与时间，五个模型读完之前是否先动笔，署名。
0072| 
0073| ```claims
0074| C01 | line | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | 47 | contains "在固定输入对象预算下，轨迹预测的事后最优对象选择上界"
0075| C02 | line | T5\cl473_lit_oracle_headroom_usage\REPORT_CL473.md | 15 | contains "Motion"
0076| C03 | line | T5\cl473_lit_oracle_headroom_usage\REPORT_CL473.md | 78 | contains "Zero of the 12 positive input-selection papers correct the gain numerically"
0077| C04 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 75 | contains "7.3%"
0078| C18 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 75 | contains "20.2%"
0079| C05 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 76 | contains ".732"
0080| C19 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 76 | contains ".791"
0081| C06 | line | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 95 | contains "0.8929839434706445"
0082| C07 | line | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 1308 | contains "L>=0.80"
0083| C08 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "0.588 [0.203, 0.962]"
0084| C20 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "15.406 [13.006, 17.788]"
0085| C21 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "12.100 [10.467, 13.758]"
0086| C22 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "2.530 [0.396, 4.664]"
0087| C09 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "1.445 [0.828, 2.086]"
0088| C23 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "1.209 [−0.574, 3.071]"
0089| C24 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "−3.739 [−5.182, −2.301]"
0090| C25 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "3.794 [1.981, 5.608]"
0091| C10 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 34 | contains "3.185"
0092| C26 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 34 | contains "5.028"
0093| C11 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 38 | contains "−0.271、−0.236、−0.095、−0.134，零在两条带内"
0094| C12 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09
0095| C13 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 17 | contains "任一上端 ≥ Δ 即撤下全称句"
0096| C14 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 22 | contains "5 模型、8 格中"
0097| C15 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 64 | contains "minADE@6 为 −2.071"
0098| C16 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 16 | contains "任一新格 W4 带跨零，方向句限于已支持的格"
0099| C17 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 90 | contains "它的原生误差约 502.8，另两个模型是 270.2 和 378.9"
0100| N01 | nocode | 日期与用途是本对话的说明，面谈时间出自负责人 12 月 22 日的话
0101| N02 | nocode | 出自写作备忘 8.21 与记忆文件里负责人 12 月 7 日的原话和组会记录，本机没有另存原件
0102| N03 | nocode | 各模型做哪些数据集按总表（五）第 2 节的八格表转述
0103| ```
~~~~

## B2: T5/cl_mainline_board_dense_20261222/MAINLINE_BOARD_DENSE_20261222.md
sha256 of the original file: 7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09; 173 lines.

~~~~text
0001| # 论文主线总表（五）　加入 DenseTNT 之后
0002| 
0003| Tier 1 - 若读法有误，会把一个模型的结果写成普遍规律。可从所列汇总原件重算恢复。
0004| Action: none
0005| 
0006| 2026 年 12 月 22 日，台北。Claude 对话接续「主线总表（二）」写成，负责人内部研究稿。接[总表（四）](../cl_mainline_five_models_20261222/MAINLINE_BOARD_FIVE_20261222.md)，旧版不动。DenseTNT 数值只用负责人批准给本总表的汇总副本，本稿与该副本同级保护，不外发。没有连服务器，没有读标签、逐窗文件或私表。改善为正，单位 mm。方括号里 C 加编号指文末原件。〔[C01][C02][C10]〕
0007| 
0008| ## 1　结论
0009| 
0010| 1. **换对象相对直接修正的优势不能跨架构推广。** W2（S 减 N6）在 Wayformer WOMD 为 +1.445，AutoBot WOMD 为 +1.209 且带含零，AutoBot nuPlan 留出为 +3.794，DenseTNT WOMD 为 **−3.739 [−5.182, −2.301]**，三颗都为负。〔[C03][C04]〕
0011| 2. **在 DenseTNT 上，S 的合并点值低于全部十条同先验直接修正。** 在 AutoBot 和 Wayformer 的 WOMD 表上，它高于全部十条。所以这次变号不取决于恰好选了 N6 作对照。〔[C03]，§3〕
0012| 3. **一个普通的线性残差修正，超过了整张单换菜单的事后最好。** DenseTNT 上，校准加 C(F0) 比原生改善 52.335，而看过未来再选换谁，平均只改善 36.660。三颗点值同向。另两个模型没有这个现象。〔[C03]，§5〕
0013| 4. **四格里重复出现的是另一件事。** 把本窗误差换成别的窗的误差再重新择优，仍能得到真实事后空间的 73% 到 79%。WOMD 三个模型的赢家动作搬到另一颗种子后，平均留下 11% 到 41%。〔[C03][C05][C06]〕
0014| 5. **论文重心随之调整。** 主张放在“事后空间不能当作选择价值的证据”，“换对象胜过直接修正”改为按架构报告的结果。这支持审计论文，不支持把 S 当方法来推。
0015| 
0016| ## 2　八格现状
0017| 
0018| |模型|WOMD|nuPlan|
0019| |---|---|---|
0020| |AutoBot|已读。W2 方向未定，上端低于参照|留出已读并关闭。W2 为正，两种带都跨参照|
0021| |Wayformer|已读。W2 为正，上端低于参照|留出未读。登记已封口，历史张量尚未送到 142|
0022| |DenseTNT|**已读。W2 整带为负**|不在八格内|
0023| |NDPNet|未读。S5 正控 12 月 22 日 14:17 停止，没有完整桶|不在八格内|
0024| |MTR|未读。08 证书在 139 生产中，17:00 时 4,029 / 5,858 窗|未读。开发阶段|
0025| 
0026| 〔[C03][C04][C07][C08]〕
0027| 
0028| ## 3　主表
0029| 
0030| $C$ 是折外校准，N6 是预定的直接修正，S 是单换策略。WOMD 为 95% 配对带，nuPlan 为 98.75% 日带 / 聚类带。区间向外保留三位。〔[C03][C04]〕
0031| 
0032| |比较|Wayformer WOMD|AutoBot WOMD|DenseTNT WOMD|AutoBot nuPlan 留出|
0033| |---|---:|---:|---:|---:|
0034| |本格参照 $\Delta$|2.702|3.789|5.028|3.185|
0035| |B，C 比原生|2.088|6.536|3.391 [2.706, 4.089]|14.264|
0036| |**W4**，N6 比 C|0.588 [0.203, 0.962]|15.406 [13.006, 17.788]|**12.100 [10.467, 13.758]**|2.530 [0.396, 4.664] / [0.738, 4.322]|
0037| |**W2**，S 比 N6|1.445 [0.828, 2.086]|1.209 [−0.574, 3.071]|**−3.739 [−5.182, −2.301]**|3.794 [1.981, 5.608] / [1.755, 5.834]|
0038| |W1，S 比 C|2.033 [1.245, 2.831]|16.615 [14.385, 18.889]|8.361 [6.966, 9.794]|6.324 [3.972, 8.676] / [3.286, 9.361]|
0039| |$D_A$，S 出手窗内|带缺，界 [−0.366, 3.051]|1.141|−3.492，无带|3.465|
0040| 
0041| DenseTNT 逐颗（06 / 07 / 08）：W4 为 12.492 / 11.731 / 12.078，W2 为 −3.645 / −4.405 / −3.167，W1 为 8.847 / 7.326 / 8.911。登记判级 W4、W1 为甲类（A），W2 为丁类（D）。N6 在 S 关门窗里净赚 0.247，所以负差几乎全部来自两条策略都有机会动手的窗。S 在 95.16% 的可换窗出手，此时“关门处理”已经说明不了多少事。〔[C03]〕
0042| 
0043| ### 同一份先验，十一种用法
0044| 
0045| 下表全部相对 $C$，三个模型用同一批场景和同一折分规则。每个模型内部，各臂共用同一份特征和预测残差。S 只能从本窗换对象造成的位移里挑一个。C(F0) 直接加上预测残差，CG(F0) 再加一道门。N1 至 N5 限制步长，N6 是定长修正，M1 沿预测残差完整方向走 N6 的步长。〔[C03][C09]〕
0046| 
0047| |臂|Wayformer|AutoBot|DenseTNT|
0048| |---|---:|---:|---:|
0049| |**S**|**2.033 [1.245, 2.831]**|**16.615 [14.385, 18.889]**|**8.361 [6.966, 9.794]**|
0050| |CG(F0)|1.050 [0.575, 1.519]|14.305 [11.119, 17.249]|52.753 [43.805, 62.428]|
0051| |C(F0)|0.916 [0.612, 1.219]|8.846 [6.924, 10.760]|48.944 [39.881, 58.703]|
0052| |M1|0.786 [0.416, 1.149]|15.926 [13.540, 18.282]|12.936 [11.261, 14.631]|
0053| |N6|0.588 [0.203, 0.962]|15.406 [13.006, 17.788]|12.100 [10.467, 13.758]|
0054| |N6-1se|0.464 [0.158, 0.763]|14.889 [12.726, 17.025]|11.525 [9.990, 13.099]|
0055| |N5|0.875 [0.466, 1.276]|9.437 [8.221, 10.631]|11.030 [9.978, 12.064]|
0056| |N1|0.890 [0.462, 1.309]|9.687 [8.451, 10.906]|9.920 [8.886, 10.950]|
0057| |N2|0.893 [0.465, 1.310]|9.690 [8.454, 10.909]|9.920 [8.886, 10.950]|
0058| |N3|0.883 [0.457, 1.298]|9.623 [8.390, 10.835]|9.888 [8.853, 10.916]|
0059| |N4|0.876 [0.449, 1.293]|9.675 [8.432, 10.900]|9.806 [8.772, 10.832]|
0060| |高于 S 的直接修正|0 / 10|0 / 10|**10 / 10**|
0061| |S 减最高的直接修正|+0.983|+0.689|**−44.392**|
0062| |换成别窗位移的 S-donor|0.533|9.943|5.735|
0063| 
0064| 名次按合并点值。DenseTNT 的 06、07 两颗也是十条全高于 S，08 有六条高于 S。S 减 C(F0) 用两条原带端点相减得 [−51.737, −30.087]，两带同时覆盖时才成立，不是配对带。〔[C03]〕
0065| 
0066| ![三个 WOMD 模型的 W2 与 DenseTNT 各臂](evidence.png)
0067| 
0068| **图 1**　原会话已画好的图，左为各格 W2，右为 DenseTNT 各输出相对校准的改善。我按副本核过图上数值，未重画。〔[C03][C11]〕
0069| 
0070| ## 4　四格里稳定的部分
0071| 
0072| |量|Wayformer WOMD|AutoBot WOMD|DenseTNT WOMD|AutoBot nuPlan 留出|
0073| |---|---:|---:|---:|---:|
0074| |事后单换空间 $\bar H$|44.172|75.106|36.660|64.377|
0075| |$\bar H$ 占原生误差|16.3%|19.8%|7.3%|20.2%|
0076| |供体比，换掉误差后重选|.732|.791|**.788 [.761, .817]**|.771|
0077| |赢家搬到另一颗后留下的比例 $T$|.108|.414|**.167**|留出未见同量|
0078| |S 比 C 的改善 / $\bar H$|4.6%|22.1%|22.8%|9.8%|
0079| 
0080| DenseTNT 三颗供体比为 .786 / .794 / .785。六个搬运方向在 .122 到 .180 之间，原 95% 带都高于零。两颗选中同一动作的窗只占可换窗的 3.8% 到 4.9%。供体比是“对别人的误差重新挑一次能赚多少”，不能读成虚假比例。$T$ 固定的是看过未来才选出的动作，也不是部署表现。末行是两个均值之比，不是逐窗兑现率。〔[C03][C04][C05][C06]〕
0081| 
0082| ## 5　DenseTNT 为什么反过来
0083| 
0084| **已确定的。** S 与 C(F0) 用同一份预测残差。N2 和 CG(F0) 走同一方向、都按预测幅度设门，主要差别是 N2 把每窗修正截到选定步长，步长网格最大 150。放开这一限制，DenseTNT 多改善 42.833，AutoBot 多 4.615，Wayformer 多 0.157。DenseTNT 三颗的 N1 与 N2 数值完全相同，说明 N2 出手的窗里，预测幅度都不小于选定步长。〔[C03][C09]〕
0085| 
0086| **我的解释，待检验。** 预测残差弱时，只准从换对象的位移里挑，等于给修正加了约束，S 略占便宜。预测残差强时，同一约束成了代价。用 C(F0) 改善占原生误差的比例表示强弱，Wayformer 0.34%、AutoBot 2.33%、DenseTNT 9.73%，而 S / C(F0) 依次为 2.219、1.878、0.171。只有三个点，看过结果才想到，不能当规律写。〔[C03]〕
0087| 
0088| **另外两种解释还没排除。**
0089| 
0090| - DenseTNT 本身三秒内的首选轨迹较差。它的原生误差约 502.8，另两个模型是 270.2 和 378.9。线性修正可能只是在补这个底座的缺陷。我没有查到它在 WOMD 上与公开成绩的比对。论文正文要写明这一条。〔[C03]〕
0091| - 收益可能集中在少数大误差窗。汇总副本没有分位或集中度，现在答不了。
0092| 
0093| 相近场景若落进不同折，会让线性修正显得更好。但三个模型的场景和折分规则相同，Wayformer 的 C(F0) 只有 0.916，所以这不像是 DenseTNT 独大的主因。〔[C03]，推断〕
0094| 
0095| **与事后空间比较的边界。** 校准加 C(F0) 减 $\bar H$，三颗为 34.373 / 4.722 / 7.929，合并 15.675。去掉校准那部分仍为 30.964 / 3.173 / 2.714，合并 12.284。用边际带端点保守相减，下端分别为 3.069 和 0.362，但没有计入原生误差自身的波动，也不是配对带。可以写“点值三颗一致超过”，暂不能写显著。〔[C03]〕
0096| 
0097| ## 6　对论文怎么写
0098| 
0099| **摘要主句（建议）。**
0100| 
0101| > Across three architectures on WOMD and one on held-out nuPlan, choosing the best single-agent swap in hindsight lowers the error by 7–20%, yet re-optimising against another scene's error yields 73–79% as much. A decision-time swap policy improves on the calibrated prediction in all four cells, but its advantage over a direct correction that uses the same prior changes sign with the architecture.
0102| 
0103| |可以写|不能写|
0104| |---|---|
0105| |四格 W4 与 W1 的下端都高于零|直接修正总是更好，或换对象总是更好|
0106| |W2 在三个 WOMD 模型上是一正、一未定、一负，上端都低于各自参照|DenseTNT 证明换对象无效。S 比 C 仍改善 8.361|
0107| |一个模型上，普通线性修正的平均改善超过事后单换空间|普通修正普遍超过事后空间。另两个模型只有 2.1% 和 11.8%|
0108| |四格供体比在 .73 到 .79|事后空间有四分之三是假的|
0109| |DenseTNT 的 S 出手窗份额和 N6 收益份额都接近全部|用 DenseTNT 支持“两条策略集中在相似场景”。它几乎每窗都出手，这一格没有辨识力|
0110| 
0111| **从旧版撤下。** 总表（四）里“S 出手窗集中了 N6 的收益和损失”作为跨模型发现，降为 AutoBot 与 Wayformer 的描述。DenseTNT 虽仍同向（97.83% 与 97.48% 对 95.16%），差距主要由出手率接近满额决定。摘要里“Wayformer 为正、AutoBot 未定”改为上面的三种方向。〔[C03][C04]〕
0112| 
0113| **主图建议。** 每个模型一列，十一种用法加 $\bar H$，纵轴用占原生误差的百分比。读者一眼能看到 S 从第一变成最后，以及 DenseTNT 的线性修正越过 $\bar H$。
0114| 
0115| **K6 例外照实披露。** DenseTNT 正控按负责人单次例外接受，未认证。P1 主视图没有恢复，24 个锚格超出经验残差范围，49 项标志保留。因此它的小效应不能说成“检出不到所以没有”。这次的 W2 是整带为负，不靠检出下限立论。〔[C12]〕
0116| 
0117| ## 7　读前预测的结算
0118| 
0119| |事件|当时给发生区间的概率|实际|
0120| |---|---:|---|
0121| |W4 点值达到参照|.32|发生|
0122| |W2 点值不大于零|.30|发生|
0123| |$T$ 小于 .30|.29|发生，.167|
0124| |供体比在 [.50, .80)|.49|发生，.788|
0125| |B−W3 在 ($-\Delta$, 0)|.51|发生，−0.207|
0126| |W2 上端低于参照|.57|发生|
0127| |$D_A$ 大于零|.75，后记 .70|没有发生，−3.492 [C03]|
0128| 
0129| W4、W2、$T$ 三项发生的都不是我们当时最看好的那一类，平方差之和为 0.745、0.841、0.817，都差于三类均分时的 0.667。我们事先低估了 DenseTNT 反向的可能。〔[C03][C13]〕
0130| 
0131| ## 8　下一格应当检验什么
0132| 
0133| **先写下判断，再读数。** 记 $\kappa$ 为 C(F0) 改善占原生误差的比例。取 AutoBot 与 DenseTNT 两值的几何中点 4.8% 为界。
0134| 
0135| |对 NDPNet、MTR 的 WOMD 首读|主观概率|
0136| |---|---:|
0137| |$\kappa$ 低于 4.8% 的模型 W2 点值为正，高于的为负，单个模型说中|.75|
0138| |NDPNet 的 $\kappa$ 高于 4.8%|.40|
0139| |MTR 的 $\kappa$ 高于 4.8%|.15|
0140| |两个模型的 S−CG(F0) 都与 W2 同号|.75|
0141| |两个模型的供体比都在 .70 到 .82|.80|
0142| |两个模型的 $T$ 都低于 .30|.60|
0143| 
0144| 若某格 $\kappa$ 高于界而 W2 为正，§5 的解释撤下。
0145| 
0146| **首读前必须带上的两样。**
0147| 
0148| 1. DenseTNT 的关键事实全部来自事后另批的四组汇总，原八列主表看不到。NDPNet 与 MTR 的首读应当把同样四组与主表同次导出，不要再走一轮单独授权。〔[C14]〕
0149| 2. 对 C(F0) 与 CG(F0) 各加两个数：预测幅度大于 150 的窗贡献了多少改善，这些窗占多少。再报 S 出手窗里实际位移与预测残差的平均幅度。拟合结束时这些量还在内存里，现有交付不保存它们。它们直接区分“步长受限”和“底座缺陷集中在少数窗”。〔[C09]〕
0150| 
0151| **DenseTNT 可以补一次汇总计算。** 每颗的场景行里留有全部臂的数值和各动作误差，原件在 241。不接标签就能给出 C(F0) 减 $\bar H$ 的配对带，以及各臂收益在误差十分位上的分布。需要负责人另批，并指定保管人。〔[C15]〕
0152| 
0153| ## 9　核对记录
0154| 
0155| DenseTNT 部分由我用独立脚本从副本重算，与原会话的 262 项核对一致。AutoBot 与 Wayformer 各臂取自原读数件。旧格数值沿总表（四）的来源。脚本 [takeover_check.py](takeover_check.py)，输出 [TAKEOVER_CHECK.txt](TAKEOVER_CHECK.txt)。“未查到”的有一项，即 DenseTNT 与公开成绩的比对，找过台账导出、总表（二）（三）（四）。〔[C03][C11]〕
0156| 
0157| ```claims
0158| C01 | sha | T5\cl_mainline_operations_20261222\dense_board_ii_20261222\DENSE_WOMD_SCIENCE.json | 1754e1062ab38d88ee5ecc8231d4048ce2d3c958fe20106612a0157b9df1fabe
0159| C02 | sha | T5\cl_mainline_operations_20261222\DENSE_BOARD_II_COPY_20261222_r2.md | a30b25349d6c7a07f35e569607df219ff5a3d3b365630a8cff9049c42f8572c5
0160| C03 | sha | T5\cl_mainline_board_dense_20261222\TAKEOVER_CHECK.txt | 624cd74af273c1192ee701ee43703e626853e8defa5de018de24a61129b6e82b
0161| C04 | sha | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | ec37a098b63bba966155e8faaff7a3acd3b69ac9d202f85445633ec15407e7d4
0162| C05 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 107 | contains ".732\|44.172\|.108"
0163| C06 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 219 | contains "② 替换 / 六路为 .771 / .840"
0164| C07 | sha | T5\cl_mainline_operations_20261222\MEETING_EIGHT_UPDATE_S5_STOP_20261222.md | 0dc7724069b041290ad64750f75b242fb7f48c4fc3ef3106bd9df0cf0d34a446
0165| C08 | line | T5\cl1329_keyan11\status\link139\k11d002_139.out | 4 | contains "COUNT certificate 4029 2201550"
0166| C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
0167| C10 | sha | T5\cl_mainline_board_dense_20261222\takeover_check.py | 1f3cfe2dc780200a47b8b513ba68b32ad7513ed1b3058a0e5028a8e68f6551bb
0168| C11 | sha | T5\cl_mainline_board_dense_20261222\REVIEW.txt | dfc373ea50c0421697143503dce0f3c30aeee4fa0d0672d3f414fa4917dc8038
0169| C12 | sha | T5\cl1330_keyan10\t1\ACCEPTED_K6_r4.json | bcee27517d1e40b264c9abc217351677093d6e346d11a3d96805a28cbec2e35a
0170| C13 | line | T5\cl_mainline_board_20261221\MAINLINE_BOARD_20261221.md | 339 | contains "W2 点"
0171| C14 | sha | T5\cl_mainline_operations_20261222\DENSE_SUPPLEMENT_SCOPE_20261222_r3.md | 56752c07dbf8e4dffceaf275bed3b4d1428b16cd07aba2c15033c64820250b0b
0172| C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 309 | contains "action_ade"
0173| ```
~~~~

## B3: T5/cl_mainline_five_models_20261222/MAINLINE_BOARD_FIVE_20261222.md
sha256 of the original file: ec37a098b63bba966155e8faaff7a3acd3b69ac9d202f85445633ec15407e7d4; 388 lines.

~~~~text
0001| # 论文主线总表（四）　五个模型中，换对象比直接修正多改善多少？
0002| 
0003| Tier 1 - 混淆策略对照、补位与叠加会误写论文主张，可从签署原件、获准汇总及本地复算恢复。  
0004| Action: none
0005| 
0006| 2026 年 12 月 22 日，台北。负责人内部研究稿。接[总表（三）](../cl_mainline_board_20261222/MAINLINE_BOARD_20261222.md)与[共同窗补记](../cl_mainline_common_support_20261222/COMMON_SUPPORT_20261222.md)。本版重排论文主次，修订摘要和读数口径，保留原文件与预测。方括号内 C 加编号表示原件，随后数字为原件行号，文末列本机 T5 相对路径与摘要。下文“原报”指获准汇总，“复算”不新增真实读数，“推断”均与结果分列。本轮只在本目录新建总表、复算与核对记录，供负责人审稿，无外部调用费用。〔[C265] 1–24，[C279] 1–17〕
0007| 
0008| ## 1　先回答五模型共同的问题
0009| 
0010| **建议摘要主句。** 在固定预测器和输入槽位的条件下，我们比较从同一校准输出出发的两条策略。一条用已有预测直接修正轨迹，另一条对候选对象做替换前向并选择动作。在已有正式主表的两个 WOMD 模型上，直接修正均提高了精度。替换策略相对直接修正的增量，Wayformer 为正，AutoBot 方向未定。两格 W2 原配对带上端都低于各自原生误差的 1%。AutoBot 在 nuPlan 留出录制上的增量为正，点值高于开发集参照，两种带都跨过参照。**效果能否跨架构、跨域重现，取决于余下五格。**〔[C09] 62–80，[C31] 43–46、56–61，[C47] 199–201、320–325，[C734] 27–38〕
0011| 
0012| **新发现，事后描述。** 在有替换候选的窗口中，S 出手窗同时集中了 N6 的正收益和损失。两个模型、三个已读格的九颗拟合全部如此。落在这些窗口的两类金额份额都高于 S 的出手份额，最小可保证差距为 **9.81 个百分点**，出现在 Wayformer 07。这支持两条策略都把较大误差改变量集中在相似场景上。它没有告诉我们两条策略在这些场景谁更好，也没有证明 S 能预知 N6 的失败。〔复算，§4，[C736] 2–17〕
0013| 
0014| **撤回和保留。** 我此前写“在 N6 之上再改善 3.794 mm”，读者容易理解成串联。现在统一为“从共同校准出发，S 比 N6 多改善 3.794 mm”。保留登记 W2，在它旁边列 S 优先时的替换贡献 $D_A$。旧讨论的 2.313、过半线、等贡献线和旧合成图第三行退出论文及机制讨论。它们留在审计记录。旧台账 H10 的问题沿冻结定义解释，本轮不改台账。〔[C53] 10，[C731] 23、283–285，[C31] 57，[C265] 10、82，[C279] 39–49、90–100〕
0015| 
0016| ### 五模型八格，观察结果与下一项判别
0017| 
0018| |模型|WOMD，同域重拟合|nuPlan，开发冻结后留出|最可能改变论文的观测|
0019| |---|---|---|---|
0020| |**Wayformer**|W2 +1.445，正且上端低于参照。三颗都多赚也多亏。改沿预测残差完整方向再改善 0.198|三次开发拟合已锁。留出可分开检验原门、同窗均匀替换、W2|若同窗排序仍强而 W2 缩小，论文须分开写排序信息与相对强基线的增量。〔[C734] 7–10、31–33，[C425] 1–24，[C305] 7–21，[C28] 155–173〕|
0021| |**MTR**|主账与单动作证书成对，先看共同支持上的判读是否随计算条件改变|独立签署 A，保留同窗和难度门对照。06、07 训练终态已到，08 有 16 轮双份回执|两个域都覆盖同一架构。若批次改变 0 或参照的判读，先报告数值敏感性。若两域结果不同，缩小跨域结论。〔[C47] 122–124、156–169、199–201、261–269，[C180] 5–18，[C273] 5–8，[C329] 62、113、137–139〕|
0022| |**DenseTNT**|K6 按单次例外接受。T1 见 06、07 闭合，08 已预约，未收正式主表|不在八格内|下一个最直接的 W2 检验。上端触及参照就撤下全部已读 WOMD 格上端均低的概括。正控限制随结果披露。〔[C263] 1，[C323] 1，[C1197] 8〕|
0023| |**NDPNet**|自身 S5 正控在做。拟有主表和门内外补表，尚无正式 W2|不在八格内|同为 F0-29，却有近远段联合精修。若净优势由多赚同时多亏构成，会与 Wayformer 同向，不能把少亏写成一般机制。〔[C37] 10–31，[C1652] 183–185，[C281] 9–12〕|
0024| |**AutoBot**|W2 +1.209，带含零。点值主要来自少亏。已有门内外与多换结果|W2 +3.794，S 优先改用策略相对 N6 为 +3.465。W2 正，量级未定|同一架构已提供域内差异和反例。留出保持关闭，停止细化单颗阈值。〔[C734] 6、14–23、27–38，[C265] 243–255〕|
0025| 
0026| 五模型是研究范围。当前正式主表覆盖两种模型，八格中三格有结果。WOMD 同一场景跨模型、同一模型跨种子都可能相关。不能用一条带跨零而另一条不跨零，宣称两架构的差异显著。〔[C280] 6–21，[C732] 106–113，[C31] 60，[C265] 42〕
0027| 
0028| ## 2　主表按比较对象分行
0029| 
0030| $J$ 为三秒首选轨迹 ADE，单位 mm。正改善表示误差下降。$S_0$ 是原生输出，$C$ 是共同校准，$N$ 指 N6，$S$ 指单换策略。$X=J(C)-J(S)$，$Y=J(C)-J(N)$。$A,F$ 分别是 S 和 N6 的实际出手指示。$E$ 始终保留登记全体分母。WOMD 逐场景配对，nuPlan 逐窗、录制、车日依次等权。三颗等权。同一先验信息不保证拟合值、步长、门或执行成本相同。〔[C09] 19–25、62–80，[C10] 141–156、190–198，[C31] 43–46、56–61，[C732] 343–349〕
0031| 
0032| ### 2.1　原报和复算
0033| 
0034| 点值用就近三位，区间端点用原精度向外保留三位。WOMD 先列各自原 95% 带。nuPlan 先列日带，再列车辆与日期双向聚类带，名义 98.75%，新增对比未经覆盖校验。代数界与置信区间分列。〔[C219] 1–33，[C12] 1，[C43] 524–589，[C199] 3，[C1192] 25、39–50，[C734] 27–38〕
0035| 
0036| |比较，单位 mm|Wayformer WOMD|AutoBot WOMD|AutoBot nuPlan 留出|
0037| |---|---:|---:|---:|
0038| |支持|5,858 场景 × 3|5,858 场景 × 3|4,817 窗、243 录制、243 车日 × 3|
0039| |各自操作性参照 $\Delta$|2.702|3.789|3.185|
0040| |B，C 相对原生|2.088|6.536|14.264|
0041| |W3，训练校准相对原生|2.564|6.821|不设|
0042| |B−W3|−0.476|−0.285|不设|
0043| |**W4 主比较**，N6 相对 C|0.588 [0.203, 0.962]|15.406 [13.006, 17.788]|2.530 [0.396, 4.664] / [0.738, 4.322]|
0044| |B+W4，N6 相对原生|2.675|21.942|16.794|
0045| |**W2 关键次要**，S 相对 N6|**1.445 [0.828, 2.086]**|**1.209 [−0.574, 3.071]**|**3.794 [1.981, 5.608] / [1.755, 5.834]**|
0046| |**$D_A$ 描述**，N6 默认，S 出手时改用 S，相对 N6|点值与带缺，代数界见下|**1.141 [−0.608, 2.953]**|**3.465 [1.700, 5.230] / [1.374, 5.556]**|
0047| |W1，S 相对 C|2.033 [1.245, 2.831]|16.615 [14.385, 18.889]|6.324 [3.972, 8.676] / [3.286, 9.361]|
0048| |B+W1，S 相对原生|4.121|23.151|20.588|
0049| 
0050| - AutoBot WOMD 的 AF 伴随带依次为 W4 [12.512, 18.209]、W2 [−0.986, 3.467]、W1 [13.876, 19.376]。$D_A$ 沿用原描述 95%，无对应 AF 带。nuPlan 的 $D_A$ 数值等于 v1.1 的 $C_x$，标明看过开发结果后设计，原定义给了带，策略解读属本轮解释，不与 $\Delta$ 比较。上版就近舍入的 $C_x$ 端点由本表替换。〔[C222] 31–46，[C81] 1，[C1192] 13、25、39–50，[C734] 28–38〕
0051| - Wayformer WOMD 可从原分解得 $W2-q\le D_A\le W2+c_a$，合并约 **[−0.366, 3.051]**，方向未知。08 单颗下界 +0.190，不能外推合并。原理是 S 弃权时，N6 的正收益全计入 $c_a$、损失全计入 $q$。〔[C671] 10–13，[C734] 7–10、24〕
0052| - 双基线会改变解释。把同一个 N6 输出改与训练校准比较，AutoBot WOMD 点差约 +15.121，Wayformer 仅 +0.111。W4/W1 在 AutoBot WOMD、Wayformer WOMD、AutoBot nuPlan 依次为 92.7%、28.9%、40.0%。这是两个有符号均值之比，不能解释成可加的贡献份额。〔[C1652] 18–28，[C734] 28、31、34〕
0053| 
0054| ### 2.2　直接修正本身的选择能改变剩余差额
0055| 
0056| M1 保留 N6 的出手窗和步长，改沿预测残差完整方向，按原规则处理零模长。CG 有自己的拟合和门。下表是原对照及同支持下的点值差。〔[C302] 21–26，[C425] 1–24，[C12] 1，[C734] 27–38〕
0057| 
0058| |量|Wayformer WOMD|AutoBot WOMD|AutoBot nuPlan 留出|
0059| |---|---:|---:|---:|
0060| |M1−N6|+0.198 [0.119, 0.279]|+0.520 [0.258, 0.780]|−0.126，两带含零|
0061| |S−M1 点值|+1.247|+0.689|+3.920|
0062| |S−CG 点值|+0.983|+2.309|未列|
0063| |把 W2 与 N6−M1 原带端点相加|[0.550, 1.967]|[−1.354, 2.812]|[1.676, 6.165] / [1.427, 6.413]|
0064| 
0065| **推断边界。** 最后一行是两个已报区间都覆盖时的算术投影。无 S−M1 的直接配对带。假设两条边际带各自有标称总覆盖，两个 95% 带同时覆盖的保守保证为 90%，两条 98.75% 为 97.5%，无需独立假设。没有据此新报显著性，也没有校正读后选择。Wayformer 取 N6−M1 的 98.75% 伴随带，投影仍为 [0.527, 1.991]。故其 S 相对 N6 的正差对这一指定方向对照有一定稳健性，不能写成胜过所有直接修正。〔[C407] 1，[C425] 18、23–24，[C733] 102–137，[C734] 29–37〕
0066| 
0067| 
0068| ## 3　互相替代、互补空窗、同窗叠加是三个实验
0069| 
0070| ### 3.1　可以从已收结果确定的策略
0071| 
0072| N6 从 C 沿速度层主轴按投影符号作定长修正，S 把换对象相对原生的位移加到 C。两者都可回退到 C。令 $U=A\setminus F$、$I=A\cap F$、$Z=F\setminus A$。下表前三行按原门在两条策略输出之间选择，未重估执行成本。〔[C10] 141–156、190–198，[C09] 62–72，[C31] 45–46、57〕
0073| 
0074| $$
0075| D=W2=E(X-Y),\quad D_A=E[1_A(X-Y)],\quad O=D_{\rm off}=-E[1_ZY],
0076| \qquad D=D_A+O.
0077| $$
0078| $$
0079| B_S=E[1_U X],\qquad D_I=E[1_I(X-Y)]=D_A-B_S.
0080| $$
0081| 
0082| |输出规则|相对 N6|相对单用 S|能回答什么|
0083| |---|---:|---:|---|
0084| |执行 S，按其原门回退|$D$|0|比较整套策略|
0085| |S 优先，A 上取 S，其他取 N6|$D_A$|$-O$|给 S 弃权窗补上 N6 是否值得|
0086| |N6 优先，F 上取 N6，其他取 S|$B_S$|$B_S-D$|给 N6 弃权窗补上 S 是否值得|
0087| |在同一窗把两条轨迹位移都加到 C|未测|未测|同窗叠加能否优于单用|
0088| 
0089| 两种优先顺序仅在 I 上不同，前者减后者恰为 $D_I$。优先 S 的组合严格胜过两条单独策略，当且仅当 $D_A>0$ 且 $O<0$。优先 N6 的组合若要同时赢，须 $B_S>\max(0,D)$。比较对象改变时再换判据。净贡献过半无须充当策略选择规则。〔推导，[C79] 16–30，[C734] 15–24〕
0090| 
0091| |AutoBot 合并点值|原 N6 对 C|原 S 对 C|S 优先组合对 C|组合相对 S|S 弃权处 N6 正收益 / 损失|同处绝对额|
0092| |---|---:|---:|---:|---:|---:|---:|
0093| |WOMD|15.406|16.615|16.547|−0.068|0.405 / 0.473|0.878|
0094| |nuPlan 留出|2.530|6.324|5.995|−0.329|1.287 / 1.616|2.903|
0095| 
0096| **局部结论。** 以这两组合并点值看，S 关门时一律让 N6 补位都没提高均值。nuPlan 的 0.329 占 W2 的 8.67%，来自这批窗上回退至 C 相对 N6 的净差。S 的门本身是策略的一部分，不能凭此把 0.329 剔出登记 W2，也不能说 S 已识别出 N6 会亏的窗。没有 $O$ 的直接带。〔[C18] 1，[C221] 3–10，[C734] 16–23〕
0097| 
0098| **反例。** AutoBot WOMD 06，S 优先相对 N6 为 +1.990，相对 S 也有 +0.022。07 相对 S 有 +0.045，相对 N6 却为 −0.025。08 相对 S 为 −0.270。故“让 N6 补位无益”只适用于所列合并点值。反向补位的 $B_S$ 当前没有实收量。07 的三条策略线所对应的零点、$D_A$、W2 推导正确，没必要围绕单颗继续做门槛研究。〔[C671] 2–13，[C734] 16–23〕
0099| 
0100| ### 3.2　把“相加”变成一个可被现有证据否定的问题
0101| 
0102| **事后压力测试。** 固定第一条策略的原出手窗和原输出。它弃权时，给第二条策略一个极有利的条件，允许看过未来才决定是否采用其原输出。问题是这样能否拿到两个单用改善的算术和 $W1+W4$。这个和是本轮提出的强参照，实际应用只要超过较好的单条策略就有价值。〔推导与复算，[C739] 8–22，[C740] 1–13〕
0103| 
0104| - 先 S。额外改善至多 $u=E[1_{\bar A}Y^+]$。知道关门处的正负额时这个上限可以由事后择优取到。缺明细时用 $c_a=E[(Y^+-X^+)_+]$ 作上界。于是 $u<W4$ 足以否定收齐两个单用改善。
0105| - 先 N6。额外改善至多 $E[1_{\bar F}X^+]\le p=E[(X^+-Y^+)_+]$，因为 N6 弃权时 $Y=0$。即使没有 $B_S$，只要 $p<W1$ 也能否定。$p$ 内还含有共同出手窗的部分，通常只是外部上界。〔[C10] 151–153、194–198，[C733] 39–54，[C739] 12–21〕
0106| 
0107| |合并描述，mm|单用改善之和|先 S 的最好补位后总改善上界|先 N6 的最好补位后总改善上界|能否靠固定优先顺序收齐|
0108| |---|---:|---:|---:|---|
0109| |AutoBot WOMD|32.021|17.020|31.464|两个顺序均排除|
0110| |Wayformer WOMD|2.620|3.638|5.118|两个顺序均未定|
0111| |AutoBot nuPlan 留出|8.854|7.611|12.114|先 S 排除，反向未定|
0112| 
0113| 上界向上保留三位，判定用未舍入值。AutoBot WOMD 最弱的一侧仍短 **0.55755 mm**。08 反向上界越过该颗参照，不能逐颗下同样结论。不过三颗各自的两种上界中，较大的均为先 N6 的上界，故即使允许各颗分别选顺序，合并仍至多 31.464。允许按窗改变优先顺序、覆盖先出手臂或重选动作时，本界不再约束它们。例如每窗事后在两条原策略间选优，改善是 $(W1+W4+E|X-Y|)/2$，三格约 43.225、6.928、22.641 mm，均超过两条单用改善之和。这不提供任何可部署的挑选方法。〔[C740] 2–13〕
0114| 
0115| **给下一格的判据。** DenseTNT 若能交齐原补表，先比较 $u_{\rm off}$ 与 W4、$p$ 与 W1，另列实际的 $-O$。一边回答理想补位的极限，一边回答照原门执行值不值得。若正控受限或量缺失，随行注明。原已签主次终点及其阈值不变。〔[C33] 7–14、65–73，[C1197] 8〕
0116| 
0117| ### 3.3　开发集做过分阶段选择，同窗相加仍未测
0118| 
0119| CL290 中的 T1 指 N6 加预存供体偏移库的规则，与 DenseTNT 首读阶段 T1 无关。T2 的本窗阶段生效时改用本窗动作，否则沿用 T1。a、b 模式在 N6 输出上加偏移，c 模式直接从 C 加。15 个外折所选的模式数为 9、1、5。本窗阶段实际生效率为 17.00%，10/15 不是叠加发生的窗口比例。〔[C284] 13、45–54、81，[C285] 88–123，[C734] 39〕
0120| 
0121| |AutoBot nuPlan 开发，名义日带|mm|解释|
0122| |---|---:|---|
0123| |T2−T1，原 E1|+1.36 [−0.03, 2.76]|允许本窗前向覆盖时的增量|
0124| |T1−N6，原 E2|+0.15 [−1.18, 1.49]|预存偏移库阶段的增量|
0125| |T2−N6，描述|+1.52 [−0.54, 3.57]|整套分阶段策略相对原 N6|
0126| |T2−S，描述|−0.98 [−3.25, 1.28]|未建立超过单用 S 的优势|
0127| 
0128| 即便两条单用策略的逐窗改善已知，叠加结果仍可能相反。一维轨迹每帧重复，参考位置 5、C 为 0、S 为 2。N6 在 1 或 9，单用均改善 1，S 改善 2。把两段位移相加，前者改善 3，后者反而损失 1。该例只说明从两个改善数不能还原轨迹几何。〔[C740] 14–16〕
0129| 
0130| 按报告原展示精度转列，不用舍入后的分项强行对齐总值。E1、E2 原判均丁。T2 没有进入此次留出。现阶段我会写“在 AutoBot 上，尚未观察到稳定的补位收益，同窗叠加的增量未确定”。若未来要测纯叠加，应固定同一门、同一偏移和同一基线，只改变是否保留 N6 位移，同时比较两条单用策略。此次不增臂。〔[C285] 32–45、64–71、94–98〕
0131| 
0132| ## 4　跨模型能检验的共同现象
0133| 
0134| ![九颗拟合中，S 的出手份额与这些窗承载的 N6 正收益、损失份额](support.png)
0135| 
0136| **图 1　复算。** 黑方块是非空菜单中 S 的出手份额或上界，圆点和菱形分别表示落在 S 出手窗中的 N6 正收益、损失总额份额或下界。三者分母不同。九行的后两项均严格超过首项。最紧的是 Wayformer 07，出手约 44.53%，正收益至少 65.26%，损失至少 54.34%。为统一展示，图中首列向上、后两列向下取一位小数。差距只指已评样本的算术关系。〔[C736] 2–17，[C737] 1–53，[C738]〕
0137| 
0138| ### 4.1　怎样在缺少 Wayformer 门内外补表时复核
0139| 
0140| 令 $R$ 指存在合法替换，$\pi=P(A)/P(R)$。令 $Y^+=\max(Y,0)$、$Y^-=\max(-Y,0)$。在不可替换窗上两臂都回到 C。比较下列三个量，分母正才计算。〔[C732] 305–309、343–347，[C10] 123–124、141–153、194–198，[C410] 内 wf16/descriptive.py 37–53、readers39/native.py 148–149〕
0141| 
0142| $$
0143| \eta_+=\frac{E[1_A Y^+]}{EY^+},\qquad
0144| \eta_-=\frac{E[1_A Y^-]}{EY^-},\qquad
0145| \eta=\frac{E[1_A |Y|]}{E|Y|}.
0146| $$
0147| 
0148| **AutoBot。** S 弃权窗上 $X=0$。写 $T_{\rm off}=E[1_{\bar A}|Y|]$，$u=(T_{\rm off}-O)/2$，$v=(T_{\rm off}+O)/2$。则 $\eta_+=1-u/EY^+$，$\eta_-=1-v/EY^-$。WOMD 用更正后的 u、v 对照，按六位显示保留舍入余量。nuPlan 用原日权。〔[C220] 1–5，[C221] 3–10，[C18] 1，[C733] 39–80，[C735] 21–47〕
0149| 
0150| **Wayformer。** 已交的 $c_a=E[(Y^+-X^+)_+]$、$q=E[(Y^--X^-)_+]$ 各自都包含 S 弃权处的相应金额，故 $u\le c_a$、$v\le q$。得到代数下界〔[C199] 3，[C410] 内 wf16/gain20.py 26–49、tables21.py 33–52，[C735] 23–47〕
0151| 
0152| $$
0153| \eta_+\ge 1-\frac{c_a}{EY^+},\quad \eta_-\ge 1-\frac{q}{EY^-},\quad
0154| \eta\ge\frac{E|X|+E|Y|-E|X-Y|}{2E|Y|}.
0155| $$
0156| 
0157| 最后一式的分子除以 2 是两臂同向时重叠的金额，逐窗取两个正收益较小者加两个损失较小者后求和。这个量本身可以复算。**N6 的误差改变量落在 S 出手窗**和**两臂同向且金额重合**仍有明显区别。〔[C734] 2–14、24〕
0158| 
0159| |已读格，按各项先等权再求比|S 在可换窗出手|N6 绝对改变量落在 S 出手窗|两臂同向重叠额 / N6 绝对额|同向重叠额 / S 绝对额|
0160| |---|---:|---:|---:|---:|
0161| |Wayformer WOMD|35.17%|至少 56.03%|56.03%|35.76%|
0162| |AutoBot WOMD|76.94%|约 98.38%|49.03%|49.77%|
0163| |AutoBot nuPlan 留出|至多 68.22%|约 92.52%|49.58%|53.32%|
0164| 
0165| **分母校验。** Wayformer 每颗 5,858 场景，2,611 个空菜单，非空 3,247，S 实际执行 1,015 / 1,446 / 965。AutoBot WOMD 的三对第 11 项支持均为 4,972，S 执行 4,230 / 3,733 / 3,513。nuPlan 每天一段录制、每段至多 20 窗，4,081 个可换窗的日权至少为 $4081/(243\times20)$，由此给出出手率上界，未把窗数率当日权。〔[C11] 1，[C243] 44–52，[C43] 604–666，[C732] 305–309，[C703] 1–11，[C14] 1，[C22] 28、203–206，[C736] 2–14〕
0166| 
0167| **反例和限制。** 这些金额份额指相对校准的误差改变量，不能读成输出位移、共同窗数量或胜率。Wayformer 后两项只是下界，不能由表中两个 56.03% 推知恰好相等。有候选时场景难度、动作幅度、两条门使用相近先验，均可造成集中。即使两类金额都集中，也可能在同一批窗口做出相反动作。〔[C734] 7–10、24，[C736] 7–10〕
0168| 
0169| ### 4.2　相似的净值来自不同损益
0170| 
0171| |对 C 的正收益总量差与损失总量差，mm|S 多赚|S 少亏|相加为 W2|
0172| |---|---:|---:|---:|
0173| |Wayformer WOMD|+2.924|−1.479|+1.445|
0174| |AutoBot WOMD|+0.198|+1.011|+1.209|
0175| |AutoBot nuPlan 留出|+0.536|+3.259|+3.794|
0176| 
0177| 按未舍入数相加。Wayformer 三颗多赚也多亏，AutoBot WOMD 07 两项方向相抵，08 多赚也多亏。**不能把 AutoBot 的合并少亏写成选择策略的共同原理。** 两格 WOMD 的 W2 相近也不能据此宣布等效。〔[C734] 3–14，[C243] 31–40〕
0178| 
0179| 原来值得问的独立性与比值问题可在这里收束。九颗的“少承受原损失份额 / 放弃原收益份额”按 $[q/EY^-]/[c_a/EY^+]$ 为 1.263 至 1.378 左右。在三个等权合成窗中，让 C 位于 0，N6 恒取 12，S 恒取 6，参考位置分别为 12、1.5、6，逐帧不变。这样 W1=3、W4=1、W2=2，前述比值为 4/3，同时 $p-c_b=2>0$。这条固定规则没有预测任何失败。八窗例也成立，六窗 $Y=10$、两窗 $Y=-10$，每对同值窗令 $X=Y\pm4$。两臂均值同为 5，共同出手窗上正收益超额的正部均值为 1.5、损失超额的正部均值为 0.5。两者之差为 1，条件均值为零的噪声足以产生它。〔[C733] 142–173，[C734] 3–14、40–42〕
0180| 
0181| 若“独立”指独立重配真实的逐窗改善，现有汇总不足以核实“九颗的参照值都更大”。单靠现有金额无法恢复独立重配下两个正部最小值的期望。例如 $Y=(1,4)$，$X=(1,5)$ 或 $(2,4)$，两例原正负金额及 $p-c_b=0.5$ 相同，独立重配参照却分别为 1.25 和 1。正的 W1 也不保证 $p-c_b>0$，取 $X=(4,-2),Y=(8,0)$ 就得到 W1 为 1 而此差为 −1。这些量不进论文机制段。另，07 的 109.990 mm 是 S 全部出手窗的平均位移，不能替代 S 单独出手窗的条件均值，因而推不出后者的日权必须小于 0.021。〔[C81] 1，[C733] 100–102，[C734] 25–26、40–42，[C733] 155–174〕
0182| 
0183| ## 5　论文的三问怎样连起来
0184| 
0185| ### 5.1　第一问，动作多了，事后空间扩大多少
0186| 
0187| **最值得放在跨模型正文的第二张表。** 在各自 WOMD 权重和同一批至少有 32 名换入候选的场景里，比较原生最优删除、均匀抽一名换入者后事后选换出位、抽 32 名再择优、穷尽全部换入人选。记为 Del、U1、U32、Uall。U1 对所有列求精确平均，U32 每窗不放回抽取、重复 100 次。下表是逐颗点值平均，无新合并带。〔[C302] 28–45，[C404]，[C405]，[C421] 1–20〕
0188| 
0189| |模型与窗数|可回退|U1−Del|U32−U1|Uall−U32|Uall−Del|
0190| |---|---|---:|---:|---:|---:|
0191| |Wayformer 1,121|否|−0.225|+22.114|+7.316|+29.205|
0192| |AutoBot 2,046|否|−1.084|+33.422|+9.828|+42.166|
0193| |Wayformer 1,121|是|+0.167|+21.709|+7.316|+29.192|
0194| |AutoBot 2,046|是|−0.285|+32.576|+9.828|+42.119|
0195| 
0196| 不回退时，一列对删除的六个点全负。可回退时六条原带都含零。两次扩大候选范围，两个口径在六颗上的原带均高于零。**单列本身没有显示稳定优势，允许事后多选才出现大差额。** Wayformer 每列 31 个动作，AutoBot 每列 14 个动作。各自支持不同，不能按增量大小给架构排名。早期 CL197 用 nuPlan 权重，另列历史，不并入。〔[C421] 1–20，[C265] 198–204〕
0197| 
0198| 事后最优值受菜单和起点约束。即使不换对象，校准和修正也能越过原生单换菜单的界。AutoBot nuPlan 07 实际误差最高档、低 L 的原生界 111.211，校准加 N6 改善 129.918，校准加 S 为 122.239。按预测难度固定后，15 组中原生界与原误差之比随 L 递增 15 组，W2 递增 3 组。分档比较混合不同场景。若给定决策信息后的每帧残差中心对称，任意固定移动与反向移动配对、用范数凸性即可得不动最优，即使事后有改善空间。不能用全体 W2 除以表内子集的事后差来衡量兑现率。〔[C265] 192–194、212、225–227〕
0199| 
0200| ### 5.2　第二问，决策时能否超过同先验的直接修正
0201| 
0202| 以 §2 的 W4、W2、W1 为顺序。分别判方向和量级。跨格重复的是比较问题，绝对阈值、校准方式、特征维数、菜单和计算环境依模型而定。WOMD 的同域交叉拟合与 nuPlan 的开发冻结后留出回答不同的迁移问题。按每条策略的完整成本讨论替换前向，不能把输入槽位固定写成推理预算相同。〔[C09] 62–80，[C31] 43–46、55–62，[C47] 301–305、320–325〕
0203| 
0204| |对照|两模型已有事实|对主张的约束|
0205| |---|---|---|
0206| |固定事后赢家动作，跨拟合照搬|Wayformer 六方向拿到目的上界 6.52%–14.71%。六条 95% 带为正，08→07 的 98.75% 带含零。AutoBot 普通迁移约 41.42%|源端已知未来，不能当作部署表现，也不能拿六方向当六个独立试验。〔[C425] 31–37，[C43] 674–956、1339–1350，[C265] 220〕|
0207| |换成供体残差后重新择优|替换菜单的供体、反号、旋转相对原目标，Wayformer 为 .732、.635、.154，AutoBot 为 .791、.693、.138|重新挑赢家与搬用固定动作不同。高供体比不能译成“虚假比例”。六路重排、扰动亦各有动作集。〔[C425] 25–30，[C265] 218–221〕|
0208| |换评价指标|Wayformer 原生至 S 的首选 FDE 从 792.063 降到 787.739，minADE6 从 114.138 升至 114.488。AutoBot WOMD 的终点 W4、W2 合并点为 37.069、6.818|三秒终点与三秒平均、首选与多模态最优不互相担保。终点合并无原带，不能沿用 ADE 参照。〔[C265] 47，[C423]，[C302] 64–75〕|
0209| 
0210| ### 5.3　第三问，选择的价值体现在哪里
0211| 
0212| 1. **同窗同菜单。** 固定 S 选中的窗及校准起点，S 首选减同菜单等概率替换 A-S，AutoBot 留出 $T=7.076$，日 [4.776, 9.376]，聚类 [3.918, 10.234]。三颗两带均正。A-S 自身对 C 约 −0.752。T 是看过开发收益后设计的次要描述，支持这套排序相对均匀抽取有信息。WOMD 的原生全体可换窗均值不能替代 A-S。〔[C09] 135–147，[C265] 65、271，[C734] 36、38〕
0213| 2. **实际关门和补位。** 用 §3 的 $D_A$ 与 $O$，再用 §4 的双向集中度和净损益作限制。T 正、W2 小、两臂集中于相近场景可以同时成立。按 N6 亏损挑窗会机械地抬高相对 N6 的差，不能拿来证明选择器预知失败。〔[C265] 65–86、221，[C734] 3–24，[C736] 2–17〕
0214| 3. **门的直接对照。** AutoBot 留出原门减预测难度门，整批同次数的 S、N6 分别为 1.989、3.600，录制内匹配分别为 1.608、3.867。整批是登记标题。录制内的难度门 S、N6 对 C 为 4.716、−1.337。两项移除损失不能当成独立因果份额，也不能把边际带端点相减称为新配对带。另，严门 N6 换门不换步长，合并 W4 为 2.861，S 相对严门仍领先 3.463，均为点值。〔[C53] 24–54，[C265] 180–187〕
0215| 
0216| **下一个能把三问连起来的独立架构是 Wayformer 或 MTR 的 nuPlan 留出。** 两格的登记均有原门、难度门和 A-S。若 T 仍正而 W2 很小，应保留排序对均匀的优势，收窄相对直接修正的结论。若 W2 大而 T 很小，应优先查门、校准与基线差异。若两者都大，也不能据此拆出对象身份本身的因果效应。AutoBot 的 v1.1 资格不外推。〔[C28] 155–173、312，[C47] 122–124、199–201，[C1192] 13、25〕
0217| 
0218| ### 5.4　多对象预算的两个原专题
0219| 
0220| - **AutoBot WOMD。** k=2、3、5 相对 N6 的点为 1.671、1.984、1.560，k=3 的原 95% 正，AF 跨零。相对单换为 +0.462、+0.775、+0.351，各带含零。原判未定。〔[C1617] 30–52，[C265] 245–253〕
0221| - **AutoBot nuPlan Q6。** 三档相对 N6 为 3.437、3.188、2.671，前两档按原条件达标。相对单换为 −0.358、−0.606、−1.123，三档两带都含零。k=3 的批次敏感点范围 [3.184420, 3.192120] 跨参照。保留原判及限制，不能据此声称多换改善了单换。k 是上限，门也可变。尚无另外四架构同口径的多换推广证据。〔[C18] 1，[C1631] 11–14，[C265] 245–255〕
0222| 
0223| ## 6　未读五格如何改变主张
0224| 
0225| ### 6.1　DenseTNT WOMD 与 NDPNet WOMD
0226| 
0227| **原读法。** 先看三颗状态和原生相对匀速的可用性。按 R3 的三颗路径，完整记录中三过二须明报，过一颗报该颗数值、不作 W 状态，零颗保留资格与归档信息。三颗未闭不取两颗中间值。以过门场景共同支持先跨颗平均、再作场景配对。保留 B、W3、B−W3、W4、B+W4、W2、W1、B+W1 八项。主判 W4，关键次要 W2。下端严格大于零和点值达到参照可以同时成立，仍不能写整带超过参照。W2 上端触及本格参照即撤下“已读 WOMD 上端全低”。W4 方向未定就把直接修正的正向句限回有支持的格。〔[C31] 55–62、101–106，[C33] 7–14、76–101〕
0228| 
0229| **DenseTNT 的例外随结果披露。** K6 有条件接受 107 组，certified 为 false。P1 主联合视图两锚均未恢复。P2 只支持所设剂量的恢复与打乱衰减。24 个锚格越出经验残差范围，保留 49 项标志。低读数不支持普遍检出力，反例同样纳入。速度缩放的目标筛选与随机补位会通过六路分散度影响 F0-29，最终轨迹接近不足以识别补位。〔[C263] 1，[C280] 21，[C265] 261–263，[C1652] 183〕
0230| 
0231| **DenseTNT 本轮三条读前判断。** 以下照本轮负责人消息记录，不核签台账，无新登记。旧稿的 $D_A>0$ 为 .75，保留其原来源及时间。本轮 .70 单列，不合并、不回写。合并指在相同有效支持上先取合并列，再作绝对值或相除。若原预测的支持、权重或分母有歧义，保留逐项值，暂不打分。原三颗事件不拿缩水支持补判。〔[C265] 275–291，[C1197] 8，[C707] 148–169〕
0232| 
0233| |预测|主观概率|怎样核|
0234| |---|---:|---|
0235| |合并 $\lvert D_{\rm off}\rvert<0.5$ mm|.85|看合并有符号差的绝对值，同时报正负两侧，避免把小净差说成无机会|
0236| |合并 T_off / N6_abs 小于 S 弃权占比一半|.75|按字段原文保留。按全体窗理解时，右侧为 $(1-\mathrm{S\_acted}/\mathrm{windows})/2$。若原意指非空菜单，分母需另标，不按命中情况选择口径|
0237| |合并 $D_A>0$|.70|看原门内合并点值，不要求区间也不改判 W2|
0238| 
0239| **关键分母改正。** 令 $q=E[(Y^--X^-)_+]$、$c_b=E[(X^--Y^-)_+]$。补表 `N6_positive_mm`、`N6_negative_mm`、`N6_abs_mm`按代码为 $p+q$、$p+q-D$、$2(p+q)-D$。最后一个是 $E|X-Y|$。因此原预测评估的是**两策略差额有多少落在 S 弃权处**。若问 N6 自身的改变量集中在哪里，分母应为 $E|Y|=\mathrm{absY\_A}+T_{\rm off}=W4+2h_N$，其中 $h_N=EY^-$。AutoBot nuPlan 07 用两分母分别得到 18.91%、14.45%。保留原预测和新描述两个量。〔[C705] 16–31，[C706] 29–52，[C33] 7–14，[C734] 21〕
0240| 
0241| **同一张补表的科学读法。** 有效时核对 $D=D_A+v-u$、$T_{\rm off}=u+v$，再读净多赚、净少亏和 §3.2。若 empty_double_fallback 有效，设 $a$ 为 S 出手数、$e$ 为空菜单数、$n$ 为总数。用 $\pi=a/(n-e)$ 检验 §4 的两项份额。若任何一项不高于 $\pi$，新模型就给出“两个方向同时集中”的反例。若只有下界不够高，保留未定。缺失、零分母和舍入临界不作判定。补表失效保留核准主表。〔[C33] 47–73、96–101，[C707] 85–99、148–169，[C712] 14–40〕
0242| 
0243| **NDPNet 提供第二项独立的架构检验。** 它的近远段表征共同参与精修，六个 sigmoid 分值不宜称为归一化后验。看 W2、相对训练校准的改判及净损益两项。若正式补表有同名同义字段，再看补位和双向集中。自身 S5 验收与接收条件独立，不能借用 DenseTNT 的例外。〔[C37] 10–31，[C1202] 156–160，[C1652] 185，[C31] 71–76〕
0244| 
0245| **能否以后补出 $B_S$。** 两套源码都写出 S_action、S_abstain 以及 C_eval、N6、S、W4、W2、W1 等量，另有 other_totals。在这些行未见 N6 实际出手标志。$Y=0$ 不能替代弃权。设参考位置 2、C 为 0、S 为 2，N6 弃权留在 0，或出手走到 4，均给 $X=2,Y=0$，但该窗的 $B_S$ 贡献一个为 2，一个为 0。若以后重提，先确认原门标志能否合法恢复以及另行授权范围。静态代码不证明实际保留情况。本轮不加字段、不作补读。〔[C39] 206–225、313–324、383–396，[C286] 200–215、303–315、353–367，[C712] 14–40，[C734] 43〕
0246| 
0247| ### 6.2　MTR WOMD
0248| 
0249| 按已签附录 W 的同域交叉拟合和独立过门规定，主比较 W4、关键次要 W2。有 64 路查询，F0-36。首选按最高概率并列取最小原号，最终六路的筛选不保证同号。必须区分正式批次 F 和单动作核对 C1。对应同支持读数若对零或参照改判，就把论文结论列成条件句。不能从单坐标超限数倒推 W2 的方向。门内补表有候选路径，不把候选验证当交付。〔[C273] 5–8，[C47] 259–269、301–305、320–325，[C167] 291–300，[C36] 66–88，[C636] 54–81，[C1202] 156–164〕
0250| 
0251| ### 6.3　Wayformer nuPlan 留出 7b 与 MTR nuPlan
0252| 
0253| **Wayformer。** 沿三颗开发原生误差日等权均值的 1% 取本格参照。先看两带 W4、W2，再读同窗 T 与两种配额。保留原来录制内难度门 S 对 C 为正 .75、难度门 N6 低于难度门 S 为 .80 的预测。两个事件同时成立不意味着原门的收益差也同向。〔[C28] 155–173、312，[C53] 203–214，[C265] 290〕
0254| 
0255| **MTR。** A 于 12 月 3 日签署、12 月 6 日推送。独立判读双带、原门与同窗对照。与 MTR WOMD 同看可检验同一架构下两种评估方案是否同向。两域训练与校准同时变化，不能把差额归因给地域。L 的 19、44 切点也不同于 AutoBot 的 26、52。〔[C180] 5–18，[C181] 1–8，[C47] 122–124、156–169、199–201，[C265] 212、301〕
0256| 
0257| **存档。** 既有三新格的菜单、方向、迁移和难度预测沿[原总表第 7 节](../cl_mainline_board_20261222/MAINLINE_BOARD_20261222.md#L275)各自比较对象和支持保留。T1 的八项与补表无法覆盖所有预测。未见对应获准读数的事件不计命中或失败。〔[C265] 275–291，[C31] 71–76、101–106〕
0258| 
0259| ## 7　每格当前的一项关键依赖
0260| 
0261| **观察范围。** 本机公开行政回执和获准汇总目录检索到 12 月 22 日 10:51，台北。各线取证时刻如下。执行方采样与本次查阅时刻分列。本次未连接服务器。此前两颗闭合、程序仍在或合成测试通过，都不替代正式验收。〔[C280] 6–21，[C281] 1–13，[C741] 6–8〕
0262| 
0263| |线|实证与时刻|下一项依赖和有依据的估算|
0264| |---|---|---|
0265| |DenseTNT WOMD|241，09:52:07，T1 active，06、07 已闭合，08 预约未闭。未见正式主表|原岗收齐闭合、真实退出与一致回执后按 r4 核收。12:54–14:58 是本轮来信的等时长推算，未核分颗起止，不作为验收时点。〔[C323] 1，[C1197] 8，[C280] 13〕|
0266| |NDPNet WOMD|241，09:52，三路均有新进展，已历至少 5+3+3 组，尚未构成 107 组验收|先取得自身 S5 结论。不能把计时作业算入，或把三路等同三倍速。完成时间未知。〔[C324]，[C281] 9–12，[C280] 16〕|
0267| |MTR WOMD|139，09:48:18，08 单动作证书生产 3,040/5,858 窗，1,686,745/3,150,786 动作。07、08 顺序主对照已收|08 生产及回读，后续证书另计。07:01:47 起 9,991 秒增加 220,034 动作，若约 79,284 动作/小时不变，再约 18.47 小时，到 23 日约 04:16。旧 134.76 小时外推作废。〔[C521] 1、9，[C327] 1、9，[C734] 44，[C280] 15〕|
0268| |Wayformer nuPlan|241 开发三次首锁，142 指定 GPU0 MIG。10:50 复核撤回齐件判断|第 13 项未签。当前缺同版本完整分析证据，见下。留出完成时间未知。〔[C305] 7–21，[C741] 6–8、27–45〕|
0269| |MTR nuPlan|142，10:00，06、07 完成 40 轮，08 在 GPU1 有 16 轮双份记录。06 已有开发账及证书|08 终态及各自原许可下的开发交接。留出完成时间未知。〔[C329] 62、113、137–139，[C280] 14〕|
0270| |Wayformer WOMD|主表、候选数和补充对照已收|跨域判断取决于其 nuPlan 结果。噪声资格映射单列。〔[C302] 6–28，[C280] 17〕|
0271| |AutoBot WOMD|主表、计数对照、终点和多换已收|外推取决于其余 WOMD 格。原实验无需为本文重算。〔[C302] 64–79，[C265] 245–253〕|
0272| |AutoBot nuPlan|单换、次要描述与 Q6 已收|留出保持关闭。第三问由其他架构验证。〔[C280] 18，[C18] 1〕|
0273| 
0274| **纠正上一份补记遗漏的停算。** 01:16:28 至 03:10:31，同三路累计 CPU 增量均为零，历时 6,843.703 秒。同期 DenseTNT 平均使用约 4.92 核。三个时点的阶段资源判断扣除后分别为 −1.10、−0.23、−0.42 GiB。03:59 的样本已见三路增加，05:31–07:05 各约一核。支持阶段切换等待，不能据进程在位推出实际算速，也不能从这些快照锁定准确恢复秒数。〔[C279] 167，[C283] 10–24，[C527] 1–11〕
0275| 
0276| ### 7.1　Wayformer 7b 为什么关乎科学判断
0277| 
0278| 登记把三颗开发锁、资格、暴露、全六模态、分析与真实键核对分开。241 从原构建和独立枚举逐键比对全部 30 位掩码，142 指定分区做无标签前向，241 收回账本、套用、封存，最后才有原许可内的一次连接。当前审查未见本次受保护构建、前向或连接已经开始。〔[C28] 331–349，[C741] 6–8、20–32〕
0279| 
0280| - 旧接口合成反例中，五个损失都不变，换一项未选动作就能使原生事后空间由 0 变 8 mm。整套候选计算必须与主表同时可复核，否则第一问可能丢失。对账键也不能代替规定的平手顺序，五取二的合成例会改变被选窗，影响第三问。新版已核部分合成路径，不能据此推断真实频率。〔[C741] 36–38〕
0281| - 10:50 审查仍缺 P7 各臂实际选择与分母、A13 依赖结构和暴露、S3 供体与两口径配对的完整实算证据。单动作证书的范围按原修订单列。该状态不影响其余七格独立推进。〔[C741] 25–32、39–45〕
0282| 
0283| ### 7.2　数值条件与辅助实验
0284| 
0285| F128 表示同窗至多 128 动作，尾批实长。C1 表示单动作核对。原生、校准、N6 共用原生预测，S 重新前向，存在跨批和位置差。W3 独立拟合。下列是前表原证据的摘要，当前实载无新凭据处不作更新。各版本、范围和逐项来源见[数值表](../cl_mainline_board_20261222/MAINLINE_BOARD_20261222.md#L322)。〔[C265] 322–345，[C282] 6–16〕
0286| 
0287| |模型|实测与限制|
0288| |---|---|
0289| |Wayformer|WOMD，241，Torch 2.11、float32、highest，F128 对单行的前三秒坐标峰约 0.011–0.015 mm。nuPlan 开发在 142，三颗覆盖不同，07、08 全账六路坐标峰约 0.468、0.144 mm，不能代替留出。|
0290| |MTR|WOMD 新配置 06 在 241，07、08 在 139，Torch 2.11、highest、关 TF32。旧 06、07 观察到 3,057 个超线中 3,056 个未换序。两卡同型号仍有驱动差异。nuPlan 开发 06 同摆放跨卡 18,832 动作一致，异摆放峰 0.048 mm。|
0291| |DenseTNT|133 的 Torch 2.8 与 118 的 2.11 单动作跨机，各颗超 1 mm 的动作有 5,071 / 5,794 / 11,416，首选未变。沿用统一 B 账，241 合成不替代实载。|
0292| |NDPNet|243 历史单动作一图，原版本缺证。Torch 2.8 复放十窗四对严格一致，不能据此排除跨路径差异。并列和极小非并列均有反例，V 仍待原证据。|
0293| |AutoBot|WOMD 原 Torch 未核，241 复放 2.11，每颗 2,427,836 动作首选未变。nuPlan 留出 highest、128，整账底噪未核，多换 k=3 的敏感性另列。|
0294| 
0295| ## 8　正文取舍与复核入口
0296| 
0297| 建议正文按“事后菜单扩充 → 校准与直接修正 → 两条完整策略的差 → 同窗排序及补位的限度”展开，摘要先报实测 W4、W2。正文机制段保留图 1 和损益异向的反例。附录放优先顺序的代数界、开发分阶段结果、直接修正方向和多换敏感性。前述新上界和跨架构集中度是读后分析，不增设注册终点。AutoBot 留出 N6−M1 原方向未定，沿用[登记原文第 260、264、270 行](../cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md#L260)的方向句及两条固定英文表注，不因表中改用相反方向展示而改写原判。〔[C09] 258–270，[C265] 349–355〕
0298| 
0299| 依次使用 research-core、research-analysis。按 T5 中获准汇总、公开代码、登记原件与执行回执复核，未重抽区间、未读取逐窗数据、标签、私表或封存件，未更改实验、签署、登记、台账或旧表。来自负责人本轮消息的判断同原封存记录分开。行政状态取本机已交回证据，未作外部咨询。以 T5 为工作目录，复算环境 Python 3.9.13，参数 `-IB -X utf8`，无随机抽样。图使用 Matplotlib 3.9.4 与 NumPy 2.0.2。三个数值脚本均经独立进程重跑，输出逐行一致。〔[C733] 1–22，[C734] 1，[C735] 1–11，[C737] 1–12，[C739] 1–11〕
0300| 
0301| |复算入口|输出|
0302| |---|---|
0303| |[compare.py](compare.py) [C733]|[COMPARE.txt](COMPARE.txt) [C734]　双基线、原带端点、方向对照、九颗损益、门内外、反例与证书斜率|
0304| |[eligible.py](eligible.py) [C735]|[ELIGIBLE.txt](ELIGIBLE.txt) [C736]　扣除空菜单、按正负分别计算的集中度界|
0305| |[topups.py](topups.py) [C739]|[TOPUPS.txt](TOPUPS.txt) [C740]　两个补位顺序的上界和相加反例|
0306| |[figure.py](figure.py) [C737]|[图 1](support.png) [C738]　逐颗展示出手率与两种金额份额|
0307| 
0308| ### 原件与摘要
0309| 
0310| ```claims
0311| C09 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
0312| C10 | sha | T5\cl965_heldout7b_apply_entry\exec\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
0313| C11 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\action_rates.json | 6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001
0314| C12 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
0315| C14 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\coverage.json | 567f97c7d5684a67641f10dd1e33fef2710260a2bd44f4cd1f9debf60c651b3e
0316| C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_[server address]\stdout.txt | d1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf
0317| C22 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\enumerate_anchors_param_v1.py | 4b18235731854a3737c3ea0c01ac4cb2e9809c50a9df46b38e140f5f4ef5e823
0318| C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
0319| C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
0320| C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
0321| C36 | sha | T5\cl1329_keyan11\da29\r2\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
0322| C37 | sha | T5\cl1330_keyan10\ndp\receive30.py | 7965694977e1efcec6f67f980d20be2c77e15e90024a28acbe46651018a70e9b
0323| C39 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 9b8a0f7507b62f51b6a1ee7480e460da2121d653c9e72c4769632689f7aaffa6
0324| C43 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
0325| C47 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
0326| C53 | sha | T5\cl_mainline_selection_note_20261221\SELECTION_NOTE_20261221.md | 69db356b40bea267a9f0865c30b8f81982b8eb37579390dfdbedd51420f64c33
0327| C79 | sha | T5\cl1330_hp_origin\ac2\supplement30.py | a0d89c7e637c78323d70e2da632065b1ed6b242aa005a9059b26f000ee873e0c
0328| C81 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d
0329| C167 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
0330| C180 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
0331| C181 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\PUSH_RECEIPT_NUPLAN_V2_20261206.txt | c168b67501b6334f1fb3d460075ddf7cd1f6258cf732f096adab326abefc669c
0332| C199 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
0333| C219 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
0334| C220 | sha | T5\cl1323_keyan10\AUTOBOT_WOMD.tsv | 4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701
0335| C221 | sha | T5\cl1329_keyan11\arm_toff\TOFF_READ_02.txt | f56c9f8e1f70df34fae34f3483e76f9d9c91302c95933c9142d16efe20ad13c6
0336| C222 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
0337| C243 | sha | T5\cl_mainline_next_after1328_20261218\WAYFORMER_WOMD_FIRST_READ.md | 5f42b7040c21f25bc80d2d760c801eabd0b330f185c0b79b3f25084a6d3d8761
0338| C263 | sha | T5\cl1330_keyan10\t1\ACCEPTED_K6_r4.json | bcee27517d1e40b264c9abc217351677093d6e346d11a3d96805a28cbec2e35a
0339| C265 | sha | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 281ae9341ae52be08c63a6c7be6043d0c03ecdf70a7a8b3ec708d94b6f8a3189
0340| C273 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
0341| C279 | sha | T5\cl_mainline_common_support_20261222\COMMON_SUPPORT_20261222.md | 4b527ad9f3f46aaa4fe09e656832e4e150553fefd842bfa64a3850c5e060d56a
0342| C280 | sha | T5\cl_mainline_operations_20261222\OPERATIONS_1010.md | 0c8f954a36e7dfe67c117180b5d1bc165325010ad77b36c4e1a864f0eccf5d2d
0343| C281 | sha | T5\cl_mainline_operations_20261222\MORNING.txt | 5d7c7db4975aaeb5e75b943fee72b39905eb0664299209da929997520ccd0716
0344| C282 | sha | T5\cl_mainline_mtr_device_20261222\NOTE.md | f2b6daf229a3bc4e4111b2bd0470d7473ffcb445df4e74335519030399e8c656
0345| C283 | sha | T5\cl_mainline_meeting_20261223\NIGHT_AUDIT.md | 3db525025ad382779b9f9e26285a23eac8574860f63d64ad3cd820a9e0db8819
0346| C284 | sha | T5\cl290_own_swap_override\DESIGN_CL290_v0_1.md | f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665
0347| C285 | sha | T5\cl290_own_swap_override\part1\REPORT_CL290_PART1.md | 16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0
0348| C286 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968
0349| C302 | sha | T5\cl_mainline_meeting_20261223\BRIEF.md | 866889669247b2c648a4bc019ed1e5b7f24843cf0afa6cb94bc893b6ef12da51
0350| C305 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
0351| C323 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10434_[server address]\stdout.txt | ed8ee2ddd16907a6198283382ac1e53bfba706243e0f1c56d05af3da53a9bba0
0352| C324 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10435_[server address]\stdout.txt | afdf3d1fd65a76d10a572c23466fc04367b6c5c8a0f930878e7a7abed89e9310
0353| C327 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_0951.out | 440d301318a30e49117fbb1d6d6ef96833aa35dc015704e2e518b17fe3f9fde4
0354| C329 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3258_[server address]\stdout.txt | d2e74cd8c992cc1d49114da0e5a76d51d301d1fc49dfee137326f7e30fe78b04
0355| C404 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10414_[server address]\stdout.txt | 8a39d132105ec0404fef79a1957b51ca3a3eec092ed0b61607609194a0531d21
0356| C405 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10415_[server address]\stdout.txt | cde06e1186d696bffdcfe8f2c8b407344dedbd8299ea85f72306670074767dcd
0357| C407 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10417_[server address]\stdout.txt | 9802d2d8fe583ad752cebc304d15bf998375a071a3c75ff0d18a3b719360883b
0358| C410 | sha | T5\cl1328_keyan10\wf\cpu28\wf24\WF21_tree.zip | eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871
0359| C421 | sha | T5\cl_mainline_meeting_20261223\COUNTS.txt | 898d3b982ac8848a79eb0e359a4c8d9013a03be9247f6821f283b21d7cc4f12d
0360| C423 | sha | T5\cl_mainline_meeting_20261223\ENDPOINTS.txt | 44c16b6e94c44e77bf13ff604676dd4c19b0db39758cb09c34106bf006e8e74f
0361| C425 | sha | T5\cl_mainline_meeting_20261223\SUPPLEMENT.txt | 78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc
0362| C521 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_0704.out | 3e0a59ab2061f67f77e45636f778a2bba9743621e50810281c3ce7961967a252
0363| C527 | sha | T5\cl_mainline_meeting_20261223\SHIFT.txt | 01809cc97e8c50a0af82fd6fb82233d7171c640a829b8ad2cba3ce265a02308a
0364| C636 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609
0365| C671 | sha | T5\cl1329_keyan11\supp_w2\r2\DA_EXISTING.tsv | 6f206bbf0e42be80b0e007f13e7cb42d0197f967e7cb0bb6b10d5aa091bd3f32
0366| C703 | sha | T5\cl1303_keyan10_mainlines\paper\MEANS.tsv | c8b0df87be1e26516c66f13db3f1da24066e81157e3a9a939e38efd8fa378425
0367| C705 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\paper24.py | b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169
0368| C706 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
0369| C707 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\executed29.py | c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278
0370| C712 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\tables29.py | 90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827
0371| C731 | sha | T5\cl_mainline_claude_takeover_20261219\backfill\LEDGER_SNAPSHOT_AFTER_20261219.txt | 3d59cc4cd449d9821566af32f3b065f4b3bf18722a1490efcb89fdbdc647e685
0372| C732 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
0373| C733 | sha | T5\cl_mainline_five_models_20261222\compare.py | c2f822a5c1b6825e7245b781215e31540761fd963990ab0662c98736fdf61a40
0374| C734 | sha | T5\cl_mainline_five_models_20261222\COMPARE.txt | 53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc
0375| C735 | sha | T5\cl_mainline_five_models_20261222\eligible.py | 4feff64b6bfa832c9e4b8593b72cc36da4155a717a8de5bf94c6f9bc2ae458ac
0376| C736 | sha | T5\cl_mainline_five_models_20261222\ELIGIBLE.txt | b834000b88048e9aed55f984b0d5fc7d8fb52709b3ea88a02e20ed3e630b2bb3
0377| C737 | sha | T5\cl_mainline_five_models_20261222\figure.py | ef20b24c560450960050b4a6eb28f6f7a4de9d15beb5dc95e3ade36f6e64b149
0378| C738 | sha | T5\cl_mainline_five_models_20261222\support.png | 94f547072918a7198d6583b7ec420057f4d9c81bf8482c165e513cc9aceea1a2
0379| C739 | sha | T5\cl_mainline_five_models_20261222\topups.py | 3b57f4cb5bc06ba45e1856563e9f0c0da752c402b137de1a32f713e93c9cb6f7
0380| C740 | sha | T5\cl_mainline_five_models_20261222\TOPUPS.txt | 5852b40e9a46af18e488897664676026710e7265409867b4d9f4d77a62eb3891
0381| C741 | sha | T5\cl_mainline_operations_20261222\WF_AUDIT_1049_r3.md | a064bbdefa35a339b32b70576132553a87bac42f69ab7631c4344ab9857f8ac8
0382| C1192 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
0383| C1197 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
0384| C1202 | sha | T5\cl1329_keyan11\REPORT_DA_TOFF_KEYAN11_20261218_r2.md | 051478771324f7d95f6233606d0c764780ee4446cd327756efa532f9cf834d5d
0385| C1617 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md | e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
0386| C1631 | sha | T5\cl_mainline_board_20261221\checks.txt | 08eee39a40a999503b766134e3de4d636a552185320e22ae8a287178e3803546
0387| C1652 | sha | T5\cl_mainline_synthesis_20261221\SCIENTIFIC_SYNTHESIS_r2.md | 5c17433850dce767a50c0fa9b517d6dbd1a5b5f3540e54e0c4d4cec6118de0d6
0388| ```
~~~~

## B4: T5/cl_mainline_dense_s6_20261223/BOARD_DENSE_S6_INTERNAL_20261223.md
sha256 of the original file: 8e710f0e9878a62ab0d1ce2a70a3ad56c7683dd17534f3726da9bc04dc24f2dd; 123 lines.

~~~~text
0001| # 内部补充：DenseTNT 的 S6 投影与符号读数，以及候选范围一表的 DenseTNT 行
0002| 
0003| Tier 1 - 若有错，内部总表里 DenseTNT 的两处读数会写错；改本件即可改正。
0004| Action: none
0005| Kind: supplement
0006| 
0007| 写于 2026-12-23 11:48，主线总表（二）（Claude 对话）。**只限内部：本件的数值不外发，不进台账，不进给执行方的派发** [N02]。
0008| 
0009| MTR WOMD 登记页已于 12 月 23 日 11:33 签署 [C90]，签后我才打开这份合并读取结果 [C91][N02]。打开之前我另存了读前判断，摘要 83a6dcb9…，在 `cl_mainline_sj_20261223` 目录 [N02]。数值由 Claude Science 在本机从原件读出并复算 [N03]。
0010| 
0011| ## 一　S6 的读数
0012| 
0013| - 状态 complete，登记句的子句是“reached 0.80”，即最高档 [C92][N08]。
0014| - 三颗合并的 L 为 0.872 [C01]，带的两端为 0.866 [C02] 与 0.878 [C03]。
0015| - K 为 0.910 [C04]，带的两端为 0.906 [C05] 与 0.914 [C06]。
0016| - 这份文件里没有逐颗的 L、换与没换模态两组、供体对照和 p [N04]。
0017| 
0018| ## 二　怎么读
0019| 
0020| - 它支持论文里投影与符号那张表的一行：在 WOMD 评估集上，DenseTNT 这个架构的 L 也到了最高档 [N05]。句子照登记的模板写，L 取上面的点值 [N05]。
0021| - S6 与 S1 读的是同一个评估集，是同一批场景上的两个预测器，不是两次独立重复；两处分开读，不合并 [N05]。
0022| - L 说的是方向：有害的删除里，位移在误差方向上的投影为负的占多少 [N05]。它不说幅度 [N05]。
0023| - K 与 L 共用亏损那一半，不算第二份证据 [N05]。
0024| - 文件没有印种子档位不一致的限定语；逐颗的 L 我没有见到，三颗是否同档是推断 [N04]。
0025| 
0026| ## 三　读前判断的结算
0027| 
0028| - 我给“最高档”的概率 0.60 [C94][N11]，结果落在最高档，记一次命中 [N02]。
0029| - 另外三条（没换的一组、换了的一组、换模态的占比）这份文件判不了 [N04]。
0030| 
0031| ## 四　候选范围一表的 DenseTNT 行
0032| 
0033| - 这是总表（四）第 5.1 节那张表的 DenseTNT 一行 [C95]。那张表原有 Wayformer 与 AutoBot 两个模型 [N05]。
0034| - 字段的算法在 DenseTNT 首读上机包的统计核心里 [C96][C97][C98]：只取换入候选不少于 32 名的窗 [C99]；Del 是最优删除，U1 是各候选列事后最优的平均，U32 是抽 32 名再择优、重复 100 次的平均，Uall 是全部候选里最优 [C100][N05]。
0035| - 不回退是原值，可回退是把负值截到零 [C101]。
0036| - 每颗 1,121 窗，三颗各自成带，没有合并带 [N04]。三颗平均是我算的 [N03]。
0037| - 不回退，三颗平均：U1 减 Del 为 −0.028，U32 减 U1 为 17.288，Uall 减 U32 为 6.672，Uall 减 Del 为 23.933 [N06]。
0038| - 可回退，三颗平均：U1 减 Del 为 0.133，U32 减 U1 为 17.063，Uall 减 U32 为 6.672，Uall 减 Del 为 23.868 [N07]。
0039| - 以下逐颗点值的顺序是种子 20261006、20261007、20261008 [N04]。
0040| - 不回退，U1 减 Del：−0.535 [C07]、0.268 [C08]、0.184 [C09]。
0041| - 可回退，U1 减 Del：−0.364 [C10]、0.356 [C11]、0.406 [C12]。
0042| - 不回退，U32 减 U1：15.727 [C13]、16.503 [C14]、19.633 [C15]。
0043| - 可回退，U32 减 U1：15.445 [C16]、16.337 [C17]、19.406 [C18]。
0044| - Uall 减 U32，两种口径同值：5.395 [C19]、6.951 [C20]、7.670 [C21]。
0045| - 读法一：只换入一名随机候选、事后再挑换出位，相对最优删除的差，六条逐颗的带都含零 [N03]。把候选扩大到 32 名、再扩大到全部，两步的逐颗带都在零以上 [N03]。
0046| - 读法二：这与 Wayformer、AutoBot 两行是同一个样子，单列没有稳定的优势，允许事后多挑才出现大的差额 [C102][N05]。前两格已经有这个现象，这里是第三个架构上再见到，不是新发现 [N05]。
0047| - 读法三：三行的支持、每列动作数和权重各不相同，增量的大小不能拿来给架构排名 [C102][N05]。
0048| - 读法四：总表（四）写另两格“不回退时六个点全负” [C102]。这里三颗的点一负两正，所以那一句不能写成三个架构都成立 [N05]。
0049| 
0050| ## 五　可加性的几项（照记录原样）
0051| 
0052| - 定义在同一份统计核心：对每个窗的增益矩阵做行加列的可加拟合，取 R² [C103][N05]。
0053| - R² 的逐颗均值：0.941 [C22]、0.947 [C23]、0.954 [C24]。
0054| - R² 高于 0.9 的窗占比 [N09]：0.822 [C25]、0.834 [C26]、0.866 [C27]。
0055| - 留出格 R² 的逐颗均值：0.39 [C28]、0.89 [C29]、0.86 [C30]。
0056| - 每颗 3,141 窗 [N03]。两种 R² 的中位数三颗都高于 0.99 [N10]。种子 20261006 的留出格均值低而带很宽，中位数却同另两颗一样高，说明均值被少数窗拉低 [N03]。
0057| - 这几项只照录，不与 AutoBot 开发集的数字比高低：数据集、模型和菜单都不同 [N05]。
0058| 
0059| ## 六　还缺的
0060| 
0061| - 论文那张表要印 S6 一整行，还缺逐颗的 L 与档位、换与没换两组、供体对照 [N04]。
0062| - 逐颗的投影产物里有换与没换两组和供体两侧的计数 [C104]。执行方总报告第 7 版说三颗各自的投影都已完成，这是执行方自报，我未核 [C105][N04]。
0063| - 所以这些量要另做一次只读摘录才能拿到，做法同这次合并读取，不重新读标签 [N05]。这一步本件不定，另行请示 [N05]。
0064| - 支撑数 L 一栏三颗为 4,702、5,197、5,362，K 一栏为 5,709、5,824、5,824 [N03]。它们数的单位我没有回程序核，未核 [N04]。
0065| - 统计核心这份副本的摘要与上机包清单一致 [C96][C97]。运行时实际加载的是否这一份，只有执行方的启动记录能证，我未核 [N04]。
0066| 
0067| ```claims
0068| C01 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "L":\{"band":\{"band":\[[0-9.,]+\],"na":0,"valid":1000\},"point":(0\.\d+) | 0.872 | point | registered:joint-three-seed
0069| C02 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "L":\{"band":\{"band":\[(0\.\d+), | 0.866 | lower | registered:joint-three-seed
0070| C03 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "L":\{"band":\{"band":\[0\.\d+,(0\.\d+)\] | 0.878 | upper | registered:joint-three-seed
0071| C04 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "K":\{"band":\{"band":\[[0-9.,]+\],"na":0,"valid":1000\},"point":(0\.\d+) | 0.910 | point | registered:joint-three-seed
0072| C05 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "K":\{"band":\{"band":\[(0\.\d+), | 0.906 | lower | registered:joint-three-seed
0073| C06 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "K":\{"band":\{"band":\[0\.\d+,(0\.\d+)\] | 0.914 | upper | registered:joint-three-seed
0074| C07 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"alignment_raw_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | −0.535 | point | registered:per-seed
0075| C08 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"alignment_raw_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.268 | point | registered:per-seed
0076| C09 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"alignment_raw_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.184 | point | registered:per-seed
0077| C10 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"alignment_abstain_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | −0.364 | point | registered:per-seed
0078| C11 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"alignment_abstain_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.356 | point | registered:per-seed
0079| C12 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"alignment_abstain_U1_minus_D":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.406 | point | registered:per-seed
0080| C13 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"alignment_raw_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 15.727 | point | registered:per-seed
0081| C14 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"alignment_raw_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 16.503 | point | registered:per-seed
0082| C15 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"alignment_raw_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 19.633 | point | registered:per-seed
0083| C16 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"alignment_abstain_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 15.445 | point | registered:per-seed
0084| C17 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"alignment_abstain_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 16.337 | point | registered:per-seed
0085| C18 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"alignment_abstain_U32_minus_U1":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 19.406 | point | registered:per-seed
0086| C19 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"alignment_raw_Uall_minus_U32":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 5.395 | point | registered:per-seed
0087| C20 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"alignment_raw_Uall_minus_U32":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 6.951 | point | registered:per-seed
0088| C21 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"alignment_raw_Uall_minus_U32":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 7.670 | point | registered:per-seed
0089| C22 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.941 | point | registered:per-seed
0090| C23 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.947 | point | registered:per-seed
0091| C24 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.954 | point | registered:per-seed
0092| C25 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"R2_above_09":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.822 | point | registered:per-seed
0093| C26 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"R2_above_09":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.834 | point | registered:per-seed
0094| C27 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"R2_above_09":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.866 | point | registered:per-seed
0095| C28 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261006":\{"R2":.*?"holdout_R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.39 | point | registered:per-seed
0096| C29 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261007":\{"R2":.*?"holdout_R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.89 | point | registered:per-seed
0097| C30 | value | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | "20261008":\{"R2":.*?"holdout_R2":\{"ci95":\[[^\]]*\],"mean":(-?\d+\.\d+) | 0.86 | point | registered:per-seed
0098| C90 | sha | T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md | 082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b
0099| C91 | sha | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | c5ae8315cd71ee46f5eb8361aea72a979803add555c261ed44beabbddbc7945e
0100| C92 | line | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-joinx-r2\joinx.json | 1 | contains ""sentence_B_clause":"reached 0.80","status":"complete""
0101| C94 | sealed | 83a6dcb9c8f449c9ea3e4095df12875ce27ca3239df129919c98902f5687978e | 0.60
0102| C95 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 187 | contains "U1 对所有列求精确平均"
0103| C96 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
0104| C97 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\LAYOUT.tsv | 58 | contains "ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c"
0105| C98 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\extract_code.py | 1 | contains "the exact bytes placed on 241"
0106| C99 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 44 | contains "if D.shape[1]<32:return {}"
0107| C100 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 52 | contains "vals=[float(transform(deletions.max())),math.fsum(transform(colmax).tolist())/len(colmax),"
0108| C101 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 50 | contains "for suffix,clamp in [('raw',False),('abstain',True)]:"
0109| C102 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 196 | contains "不回退时，一列对删除的六个点全负"
0110| C103 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 26 | contains "values=dict(R2=fit['R2'],R2_above_09="
0111| C104 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign.py | 80 | contains "'donor_gain', 'donor_loss', 'switch_L',"
0112| C105 | line | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r7.md | 51 | contains "三颗各自的投影都完成了"
0113| N02 | nocode | 作者对保管规则、约定和自己读前判断的说明
0114| N03 | nocode | Claude Science run_dc0ajyvh858ary4vyqdeg3c81q（本机，2026-12-23）及同日在本机用只读脚本从原件读出并复算的输出，不在 T5 内
0115| N04 | nocode | 作者对这份文件里有什么、没有什么，以及自己读了什么、没读什么的说明
0116| N05 | nocode | 作者的读法、范围说明和对代码的转述
0117| N06 | nonvalue | −0.028,17.288,6.672,23.933 | 三颗逐颗均值的算术平均，由 N03 那次运行算出，原件里没有这四个数
0118| N07 | nonvalue | 0.133,17.063,6.672,23.868 | 三颗逐颗均值的算术平均，由 N03 那次运行算出，原件里没有这四个数
0119| N08 | nonvalue | 0.80 | 登记子句原文里的档位阈值，不是读数
0120| N09 | nonvalue | 0.9 | 字段定义里的阈值，不是读数
0121| N11 | nonvalue | 0.60 | 读前判断里的主观概率，摘要见 C94，不是读数
0122| N10 | nonvalue | 0.99 | 对六个中位数给的一个下界，六个值由 N03 那次运行读出，都在这个数以上
0123| ```
~~~~

## B5: T5/cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
sha256 of the original file: 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b; 198 lines.

~~~~text
0001| # Registration addendum v0.10 (freeze candidate, not frozen): pre-registered replication of an exploratory finding on the sign of deletion effects
0002| 
0003| v0.10 written 2026-11-22 14:44–14:47 (UTC+08:00). It applies to v0.9 (`4600a6e2…`) the three wording corrections adopted in `GATE_REBUTTAL03_REPLY.md` after the checker's reply to `REBUTTAL_03_CHECK_v0_8.md`. v0.9 applied the corrections of `GATE_SCIENTIFIC_CHECK_v0_8.md` (scientific check `CHECK_v0_8.md`, SHA-256 `c09b3711f80886288eb796ad4cd20664b8e073c7bb1a3d05772075a4faf34f5a`) to v0.8 (`42b0d6ec…`). v0.5–v0.7 are withdrawn.
0004| 
0005| v0.8 keeps the scientific core and moves implementation detail to an implementation specification that is bound at freeze (section 8). Changes of substance:
0006| - the remainder bound and the bound-certified share K (sections 0 and 3);
0007| - the donor comparison is reported as a descriptive table entry only.
0008| 
0009| The reasons are recorded in `RETROSPECTIVE_2026-11-22_review_driven_decisions.md` and `GATE_REBUTTAL_REPLY_RECHECK.md`.
0010| 
0011| **Binding conditions.** This addendum becomes binding only after a scientific check, the lead's approval of its exact bytes and an external timestamp. Until then, no truth of S1, S2 or S3 is read for this analysis. S4 uses the nuPlan development truth already read for CL474.
0012| 
0013| ## 0 Origin, identities and claim
0014| 
0015| **Research question served.** Outside a narrow band (section 0), the sign of a deletion's effect on the error is fixed by the component of the prediction shift along the realised future error direction; inside the band the error magnitude can affect the sign. This offers a geometric account consistent with the prior finding that deletion effects were more predictable in magnitude than in sign (Beyond Accuracy, Park et al., NeurIPS 2026): outside the band the sign depends on the realised future error. This addendum measures how often the sign is fixed in this way at new sites. It does not itself test whether decision-time inputs can predict the error direction, or whether a policy can realise hindsight gains; those questions are outside this addendum.
0016| 
0017| **Discovery.** CL474 is a post-hoc descriptive analysis on the AutoBot nuPlan development set (three seeds), designed after related development results had been seen. It is exploratory.
0018| 
0019| **Quantities.** For one action, at each scoring frame t:
0020| - e_t = baseline best-mode error (prediction − truth), in metres;
0021| - δ_t = displacement of the action's best mode from the baseline best mode;
0022| - D = 1000·mean_t(|e_t| − |e_t + δ_t|), in mm;
0023| - g = −1000·mean_t ê_t·δ_t, with ê_t = e_t/|e_t| (zero if e_t = 0).
0024| 
0025| At each frame with non-zero baseline error, the contribution to g is the first-order change in gain along the displacement, i.e. the first-order reduction of the error norm. At a frame with zero baseline error that contribution is set to zero; such frames are counted (section 3).
0026| 
0027| **Identity and bound.** For each frame, 0 ≤ |e_t + δ_t| − |e_t| − ê_t·δ_t ≤ b_t, where b_t = min(|δ_t|²/(2|e_t|), 2|δ_t|), and b_t = 2|δ_t| when e_t = 0.
0028| - The lower bound follows from convexity of the norm.
0029| - The upper bound follows from concavity of the square root and from the triangle inequality.
0030| - Averaging over the frames and multiplying by 1000 gives, in exact arithmetic,
0031| 
0032|   **g − B ≤ D ≤ g**, with B = 1000·mean_t b_t.
0033| 
0034| **Consequences.**
0035| 1. D > 0 implies g > 0. Agreement on gains is guaranteed and is not evidence.
0036| 2. g < 0 implies D < 0.
0037| 3. g > B implies D > 0.
0038| 4. The sign of D is therefore certified by g except in the band 0 ≤ g ≤ B. Every harmful deletion (D < 0) with g ≥ 0 lies in that band.
0039| 
0040| **What is tested at new sites.**
0041| - L: among harmful deletions (D < −1 mm), the share with g < 0.
0042| - K: among deletions with |D| > 1 mm, the share whose sign is certified by the bound (g < 0 or g > B).
0043| - A descriptive donor comparison.
0044| 
0045| **Development values.**
0046| - L_seed lies in [0.9215, 0.9231], [0.9157, 0.9186] and [0.9130, 0.9151] for seeds 20261006, 20261007 and 20261008 respectively. These are outward-rounded bounds from the stored aggregates; exact values come at anchor step 2.
0047| - K and the donor values are not yet computed.
0048| 
0049| **Not claimed.**
0050| - That g is a decision-time predictor (it uses the truth).
0051| - Approximate linearity in magnitude.
0052| - That the published magnitude result is reproduced. The CL474 pooled Spearman of |D| against movement was 0.645, against 0.82–0.89 in prior work. Comparability depends on the published definitions.
0053| 
0054| **Frozen registrations.** No registered element of any frozen registration changes.
0055| 
0056| ## 1 Definitions (the reference files govern)
0057| 
0058| | File | SHA-256 |
0059| |---|---|
0060| | `cl474_core.py` | `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945` |
0061| | `cl474_run.py` | `ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99` |
0062| | `report.py` | `34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844` |
0063| | `cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
0064| 
0065| 1. **Population.** The site's frozen eligible windows with all first 30 scoring frames valid. S0 is the unique row with action type 0. Use the first 30 output frames and the first two coordinates, as float64.
0066| 2. **Coordinates.** The target agent's heading-aligned frame at prediction time, as produced by each site's pipeline. Each site's release record confirms this.
0067| 3. **Best mode, D, ê, g, switch.** As in `cl474_core.best_mode` and `window_fields` / `project` (`cl474_core.py:11-16, 19-38`). The probability winner is retained on an exact ADE tie; otherwise the first argmin is used.
0068| 4. **B.** As in section 0, computed from the same baseline and action best modes as D and g.
0069| 5. **Actions.**
0070|    - Primary: rows with `a_type == 1` in every eligible window.
0071|    - The window candidate count L_w is read at `cl474_run.py:138`; it is distinct from the statistic L.
0072| 6. **Comparisons.** Tier comparisons use exact rational arithmetic on integer counts.
0073| 
0074| ## 2 Primary statistic and readings
0075| 
0076| **L_seed.** Among primary actions (six-mode, deletion) with D < −1 mm, the count with g < 0, divided by the count of those actions.
0077| 
0078| **Interpretable seeds.**
0079| - S2–S4: the three registered seeds.
0080| - S1: as in section 5.
0081| 
0082| **L.** The arithmetic mean of L_seed over the interpretable seeds. If any interpretable seed has no action with D < −1 mm, L is NA. In the sentences, "mean loss-side sign agreement" means L as defined here.
0083| 
0084| | L | Reading |
0085| |---|---|
0086| | L ≥ 0.80 | Confirmed: for most deletions that raise the error by more than 1 mm, the prediction shift has a positive component along the window's own realised error direction, i.e. to first order it moves the prediction further from the truth (g < 0); g < 0 always implies that the deletion raises the error. |
0087| | 0.50 ≤ L < 0.80 | Partly confirmed; the value is reported with the switched / not-switched split. |
0088| | L < 0.50 | Not confirmed at this site. |
0089| 
0090| **Seed rule.** If any interpretable seed's L_seed lies outside the site's tier interval, the reading carries "on average across seeds", and each seed's value is printed.
0091| 
0092| **Lines.**
0093| - The lines are predictions from the discovery data. They correspond to CL474's p lines 0.90 / 0.75 in the reference case of a 0.5 gain share in each seed, through the within-seed identity p_i = q_i + (1 − q_i)·L_i.
0094| - They were set with the development L (about 0.91–0.92) known; this is disclosed.
0095| 
0096| **Reporting.** Sites are read separately, never pooled, and all are reported.
0097| 
0098| ## 3 Secondary statistics (per seed, and means over interpretable seeds)
0099| 
0100| 1. **K, the bound-certified share.** Per seed, among primary actions with |D| > 1 mm, the share with g < 0 or g > B. K is the mean of these shares over the interpretable seeds; S1 with one passer reports the seed value only. Also reported:
0101|    - the count in the band 0 ≤ g ≤ B and the distribution of D there;
0102|    - the count with g = 0;
0103|    - per seed, among windows contributing at least one primary action with |D| > 1 mm, the number of (window, scoring frame) pairs with exactly zero baseline best-mode error.
0104| 
0105|    K has no line.
0106| 2. **p.** Among primary actions with |D| > 1 mm, the share with sign(D) = sign(g). It is printed with "agreement on gains is guaranteed by D ≤ g" and given no tier name.
0107| 3. **Switch split.** L and K within switched and within not-switched actions (switch = change of best-mode index).
0108| 4. **Top-1 version.** L and K with the probability winner in place of the best mode, using the S0 Top-1 error direction.
0109| 5. **Donor comparison (descriptive table entry; no criterion and no dedicated sentence).**
0110|    - On primary actions with |D| > 1 mm whose window has a non-empty donor pool, the donor directions replace ê_t.
0111|    - Reported: the three-sign total variation TV_donor = ½ Σ_s |Δ_s|, where Δ_s = rate of sign s among gains − rate among losses, together with the three Δ_s. The own-direction values TV_own and Δ_s,own are computed on the same actions.
0112|    - For one projection sign under equal class priors, the optimal balanced accuracy is (1 + TV)/2.
0113|    - Donor rules are in section 5.
0114| 6. **CL474 companion table.** The `Group.finish` output (`cl474_core.py:113-124`) for {top1, min6, fixed6} × {delete, legal_delete, replace}, for continuity with CL474.
0115| 7. **Intervals.** Descriptive 95% window-cluster bootstrap percentile intervals for L, K, p and TV, with donor draws held fixed. The procedure is fixed in the implementation specification. Intervals change no reading.
0116| 
0117| ## 4 Placement and sentences
0118| 
0119| **Table.** A separate main-text table, "Pre-registered replication of an exploratory finding: sign of deletion effects", with rows for the development discovery (exploratory), S1, S2, S3 and S4. Every row is printed, whatever its outcome. It is not merged with the policy-endpoint tables.
0120| 
0121| **Sentences.**
0122| - **A (always):** "On the AutoBot development set where the pattern was discovered, mean loss-side sign agreement was L = {value}."
0123| - **B (S1 and S2, in that order):** "At {site}, mean loss-side sign agreement {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})."
0124|   - Add the seed qualifier when the seed rule applies.
0125|   - Add the S1 two-of-three label where section 5 requires it.
0126|   - An unavailable site is written as "At {site}, the reading is unavailable ({reason})."
0127|   - Only if both S1 and S2 have a reading and neither reaches 0.80, B is preceded by "No confirmatory site reached the confirmation line L ≥ 0.80."
0128| - **C (always):** "On the same held-out recordings as S2, the second architecture gave {B's clause form for S3}."
0129| - **D (always):** "A same-sample check on the second architecture, on the development windows, gave {B's clause form for S4}; it is not an independent replication."
0130| - **K (each site with a site value):** "Among deletions with |D| > 1 mm, the mean across interpretable seeds of the fraction satisfying g < 0 or g > B was K = {value} (seed range {min}–{max}). Either condition guarantees that D and g have the same sign." Section 5's two-of-three label and single-passer rule apply.
0131| 
0132| **Small cells.** Values covered by a site's small-cell rule are suppressed, and dependent sentences give the reason only.
0133| 
0134| ## 5 Sites
0135| 
0136| | # | Site | Status |
0137| |---|---|---|
0138| | S1 | AutoBot, WOMD evaluation set, seeds 20261006/07/08 | Confirmatory |
0139| | S2 | AutoBot, nuPlan held-out recordings, ego | Confirmatory |
0140| | S3 | Wayformer, the same held-out recordings | Secondary (architecture); S2 and S3 together are one independent sample |
0141| | S4 | Wayformer, nuPlan development set | Pre-registered same-sample check; not an independent replication |
0142| 
0143| **S1 seeds.**
0144| - The interpretable seeds are those that pass the host usability gate (`SPEC_WOMD_READER_v0_3.md`, SHA-256 `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`, row 007 and line 59). A gate value of NA counts as a fail.
0145| - Site means and readings exist only with at least two passers.
0146| - With exactly two, every table and sentence showing combined results carries "two of three registered seeds passed the usability gate".
0147| - With one, only that seed's values are reported and no reading is made.
0148| - Failed seeds are printed as "archived, not interpreted".
0149| 
0150| **S1 computation.**
0151| - A new hook after item 12 in the WOMD reader computes all quantities inside the single read per seed, from the formal ledger and in-memory truth (`womdr/seed_main.py:285-291`, `womdr/item12.py:54-58`).
0152| - Donor directions come from item 12's actual draws (`womdr/item12.py:71-73, 89-91`).
0153| - Outputs are written only through rows added by a reader specification amendment.
0154| 
0155| **S2.**
0156| - Computed inside the single label join of `HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` (SHA-256 `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`, §1.5), after policy choices are sealed.
0157| - Requires a versioned amendment of that registration, bound at 7b, which adds the needed ledger fields and outputs.
0158| 
0159| **S3, S4.**
0160| - A versioned revision of the Wayformer plan v1.0 (SHA-256 `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e`) binds the same items.
0161| - It is time-stamped before the earlier of: the AutoBot held-out reveal, and the first formal Wayformer label.
0162| 
0163| **Donor rule, nuPlan sites.**
0164| - `cl240_core.speed_tier` and `donor_pools`: same speed tier, different vehicle-day, ranked by baseline Top-1 error, up to 20 nearest.
0165| - 20 draws per window by `cl240_core.stream(seed_no, k)`.
0166| 
0167| **Empty pools.**
0168| - A window with an empty pool keeps all its actions in L, K and p, and contributes nothing to the donor entry.
0169| - Empty-pool windows are counted and reported. This replaces the exception at `cl474_run.py:129-130`.
0170| 
0171| ## 6 Disclosure (added by this addendum)
0172| 
0173| "We found the sign pattern post hoc on AutoBot nuPlan development windows. The inequality g − B ≤ D ≤ g holds by construction; it guarantees agreement on gains and certifies the sign wherever g < 0 or g > B. We pre-registered the loss-side criterion for the WOMD evaluation set and the nuPlan held-out recordings. The Wayformer held-out analysis uses the same recordings as AutoBot, and the Wayformer development check reuses the discovery sample. Before registration we knew approximate development ranges of the donor positive-rate difference (about 0.004–0.045, assuming no exact-zero projections). We considered converting an earlier 0.05 agreement tolerance into a 0.10 tolerance on that difference, and registered instead a descriptive donor comparison without a threshold. Development values are not counted as a test."
0174| 
0175| ## 7 Discipline for truth reads
0176| 
0177| 1. **Reference values.** Read by script from hash-bound files and logged; none is typed by hand.
0178| 2. **Anchor step 1 (before freeze, no truth).**
0179|    - On the AutoBot nuPlan development ledgers with `cl474_run.py`'s dry truth, the new module reproduces the CL474 aggregates exactly.
0180|    - On synthetic trajectories, every new statistic equals its analytic value, including g − B ≤ D ≤ g.
0181| 3. **Anchor step 2 (after freeze, before any site read).** Three development-truth accesses, one per seed, approved 2026-11-22 12:31 and logged.
0182|    - **CL474 aggregates.** `seeds.<s>.metrics`, `seed_mean` and `primary` equal `RESULTS_CL474.json` (SHA-256 `4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1`).
0183|    - **Integer check of L.** Read N, h and M from `seeds.<s>.metrics.min6.delete.sign.1.all`; set H = round(N·h) and B₀ = round(N·M). Require:
0184|      - the observed gain count P ∈ {B₀, N − B₀};
0185|      - loss hits = H − P;
0186|      - L_seed = (H − P)/(N − P).
0187|    - **Bound check.** No action violates g − B ≤ D ≤ g, beyond a floating-point tolerance fixed in the implementation specification.
0188|    - The development row is filled from these values.
0189|    - Any failure blocks all site reads pending a ruling.
0190| 4. **Single read.** One authorized label access per site and seed. A failure of this addendum's computation does not stop the host's registered endpoints. There is no re-read without a ruling.
0191| 5. **Implementation specification.** The implementation specification and the module code are hash-bound at freeze. Executors follow check discipline v1 (`DISPATCH_CHECK_DISCIPLINE_v1.md`, SHA-256 `cdb9750d97e0069113934a393bc3d03de4e661d32fe76d29e43bdb4b17822924`).
0192| 
0193| ## 8 Not verified
0194| 
0195| - The held-out and Wayformer ledgers.
0196| - The held-out reader entry point.
0197| - Exact development L, K and donor values (computed at anchor step 2).
0198| - The published movement definition.
~~~~

## B6: T5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md
sha256 of the original file: e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd; 336 lines.

~~~~text
0001| # NDPNet and DenseTNT WOMD analysis contract — r3
0002| 
0003| Tier 1 - A wrong transfer of a score, population or baseline changes the scientific estimand; recovery is document correction before any scoring [N01].
0004| Action: none
0005| Kind: version-page
0006| 
0007| Document preparation followed research-core and CL635 check discipline v4 [C18][N01]. The earlier review used reviewer tools v5; this revision uses v6 [C510][N01]. The controlling analysis dispatch is bound as C00; this contract delivers definitions and dependency dispositions, not model-specific signoff or authority for prediction, fitting, truth access or a new experiment [C00].
0008| 
0009| This revision accepts the score definitions and the W contrasts from the executor’s submission [C45][C46]. It corrects the dependencies of round two, restores the ordinary pairwise transfer, resolves the CV interval convention and specifies the two matched-action selectors. It records the scientific dispositions of both consultations [C47][C48][C29]. The freeze record will identify the exact approved files and review receipts [C509]. Separate model-specific signoff governs subsequent use [C00].
0010| 
0011| Revision r3 binds the items the owner approved on 2026-12-06 [C55][C56]: the third seed 20261008 under the registered three-seed rules (E5, E8, K3a, K3b); the one-to-one K31 binding of the noise and count controls (K2); projection–sign extension sites S5 and S6 with site indices 5 and 6 (K4, K5). It also binds the order the owner set on 2026-12-11 [C57][C58]: each seed's first truth read computes the main-ledger readings without waiting for noise products, and noise production follows main-ledger production, not access to the main readings. Under the coordinator's sequence accepted by the owner [C219][C220][C221], each seed has at most three reads in order: main readings, the registered 0.1 m noise reading subset, and display-only curves (K1 and T1–T4)[C310]. Rows outside these, and outside the dependency and counterexample lines named in the r3 change list, keep their r2 text [N01].
0012| 
0013| ## Reading and applicability
0014| 
0015| **R** denotes a prior registered rule, **A** its explicitly labelled new-model adaptation, and **H** a subsequent hypothesis requiring its own design and authority [N01]. An R citation supplies the original definition, not evidence that a new model has replicated its result [N01]. Each row below gives the rule, its producer/consumer or source clause, decision inputs/cost, fit/outcome requirements and permissible interpretation [N01]. Costs are predictor forwards beyond S0, not measurements of elapsed time [N01].
0016| 
0017| The premises are the controlling dispatch and consultation decisions (scope), base WOMD registration and addendum 04 (estimands and inference), CL156 (nuPlan policy template), accepted A/B review (native inputs/action identity), and the cited feature, score, arm and aggregation consumers (transfer limitations) [C00][C01][C02][C04][C05][C07][C08][C15][C19][C29]. Scientific sources and CL699/CL698 supply interpretation and strengthening boundaries; planted-signal and projection documents supply their original applicability limits [C03][C16][C23][C39][C40][C41][C42][C43][C44]. The claims block binds the source files and the decisive score-producing/consuming lines [C30][C31][C32][C33][C34][C35][C36][C37].
0018| 
0019| Step 0 disposition: the source differences below are real adaptation requirements, not evidence contradicting the controlling dispatch [C00][C29]. No new measurement of training completion, formal ledgers, CV gates, calibration tables, perturbations or evaluation futures is asserted here [N01]. Protected outcomes and remote state remain unread for this assignment; availability below means a required product, not an observed artifact [C00][N01]. Operational clauses and cited code were inspected; this document does not claim a complete audit of every training implementation or an execution validation of a future reader [N01].
0020| 
0021| ## Population, geometry and scores
0022| 
0023| | ID / status | Rule, source and producer → consumer | Decision inputs and cost | Fit / outcome, population and permissible statement |
0024| |---|---|---|---|
0025| | P1 A | Bind model, seed, window, SDC, raw20 pose and ordered physical action; raw0–20 inputs, six native raw21–80 paths, score only raw21–50 [C00]; use the accepted K31 roster and ruled outside ties, never a fresh ID sort; A/B review → prediction ledger → all endpoints [C00][C04][C13] | Histories, map and physical action; each requested ledger action costs one forward [C13] | Retain 5,858 IDs, including 3,247 replacement-eligible and 2,611 without outsiders before final truth filtering; later apply the registered 30-valid-frame rule, reporting retained/final/eligible/abstaining counts per model and seed; the raw80-valid training restriction on 387,903 centers is not an evaluation filter [C00][C01][C17] |
0026| | P2 R/A | Native Top-1 is the first maximum of each action's stored scores; J_a = 1000 mean over 30 frames of Euclidean distance between its path and logged SDC future in world metres; ledger → CL436 scoring [C07][C13] | Own scores determine the winner, not cross-action score magnitudes; strictly increasing transforms preserving precision and ties preserve this choice; no additional forward beyond the chosen action [C00] | Outcome units mm, common final support; truth enters J only at authorized scoring [C00]; minADE@6 minimizes whole-path ADE, never per-frame minima; cross-action native slot numbers do not establish mode correspondence [C00][C07] |
0027| | P3 R/A | Position features: translate by raw20 SDC and rotate to x forward/y left; displacement/error/axis vectors rotate without translation; forecast indices 9,19,29 represent 1,2,3 s; feature producer → ridge/residual/correction consumer [C00][C05][C06][C08] | Pose, history and S0 geometry; zero extra forwards [C00] | Corrections are constructed in that heading frame and transformed consistently for world-frame ADE; a frame/sign mismatch changes the tested intervention [C00][N01] |
0028| | P4 A | Keep all six emitted native slots, including legitimate repetitions; unweighted endpoint x/y population SD at raw50 uses ddof=0; CL244 s0_summary → F0 assembly [C06][C33] | Six S0 paths, native winner; zero extra forwards [C00] | Geometric spread is not uncertainty calibration; H_nat = J0 − min_k J(T0k) also uses the native S0 winner; truth-only six-path oracle is not a decision rule [C00][C02] |
0029| | P5 A main | **F0-29** on eligible windows: 18 K31 context + N/100,L/100,v0 + six Top-1 xy coordinates at 1/2/3 s + two unweighted endpoint SDs; CL279 assembly and CL244 s0_summary → CL436 arms [C00][C05][C06][C34] | History/context, S0 geometry and within-S0 winner; zero extra predictor forwards to form the prior [C00] | Original eligible F0 has 36 columns, not 18; omit six numeric scores and the top-two gap, keeping the winner; separate all-window metadata is not the eligible design matrix; fit all dependent arms on this fixed main view [C00][C05][C29] |
0030| | P6 A sensitivity | **F0-36-weight6** restores six q values and largest-minus-second-largest q in original F0 positions; NDP q=s/sum(s) for focal-head sigmoid scores, DenseTNT q=exp(s−logsumexp(s)) over six emitted full-grid log scores after NMS; native producers → F0 consumer [C00][C10][C11][C12][C30][C31][C32][C33][C34] | Normalize each S0 independently, preserve native order/winner and repeated slots; zero extra predictor forwards, additional separate nested fits [C00] | Refit N6 and S separately on the same support/folds and compare W4/W2 with F0-29; never select the main view from outcomes; these are weight conventions, not calibrated probabilities; a unique-candidate conditional reading requires distinct candidate IDs; agreement supports robustness to this one numeric representation; divergence identifies dependence on that representation at the observed resolution. Both priors still see S0/history only. The magnitude comparison addresses neither calibration quality nor ledger H1 [C00][C29][N01] |
0031| | P7 R unavailable | Literal pwADE = sum_k p_k ADE(T_k,y), not ADE(sum_k p_k T_k,y); F1 weighted mixture offsets, dispersion, top weight and entropy depend on a numerical weight law; CL436 scoring and CL248 f1_extra consume it, with the latter dividing by sum [C07][C09][C35][C36] | Legacy six-way law is not supplied by either native score producer [C10][C11][C12] | Mark exact legacy pwADE and probability-derived F1 replication unavailable; q analogues require a separately justified question; no calibration, entropy, reliability, probability-mass or normalization-sweep outputs are assigned [C00][C29] |
0032| 
0033| ## Decision rules and calibration
0034| 
0035| | ID / status | Rule and source / consumer | Decision inputs and forward budget | Fit, support, baseline and interpretation |
0036| |---|---|---|---|
0037| | D1 R/A | S0 and R_swap: preserve native S0; uniform replacement uses the exact mean over the full eligible R menu, not Monte Carlo; CL156 policy template → physical-action ledger and CL436 items18 [C15][C13][C14] | S0: zero extra; a sampled executed R: one extra; its exact expected outcome requires all nL replacement forwards in the ledger [C00][C15] | All-final reporting with empty-menu gain zero; R_swap measures uniform intervention, not an oracle; CL156 is a nuPlan template rather than an original WOMD registration [C00][C15] |
0038| | D2 R/A | H_cv uses historical relative position/velocity and closed-form minimum separation over 0–3 s; choose the least close incumbent and closest outsider in their registered first-tie order, score their separation difference in metres, act strictly above tau; CL156 P5–P6 [C15] | Raw19/20 valid ego/actor history for scoreable motion, registered roster/outside order; zero candidate-query forwards to choose, at most one extra to execute [C15][C00] | No eligible/scoreable pair means abstain; retain zeros in all-window utility/action rate; tune the gate only on inner-held-out training scenarios [C15]; tau=0 is the named descriptive rule, not a substitute selected after results [C15][N01] |
0039| | D3 R/A | G_direct fits replacement Top-1 gains from histories/context/ranks; P_del fits deletion gains and chooses the maximum-scored deletion only on replacement-eligible windows [C15]; G_rank remains exploratory; CL156 P2–P6 and CL162 features [C15][C28][C00] | Histories and physical ranks, no held-out future or target-action output to select; at most one extra forward to execute; training labels require appropriate action ledgers [C15] | Recompute N=n+L excluding SDC, L, context summaries and slot/31; outside ranks follow actual registered order rather than a new distance/ID sort; do not copy K14 arrays; all-window abstentions contribute zero gain relative to S0 [C00][C04][C28] |
0040| | D4 R/A | First-policy fitting: source MLP LayerNorm→64 SiLU→32 SiLU→1, weighted MSE labels divided by 100 and predictions restored to mm; AdamW lr=0.001, betas=(0.9,0.999), eps=1e-8, weight decay=1e-4, batch 8192, snapshots 1000/3000/10000 from the same path[C425][C410][C411][C412]; CL156 [C15] | Histories/context and training-fold gains only; fitting cost separate from execution budget [C15] | Transfer day hierarchy to scenario-equal weights, equal action weights within scenario; weighted fit-side float64 standardization, near-zero SD below 1e-6 mapped to zero, clip ±10 then float32; source dimensions h16/c6/context18/rank5 remain distinct from F0; this is a labelled WOMD/K31 adaptation [C15][C28][N01] |
0041| | D5 R/A | Gate grid: +infinity; target rates {0.01,0.02,0.05,0.10,0.15,0.25,0.35,0.50,0.75,1.00} via type-7 quantiles with rate 1 mapped to −infinity[C413][C414][C415][C416][C417][C418][C419][C420][C421][C422]; finally zero; strict score>tau; CL156 P6 and A04 section 6 [C15][C02] | Use finite inner-held-out eligible scores, never outer-test score quantiles; no random splitting of ties [C15] | Empty score set means all-abstain; retain duplicate grid entries; maximize zero-extended scene-equal utility, tolerance 1e-6 mm then lower action rate, smaller training budget, smaller grid index for first policies; preserve each A04 arm's own tuning/ties rather than imposing this first-policy tie rule on all arms [C15][C02] |
0042| | D6 R/A | C-train: per-model/per-seed training-SDC error e=t0−y, speed v>=0.5, nine linear-quantile cuts defining P10 with search-right[C311]; median 30×2 error in each stratum, each at least five finite rows; A04 section 5 → CL436 calibration consumer [C02][C08] | S0 and speed, zero extra predictor forwards after fitting [C02] | Needs the seed's actual training-SDC error table and speed cuts, not the center manifest; v<0.5 is uncorrected, otherwise subtract fitted bias[C312]; missing/invalid table leaves C-train, W3 and dependent contrasts pending, never substitute C-eval or a zero table [C00][C02][C08] |
0043| | D7 R/A | C-eval: eligible fit-side native errors, speed P10 median with P3 fallback when the fine stratum is empty; both empty or nonfinite is a stop; apply to all final windows, including ineligible ones; A04 sections 5–6 → CL436 arms [C02][C08] | S0/history/speed, zero extra predictor forwards; future only on permitted calibration-fit scenarios [C02] | e=t0−y, residual r=e−bias; nested training residuals require their own exclusion fits, not one global calibration; C-eval defines the baseline for N6/S and related residual arms [C02] |
0044| | D8 R/A | Fold = integer SHA-256 of UTF-8 concatenation of `womd-fold-v1\|` and scenario ID, modulo 5; fit separately for every model/seed; A04 sections 5–6 [C02] | Decision sees only its fitted objects and permitted inputs; held-out future is used only for outcome scoring [C02] | For outer fold a and inner b exclude both from standardization, calibration residual construction and ridge fitting; choose hyperparameters/gates on the union of inner-held-out predictions, refit excluding a, retain numerical tau; ridge uses fit-side mean/SD, zero constant columns and unpenalized target mean, not the clipped policy-MLP standardizer [C02][C06] |
0045| | D9 R/A | N6: fit the F0 residual ridge, alpha in {0.1,10,1000,100000,10000000}[C313]; per speed stratum obtain first right singular axis of uncentered residuals, orient sum of x components nonnegative and scale mean per-frame norm to 1; step uses median residual norm m_k in mm; A04 section 6 → CL259 controls [C02][C38] | F0-29, speed and fitted r_hat/axis/m_k; zero extra predictor forwards [C00][C02] | Correction = (kappa m_k/1000) sign(inner(r_hat,axis)) axis, subtracted from C-eval path; kappa={0.05,0.1,0.2,0.3,0.5,0.75,1}[C314][C315][C316][C317][C318][C319]; gate abs(inner)>tau; missing stratum or zero inner product receives NaN decision score and abstains before gate construction; inner tuning uses registered utility/ties, not an outcome-selected new grid [C02][C38] |
0046| | D10 R/A | S scores real replacements using pseudo-target t0−lambda r_hat, lambda={0.1,0.2,0.3,0.5,0.7,1,1.5,2}[C320][C321][C322][C323][C324][C325]; first maximum among replacements in numeric (slot,outside-index) order, then strict score>tau; CL243 dhat/best_first → CL436 arms [C02][C27][C37][C08] | Same prior columns/source as N6 but own tuning; reads real candidate Top-1 paths, up to nL extra forwards to execute selection even though prior formation uses only S0 [C00][C02] | Never add S0 to the maximization or depend on SQLite lexical collation; score the fired increment against calibrated residual target t0−r, then add C-eval gain for total gain vs S0; abstain/ineligible returns C-eval with increment zero, not necessarily total zero [C00][C02] |
0047| | D11 R/A | C(F0), CG(F0), N1–N5 retain their A04 transformations and own gates/tuning; C includes lambda=0; CL244 ridge, CL248 CG and CL259 controls → CL436 arms [C02][C06][C09][C38][C08] | Main F0-29 propagates into all parent residual fits; N1 fixed norm, N2 clipping, N3 temporal projection, N4 S0 native-offset span, N5 longitudinal cap; zero real-menu forwards for these corrections [C02][C38] | Report as descriptive controls on all-final support relative to C-eval, with ineligible baseline; their final Top-1 outcome does not make them independent of the prior definition; no weight-sensitivity expansion for these arms [C00][C02] |
0048| | D12 R/A | S_donor selects first different-scenario same-P3 donor by registered speed-rank rule without donor future, applies donor action offset to recipient residual; M1 rescales r_hat direction on N6-active windows, retaining N6 when its norm is zero; M2 transfers residual prediction using fits excluding both recipient outer fold and donor fold, recipient axis/m_k and regating; A04 section 6 → CL436 arms [C02][C08] | S_donor requires donor menu products; M1/M2 require fitted priors and specified donor support; distinguish these decision-time donors from truth-residual placebos [C02] | Missing decision donor means specified abstention; keep same N6 alpha/kappa/numerical tau where required; all inherit F0-29 and return C-eval for ineligible/closed-gate rows [C02][C00] |
0049| | D13 R/A | N6-1se keeps N6 alpha/kappa and chooses among U>=U*−SE the least-active gate then smallest grid index; SE is selected N6 inner-row sample SD/sqrt(n), all scenarios including zeros, n<2 stops [C02]; A04 section 6 [C02] | Same S0 inputs/fits and zero extra forwards as N6 [C02] | Descriptive tuning sensitivity, not a new main endpoint or proof that a gate generalizes across models [C00][C02] |
0050| 
0051| ## Hindsight, contrasts and inference
0052| 
0053| | ID / status | Definition and source / consumer | Information, products and support | Interpretation / disposition |
0054| |---|---|---|---|
0055| | E1 R/A | g_a=J0−Ja, H=max({0} union {g_R}); H_nat as P4; distinguish Hdel (legal replacement-eligible deletion convention) from Hdelall (all physical deletions), and retain Hcomb/order controls in source roles; base sections 3–4, A04, CL436 items18 [C01][C02][C14] | Truth-only oracle; full replacement/deletion/order ledger as relevant; empty R menu gives H=0 and uniform gain=0; report all-final and eligible-conditional means separately [C00] | Ledger H4 compares hindsight opportunity with signed realized gains under stated decision information. H includes abstention and can be zero. Compare raw single-swap policies to their own raw menu bound. H bounds the unchanged raw S0/R outputs [C00][C16]. It does not bound continuous or calibrated-menu outputs; large H means opportunity in that menu, not realized usable information [C00][C16] |
0056| | E2 R/A | W4 = gain(N6)−gain(C-eval), **primary**; A04 section 7 → CL436 arms/joint aggregation [C02][C08][C19] | Paired all-final mm; same calibration and main prior support; zero candidate-query forwards for N6 [C00][C02] | Tests realized residual-direction correction beyond calibration, not the value of the replacement menu [C00][C16] |
0057| | E3 R/A | W2 = gain(S)−gain(N6), **key secondary**; A04 section 7 [C02] | Paired all-final mm, same prior columns but own tuning and S menu-query cost [C00] | Ledger H10 compares these two specified strategies for executing an S0-informed direction. Their fitted priors, scales and gates may differ. W2 is signed with no prescribed ordering; report its own interval/state regardless of W4. A positive W2 supports this menu strategy against this analytic strategy at the reported cost and resolution. Its sign cannot isolate a pure executor effect or answer ledger H1 [C00][C02][C16][C29][N01] |
0058| | E4 R/A | W1 = gain(S)−gain(C-eval), secondary; W3 = gain(C-train)−gain(S0), secondary; A04 section 7 [C02] | W1 needs S/C-eval, W3 needs actual C-train table; pair within identical final support [C00][C02] | W1 alone does not establish selection's increment beyond N6; W3 is pending without its table; W1=W4+W2 for paired point estimates and each common bootstrap draw, not for marginal CI endpoints [C00][N01] |
0059| | E5 R/A | Native Top-1 vs CV usability gate: the directional gate requires the upper endpoint (bootstrap quantile 0.975) of the central paired 95% interval [0.025,0.975] strictly below zero for ADE(model)−ADE(CV)[C326][C327][C328]; base §4 item 2 and CL436 base/joint consumers [C01][C14][C19][C50][C51] | Common final outcomes for each of the three registered seeds; CV uses permitted history [C01][C55] | Report every instance and gate; three passing seeds give three-seed statements; exactly two give statements over those two, with "two of three registered seeds pass" written at each place [C68]; one passing seed gives that seed's values with no W state [C97]; none gives gates and archive-only errors; no pooled W state or Delta with fewer than two passers [C02] |
0060| | E6 R/A | Scene-equal paired resampling, common rows across arms and seeds; PCG64 seed 20261115, first 2000 rows for base quantities followed by 18000 from the same generator for applicable 20000-draw quantities; base/A04 sections 7–8 [C01][C02] | Scenario-wise seed average before resampling; identical scenario identities/folds and paired support required, no seed-wise independently resampled pooled CI [C02][C19] | W intervals are marginal 95%, not simultaneous and not retraining-variance intervals[C329]; applicable addendum noise intervals use their registered 98.75% convention[C330]; undefined required replicate gives an unavailable addendum CI, not silent finite-row deletion [C02] |
0061| | E7 R/A | Delta_W = 1% of passing seeds' mean all-final native Top-1 ADE in mm, fixed across resamples [C02][C331]; W point d and marginal interval [l,u]: take the first matching state in A–E order, even when d falls outside [l,u] [C451]: A l>0 and d>=Delta; B l>0,d<Delta,u>=Delta; C l>0,u<Delta; D l<=0,u<Delta; E l<=0,u>=Delta; nonfinite dependencies NA; A04 section 7 [C02] | At least two passing seeds for pooled scale/states; each endpoint has its own dependencies, not an all-or-nothing deletion of unrelated finite results [C00][C02] | Preserve endpoint-specific readings: A is not a claim that l>=Delta; only appropriate W1/W4 A supports the source's material positive wording with adaptation qualification [C02]; W2 D bounds advantage below Delta and a wholly negative band favors N6; E is inconclusive, not equivalence [C02][N01] |
0062| | E8 R/A | Scope is the three registered seeds 20261006/20261007/20261008 for each new model under the registered three-seed rules: a scenario-wise mean over passing seeds before scene resampling, and every statement naming how many of the three registered seeds pass [C01][C55][C68][C88] | The registered three-seed joint path applies; the joint consumer requires three completed seed status records [C19][C83] | Before any truth read for a model, all three main ledgers must be complete and their readbacks accepted, unless the owner has already entered that model's fallback decision in the ledger before its first truth read; the applicable training and access requirements still apply [C213][C210]. Before all three authorized main reads in the three-seed path are complete, a two-seed interim summary stays internal and out of paper tables [C96]. The owner may select the fallback if the third seed's training or main ledger fails, or if the owner determines before any truth read that the third seed cannot be completed in time [C90][C91][C210]. Restore r2 lines 56 (E5: two-passer label and reporting scope), 59 (E8: require model-specific signoff for the two-seed adaptation), 69 (K3a: the 06/07 pair only), 70 (K3b: original three-seed transfer unavailable), and 90 (joint/noise dependency: original three-seed uses not authorized) for that model only [C200][C210]. The fallback does not confer new access or turn two seeds into support for any three-seed-only claim [C02][C210] |
0063| | E9 R/A | Truth-residual placebo: registered same-P3/different-scenario donors with J0>0, nearest 20 error-rank donors, rescale to recipient J0; sign and 90/270-degree rotations are recipient-menu rescored; A04 item 12a [C02] | Requires truth residuals and the recipient's real raw menu; no new forward once appropriate menu exists [C02] | Preserve actual donor draws, donor-empty counts and defined-subset numerator versus all-final denominator ratio of means; average per-seed ratios, never pool numerator/denominator across seeds; zero denominator NA; no donor availability shrinkage of unrelated primary outcomes [C02] |
0064| | E10 R/A | Speed/acceleration-stratified signed Top-1 and CV residuals at 1/2/3 s, including C-train's distinct training-SDC input; A04 item 12b [C02] | Outcome-based residual description, not decision-time features; zero new forwards with native/CV outputs [C02] | Keep full-final and specified strata denominators; literal probability-weighted-mean version is unavailable under P7; no substitution of a q analogue without a separate scientific question [C00][C02] |
0065| 
0066| ## Required controls and subsequent hypotheses
0067| 
0068| | ID / status | Source and rule / consumer | Additional product and cost | Claim boundary and current disposition |
0069| |---|---|---|---|
0070| | K1 R/A | Same-input retest, specified perturbation noise and round two remain owner-required, distinct from order control, cross-seed transfer and truth placebo; base sections 3–4, A04 items 9–10, CL699 [C01][C02][C03] | Same-input repeatability (base §4 item 1) needs repeat outputs on identical inputs. A04 items 9–10 use their specified noise products, including perturbed ledgers for N2 retest stability [C01][C02]. For original-input round-two N6/S, read existing native action ledgers, history/context, folds and authorized futures for nested fitting and evaluation; the source consumer reads Y0, real paths and S0 six paths from the ledger. This analysis adds zero predictor forwards once those ledgers exist. At decision time S still pays for all queried candidates [C00][C02][C03][C08][C52][C53] | Bind retest/noise products separately from the original-input round-two fit; no inference that calibration gain or oracle headroom certifies strategy sensitivity; do not describe an order change as stochastic retest or truth placebo as a perturbation forward [C00][C03]. Noise products are produced after main-ledger production no longer holds a card, whether or not its main readings are available, and scored in separate authorized reads for the reading subset and the display-only curves (T1–T4); this changes the order and the read count, and the owner requirement stands [C57][C58][C89] |
0071| | K2 R/A | Registered additive and count-matched menu controls (D/U1/U32/Uall and adjacent differences), order control O_i and boundary-swap retain original source roles; base section 4/A04 items 9–10 → CL436 items18 [C01][C02][C14] | Additivity/order and available matched R subsets reuse the real ledger; matched noise menus additionally need noise outputs; boundary swap needs valid incumbent/outside history, absent valid pair is NA [C14][C02] | K31 binding follows each registered rule one-to-one rather than K14 numbers [C55][C61]: N1 draws L_w times per non-ego occupied slot, 31 × L_w per replaceable window, 2,996,460 per seed per delta [C74]; N1b moves all 31 occupied slots in each draw with 31 angles in slot order, experiment 3, as many draws as N1, its joint norm sqrt(31) times N1's and disclosed as in the registered N1b clause [C62][C94]; delta in {0.1, 0.3, 1.0, 3.0} m and epsilon in {0.01, 0.1} m are unchanged [C59][C332][C333][C334][C335][C336]; streams are [20261117, experiment, amplitude index, window index] with the 5,858 windows numbered by scenario_id UTF-8 byte order [C64][C98]; N2 takes one angle per object, occupied slots in slot order then outside candidates in K31 roster order, the same draw for both models and all three seeds [C95]; N2 re-runs native, all legal deletions and all legal replacements without O, 3,150,786 forwards per seed per epsilon [C60][C70]; the candidate-matched version uses final scored windows with L_w >= 32; 1,121 is the input count before final filtering [C452][C453], N1 draws 0–31 per slot (31 × 32 = 992) and the first 992 N1b draws, beside the unchanged U32 [C63][C73][C93]; U1/U32/Uall/D keep their definitions on a 31 × L matrix in place of reshape(14, L) [C82]; reading thresholds are unchanged [C59]; for these two models, use the registered WOMD sentences below with only the slot-count substitutions 14L → 31L and √14 → √31 [C210][C211][C212] |
0072| | K3a R/A ordinary passing pairs | Base §4 item 7, CL168/CL176 wrappers. Within each model, for each of the seed pairs (20261006, 20261007), (20261006, 20261008) and (20261007, 20261008) in which both seeds pass, retain A→B and B→A on the pair's common final scenarios, and list the missing pairs [C54][C88]. For directed raw transfer, select the source seed's positive raw hindsight swap, breaking exact positive ties by smallest outgoing slot then incoming ID in UTF-8 byte order. Apply the identical physical swap on the target and record J0_target−JR_target. Genuine source abstention contributes zero; retain negative target gains [C01][C49][C54] | Both original ledgers and authorized futures, same outgoing/incoming identities; zero new predictor forwards once both ledgers exist. Use the registered base pair quantities, support, scales and intervals. Name every available pair with both directions [C01][C49] | Measures action repeatability across trained instances. The source uses its logged future. Independently maximizing each seed's gain would answer a different question. With fewer than two passing seeds the pair is unavailable [C01][C29][N01] |
0073| | K3b R/A three-seed incoming transfer | On the E8 three-seed path, original T uses T1 records alone for a passing target with two passing incoming sources and identity-matched actions [C02][C511][C512]. T_B is the arithmetic mean of the two directed transfer ratios into seed B [C532]. S, T′ and S′ use the applicable T1 and T3 records [C513] | T_B uses the two incoming transfer ratios from permitted keys and scalars saved by the main reads; S_B with the other noise terms is computed only after the applicable noise reads [C02][C66][C511][C513] | Missing known source yields dependency NA; a documented unavailable input is not an integrity stop; for inputs in place apply the A04 Step 1a precedence. An integrity stop at either amplitude suppresses every item 10 sentence. If an original ledger or winner is implicated, withhold both item 9 and item 10 interpretations pending owner disposition and trace every affected quantity, including previously reported T1 results [C454][C455][C514]. Unrelated W results do not automatically fail [C514]; missing action identity is not abstention; with one incoming ratio missing, T_B and S_B are NA and the remaining ratio is not used in its place [C02][C69]. Under the E8 two-seed fallback no original three-seed transfer/noise conclusion is drawn [C02][C90] |
0074| | K4 R/A, sites S5/S6 bound in K5 | Projection–sign: e=baseline whole-path best-mode error, delta=action best-mode minus baseline best-mode, D=1000 mean(norm(e)−norm(e+delta)), g=−1000 mean(unit(e) dot delta), B=1000 mean min(norm(delta)^2/(2 norm(e)),2 norm(delta)); at e=0 use unit(e)=0 and bound 2 norm(delta); g−B<=D<=g; projection addendum and implementation → reader amendment [C41][C42][C43][C44] | All-deletions primary population, not only replacement-eligible; requires all six native baseline/deletion paths, future and applicable fixed donor draws; Top-1 variant separate; reuse ledger, no new forward [C41][C43][C44]; computed in each seed's main-ledger truth read, in the hook after item 12 [C85] | Lloss=share(g<0 among D<−1 mm), Kcert=share(g<0 or g>B among abs(D)>1 mm); best-mode ties prefer native winner when it is an ADE minimizer, otherwise first minimizer; index switches are not physical mode matching; exact bound is not empirical evidence of a mechanism [C41][C43] |
0075| | K5 R/A extension sites | Sites S5 (NDPNet) and S6 (DenseTNT): WOMD evaluation set, seeds 20261006/07/08, new-model extension sites written as architecture-secondary, not original confirmatory sites; site_index 5 and 6 follow S1–S4 = 1–4 [C41][C76][C87][C92][C102][C103] | Bootstrap SeedSequence([20261122,35,site_index]), 1000 draws, reinitialized for each seed; donors are the model's actual item 12a draws from SeedSequence([20261118, 12, sidx, lexical u]) with sidx the seed's position in (20261006, 20261007, 20261008); donor-sequence digests recorded by item 12 and by the hook as for S1 [C75][C80][C81][C99] | Seed rule as S1: site values and readings exist with at least two passers; exactly two carry "two of three registered seeds passed the usability gate" [C84]; one passer gives that seed's values and no reading [C84]. Use the registered Lloss tiers L ≥ 0.80, 0.50 ≤ L < 0.80, and L < 0.50 without change, plus the registered seed-tier discordance qualifier and suppression/unavailable rules [C41][C200][C214][C337][C338]. Apply the S3 architecture-secondary sentence form to the named model and the WOMD evaluation set; use the templates below, not the original nuPlan shared-recordings wording [C210][C214]. Outputs go through rows added by a reader specification amendment, structured as S1's rows 273–286 with the site name and site_index replaced; cells with 4 or fewer supporting scenes keep identifying and suppression metadata; no scene or action key export [C77][C78][C79][C86] |
0076| | K6 R transfer boundary | CL156 addenda 05/06 planted-gain procedures target the original first-policy pipeline, with labels entering fit, tuning and scoring and registered role-independent permutation controls [C39][C40] | Applicable measured evidence must bind the actual pipeline; a procedure or another site's result is not a measured N6/S sensitivity check [C03][C39][C40] | Existing template cannot certify these new-model N6/S readers; report evidence absent/unbound at handback, retain owner-required later strengthening disposition rather than inventing a positive-control run in this assignment [C00][C03]. Before releasing a model’s first main read, require the positive control approved for that access stage [C528]. Bind that model’s final reader, adapters and configuration to per-fault evidence and a full-scale dry run on authorized unlabelled inputs with synthetic outcomes [C529]. Predeclare the planted relation, independent oracle and signal-breaking control; exercise the main view, both policies, nested fits, gates, per-seed scoring and joint reporting through the release entry, with recovery and failures recorded by model [C529]. This condition is for access, not for freezing this text [C528][C529]. |
0077| | K7 A descriptive | For fixed (w,i,j), J0−JR = (J0−JO_i)+(JO_i−JR), O_i and R_ij sharing compacted prefix and tail position; accepted A/B actions → native Top-1 score [C00][C04] | Reuse S0/O/R predictions, zero additional forwards; use two prespecified selectors per model/seed. Hindsight selects K3a's positive raw winner. Decision time uses the actual outer-held-out S(F0-29) replacement after its own D10 gate. Use the exact same (i,j) for all paired terms. For abstention or an empty menu, record zero raw treatment contributions to the all-final mean and no selected action ID. Show selected counts and denominators separately for both selectors [C00][C29][C49][N01] | Aggregate signed terms on identical support within each selector; report all-final and selected-only means with counts (empty selected subset undefined). For the same deletion D_i, JO_i−JR=(JD_i−JR)−(JD_i−JO_i). This is an equivalent description of the tail-identity term. Keep hindsight-selected and decision-selected rows separate; terms concern raw native outputs, not S's calibrated realized outcome; algebra decomposes the selected intervention without identifying an architectural cause [C00][N01] |
0078| | Next-A H (ledger H1) | Compare G(N6[F0-29 + X]) − G(N6[F0-29]), with G the signed all-final realized gain against common S0. For all real replacements form d_R(t)=t_R(t)−t0(t) in the common SDC frame [C00][C09][N01]. Concatenate flattened coordinate means and then population SDs across replacements at each of 30 times (x,y), giving 120 features. Keep N6 execution rule, learner family, menu, folds, residual targets, tuning opportunity and execution budget matched [C00][C09][C16][C29] | Extra information is the real-menu forwards, up to nL per eligible window; if those ledgers already exist, computational reuse does not erase the decision-time information cost [C00][N01] | Future test of incremental information to a fixed executor; report signed realized increment and cost, both arms return C-eval on ineligible windows, so paired increment there is zero. A resolved positive increment supports useful information in X for N6 at this observation cost. A small upper bound limits the tested summary/learner/executor at the stated resolution. A wide interval remains inconclusive. This comparison leaves the information content of other summaries and S execution ability open [C00][C16][N01] |
0079| | Next-B H | Prior information (F0-29 or F0-29 + X) × executor (N6 or real-menu S) [C00][C29] | For each prior information set, give both executors the identical fitted, held-out residual predictions. Keep folds and support common. State which step sizes and gates are matched or tuned by strategy; count each queried forward once when X and S share a menu. Separately tuned gates make the executor contrast conditional on those tuning procedures [N01] | Worth its cost to separate prior quality from execution geometry and their interaction; W2 alone is not this factorial [C00][N01] |
0080| | Next-C H | Six-path correspondence diagnostic across actions [C00][C29] | A candidate matching cost is mean Euclidean separation over the same 30 frames per pair of paths, minimized over one-to-one assignments of all six slots. Retain repeated slots, the native winner and ambiguity among optimal assignments. Specify the analyzed actions and tie treatment before attributing shifts; additional analysis even when predictions can be reused [N01] | Worth its cost to separate winner switching from matched-path displacement; slot identity alone cannot support this claim [C00][N01] |
0081| | Next-D H | Same-cap retraining comparison [C00][C29] | New training plus matched evaluation under its own authority and budget [N01] | Worth its cost only for a question about capacity/representation/training-population confounding; subsampling K31 replacement menus cannot recreate the S0 produced at K14. Match the baseline roster, cap and training populations for a cap claim, and disclose remaining objective/representation differences. Comparisons to earlier models carry the raw80 training-population difference [C00][C17][N01] |
0082| 
0083| K31 采用 A04 的 WOMD 英文句，除了两处槽位替换外不改字；其余注册句及判据不变。[C219][C211][C212]
0084| Square-bracket evidence tags such as [C211] are annotations, not part of registered wording or any copyable sentence template [N01].
0085| <!-- [C211] --><pre>For each of the three checkpoints, the best of 31L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits, treating scenarios as independent)[C339][C340].
0086| If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count.</pre><!-- [C212] -->
0087| 
0088| S5/S6 按 S3 的架构次要句式，具名模型与 WOMD 评估集，不声称与 nuPlan 的 S2 共用录制。到档子句及各种限定照原登记，不建立新阈值。[C210][C214]
0089| 
0090| ```text
0091| On the WOMD evaluation set, the NDPNet architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})[C341][C342].
0092| On the WOMD evaluation set, the DenseTNT architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})[C343][C344].
0093| ```
0094| 
0095| Further ideas retained from both consultations [C29][C47][C48]. A matched query-budget comparison or real-versus-donor menu under one fitted prior becomes relevant if menu geometry or search cost drives the paper claim. D/U1/U32/Uall, ordinary transfer and S_donor already provide partial comparisons; the proposed comparison would require explicitly matched support and information budgets. DenseTNT pre-NMS basin mass requires the wider grid and a basin definition; an NMS padding mechanism requires candidate IDs and selection traces; reliability requires a prespecified event and evaluation protocol. These become valuable when the paper claims how modes or probabilities are formed. For the present claim about realized trajectory gains, P6 is the planned numeric comparison [C00][C29][N01].
0096| 
0097| ## Truth-read order (r3)
0098| 
0099| | ID | Rule and source | Products, inputs and timing | Boundary and disclosure |
0100| |---|---|---|---|
0101| | T1 | Each seed's first truth read computes the main-ledger readings: W4 (E2), W2 (E3), the truth placebo E9 and every other row of this contract that needs no noise product, including original-input round two (K1); it has no noise-product prerequisite, including for the main joint analysis [C458] and may open only once the model-level E8 pre-read condition and the applicable access conditions have been satisfied [C57][C58][C210] | The seed's formal main ledger and the reader's main-read entry (R1); E9 needs no new forward once the menu exists [C02] | A04 scores items 9–10 inside the same single read per seed and places their gates before any truth read [C65][C66][C67]; for NDPNet and DenseTNT that placement is replaced by the T1–T4 sequence of up to three reads per seed under the owner's rulings of 2026-12-11 and 2026-12-12; disclose the deviation with these readings [C57][C58][C219][C220][C221] |
0102| | T2 | Noise production follows main-ledger production, not access to the main readings: first the 0.1 m reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m), then the N1 and N1b curves at 0.3, 1.0 and 3.0 m[C345][C346][C347][C348][C349]; each model may start when its main-ledger production no longer holds a card and a card is available [C57][C58] | Per seed, the reading subset is 12,294,492 forwards (3.7264 times the main ledger) and the curves 17,978,760 (5.4493 times), with N2 without O [C70][C71][C72] [C350][C351]| K2, the random streams, amplitudes, display form for the curves (the registered per-seed, per-amplitude summaries and applicable intervals, plus the three-passer arithmetic means as points only; where undefined or not all three pass, mark the affected mean unavailable, never average a subset) [C456][C457], gates and thresholds are fixed by this contract before the first main truth read. For each seed, compare its reading-subset seal with its own main read, and each named curve seal separately with its own main and noise reads. Report before or after only for pairs of events that occurred [C515]. Otherwise identify the absent event and its reason in the disclosure, with no access entry for an unperformed read [C515]. No assumption is made that main readings are known during noise production [C210][C215][C219][C220] |
0103| | T3 | On the three-seed path, verify the seed's completed T1 and passing usability result before any T3 access [C459][C511][C516]. Process a passer only after the model-wide requirements and its own separate release are met, with its own access entry [C516][C517]. An interrupted main read follows the stop clause, not the failed-gate disposition [C100][C518]. The per-seed skip and the allocation of the original model-level gates across the separate reads are adaptations specified by this contract, subject to the owner's approval of its exact final bytes [C516][C519]. Score only the registered T2 reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m) [C352][C353], including candidate matching as in K2; no dependency on curves [C219]. | Before the model's first T3 access require all three model-level pass receipts, including for any seed that failed usability, and require the exact four T2 reading-subset products for each registered seed to be digest-bound, sealed and individually inventoried by model, seed, method and original amplitude index. A missing inventory entry or an empty scope cannot authorize access [C460][C519][C520]. | Report available numerical results for passing seeds, but issue no item 9 or 10 interpretation unless all three pass. The E8 fallback is separate [C459][C210]. Use only saved, permitted keys and scalars for cross-seed work [C66][C516]; no truth reopen. One run per authorized read; stop on failure, no rerun with changed code [C66][C100][C219]. |
0104| | T4 | Display-only N1 and N1b curves at 0.3, 1.0 and 3.0 m retain the registered T2 display [C354][C355][C356][C456][C457]. Before T4 access check the seed's passing T1 result and its own nonempty, named, sealed curve scope [C521][C522][C530][C531]. Require that seed's successful authorized T3, with separate T4 release and entry [C521][C522]. If its T3 was omitted, leave its curves unscored with no curve access entry, unless the owner expressly records a different sequence for that omission [C521][C522]. Disclose any exception; it changes no other gate or original amplitude index and cannot recast an interrupted read as an omission [C522][C518]. Per-seed gating, the placement of model-level gates, and the omission exception are adaptations specified by this contract, subject to exact-version approval [C519][C522]. Curves enter no reading rule [C217]. | Before the first curve access retain all three model-level pass receipts, including for seeds failing usability, and verify digest-bound seals for the named, nonempty curve scope fixed before release independently of observed readings [C216][C521][C522]. | At most three reads per seed. A block not both sealed and named at the authorized access stays unscored unless the owner separately rules; later arrivals do not authorize another read. Write only authorized scalars and permitted identity keys, not truth coordinates or frame-level errors [C66]; cross-seed work never reopens truth. One run per authorized read; stop on failure, no rerun with changed code. Round two stays in T1 and reuses main ledgers. An unavailable product limits its comparison only for lawfully obtained data and interpretation [C523]; it cannot waive a product gate or the K3b integrity stop [C02][C66][C89][C100][C521][C455][C523]. |
0105| 
0106| - T1 对 A04 的偏离：A04 原为每颗一次，噪声闸先于任何真值读取；补充 02 为两个新模型先分主读数、噪声读数，本稿再依 CL1035 写明每颗至多三次并披露。负责人原话仅“同意曲线另读一次真值”[C220]；主读数 → 0.1 m 噪声读数 → 曲线，是统筹提出[C357]。[C65][C66][C67][C202][C219][C220][C221]
0107| - T2 的前向次数不含 O [C70][C71][C72]；方案 2.4 中的 12,591,428 是读法子集含 O 的次数，30,570,188 是全套含 O 的前向合计，不是曲线对应数 [C55][C423][C424][C426].
0108| 
0109| ## Dependency disposition and handback
0110| 
0111| | Product / conflict | Current disposition and exact consequence |
0112| |---|---|
0113| | Native A/B inputs/actions and r4 command erratum | Accepted preparation is the cited review's evidence, not new formal prediction results; retain its CRLF wrapper erratum; no obsolete launch command is reproduced here [C04][C00] |
0114| | Formal prediction ledgers, truth eligibility and per-seed CV gate | Pending separately authorized production/readback and scoring; counts above describe retained input support, not measured final outcomes; no endpoint value supplied in this contract [C00][N01] |
0115| | Training-SDC C-train table | Pending same-seed SDC errors/cuts; W3 and C-train-dependent outputs remain pending; CL436 arm preparation currently requires the external table even for an otherwise C-eval-based analysis, so a future adapter must represent this logical separation without a dummy table [C08][C00] |
0116| | K31 vs legacy reader | CL436 items18 has a reshape using 14, while the dispatch requires K31; copying it would misinterpret the menu; adapt by registered physical identities, preserving source estimands before any authorized scoring [C14][C00] |
0117| | Three seeds and the legacy joint/noise consumers | With three seeds the registered joint path and the three-seed definitions apply (E8) [C19][C83]; read the noise subset under T3 and the display-only curves separately under T4 [C57][C58][C219]; under the E8 two-seed fallback the r2 text returns: pooled two-passer W reporting needs explicit model-specific signoff and the original noise/access conditions stay unresolved for their original uses [C19][C02][C00] |
0118| | Native scores vs probability consumers | Main F0-29 and the sole labelled weight6 sensitivity resolve prior inputs; literal probability-derived results remain unavailable, rather than feeding sigmoid/log scores into probability consumers [C07][C09][C10][C11][C12][C00] |
0119| | Perturbation, retest and round two | Bind repeated/perturbed outputs and their K31 protocol for retest/noise. Original-input round-two N6/S reuses original action predictions plus authorized nested fits and scoring inputs (K1). W3 separately depends on C-train. Noise production follows main-ledger production and may precede the main read; scoring uses separate authorized accesses for the reading subset and the display-only curves (T1–T4) [C57][C58][C210][C219]. A missing product never waives a T3 or T4 access requirement [C523]. For lawfully obtained results, mark only dependent quantities unavailable, subject to K3b and the registered interpretation rules [C523][C455] |
0120| | Projection inputs/sites and planted evidence | S5/S6 site and product binding is fixed in K5; applicable measured planted-sensitivity evidence remains pending; source procedures are preserved without claiming transfer of their measured outcome or confirmatory status [C03][C41][C42][C43][C44][C218] |
0121| | Scientific conflict | No contrary scientific ruling identified beyond the explicitly documented adaptation boundaries; remaining source-specific design/binding questions are not silently resolved by new thresholds or output substitution [C00][C29][N01] |
0122| 
0123| Document acceptance consists of mapping every dispatch item to the rows above and verifying the bound citations with the adjacent commit receipt; no new production test suite is delivered [C00][N01]. The document review's counterexamples are: relabelling F0-36 as score-free (P5/P6 fail), copying a K14 reshape (D3/K2 fail), using held-out calibration (D8 fails), maximizing S over S0 plus replacements (D10 fails), setting abstention total gain to zero (D10 fails), reading W1 as W2 (E3/E4 fail), calling two seeds the original three-seed noise study (E8/K3b fail), or holding a main reading until noise products exist (T1 fails) [N01]. These are review properties, not claims of executed synthetic tests [N01].
0124| 
0125| Permissible eventual paper statements must name the model, passing seed coverage, final/eligible population, menu, score view, decision-time information and forward cost, and endpoint resolution [C00][C02][C16]. Large oracle headroom with weak realized gains limits the tested rules at that resolution; discordant models limit a cross-model statement; neither establishes that useful neighbor information cannot exist [C00][C16][N01]. Preparation ends with this document and its source-validation receipt; model-specific signoff and formal prediction/scoring authority are separate events [C00].
0126| 
0127| ```claims
0128| C00 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\DISPATCH_WOMD_NDPNET_DENSETNT_ANALYSIS.md | 452fcfb1210251521bf35f5c7c1afcddd49734bee427623aaa52863b0b4f9967
0129| C38 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
0130| C39 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
0131| C40 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
0132| C41 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
0133| C42 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
0134| C43 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
0135| C44 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
0136| C01 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
0137| C02 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
0138| C03 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
0139| C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_WOMD_AB_R5.md | a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6
0140| C05 | sha | T5\cl279_womd_analysis_port\port\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
0141| C06 | sha | T5\cl248_forward_information\code\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
0142| C07 | sha | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | f2a090627eb0523e7c958462d00aade395a15e9a5896412285ceb3ef355d02ad
0143| C08 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
0144| C09 | sha | T5\cl248_forward_information\code\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
0145| C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
0146| C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
0147| C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils.py | a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9
0148| C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
0149| C14 | sha | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
0150| C15 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
0151| C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\SCIENTIFIC_SOURCES.md | 31d08f7a11d93f4407e47beebc561df91c484c97f7f1c725da5b4b8fca3fa533
0152| C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\POST_CHECKPOINT_PLAN_WOMD_20261203.md | 65f76845caff08029ea43f45e3925f99b8f33604c379ba07f8cbbadcde1c49bb
0153| C18 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
0154| C19 | sha | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | fabbd9d118fdcd67a9feb36b99cb6c1f2ac07ea17aff1b40806bac27f9277448
0155| C23 | sha | T5\cl698_strengthening_cross_model\OPINION_CL698_STRENGTHENING.md | ea4aa2c5af97fdb173799a883d620b3b9933a7c6ae51f996a7df93417f0679d1
0156| C27 | sha | T5\cl259_direction_prior_selection_controls\code\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
0157| C28 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
0158| C29 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\CONSULTATION_DECISIONS.md | 750faa80fb282ff7fb7405a8a86b37f976126e852ef7f40b610766f412ab3821
0159| C30 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | 89 | contains "scores = out["pi"][center].sigmoid()"
0160| C31 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | 605 | contains "F.log_softmax(scores, dim=-1)"
0161| C32 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils.py | 1003 | contains "pred_probs.append(scores[i])"
0162| C33 | line | T5\cl248_forward_information\code\cl244_core.py | 56 | contains "return np.concatenate([p, [ps[0] - ps[1]], pts, end.std(axis=0)])"
0163| C34 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 89 | contains "_, rep = assemble(common, ctxm, summary, dev.repl)"
0164| C35 | line | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | 57 | contains "math.fsum(float(p[k]) * float(pm[j, k])"
0165| C36 | line | T5\cl248_forward_information\code\cl248_core.py | 18 | contains "p = p / p.sum()"
0166| C37 | line | T5\cl259_direction_prior_selection_controls\code\cl243_core.py | 72 | contains "def best_first(scores):"
0167| C45 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\EXECUTOR_WOMD_ANALYSIS_SPEC.md | 21337c0bfa3edf2324830392350d4c77e029d8d793fecfc93cf98c7741e64ae6
0168| C46 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\CLAIMS_EXECUTOR_WOMD_ANALYSIS_SPEC_2.txt | 9c3b0577b4494aeb4be4d3c9bbe87f8aea84858ca79ef046d577008cb4693314
0169| C47 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\claude-fable-5-2.md | dc7723c84b92e65d23fe107cfb1acf9c8a0039d1c7bd4508d3221e2dc8f2e842
0170| C48 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\gpt-6.2-astra.md | 958df07dbc252bd7d4b5f1c6ffef2be1fc3598fee9baa5c1331bfa009d221dbe
0171| C49 | sha | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244
0172| C50 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | contains "[.025, .975]"
0173| C51 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 228 | contains "ci[1] < 0"
0174| C52 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 97 | contains "arrays, _ = ledger.load(w)"
0175| C53 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 113 | contains "res = X8.score_ext("
0176| C54 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "跨种子分析"
0177| N01 | nocode | Prospective design decisions for these two models, scope of documentary delivery, mathematical deductions and boundaries of interpretation.
0178| C55 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 56d8d5df4e313294fa397ccb5739de4eea862cd3b8b6efebe71d96f6698d1b82
0179| C56 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7091 | contains "同意，但是要加快进度"
0180| C57 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
0181| C58 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
0182| C59 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
0183| C60 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "原生、全部合法删除、全部合法替换"
0184| C61 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 41 | contains "每个非 ego 占用槽位恰好 L_w 次"
0185| C62 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 43 | contains "同一 δ 下 N1b 的联合位移范数是 N1 的 √14 倍"
0186| C63 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 49 | contains "共 14 × 32 次"
0187| C64 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "N2 的抽取顺序"
0188| C65 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "WOMD 上不另开读取"
0189| C66 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "每颗种子读一次"
0190| C67 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "第 9、10 项的闸先于读真值"
0191| C68 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 390 | contains "只有两颗通过：用这两颗"
0192| C69 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "缺一条时 T_B 与 S_B 记 NA"
0193| C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^N2 per eps without O 3150786 \(S0 \+ D \+ R\) | exactly 1
0194| C71 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^reading subset per seed .* 12294492 ratio to main 3\.7264$ | exactly 1
0195| C72 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^curves per seed .* 17978760 ratio to main 5\.4493$ | exactly 1
0196| C73 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^windows with L_w>=32 1121 | exactly 1
0197| C74 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^S0 5858 D 148468 R 2996460 O 148468 total 3299254 | exactly 1
0198| C75 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "SeedSequence([20261122,35,site_index])"
0199| C76 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "S1–S4 用 1–4"
0200| C77 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 28 | contains "273 · S1 · L"
0201| C78 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 41 | contains "286 · S1 · Identity"
0202| C79 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 138 | contains "at 4 or fewer"
0203| C80 | line | T5\cl436_womd_reader_implementation\code\womdr\item12.py | 90 | contains "SeedSequence([20261118, 12, sidx, int(lex[w])])"
0204| C81 | line | T5\cl436_womd_reader_implementation\code\womdr\common.py | 13 | contains "SEEDS = (20261006, 20261007, 20261008)"
0205| C82 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 80 | contains "reshape(14, L)"
0206| C83 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 54 | contains "three completed seed status records are required"
0207| C84 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 145 | contains "Site means and readings exist only with at least two passers"
0208| C85 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 151 | contains "A new hook after item 12"
0209| C86 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 153 | contains "Outputs are written only through rows added"
0210| C87 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 138 | contains "AutoBot, WOMD evaluation set, seeds 20261006/07/08"
0211| C88 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "三颗登记种子中有几颗通过"
0212| C89 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 12 | contains "MTR 及后续模型含第二轮与噪声对照：同意"
0213| C90 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 22 | contains "r2 E8 的两种子适配文字保留作后备"
0214| C91 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 45 | contains "就在看到任何读数之前退到两颗"
0215| C92 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 98 | contains "\| site_index \| 5 \| 6 \|"
0216| C93 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 65 | contains "31 × 32 = 992"
0217| C94 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 61 | contains "联合范数是 N1 的 √31 倍"
0218| C95 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 63 | contains "同一窗口同一次抽取的平移对两模型、三颗种子相同（配对）"
0219| C96 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 20 | contains "two-seed interim"
0220| C97 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 391 | contains "只有一颗通过"
0221| C98 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "按 scenario_id 的 UTF-8 字节序升序，从 0 编号"
0222| C99 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 103 | contains "直接用该模型 item 12a 实际抽到的供体，不重抽"
0223| C100 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "真值运行只做一次"
0224| C102 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 96 | contains "S5：NDPNet，WOMD 评估集"
0225| C103 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 97 | contains "新模型扩展站点"
0226| C200 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
0227| C202 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
0228| C210 | sha | T5\cl1026_contract_r3_review\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618
0229| C211 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | contains "best of 14L"
0230| C212 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 248 | contains "larger displacement prevents"
0231| C213 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "三颗种子全部训练结束之后"
0232| C214 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 128 | contains "the second architecture gave"
0233| C215 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 28 | contains "各模型主线读数的生产不再占卡之后"
0234| C216 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "对三颗种子都有签收的通过回执"
0235| C217 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
0236| C218 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 93 | contains "Pending new-model site/product binding"
0237| C219 | sha | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12
0238| C220 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
0239| C221 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "三次读取的次序写成统筹的建议经负责人同意"
0240| C310 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
0241| C311 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 541 | ^.{16}(0\.5) | 0.5 | exact | single
0242| C312 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 541 | ^.{16}(0\.5) | 0.5 | exact | single
0243| C313 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{5}(0\.1) | 0.1 | exact | single
0244| C314 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{60}(0\.05) | 0.05 | exact | single
0245| C315 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{66}(0\.1) | 0.1 | exact | single
0246| C316 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{71}(0\.2) | 0.2 | exact | single
0247| C317 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{76}(0\.3) | 0.3 | exact | single
0248| C318 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{81}(0\.5) | 0.5 | exact | single
0249| C319 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{86}(0\.75) | 0.75 | exact | single
0250| C320 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | \u039b = \{(0\.1) | 0.1 | exact | single
0251| C321 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{39}(0\.2) | 0.2 | exact | single
0252| C322 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{44}(0\.3) | 0.3 | exact | single
0253| C323 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{49}(0\.5) | 0.5 | exact | single
0254| C324 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{54}(0\.7) | 0.7 | exact | single
0255| C325 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{64}(1\.5) | 1.5 | exact | single
0256| C326 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 529 | ^.{7}(95) | 95% | exact | single
0257| C327 | value | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | \[(\.025), | 0.025 | exact | single
0258| C328 | value | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | , (\.975)\] | 0.975 | exact | single
0259| C329 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 404 | ^.{13}(95) | 95% | exact | single
0260| C330 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 238 | ^.{82}(98\.75) | 98.75% | exact | single
0261| C331 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | ^.{8}(0\.01) | 1% | exact | single | 100
0262| C332 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
0263| C333 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
0264| C334 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
0265| C335 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
0266| C336 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
0267| C337 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
0268| C338 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
0269| C339 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | ^.{85}(0\.1) | 0.1 | exact | single
0270| C340 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | ^.{157}(98\.75) | 98.75% | exact | single
0271| C341 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
0272| C342 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
0273| C343 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
0274| C344 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
0275| C345 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
0276| C346 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
0277| C347 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
0278| C348 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
0279| C349 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
0280| C350 | value | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 4 | ^.{88}(3\.7264) | 3.7264 | exact | single
0281| C351 | value | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 5 | ^.{64}(5\.4493) | 5.4493 | exact | single
0282| C352 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
0283| C353 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
0284| C354 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
0285| C355 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
0286| C356 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
0287| C357 | value | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | ^.{44}(0\.1) | 0.1 | exact | single
0288| C410 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | 学习率 (1)e-3 恒定 | 0.001 | exact | single | 0.001
0289| C411 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | β = \((0\.9), | 0.9 | exact | single
0290| C412 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | β = \(0\.9, (0\.999)\) | 0.999 | exact | single
0291| C413 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = (0\.01)(?=[,：]) | 0.01 | exact | single
0292| C414 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ (0\.02)(?=[,：]) | 0.02 | exact | single
0293| C415 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ (0\.05)(?=[,：]) | 0.05 | exact | single
0294| C416 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ (0\.10)(?=[,：]) | 0.10 | exact | single
0295| C417 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ (0\.15)(?=[,：]) | 0.15 | exact | single
0296| C418 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ (0\.25)(?=[,：]) | 0.25 | exact | single
0297| C419 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ (0\.35)(?=[,：]) | 0.35 | exact | single
0298| C420 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ (0\.50)(?=[,：]) | 0.50 | exact | single
0299| C421 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ 0\.50,\ (0\.75)(?=[,：]) | 0.75 | exact | single
0300| C422 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ 0\.50,\ 0\.75,\ (1\.00)(?=[,：]) | 1.00 | exact | single
0301| C423 | value | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 81 | ^### (2\.4) 成本$ | 2.4 | exact | single
0302| C424 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 83 | contains "12,591,428 次"
0303| C426 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 83 | contains "30,570,188 次前向"
0304| C425 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 127 | contains "抽 8,192 行"
0305| C450 | sha | T5\cl1046_gate_contract_r3_candidate_cl1045\GATE_CL1046_CONTRACT_R3_READ_r3.md | acbc39ce2c19368ef69ef2dfefd8973f26df58fa53227447b03b1b0c6131ab60
0306| C451 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 413 | contains "按下面的顺序判"
0307| C452 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 408 | contains "并列冻结版第 5 项对应的 U32 行及其原有区间"
0308| C453 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 558 | contains "得到最终评估窗口集"
0309| C454 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 226 | contains "因输入缺失而无法连接时"
0310| C455 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 232 | contains "牵涉原输入时，先要用户裁定"
0311| C456 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 406 | contains "第 9、10 项每颗种子的量用 98.75%"
0312| C457 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 407 | contains "第 9、10 项三颗种子的算术平均"
0313| C458 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 111 | contains "R8 joint input paths observed ['NDPNet/main/20261006.access'"
0314| C459 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 262 | contains "搜索读法不适用；只报通过的种子的数值"
0315| C460 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 574 | contains "封存与闸的回执齐全并签收"
0316| C509 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 63 | contains "The freeze record identifies the approved files and review receipts"
0317| C510 | sha | T5\cl1050_gate_contract_r3_post_review_cl1049\GATE_CL1050_CONTRACT_R3_FINAL_READ.md | b73cd921c28637e0207fc07ae01e3e1f7a3ddc8796d6cea92c437cc9ac6c2d0c
0318| C511 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "各支的量词照补充说明 03 第三节"
0319| C512 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 159 | contains "two passing incoming sources required"
0320| C513 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "各自输入的状态之后"
0321| C514 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 32 | contains "withhold both item 9 and item 10 interpretations pending owner disposition"
0322| C515 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 46 | contains "Report before or after only for pairs of events that occurred."
0323| C516 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "可用性门的结果"
0324| C517 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "闸先于读真值"
0325| C518 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "中途失败即停，不改代码重跑"
0326| C519 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 57 | contains "绑定最终批准记录"
0327| C520 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 40 | contains "已封存的读法子集"
0328| C521 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
0329| C522 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 42 | contains "A sequence exception changes no other gate."
0330| C523 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 24 | contains "A missing product never waives a T3 or T4 access requirement."
0331| C528 | ruling | T5\cl1054_dispatch_contract_r3_second_review_edits\USER_INSTRUCTION_20261212_2329_POSITIVE_CONTROL_BEFORE_MAIN_READ.md | 5 | contains "同意挡在主读取前"
0332| C529 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 147 | contains "bind its final reader, adapters and configuration to the fault evidence and a full-scale dry run on authorized unlabelled inputs with synthetic outcomes"
0333| C530 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "负责人的原话只有第 5 行那一句"
0334| C531 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 41 | contains "单独放行，单独记访问"
0335| C532 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "N2 的 T_B 是进入种子 B 的两条定向迁移比的平均"
0336| ```
~~~~

## B7: T5/cl_mainline_n6_method_check_20261223/CHECK_N6_FRAGILITY_F0_20261223.md
sha256 of the original file: c6a21042fd6bbc172e65651b6481fd3520139f363af8a1f12c9c841cd2ab20f9; 84 lines.

~~~~text
0001| # 核对记录：N6 的三个脆弱点数字，与 F0 的 18 个场景上下文列
0002| 
0003| Tier 1 - 若有错，面谈文档和论文里对 N6 的描述会带着读错的数；改文档即可改正 [N01]。
0004| Action: none
0005| 
0006| 写于 2026-12-23 10:53，主线总表（二）（Claude 对话）。负责人 10:43 要求回原文件核对这三个数，并再去找 F0 的定义文件 [C01][C02]。先调用 research-core 与 Claude Science [N03]。
0007| 
0008| ## 一　三个脆弱点数字
0009| 
0010| | 条目 | 原文件与行 | 结果 |
0011| |---|---|---|
0012| | 去掉贡献最大的 3% 窗口后，N6 减校准的总均值还剩多少 | 第 0 部分报告第 45、49 行 | 属实。总均值 +5.118463 mm，去掉后 +0.264282 mm [C03][C04] |
0013| | “3%”指什么 | 同报告第 20、53 行 | 在值不为 0 的 2206 个窗口里，按“权重乘值”从大到小取前 67 个 [C05][C06] |
0014| | 40 天里为正的天数 | 同报告第 39 行 | 属实，33 天 [C07] |
0015| | 约 57% 时不赚不亏 | 第 21 轮 Fable 答复第 40 行；第 1 部分报告第 76、80 行 | 数属实，但它是推算：按“方向信息保留的比例”在 M2 与 N6 之间线性内插得到 [C08][C09][C10] |
0016| 
0017| 复算（Claude Science，12 月 23 日，只用上表的数）[N02]：
0018| 
0019| - 1 − 0.264282 ÷ 5.118463 = 0.9484，即这 67 个窗口占净值的 94.84% [N02]。
0020| - 67 ÷ 2206 = 3.04%；按全部 2915 个窗口计是 2.30% [N02]。
0021| - 6.74 ÷ 11.86 = 0.5683 [N02]。
0022| 
0023| 读法上的两处更正 [N03]：
0024| 
0025| 1. “净收益 95% 来自 3% 的窗口”不能当作收益集中在少数窗口的证据。同一份报告登记了七条集中度触发线，这一条的触发线是去掉后总均值不大于 0，没有触发；另外六条的 A 列也都写着不成立 [C04][C07][C11][C12][C13][C14][C15]。台账 12 月 20 日 18:27 条里我自己已经写过这条异议，10:36 的答复没有回看它，是我的疏漏 [N04]。
0026| 2. 按等权近似复算：每个非零窗口的平均净收益约 6.76 mm；若逐窗收益是标准差 90 mm 的正态分布，前 67 个窗口同样占净值的 94.5%；标准差取 60 mm 时是 64.0%，取 120 mm 时超过 100% [N02]。所以这个数说的是逐窗收益有正有负、离散度远大于净均值，不是集中 [N03]。逐窗的实际离散度我没有读，90 mm 是能复现该数的取值，不是实测 [N03]。
0027| 
0028| 面谈文档里“脆弱点”一段据此改写 [N03]。
0029| 
0030| ## 二　F0 的 18 个场景上下文列
0031| 
0032| 定义文件找到了：策略流程代码包里的特征文件。本机副本的摘要，与 CL259 真实数据配置里绑定的摘要相同 [C16][C17]。上一轮只按文件名在四层目录内找，没有先看调用它的脚本从哪个包导入，是找法不对 [N04]。
0033| 
0034| | 条目 | 原文件与行 | 结果 |
0035| |---|---|---|
0036| | 18 列的组成 | 特征文件第 54 行 | 16 个逐对象历史特征各取一个均值，再加自车的 2 列 [C18] |
0037| | 均值怎么取 | 特征文件第 28、55、204 行 | 对原生输入的 14 个周边对象位取平均 [C19][C20][C21] |
0038| | 16 个逐对象特征 | 特征文件第 35 至 37 行 | 末帧位置的 x、y；平均速度的 x、y；末帧到原点的距离、历史最小距离、历史平均距离；三个类型标志（车、行人、骑行者）；末两帧的速率；路径长度除以时长；末帧航向的正弦、余弦；有效帧占比；有效时长 [C22][C23][C24] |
0039| | 自车的 2 列 | 特征文件第 56 行 | 末两帧的速率；历史路径长度 [C25] |
0040| | F0 怎样拼成 | 第 245 号任务的运行脚本第 73、88 行 | 18 列上下文、N 除以 100、L 除以 100、初速度、原生输出摘要，依次拼接 [C26][C27] |
0041| | 计数 N | 特征文件第 253、325 行 | N 是窗口里参与排序的周边对象总数，候选的名次从 15 排到 N；N 超过 14 的窗口才算可替换 [C28][C29] |
0042| 
0043| 这 18 列都是历史运动的摘要，不含地图，也不含预测器的输出 [N03]。预测器的输出只经那 15 列摘要进入 F0 [N03]。
0044| 
0045| ## 三　没有核的
0046| 
0047| - 逐窗收益的实际离散度。逐窗文件不在本对话可读的范围内 [N03]。
0048| - L 与 N 的精确关系式。只核到候选名次从 15 排到 N，没有逐行读完做一致性检查的那个函数 [N03]。
0049| 
0050| ```claims
0051| C01 | line | T5\cl_mainline_n6_method_check_20261223\OWNER_N6_1043_20261223.txt | 3 | contains "我建议你原文件核对。"
0052| C02 | line | T5\cl_mainline_n6_method_check_20261223\OWNER_N6_1043_20261223.txt | 4 | contains "再去找一下"
0053| C03 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 49 | contains "+5.118463 \| +2.501494"
0054| C04 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 45 | contains "+0.264282"
0055| C05 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 20 | contains "在值不为 0 的窗口中按贡献从大到小取前 ceil(0.03 × 个数) 个"
0056| C06 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 53 | contains "值不为 0 的窗口 2206 个，去掉 67 个"
0057| C07 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 39 | contains "33 \| < 26 \| 不成立"
0058| C08 | line | T5\cl297_external_view_round21\response_fable52\RESPONSE_ROUND21.md | 40 | contains "11.86 = 0 at f = 0.57"
0059| C09 | line | T5\cl290_own_swap_override\part1\REPORT_CL290_PART1.md | 76 | contains "+11.86 [+7.96, +15.76]"
0060| C10 | line | T5\cl290_own_swap_override\part1\REPORT_CL290_PART1.md | 80 | contains "-6.74 [-10.20, -3.28]"
0061| C11 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 40 | contains "0.8795 \| < 0.60 \| 不成立"
0062| C12 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 41 | contains "0.0833 \| > 0.20 \| 不成立"
0063| C13 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 42 | contains "7 \| < 7 \| 不成立"
0064| C14 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 43 | contains "0.3178 \| > 0.35 \| 不成立"
0065| C15 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 44 | contains "0.5237 \| > 0.55 \| 不成立"
0066| C16 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
0067| C17 | line | T5\cl259_direction_prior_selection_controls\code\config_real.json | 84 | contains "aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5"
0068| C18 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 54 | contains "for j, n in enumerate(H_NAMES)] + ['ego_speed_last2', 'ego_path_len']"
0069| C19 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 28 | contains "PAST, ANCHOR, DT, K = 21, 20, 0.1, 14"
0070| C20 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 55 | contains "mean over S0 slots 1-14 of h column"
0071| C21 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 204 | contains "H.mean(axis=0)"
0072| C22 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 35 | contains "H_NAMES = ['last_x', 'last_y', 'vavg_x', 'vavg_y', 'dist_last', 'dist_min', 'dist_mean', 'type_vehicle',"
0073| C23 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 36 | contains "'type_pedestrian', 'type_cyclist', 'speed_last2', 'path_rate', 'heading_sin', 'heading_cos',"
0074| C24 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 37 | contains "'valid_frac', 'time_span']"
0075| C25 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 56 | contains "'ego displacement / time between its last two valid frames', 'ego history path length (valid frames joined across gaps)']"
0076| C26 | line | T5\cl259_direction_prior_selection_controls\code\cl245_run.py | 73 | contains "ctx_pos = [FV.X_O_NAMES.index('ctx_' + nm) for nm in FV.CTX_NAMES]"
0077| C27 | line | T5\cl259_direction_prior_selection_controls\code\cl245_run.py | 88 | contains "'rep': np.column_stack([ctx, Nw / 100.0, Lw / 100.0, dev.v0, S0S])"
0078| C28 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 253 | contains "list(range(K + 1, int(w['N_w']) + 1))"
0079| C29 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 325 | contains "repl = [wid for wid in wids if int(metas[wid]['N_w']) > K]"
0080| N01 | nocode | 定级理由由本件作者写
0081| N02 | nocode | 本对话在 Claude Science 里的复算输出，不在 T5 内
0082| N03 | nocode | 作者的读法、改写，或对自己读了什么、没读什么的说明
0083| N04 | nocode | 作者对自己疏漏的说明；台账是 Google 文档，没有存快照
0084| ```
~~~~

## B8: T5/cl_mainline_consult_deepen_20261225/LEDGER_SNAPSHOT_20261225.txt
sha256 of the original file: d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979; 441 lines.

~~~~text
0001| [Snapshot of the hypothesis-and-reasoning ledger (a Google Doc), taken 2026-12-25 10:45 UTC+08:00 by script from a plain-text export. Each line is prefixed by its line number in that export and a tab. Lines 1-352 hold the usage rules, the overview, hypotheses H1-H10 and their dated result write-backs. The later ranges are dated log entries: 2026-12-20 (independent reviews of the mainline board), 2026-12-23 (the professor's feedback and hypothesis H11), 2026-12-24 (scope correction of H11, contribution wording, novelty-search outcome, label-free range table). Omitted ranges are marked [...]. Nothing inside the kept lines was changed.]
0002| 
0003| 1	假设与推理台账
0004| 2	本台账按假设组织推理链：每个假设从哪里来、证据各指向哪边、外部模型怎么看、审查方在哪里改过口、下一步用什么检验。研究日志按时间记事件，索引记当前生效的规则与文件 SHA，本台账记“为什么这么想”。建立于 2026-11-17 23:5x（UTC+08:00），内容截至 2026-11-18 10:4x。
0005| 3	使用规则
0006| 4	读：每次工作之前先读本台账，尤其是分析实验结果、评估 Fable / Codex / GPT 的意见、设计实验之前；上下文压缩后先读本台账，再读研究日志。
0007| 5	写：每份报告读完、每轮外部问询之后，同步更新对应假设；新假设新开一节。
0008| 6	每个假设六栏：表述、来源、证据、外部意见、状态、下一步检验。证据逐条注明实验编号、数字与带，并标“已核 / 推断 / 估计”。
0009| 7	状态取值：未检验、部分支持、主体支持、被否定、作废。被改写或作废的旧表述留在“表述”栏，写明理由与时间，不删除。
0010| 8	数字口径：除特别说明外，均为 nuPlan dev、AutoBot 三系统平均、mm、名义 98.75% 日级带；Δ = 3.185 mm。
0011| 9	总览（截至 2026-11-18 23:07；本节末三条为 11-18 下午至晚间的结论、裁定与审查方的盲点清单）
0012| 10	H1 额外前向是否带来可兑现的误差增量信息：未获支持；事后对比中 F3、F2 相对 F1 的带上端都 < Δ；增量主要在 S0 自己的 6 个模态（F1），不在额外前向（CL248）。
0013| 11	H2 选择胜过同信息修正，是靠门槛还是靠动作结构：两者都有，各约 0.35 mm，远小于 Δ（CL248 补充 02）。
0014| 12	H3 翻模态：选择超出修正的价值集中在翻到另一原生模态的窗口：未检验；CL248 支持“S0 信号能识别该改的窗口”，不支持“必须换对象”。【12-04 更正】未修正基线上，预测器真换了最高概率模态的窗口（1.78%）承载的兑现收益约为 0；原先说的那一半落在位移大的窗口（CL887、CL891，见 H3 一节）。
0015| 13	H4 事后空间大小不代表决策时可兑现价值：部分支持（仅 nuPlan dev、AutoBot）。
0016| 14	H5 速度层偏差的来源：流程解释基本排除；模型性质与分布偏移未分开。
0017| 15	H6 决策时可兑现的收益主要是速度层偏差修正：主体支持，但不是全部。
0018| 16	H7 S0 原生模态信号 + 设门槛的修正：未检验（CL248 的事后线索，+3.10，带含 0；集中在少数几天，种子 1 去掉 3 天后基本消失）。
0019| 17	H8 C-med 是模型自带偏差的修正还是目标域再校准：未检验（Fable 第 14 轮提出；偏差表目前在 dev 折上拟合）。
0020| 18	H9 取众数的 Top-1 遇上偏斜的未来分布（H5 的候选统一解释）：未检验（审查方推断）。
0021| 19	第 14 轮后（11-18 00:5x）：H1、H7 状态不变；H2 的 0.33 mm 有两种未区分的机制；H6 的措辞下调为“修正不劣于选择”；H5 的判别测量并入 H8、H9 的训练集任务。
0022| 20	已写待发（11-18 01:1x）：CL253（规格 v1.1 722f9ac2…；v1.0 ac6cafd3… 已随第 24 次推送 baf321e1… 留档，Codex 复审 46be47ed… 提出 11 条措辞与绑定问题、无真值泄漏，全部处理，修订说明 9d972de2…）：修复调参后重跑 F0 / F1 / F3（各用法按自己的决策目标选 α、λ，主终点 F3 − F1）；换对象前向作为投票（多数表决改选原生模态，对照一次前向的概率差距改选）与作为门槛；CG(F1) 的门槛扫描、跨天供体超额、不拟合的变体；H̄_nat 的安慰剂真值。终点 E1–E5 与 E_H7，读法按五种状态（甲–戊）事先写定：有终点为甲或乙即重开，全部为丙或丁即关闭。CL254（规格 v1.1 a3828752…；v1.0 344f06fa… 已随第 24 次推送留档，修订说明 7a3ab6eb…）：训练集上的位移分布、模型偏差、训练集拟合的偏差表用到 dev；终点 E_T 对照 6.83 mm；在 241 上做（训练 H5、checkpoint、代码都在 241，不用 139）。Codex 复审派发 CL255（a5ccd508…，含被绑定脚本的路径与 SHA）；第 24 次推送已完成（提交 baf321e1…，11-18 01:19:20）；v1.1 的第 25 次推送派发 CL257（清单 665dbbcc…）。主判定只用三系统平均。第 25 次推送已完成（提交 f43a2bcb…，11-18 01:33:15），CL253、CL254 随后派发。执行中的变更（11-18 10:2x）：① 审查方的标注错误：规格写“训练 H5 在 241”，依据是 11-10 的 job_payload，实际该目录已于 11-15 清空；CL254 补充 01（0c64b399…）改为按规则在 243 / 139 中选机，执行方核实后选了 243（20 个根目录与三颗 checkpoint 都在，三份 roots 一致）；训练记录没有录制标识，TR 只有窗口等权。② 审查方的第二个错误：前向路径核对误用了同输入重复的 1e-5 m；跨机器、改批组成应用登记修订 A4 的 1e-3 m 且 Top-1 相同（已核冻结文本第 137–139 行）。实测 Top-1 200 / 200 相同、最大差 2.29e-5 m；补充 02（03db31c2…）在看到核对结果之后改了判据，已照实记录，用户 10:19 同意。③ CL250 因 B0 等待超过六小时停止（20261006 当时 99 / 100），补充 03（bea5fee8…）恢复阶段 B，格式仍为 xy30。第 26 次推送派发 CL258（清单 3bde9765…）。教训：规格里凡是“某数据在某机器”的说法，写之前做一次只读查询；容差要先对照登记修订 A4 判断属于哪一类。已核的新事实（CL179）：训练集的中心对象都经过 trajectory_filter，移动不足 2 m 的 ego 不进训练集；dev 有 783 / 2,915 个这样的窗口，所以静止层在训练集与 dev 上不是同一个总体，比较须分“通过过滤”与“豁免”两类。已核（cl248_core.py）：CL248 给换对象前向的特征只有偏移的逐时刻均值与标准差，模型是线性的；线性模型无法让换对象的敏感度去调节原生模态方向的幅度，所以 H1 被排除的范围限于“线性 + 均值 / 标准差 + 有缺陷的调参”。
0023| 21	CL253 交付（11-18 10:26，已核）：① H1 关闭：E1–E5 全部为丁，换对象前向作为信息来源没有 ≥ Δ 的增量。② 意外的正面结果（H10）：修复调参后，用一次前向特征的方向先验做选择，S(F0) 对 C-med +7.62 [4.74, 10.50]，比同信息的设门槛修正多 +5.92 [3.45, 8.38]，三颗种子一致；此前的小数字是审查方的调参设计压低的。属描述量，待同信息限幅修正对照与留出集确认。③ H7：不拟合的混合 +2.68 [−0.61, 5.97]（戊）；供体超额带下端 > 0，方向是逐窗特有的。④ H4：H̄_nat 的供体比值 0.826，第二个动作集上重复出现。⑤ H6 被削弱，H2 更正。
0024| 22	CL254 交付（11-18 11:19，已核）：① H8：终点 E_T = −18.34，按预写读法为乙；但负值全部来自训练集结构上缺失的那类窗口（不动的 ego，−32.75），在通过过滤的窗口上训练集的表与 dev 折的表相当（14.48 对 14.12）。② H5：分布偏移排除，偏差在训练集上达到 dev 的 94%。③ H9：高速层不成立（偏斜只解释约四成），静止层相容。第 29 次推送已完成（提交 04c6245f…，11:18:30），CL259 v1.2 可派发。
0025| 23	11-18 下午至晚间的结论（CL259、CL290，第 19–21 轮；详见 H10）：dev 上的分解为 C-med 13.66 → 一次前向的定步长修正 +5.1（N6；方向换成 r̂ 的完整方向的 M1 为 +5.4，分不出）→ 本窗口的换对象前向再加约 1–3（K6 = S − N6 = +2.50 [0.63, 4.37]；事先写定读法的 E1 = T2 − T1 = +1.36 [−0.03, 2.76]，丁，只对 T2 这个叠加构造成立）。点值都小于 Δ；“换对象前向有 ≥ Δ 的独有价值”没有确立，也没有排除。机制：r̂ 给得出方向、给不出步长，步长取自速度层的残差量级；信息是窗口特有的（换成别的窗口的预测亏 6.74）；偏移库在 N6 之上不加东西。脆弱点：N6 的净收益 95% 来自 3% 的窗口，方向信息掉到约 57% 即不赚不亏；按天看是广的（33 / 40 天为正）。
0026| 24	用户 11-18 21:52 的裁定（记录 270ede6a…，cl265 目录）：① 选择这条线在开发集上到此为止；② 留出集与 WOMD 的主正面终点为 N6 − 基线，关键次要终点为 S − N6；③ WOMD 补充说明 04 的终点为四个（W1 = S − C-eval，W2 = S − N6，W3 = C-train − S0，W4 = N6 − C-eval），区间水平 98.75%（替代 98.33%）；④ 描述臂为 M1、M2、“一个标准误门槛”的 N6，不带 T1、T2。用户 11-19 11:42 的裁定（记录 88b08b5c…）：W1–W4 的区间水平改为各 95%，替代上面第 ③ 项的 98.75%（依据第 23 轮两份一致的回答）；CL308 与训练共卡的规则照审查方的建议。
0027| 25	审查方没看到、由 Codex 或 Fable 指出的要点（11-18，用户 21:52 要求单列）。第 18 轮（两边）：零幅核对查不出位移加错了地方，须有非零幅的逐抽核对与随机向量的独立重算。第 19 轮（Fable）：N1–N5 实际是同一个臂，K1–K5 全甲是同一个胜出数了五遍；“纯方向档出手窗口平均收益 −29.9”是三颗种子数值的简单平均，按窗口数合并是 +6.7；K6 的选择偏差两边都有（N6 六选一，S(F0) 也是三选一）。第 20 轮（两边）：用 S 的打分不能原样重现 N6，须把 N6 作为冻结成分嵌入；两类候选量级不同，不能共用尺度与门槛；（Fable）顺序式打分可能奖励把 N6 撤回的替换；库太小会使终点偏高，须设标志；（Codex）方向对照要在相同窗口、相同步长上做，不调参，否则方向与覆盖面混在一起。Codex 对 CL286 规格的复审：开工绑定会在冻结前解析由标签算出的表；写表程序会对很小的组写分位数；零幅时 −0.0 加 0.0 会改变字节。第 21 轮（Fable）：恒等式 S − N6 = (S − T2) + E1 + E2，E1 只是这一种叠加构造的边际价值、对换对象前向是偏低的估计，不能读成“排除了 ≥ Δ”；S_donor 的 +4.38 来自 r̂ 而不是替换的内容；脆弱性可以用 M2 与 N6 算出临界比例（57%）；现在换成 M1 是第七次事后挑选；尾部集中主要是损失函数的性质，能改的只是在不赚不亏的大多数窗口上少出手。（Codex）N1 的全局步长与 10.7% 的覆盖面把“步长”与“门槛”混在一起，所以“r̂ 的幅度能否定出有用的步长”仍未定，“给不出步长”是审查方说得过满的地方；那 67 个大赢窗口是用实现的结果找出来的，不能当作方法的一部分；对自己的解释要写出能否定它的条件。共同的型态（审查方自己的归纳）：① 把某个构造或某个臂的结果读成对一类方法的结论；② 没有把几个对比写成恒等式来看差从哪里来；③ 引用汇总数时没有核它是怎么汇总的；④ 选择偏差只算了对自己不利的一边或只算了一边；⑤ 凭记忆写出处、没读完就下判断。独立 Codex 会话对 WOMD 补充说明 04 草稿 v0.4 与 CL298 规格的复审（11-18 22:50 交付）里，审查方没看到的：随机流的编号须先于读真值，而草稿把编号放在要读未来帧的资格过滤之后；状态名不等于结论（甲只要求带下端 > 0、点值 ≥ Δ，不等于“收益至少 Δ”；丁不等于“两者相差不到 Δ”，N6 高出 S 很多也是丁）；M2 同时换掉了符号、出手窗口与模型的排除集，它的结果不能读成 N6 的机制；有种子不可用时各项的总体没有定义；不同区间水平下问的预测不能并在一张表里判分；回测与替身干跑都通过，不等于 WOMD 路径是对的（可以一致地错）。新增一条型态 ⑥：写规则时没有走一遍“执行到这一步时手里有哪些信息”。
0028| 26	第 25、26 轮重问（材料包由 Codex 起草、独立预审与两次消解核对后定稿：第 25 轮 v5 9d7f2086…，第 26 轮 v4 f09c60e9…）。审查方的初始判断（写于 2026-11-19 15:30，派发与任何回答之前；均为推断）：① 第 25 轮搜索句：两个数据集都保留 l > 0.50、u ≤ 0.20 两句，措辞已限定幅度与干预，把握 0.6。② 重测句：保留冻结的有序分支，把握 0.55；但预计 S 的带很宽（1 − T 约 0.45，R 的不确定性被放大约 2 倍），nuPlan 40 天下最可能落到第 6 支只报数字；回答方可能建议直接读 R 而不是 S。③ 第 26 轮第 1 问：W1 保留 S − C-eval（它是 nuPlan C-med 的对应物，复现的是 +7.62 那个量；C-train 会把校准迁移的失配混进选择的估计量），把握 0.7。④ 第 2 问：保留 W4 主、W2 关键次要，把握 0.6；弱点是这个层级定在 dev 结果之后，且 N6 的收益高度集中（约 2.3% 的窗口）。⑤ 第 3 问：nuPlan 留出集同样 N6 − 校准为主、S − N6 为次，按闭合推断的规则只报描述，两条带并列、以宽者定措辞，第一轮三个参照作描述，把握 0.55。⑥ 第 4 问：两个描述读法用固定 95%（照型态 ⑦：带加宽只把方向句推向“未定”），把握 0.65。用户 15:30：nuPlan 上还差的实验（暴露检验、非自车、策略补充说明 05、信息上界 B 等）等问询结果回来后统一讨论做不做、怎么做。
0029| 27	第 25、26 轮回答（11-19 15:40 交付，审查方 15:41 读完四份原文，SHA 本机核过；第 25 轮 Codex ad7ae5bd…、Fable 5.2 6bb1ef26…，第 26 轮 Codex 54670998…、Fable 5.2 27fe8820…）。第 26 轮：四问两边与审查方的初始判断全部一致（W1 = S − C-eval；WOMD W4 主、W2 关键次要；nuPlan 留出集 N6 − C-med 主、S − N6 关键次要，两条 98.75% 带的写法延伸到新对比并标“名义、未验证”；描述读法固定 95%，98.75% 并列）。小分歧：Codex 给三个新对比（含 S − 校准）配带，Fable 只给两个；Fable 在两个水平不一致时标“取决于水平”。第 25 轮：两边都保留门槛与次序，但都改措辞——“小部分”改为字面的“至多五分之一”（‘small’ 是在错误前提下引出的价值判断），含等号的 0.50 不支持“大部分”，改为“至少一半”；带标“名义 98.75%”；S 的 R 与 T 分母不同，措辞不得声称“种子特有部分”。分歧：Fable 加 T′、S′（在扰动后的账本上算跨种子迁移，称不需新前向），分支要 S 与 S′ 同时成立；Codex 只把 T′ 列为最能改变答案的缺失事实。审查方对照：第 26 轮四项都对；第 25 轮审查方只看了门槛与分支的逻辑，漏看了措辞本身（‘small’、‘most’、‘seed-specific part’）；审查方“回答方可能建议直接读 R”的预测不对。两边看到而审查方没看到的：只有 N1b 达到高分支时，√14 倍的位移使它不能归于方向数；改批的容差 1 mm 大于次优差距的下四分位 0.057 mm，确定性靠的是逐位重放而不是 N2（Fable）。材料包的一处歧义（型态 ⑧）：状态句“WOMD 第一波在键的往返核对中停下”没写原因（实为训练保护线让路），Fable 读成核对失败，把“失败原因”列为缺失事实；不改变它的任何选择。
0030| 28	用户 11-19 15:46 与 15:53 的裁定（记录 0dff0c85…、9f80de30…，cl336）：第 26 轮第 1、2 问照现稿（第 3 问改了 nuPlan 留出集的终点：N6 − 校准为主、S − N6 为关键次要；第 4 问：两条描述读法定在固定 95%、旁列 98.75%）〔11-19 23:20 更正：原写“第 26 轮四问照现稿”，与 15:46 记录第 21–31 行不符；CL366 回报第 4 节问题 10 指出〕，nuPlan 留出集三个新对比（N6 − 校准、S − N6、S − 校准）配两条名义 98.75% 带，描述读法两水平不一致时标“取决于水平”；第 25 轮门槛不变、句子改字面，选 C：加 T′、S′，第 3–5 支要 S 与 S′ 同时满足。审查方建议 C 的理由（推断）：B 与 C 工作量相同，C 排除“论文句子被自己报的 S′ 驳倒”；若 H̄′ ≈ H̄、T′ ≈ T，加条件几乎不改变结果。nuPlan 待办：暴露检验与非自车做；策略补充说明 05 与信息上界 B 交第 27 轮问询，审查方在此改口：此前说“补充说明 05 并进留出集报告即可”过满，只用预测难度的参照可能恰是 N6（收益集中在约 2.3% 的窗口）的关键对照。审查方的盲点（11-19 下午）：① CL337 独立复审（8a285f45…）查出 CL286 的冻结代码里没有把真值阶段串起来的生产入口（H5 构造只核原解锁、CL152 写表前没有小格停止、CL168 在核对前写暂存），审查方在 CL286 v0.1–v0.3 的审查和 14:36 冻结时都没看到——型态 ⑥（没有走一遍“执行到这一步时手里有什么”）；以后凡是读真值的任务，冻结前都要求一张逐步走查表（输入、来源、代码、是否已冻结）。② 第 27 轮起草派发里把补充说明 05 与实验 B 并成“都在第一轮策略结果之前”，错（B 定于 09:33，晚于 09:16）——型态 ⑤。
0031| 29	第 27 轮（策略补充说明 05、信息上界 B）审查方的初始判断（写于 2026-11-19 17:27，材料包 v4 定稿与派发之前、任何回答之前；判断为推断，所引数字已核）：① 第 1 问·难度参照：照原稿用于 G_direct 的 D1–D3 放弃并披露。G_direct 三系统总收益 −1.58，出手 211 / 135 / 595 个窗口（共 2,915），15 个“系统 × 外折”中有 7 个门槛为 ∞、整折不出手（CL231 A.2、A.7）；把一个没有收益的策略分解成“选窗 vs 选动作”，结论几乎事先已定。改到 N6 上也不照搬：配数的“按预测难度选窗”参照要在 dev 上拟合 P_diff，与 21:52 的关闭冲突，且 N6 出手约占可替换窗口的 64%（CL259 §2.2），换窗的空间有限；随机符号参照因 ADE 对修正量是凸的，期望增量 ≤ 0，比较必然有利于 N6，没有信息量。② 第 1 问·条件分析：并进留出集报告，作事先写定的描述——N6 − 校准、S − N6、S − 校准按真实原生误差五分位与 L 档报增量、出手率、出手窗口胜率与集中度，格子边界与最小格数在解封前定；不训练、不加读取。理由：N6 出手窗口上增量为正的只占 50.1%，均值却是 +8.55（CL259 §2.3），再加上约 2.3% 窗口的集中，最需要排除的替代解释是“N6 的方向只在高误差窗口上有信息，其余接近抛硬币”，按原生误差分层正好回答它。B1、B3 用 dev 上的现有表做（不训练、不加读取），它们描述的是事后空间而不是选择或修正；是否落在 21:52 关闭的范围内，需用户定。CL231 已有的分层显示 H 随 L 档上升（51 → 69 → 89 mm），原生误差却不升（330、315、321 mm），提示“候选越多、取最大越大”的多重性效应；B1 正好把它量化，论文的事后空间部分会被问到。把握 0.55。③ 第 2 问：B 不做，披露。理由：L3、L4 的结果已被 CL240 基本定下（给定真实误差方向，一阶投影的窗口内秩相关中位数约 0.9999），特权信息“有效”只说明它强，不说明历史缺什么；L1、L2 与 CL253 的关闭和 S 的结果重叠；任何结果都只关于 G_direct 这个学习器的能力；代价约 12–15 GPU 小时、一次真值读取，并要重开 21:52 的关闭。放弃的是“同一学习器下，缺的是信息还是学习器”的分离；论文本就不该作这种论断，S 已说明用一次前向的特征构造方向可以兑现。把握 0.7。④ 预计分歧：回答方可能主张保留 L1 或 L2 作为“可部署信息”一档，或主张在留出集上加一个训练好的难度参照（需在 dev 上拟合 P_diff）。⑤ 审查方的漏项（v3 终审时发现）：第 1 问要回答方匹配出手数或出手率，材料包却没给三个策略的出手数，也没说 G_direct 有 7 / 15 个外折不出手，并漏了 CL231 已有的分层；审查方写起草派发时也没要求。已发 v4 修改派发（cl349，8a2a33c6…）。
0032| 30	第 28 轮（CL168 写表许可区间）审查方的初始判断（写于 2026-11-19 20:24，材料包 v3 0cf729c5… 定稿之后、派给回答方之前、任何回答之前；判断为推断，所引事实已核）：① 区间：rho_D、st、ts 三组各取 [6, 2,455]，六个对比通用。下界 6：小格规则的检验标准是“写出的统计量能否反解每个窗口的值”（第 39 条补记二）；CL168 每组写五个 type-7 统计量，n ≤ 5 时五数即全部有序值，n = 6 起不能全部反解。CL152 对同样五个统计量用“≤ 4 即停”，等于允许 n = 5，与这一检验不一致。两者的实际差别为零：历史计数 2,454–2,455，且到达 CL168 时 ts ≥ 5 已由 C 保证。在 5 与 6 之间取 6 的把握 0.55。上界 2,455 是三组在这一名册上的最大可能值，不起限制作用。② 实质判断：这三组的逐窗值（g_st、g_ts、rho_D）按补充说明 01 第 50 行本就允许写在 241 的 window_cross.csv 里，本机报告也不含这些五数概括；小格规则在这里只是字面适用，下界对披露没有实质影响，只拦退化情形。③ 第 3 问：只靠计数区间即可满足规则，不建议改冻结的写表程序（去掉最小值、最大值要重新冻结，代价大于收益）。④ 预计分歧：回答方可能主张更高的下界（如 10、20、30）作保守；或主张规则不适用于允许落盘的派生量、下界可取 1；也可能建议在 staging 中抑制极值。
0033| 31	第 28 轮回答（11-19 20:32 交付，审查方 20:33 读完两份原文，SHA 本机核过；Codex 0ea74855…，600 字；Fable 5.2 605d131d…，672 字）。① 区间：Codex 三组各 [6, 2,455]，与审查方初始判断完全一致，理由相同（n ≤ 5 时五数即全部值，照搬 CL152 的“≤ 4 即停”会允许完全反解）；Fable 三组各 [20, 2,455]，理由是 n = 6 时只剩 1 个自由度，到 20 时 15 个值仍自由、三个内部分位点都是插值。两边上界都取 2,455（审查方 19:08 旧记录里的 2,915 偏大，已作废），都主张六个对比通用、不改冻结的写表程序。② 两边都说：服务器上的读者在 CL168 写表之前就能从允许落盘的打分表重算每个窗口的值，分位数行对它不增加信息；只看本机报告的读者拿不到任何单窗值。③ 审查方对分歧的判断（推断）：维持 6。理由：既然两边都承认分位数行对任何读者都不增加信息，20 比 6 多出的保护对谁都不起作用；小格规则已有的操作标准是“能否精确反解”（第 39 条补记二），按这一标准推广到五个统计量就是 6；20 是另设的政策数，没有依据为何是 20 而不是 10 或 30。实际计数在 2,400 以上（st 已知 2,454–2,455），两个值的差别只在数据退化时才会显现。④ Fable 的补充：依据文件应写明 rho_D、g_st、g_ts、absdJ0 属于允许落盘的量。审查方采纳：补充说明 01 第 50 行本就明文允许“跨种子逐窗表”，即 window_cross.csv，只是材料包里写成了“ADE 标量”，依据文件应直接引这一句。⑤ Codex 的补充：坐标与逐帧误差向量的禁写另靠文件与日志内容控制，与区间无关；现有写表程序不写这两类。⑥ 审查方的漏项：审查方先提 5 时没有先看 CL168 写哪些统计量，19:12 看了代码才改为 6；当时也没有注意到上界应为 2,455 而不是 2,915。问询两点都保住了。
0034| 32	第 27 轮回答（11-19 21:08 交付，审查方 21:09 读完两份原文，SHA 本机核过；Codex f6dfa05b…，Fable 5.2 7ae5ba48…，Fable 封顶部分 1,188 字，超限 88 字，不影响内容）。① 第 2 问：两边都不做 B、披露、保留 21:52 的关闭，与审查方初始判断一致。Fable 补一点：B 的读法都以 G_direct 对原生与 Δ 为准，而论文的论断已经是对 C-med 的增量，故 B 的任何结果都不改变留出集对比。② 第 1 问：两边都不在 dev 上照原稿做；Fable 放弃 G_direct 的分解并披露（与审查方一致），Codex 把 G_direct 留作留出集上的历史对照。两边都主张在留出集上给 N6 与 S 加一个按出手数匹配的“预测难度选窗”参照，P_diff 在全部 40 个 dev 天上各系统拟合一次（固定 3,000 步）；Codex 明说这要登记为 21:52 关闭的一个窄例外。分歧：Codex 给 N6 设“两个符号取平均”的动作参照——审查方与 Fable 都指出，由于 ADE 对修正量是凸的，这个参照对 C-med 的期望增量 ≤ 0，比较是机械的，不采纳；匹配单位 Codex 用同一 recording 内、Fable 用每个系统整批；分层主口径 Fable 用 P_diff 五分位 × L 档（决策时可得），实际原生误差分层只作描述。③ 审查方在此改口（推断）：初始判断主张只按实际原生误差五分位分层描述，不加训练好的难度参照。Fable 指出实际原生误差与收益共享未来（误差越大，修正的空间越大），按它分层只能定位收益在哪里，回答不了“N6 是不是在做难度识别”——这是审查方漏看的。要检验这个替代解释，需要决策时可得的难度预测（P_diff）与按出手数匹配的选窗参照。审查方原先以 21:52 关闭与 64% 出手率为由不加；两点仍然成立，但前者可以用一个窄例外解决（P_diff 不是选择或修正策略，在 dev 上只拟合不读结果），后者只是使对比的空间变小，应写进读法而不是放弃。审查方现在建议：放弃 G_direct 分解并披露；留出集上给 N6、S 加 P_diff 按出手数匹配的选窗参照（W-N6、W-S）与 S 的均匀动作参照（A-S），不设 N6 的符号平均参照；主分层用 P_diff 五分位 × L 档；B1、B3 放到留出集，B1 的调整变量加自车速度；全部标为看过 dev 收益后设计的次要描述。匹配单位等细节在留出集第二轮登记 v0.2 里定，经独立复审。
0035| 33	用户裁定第 27 轮（11-19 21:15、21:26；记录 cl363_rulings_round27 7546d378…、cl364_rulings_round27_matching_unit 5ef13900…）：① B 不做，论文披露；所有实验完成后可作延伸另立登记。② 放弃 G_direct 的分解并披露。③ 留出集报告加 N6、S 的 P_diff 按出手数匹配的选窗参照与 S 的均匀动作参照（A-S），不设 N6 的符号平均参照；主分层 P_diff 五分位 × L 档；B1、B3 放留出集，B1 的调整变量加自车速度；全部标为看过 dev 收益之后设计的次要描述；21:52 关闭开窄例外：每个系统在全部 40 个 dev 天上拟合 P_diff 一次，不读任何 dev 结果。④ 匹配单位（21:26，按审查方建议）：两种都登记。系统级整批匹配为标题对照，论文“胜过难度挑窗”以它为准，读作“在相同干预次数下”，同时报两种开窗率；录制内匹配为分解对照，两种开窗率按构造对齐，只有它可写“在匹配的开窗率下”；录制内参照减系统级参照报为录制间分配的差别；新对照共 5 个；不按日匹配。候选池两种相同：只在策略去掉门槛后的动作存在的窗口里挑（N6 投影非零且训练分位桶非空；S 为全部可替换窗口，S 是否另有弃权条件未核），不用 Fable 的“零投影名额不补”。两种都报选窗分歧率，只报数不设阈值。⑤ 审查方建议的理由（推断）：系统级回答的正是“只看难度的门在同样次数下能否找到那些窗”；录制内把策略自己的录制分配送给了参照，且 dev 出手率 55–75% 下录制内的余地更小。但系统级只对齐原始次数，而增益按日等权层级平均，差值里混有分配成分，所以两种都要。细节写进留出集第二轮登记 v0.2，经独立复审后冻结。⑥ 审查方的错记（21:37 自查发现，勘误 01 a7f491c5…）：21:15、21:26 两份裁定记录把五处用户没有裁的内容写成了“裁定的内容”：实际原生误差分层只作描述；B2 改写为针对 N6、S；P_diff 的具体设定；A-S 的定义；5 个参照对照的带（还把材料包第 27 行说的 N6 − 校准、S − N6、S − 校准错引为参照对照的依据）。用户 21:39 全部采纳（记录 bb3ce767…）：B2 用 Fable 的两种分数（实际原生 J 与 P_diff）加 Codex 的并列半分；参照对照用两条名义 98.75% 带与宽带规则、分层格子只报点值。用户同时指出这是不应再犯的低级错误。审查方的做法改为：裁定记录里“裁定的内容”每条都要能对应到用户原文的一句，其余一律写进“审查方补充（待确认）”一节；写完、算 SHA 之前逐条对照原文与所引行号。⑦ 21:42 为写 cl365 派发再逐句复核，发现勘误 01 又漏了三处（勘误 02 40c91538…）：参照用策略自己去掉门槛后的动作；B 作延伸时另立登记、由用户解除关闭；零投影与空桶的频率解封后报告。用户 21:43 三处全部采纳（记录 04a1edcb…）。⑧ 22:3x 审查方重核 CL365 草稿时查到（已核，切分报告第 33、39–40 行）：留出集每个车日只有一个录制（243 个录制对 243 个车日），而 dev 是 146 个录制对 40 个车日。审查方 21:23 的匹配单位建议按 dev 的结构论证，没有先查留出集；在留出集上录制内匹配即车日内匹配，“不按日匹配”无单独含义，“录制间分配”即“车日间分配”；裁定的实质不变。勘误 03（3f9d143e…），用户 22:46 确认（记录 e3187893…）。用户 22:44–22:46 要求审查方每次都按工作顺序：先列清单 → 逐项回原文核对并记核对表 → 全部核完才下结论 → 写完逐句自查 → 最后收尾；已记入记忆。
0036| 34	审查方对 43 项待定事项的初始判断（写于 2026-11-19 23:25，第 29 轮问询之前、任何回答之前；均为推断）。全文 cl372_reviewer_views_pending_items\REVIEWER_VIEWS_PENDING_ITEMS_2026-11-19.md（e909036fd37793f47da2f0af95176ae6241ae0626a75ccc49ced61300b42f7a1），不给回答方看。要点：① 总原则：留出集已登记的配对对比统一给点值与两条名义 98.75% 带，跨 0 记“未定”，不配新的读法句，格子只报点值（用于 O1、O3、O11、O12、O20）。② O3 的 SE 单位取车日（dev 的 OOF 分组单位就是车日），把握 0.7；O4 两个五分位都在留出集上取，0.75；O5 沿用 Stage 2 第 323 行的显示规则，0.75；O6 内层 U* 与 SE 内部算出、封存、读后披露，0.6；O9 倾向 Codex 的 observed gain，0.6；O10 报告 P_diff 的排序精度，0.8；O14 与 D8 登记独立冻结、7b 引用，0.65；O19 供体取其他留出车日，0.65。③ 暴露检验：D1、D2 宽读，dev 上只做预测器本身的量（J(S0)、H、Hdel），0.65–0.7；D7 跳过第三层，0.75；D8 层差只报点值与覆盖、不给带，0.55。④ 阈值类：T1 保留 10% 硬停、只防过滤出错，0.5；T2 不设判读线，0.5；T3 只按精度追加、界值待问，0.45；T4 两档固定并列、不设“很少”线，0.6。⑤ WOMD：P1 披露逐字采用，0.7；P3.1 第 3–5 支加场景独立限定、诊断句不加，0.6；P3.2 照冻结文本给带，0.7；P5 照补充说明 03 的专条，0.55；P7 两者都用于 WOMD（须用户一句确认），0.75；P9 停止受影响的 T′、S′ 并报告，0.65。审查方此前在区间水平类选择上三次被推翻、方向都偏宽；本次 D8 倾向“不给带”，方向相反，记下以便对照。
0037| 35	CL308 续跑第二次让出（11-19 23:41；把关记录 efcc538a…，cl374）。已核：部署的监视器只看 T0 之后头两个 epoch，两次越线都是执行方本机检查发现的；审查方 14:49 说“这次正是它发现了越线”不对。推断：这次越线多半不是 CL308 造成的（单线程 nice 19，7.40 小时只用 1.6 小时 CPU；变慢与服务器负载升到 40 以上同时），保护线多半挡下了一个不伤训练的任务；训练结束后这条线不再适用，不改规则。审查方建议（待用户定）：K 训练结束后从头再跑、不改代码；用时线不计入两次因让出而作废的 K（9.13 小时，照记），每颗预估约 18.1 小时、余量约 5.9 小时（估计）。用户 23:53 选 (b)（记录 af256c88…，cl375）。审查方写记录时另查到（已核，admission.py 第 40–57 行）：入场判据只看最近两个 epoch，terminal.json 不参与判定；训练结束后若最后两个 epoch 均值超过 41.92，CL308 会被永久挡住，而 14:49 第 2 条写明训练结束后保护作废——代码没有实现这条裁定。拟准的一处改动待用户确认。
0038| 36	H1 额外前向是否带来可兑现的误差增量信息（机制部分主假设）
0039| 37	表述：额外的前向（换对象得到的输出偏移、S0 的 6 个原生模态）是否带来超出“一次前向 + 速度层先验 / S0 与 ctx 特征”的、可兑现的关于误差的信息。作废的旧表述（11-17 下午提出，17:04 作废）：“在一阶近似下，给冻结预测器选上下文是一种受约束的输出修正，其决策时价值不超过同信息直接修正，并适用于任何给冻结模型挑输入的问题。”作废理由：“不超过同信息修正”在总体层面由定义成立（选中的输出在决策时可算，修正类包含它），不需检验；向一般问题推广是拔高，单数据集、单架构、仅 dev 的证据不支持。
0040| 38	来源：审查方读 CL244 后提出；前提是 CL240 证实的一阶投影机制（收益约等于偏移在误差方向上的投影）。用户 17:36 全力支持（裁定 2c636b7e…）。
0041| 39	证据：已核 CL244：一次前向的中位数修正 C-med P10 为 13.7 [7.3, 20.0]，高于约 435 次前向的 S-PI 9.8。已核 CL245：修正之后，用 S0 与 ctx 特征学到的残差先验，经选择再拿 +1.04 [0.57, 1.51] / +1.30 [0.77, 1.82]；这部分信息来自 S0 特征，前向只作执行器，所以不直接检验 H1。已核 CL244：三种子集成 9.0 与 S-PI 不可分（推断：那是多模型信息，不是同一模型的动作信息）。
0042| 40	外部意见：Fable 第 12 轮估计 S-PI 在修正之外多拿 ≥ Δ 的概率 12%，修正后的增量预计 < 1.5 mm（实测 1.0–1.3，一致）。Codex 第 13 轮：不受限的修正原则上能复现任何输出位移，有意义的比较必须指定修正族（审查方采纳，CL248 的三种用法即指定修正族）。
0043| 41	状态：未检验。边界：只能证伪；“支持”须事先写定的等价判定（增量带上端 < Δ），并只限线性岭回归与所用特征的范围；推广靠 WOMD 与第二架构。
0044| 42	下一步检验：CL248（规格 v1.1 c9493dc0…，修订 01 a9df00a6…），特征 F0（S0 与 ctx）、F1（加 6 模态）、F2（加便宜动作集偏移统计）、F3（加全量动作库偏移统计）。主终点 S(F3) − S(F0) 与 CG(F3) − CG(F0)。读法：两者带下端 > 0 且点值 ≥ Δ → 前向带可观信息，第二轮主线改为用前向派生信息；任一下端 > 0、点值 < Δ → 可检出但小于 Δ；两者上端 < Δ → 在上述范围内不带可兑现增量信息；带含 0 且上端 ≥ Δ → 不确定。
0045| 43	CL248 结果（11-18 00:12，报告 ac4ae0c5…，清单已核）：主终点 S(F3) − S(F0) = +2.43 [0.11, 4.75]，CG(F3) − CG(F0) = +2.34 [−1.20, 5.88]。按预写读法触发“任一主终点带下端 > 0、点值 < Δ：可检出但小于 Δ”。但这个读数不能按字面用，原因有三。其一，F3 包含 F1，而增量几乎都出现在 F1（S0 自己的 6 个模态，零额外前向）：CG 为 F0 13.66、F1 16.75、F2 16.57、F3 16.00；S 为 13.70、15.14、14.97、16.13；F2、F3 相对 F1 没有清楚的增量，所以“额外前向”本身带信息没有得到支持，信息主要在 S0 的原生模态里。其二，解耦调参让 F0 臂退化：60 个折全部选到网格上端 α* = 10000，C(F0) 恒等于基线，CG(F0) 出手率 0.0007，S(F0) 比 CL245 的耦合版低 1.00 [0.15, 1.84]；F3 − F0 因此是相对一个被削弱的对照。其三，种子 1 的 S(F3) − S(F0) 为 −0.09。
0046| 44	审查方的设计失误（修订 01）：α 按预测误差选、且网格上端只到 10000，λ 上限 2.0 补不回收缩掉的幅度；预测误差准则与决策价值不一致（按误差几乎不可预测，按收益却有可兑现的部分）。修订 01 纠正了 λ 耦合的偏向，却引入了这个新的偏向。
0047| 45	状态更新：主假设“额外前向带来增量信息”未获支持，也未被等价判定否定（带上端 4.75、5.88 都 ≥ Δ）；新线索转入 H7。待补（不读真值，用已存的逐窗总收益）：F3 − F1、F1 − 耦合 F0 的配对差与带。
0048| 46	补充 02（11-18 00:24，事后追加）：额外前向相对 F1 的配对差，带全部含 0 且上端都 < Δ：CG(F3) − CG(F1) = −0.75 [−2.24, 0.73]，CG(F2) − CG(F1) = −0.18 [−0.94, 0.58]，S(F3) − S(F1) = +1.00 [−0.71, 2.70]，S(F2) − S(F1) = −0.17 [−1.10, 0.77]，C(F3) − C(F1) = +0.26 [−0.04, 0.56]。按等价判定的逻辑（上端 < Δ），在线性岭回归与这组汇总特征的范围内，换对象的前向相对 S0 原生模态没有带来 ≥ Δ 的可兑现增量信息。这是事后对比，且受 α 触边的调参缺陷影响，不能当作登记的结论。
0049| 47	第 14 轮（11-18 00:46，Codex c066853f…、Fable 8658e036…，均已读原文）：两边都认为换对象的前向没有显示出 ≥ Δ 的可兑现信息。Fable：真实增益 > 0 的概率 0.70、≥ 1 mm 0.25、≥ Δ 0.04，估计约 0.3 mm；Codex：70% 认为有一些信息，但很可能远小于 Δ。Fable 把主终点拆成三段（已核，由 Arm U 数字复算）：2.43 = 1.00（F0 调参失败：Sc(F0) 14.70 − S(F0) 13.70）+ 0.44（原生模态：S(F1) 15.14 − Sc(F0) 14.70）+ 1.00（换对象统计量：S(F3) 16.13 − S(F1) 15.14，带 [−0.71, 2.70]）。更正本节上文：“增量几乎都出现在 F1”只对 CG 成立（CG(F1) − CGc(F0) = +2.38，带含 0）；对 S，原生模态相对调好的 F0 只多 0.44，其余是调参修复与换对象统计量。已核（代码）：耦合调参的 α 网格为 0.1…1000，选中的 0.1 是下端；解耦调参的网格为 0.01…10000，选中的 10000 是上端。两种方案的 α 都没有在网格内部取到最优，两套网格也不同（Fable 指出，成立）。已核：岭回归在训练窗口上标准化、截距不惩罚，Fable 担心的“未标准化”不成立；但同一 α 对 36 列与 278 列的有效收缩不同，这一点成立。状态：不变（未获支持，未被登记的等价判定否定）。下一步：修复调参后重跑（α 上端扩到 1e7 并加只含截距的模型，三种用法各自按决策目标选 α、λ，网格相同，主终点改为 F3 − F1）；S(F3) − S(F1) 带下端 > 约 1 mm 则重开此线，否则关闭。
0050| 48	CL253（11-18 10:26，报告 45a7877d…，60 / 60 个交付文件 SHA 与 SUMMARY 抽查已核；回归核对逐位通过）：五个终点的三系统平均全部为丁。E1 = S(F3) − S(F1) = −2.12 [−4.26, +0.02]；E2 = CG(F3) − CG(F1) = −0.12 [−1.95, +1.72]；E3 = 投票 − 概率差距 = +0.12 [−1.70, +1.93]；E4 = −2.24 [−4.41, −0.07]；E5 = −1.48 [−3.33, +0.36]。按规格 6.1 事先写定的读法：关闭。结论（范围照规格）：在 AutoBot、nuPlan dev 上，线性特征、投票、门槛三种使用方式下，换对象的前向相对一次前向都没有 ≥ Δ 的可兑现增量。单系统上 E3 有两颗种子为戊，只作描述。状态：主假设“额外前向带来增量信息”在所检验的范围内被否定。注意区分：这里否定的是换对象前向作为信息来源；换对象前向作为执行器的价值见 H10，结论相反。
0051| 49	结果回写｜H1
0052| 50	2026-12-11｜CL989｜推断：支持。投影—符号 S1 是 H1 一阶投影前提在第二个数据集（AutoBot WOMD）上的证据，未直接检验额外前向的可兑现增量，读数与出处见 H10 机制行。
0053| 51	H2 选择胜过同信息修正，是靠门槛还是靠动作结构
0054| 52	表述：CL245 中，同一残差先验下选择比再做一次线性修正多 +0.71 [0.44, 0.98] / +0.86 [0.43, 1.30]。这个优势来自“选择可以不出手”（门槛），还是来自动作偏移携带了修正表达不了的结构。
0055| 53	来源：审查方读 CL245 时提出（11-17 19:1x）。
0056| 54	证据：已核 CL245：选择出手率 46–52%，对照修正对每个窗口都做。CL245 的选择臂借用修正臂的 λ*，λ* = 0 的折里被迫不出手，对选择是不利的（偏保守）。
0057| 55	外部意见：Codex 第 13 轮认为选择的优势可由“离散的位移菜单 + 校准”解释，翻模态只是记账。
0058| 56	状态：未检验。CL245 预写读法“动作偏移携带修正无法表达的结构”已触发，但审查方认为门槛是未排除的替代解释。
0059| 57	下一步检验：CL248 的 CG(F0) − C(F0) 与 S(F0) − CG(F0)。前者带下端 > 0 且后者带含 0 → 主要是门槛；后者带下端 > 0 → 动作结构。
0060| 58	CL248 结果（11-18）：解耦调参下 F0 两臂都退化，S(F0) − CG(F0) = +0.05 [−0.77, 0.86] 没有信息量。可用的证据：耦合调参下 Cc 13.99、CGc 14.37、Sc 14.70，对基线分别为 +0.33 [−0.29, 0.96]、+0.72 [0.17, 1.26]、+1.04 [0.57, 1.51]，即门槛约占选择优势的一半（两两之差没有带）。F1–F3 上 CG − C 约 +2.1~+3.1、S − CG 为 −1.6、−1.6、+0.1，带都含 0。点估计一致指向：设门槛的修正不输给选择。状态：倾向“门槛”，未达到预写判据；动作结构没有得到任何正面证据。
0061| 59	补充 02（11-18 00:24，事后追加）：耦合调参下 CGc − Cc = +0.38 [0.16, 0.60]，Sc − CGc = +0.33 [0.12, 0.53]，两者带下端都 > 0。更正上一条：门槛与动作结构各贡献约 0.35 mm，都可检出，都远小于 Δ；“动作结构没有任何正面证据”的说法不对。按预写判据（S − CG 带下端 > 0 → 动作结构）在耦合 F0 上触发；但 F1、F2 上 S − CG 为负（带含 0），所以动作结构的优势只在弱先验下出现。状态：两者都有，量级都很小。
0062| 60	第 14 轮（11-18 00:46）：两边都同意选择特有的部分只有 0.33 mm（约 Δ 的 10%）。机制有分歧。Codex：投影到可达集起正则作用（弱先验下，受约束的投影丢掉先验的噪声分量、减小二阶惩罚；先验变强后约束反而损失有用位移，所以 F1、F2 上 S − CG 为负）。Fable（概率 0.6）：借用调参的不对称（α、λ = 0.1 是为全窗修正调的，CG 只能用 0.1·r̂ 或不出手，S 还保有逐窗的幅度与方向自由），预测 CG 自己调 λ 后 S − CG ≤ 0。审查方判断（推断）：解耦调参下 F0 两臂都退化，S(F0) − CG(F0) = +0.05 不能当作 Fable 预测的证实；两种机制目前没有被区分。区分办法：修复调参后看 F0 上的 S − CG，带下端 > 0 支持 Codex，≤ 0 支持 Fable。量级只有 0.3 mm，不单独立项，随 H1 的修复调参重跑顺带读出。Fable 另给出可检验的幅度说法：CG 出手窗口里有用修正约 170–275 mm，换对象菜单的典型位移约 19 mm，所以 S 在这些窗口沿 −p 的实际位移至多约 |p| 的四分之一（未核）。
0063| 61	CL253（11-18，已核）：修复调参下 S(F0) − CG(F0) = +5.92 [3.45, 8.38]，S(F1) − CG(F1) = +2.72 [0.28, 5.17]，S(F3) − CG(F3) = +0.72 [−1.82, 3.26]；CG(F0) − C(F0) = +1.37 [−0.25, 2.99]。按规格 6.3 的预写读法，带下端 > 0，与 Codex 的“受约束的投影起正则作用”相容；Fable 的预测（CG 自己调参后 S − CG ≤ 0）与结果相反。审查方此前写“两者各约 0.35 mm、远小于 Δ”，那是耦合调参下的数；修复调参后动作结构的贡献在 F0 上约 5.9 mm，超过 Δ。更正后的状态：在弱而有噪声的方向先验下，选择明显胜过同信息的设门槛修正；先验特征越多，这个优势越小。详见 H10。
0064| 62	结果回写｜H2
0065| 63	自 11-18 并入 H10，读数见 H10
0066| 64	H3 翻模态：选择超出修正的价值集中在翻到另一原生模态的窗口
0067| 65	表述：选择相对修正的独特价值在少数窗口：换对象让 Top-1 输出跳到（接近）另一个原生模态，是离散跳变；大量模态内小平移由修正做得更好。第二轮选择器应由 S0 信号识别“Top-1 可能选错模态”的窗口，只在那里出手。审查方补充推论（22:5x，假设）：换对象引起的翻模态只发生在近乎平局的模态之间，所以“概率差距作门槛、先验给方向”可能在一次前向内实现。
0068| 66	来源：审查方 22:2x 读 CL247 时提出；用户 22:44 认为无论 Codex 怎么说都值得做。
0069| 67	证据：已核 CL247：S-PI-med 出手窗口中 12.8% 翻模态，贡献 U 的 48%（4.60 [2.33, 6.88]），其余 4.30 来自模态内平移；种子 3 翻模态部分只有 1.43 [−0.75, 3.62]；均值先验版翻模态 20.6%、贡献 6.35。反对：已核 CL247 原生重排序（同先验直接在原生模态间换）比 S-PI 低 6.06 [−9.98, −2.15]（均值先验），中位数版带含 0。逻辑缺口（Codex 指出，审查方承认）：分解在未修正基线上做，“翻模态贡献一半”不能说明这部分是修正做不到的。
0070| 68	外部意见：Codex 第 13 轮（eb5db14c…）80/20 倾向“候选位移分辨率加校准”；对原生重排序失败的解释是分辨率不匹配（先验方向不准时大位移受罚，原生模态间位移太粗）。审查方：采纳逻辑缺口与区分测量；不采纳其 80%（未测量）与其选择器设计（与 S-PI-c 等价）。
0071| 69	状态：未检验。
0072| 70	下一步检验（CL248 交付后写，读法事先写定，“超额约 0 即放弃此线”）：修正后基线上，翻模态窗口里选择相对“修正 + 设门槛修正”的超额；跳变是否真实（Top-1 序号是否改变、到新模态的距离分布）；翻模态窗口与其余窗口的 S0 概率差距对比；带概率差距门槛的原生重排序。
0073| 71	CL248 的相关证据（11-18）：只用 S0 的 6 个模态特征（F1）的设门槛修正，在约 4.7% 的窗口上做大幅修正（门槛约 136–420 mm），总增量 +3.10 [−0.92, 7.11]，三颗种子都为正（1.6、4.0、3.7）。这支持假设的第 (i) 部分（S0 信号能识别值得大幅改动的窗口），但执行器是修正而不是换对象：同一特征下 S(F1) − CG(F1) = −1.62 [−4.38, 1.15]。“换对象才能翻模态”没有得到支持。转入 H7。【2026-12-04 更正与新增证据（模态翻转做强；CL887、CL891，已核）】上面“12.8% 翻模态，贡献 U 的 48%”两个数都要加限定。（一）12.8% 用的是“所选输出最近的 S0 原生模态变了”这个定义；按“预测器自己的最高概率模态编号变了”只有 2.09%，两者都是的只有 1.78%（三系统合计 7,363 个出手窗口里 131 个）。（二）48% 是三个系统各自份额的算术平均；按三系统平均的贡献相除是 4.604 ÷ 8.899 = 51.7%。（三）把 S-PI-med 的兑现收益按四格拆开（点值，无带）：两个定义都为翻的窗口承载 −1.3%（逐系统 −3.0%、−1.0%、+1.2%）；只按最近模态为翻的窗口（权重占 11.5%）承载 46.9%；都不是的承载 54.0%；位移最大的五分之一窗口承载 71.6%（逐系统 73.3%、77.0%、58.8%）。均值先验版同向（4.3%、54.4%、41.8%、72.4%）。所以未修正基线上那一半收益不在“跳到另一原生模态”的窗口，而在位移大、越过了最近模态分界的窗口。本假设“离散跳变”这层意思，在未修正基线、S-PI-med 与 S-PI-mean 上没有得到支持，与 Codex 第 13 轮“翻模态是几何记账”的说法一致。修正后基线上 S(F0) 的同类拆分没有做，状态仍记未检验。【12-04 20:23 补充边界（CL897 问询后；审查方自算，点值无带，未经执行方复核）】一个窗口的收益绝对值不超过所选输出的位移（反三角不等式；14,021 个出手窗口逐窗检查，违反数 0）。所以“位移最大的五分之一承载 71.6%”里，约 60.7 个百分点是这一组的位移质量份额，超出的约 11 个百分点合 0.97 mm（逐系统 1.31、1.55、−0.02）。按每毫米位移的收益看：全部出手窗口 0.232；只按最近模态为翻的窗口 0.350；两个定义都翻的窗口 −0.062（它们占位移质量的 4.7%，移动得远而不得益）。上一段“真跳变窗口承载约 0”对 S-PI-med 成立；对均值先验版应说“不超过其权重份额”（3.8% 对 4.7%）。另：51.7% 是“跳到最近模态”这一步的贡献比，A 类窗口的净收益份额是 45.7%，两者不是一个量。
0074| 72	结果回写｜H3
0075| 73	2026-12-04 15:34｜CL247｜nuPlan dev，S-PI-med，未修正基线。三系统平均的 m(a)≠k0 比例为 0.1275（台账写作 12.8%），Dsw 贡献为 4.604 [2.333, 6.875] mm，Dsw 份额为 0.479。逐系统份额为 0.639、0.551、0.247。推断：待定。这里按最近原生模态分解收益，尚不能据此判断预测器是否改变了最高概率模态，也没有比较修正后的超额收益。
0076| 74	D:\Codex\2026-10-23\task-5\cl247_bias_audit_native_rerank\REPORT_CL247.md:48–53
0077| 75	SHA256  FEED2FE898243AED02B3C451ED1BA806DEBDAE454C333E0A35FA9B4FC3ACBCE4
0078| 76	2026-12-04 18:24｜CL887、CL890｜H3。nuPlan dev，S-PI-med，三系统合计 7363 个出手窗口。最近原生模态改变（A）占 12.7530%（台账写作 12.75%），最高概率编号改变（B）占 2.0915%（台账写作 2.09%）。两者都变 131 个（1.78%），只有 A 变 808 个，只有 B 变 23 个，均未变 6401 个。B∣A 为 13.9510%（台账写作 13.95%）。推断：削弱。用 A 识别离散跳变会把大量编号未变的窗口计入。计数本身没有测量收益。
0079| 77	D:\Codex\2026-10-23\task-5\cl887_flip_definition_overlap_count\exec\REPORT_CL887.md:8、12–14、22
0080| 78	SHA256  233DC4887032E92C9C41D5AB8C15716261C7A6D36DE69721F346AF3D6B5A8436
0081| 79	D:\Codex\2026-10-23\task-5\cl890_gate_cl887_delivery\GATE_CL890_CL887_DELIVERY.md:25、31
0082| 80	SHA256  EF907657D2785EC0686E99E890180638C4B7D614B6DD297D4EE8659D837FF9DA
0083| 81	2026-12-04 18:59｜CL891、CL892｜H3。nuPlan dev，未修正基线，探索性点值，无带。三系统平均按平均分子除以平均分母。最近原生模态改变记作 A，最高概率编号改变记作 B。S-PI-mean 中，两个定义都翻的窗口（11 格）出手权重占 4.48130%，收益占 4.34826%（台账写作 4.3%）。S-PI-med 的 11 格收益占 -1.26495%（台账写作 −1.3%），只变 A 的占 46.93115%（台账写作 46.9%），只变 B 的占 0.28438%，都不变的占 54.04942%（台账写作 54.0%）。按所选输出到 S0 Top-1 的 ADE 分组，S-PI-med 位移最高组贡献 71.64514%（台账写作 71.6%）。推断：削弱。两个策略的收益都没有集中在 11 格。修正后基线上的超额收益仍待检验。
0084| 82	D:\Codex\2026-10-23\task-5\cl891_gain_by_flip_cell\exec\REPORT_CL891.md:8–16、42–49、89
0085| 83	SHA256  3BE557A05F1127C151876696B9E1E661CFC6FDF0FE6B01AC094795CBD8FE2D63
0086| 84	D:\Codex\2026-10-23\task-5\cl892_gate_cl891_delivery\GATE_CL892_CL891_DELIVERY.md:28–34
0087| 85	SHA256  5D48546D2568E50028BE0872E4400EE6FE264074D41DCAAF51A6B385A1C22992
0088| 86	2026-12-04 19:36｜CL894、CL896｜H3。nuPlan dev，S(F0) − N6，假分组测算。出手窗口抽取比例 0.20（台账写作 20%）时，富集量半宽中位数在等概率抽取下为 0.77164871 mm（台账写作 0.772），按幅度抽取为 1.27732623 mm（台账写作 1.277）。对应的过半量半宽中位数为 1.91557591、2.12737765 mm（台账写作 1.916、2.127）。按幅度抽取时富集点值均值为 0.67907466 mm（台账写作 0.679）。推断：待定。假分组给出区间宽度的参照，未测量真实翻模态组的超额收益。
0089| 87	D:\Codex\2026-10-23\task-5\cl894_preread_resolution_check\exec\REPORT_CL894.md:8–12、27–32、37–38、61
0090| 88	SHA256  CC9718B84B3760587EF60A834B36146EC9374CAFC88758ED2D7928756BBF21FB
0091| 89	D:\Codex\2026-10-23\task-5\cl896_gate_cl894_delivery\GATE_CL896_CL894_DELIVERY.md:30–35
0092| 90	SHA256  FA39640BEEF7BFAD6BD8AE0E3BCE426E5D485B1F059EB1DEECCD91FAD7A33365
0093| 91	2026-12-04 20:23｜CL899｜H3。S-PI-mean，最高概率编号改变的所有出手窗口（B，含 11 格和只改编号的 01 格），收益占 3.8%，权重占 4.7%。该项沿用对照记录的汇总，CL891 的 4.34826% 仅对应 11 格。推断：削弱。按 B 分组，收益份额未超过权重份额。
0094| 92	D:\Codex\2026-10-23\task-5\cl899_dev_read_review_comparison\COMPARISON_CL899_DEV_READ_REVIEWS.md:20、47
0095| 93	SHA256  D20E2618678B346460FD9814CAC488C9246F3F8A7515FC93624CF403AD822619
0096| 94	2026-12-04 20:57｜CL900、CL903｜H3。nuPlan dev，未修正基线，超出位移质量份额的收益 V，三系统日序列逐日平均，mm。依次列位移最高五分组、只变 A、A 与 B 都变。
0097| 95	S-PI-med 为 0.94577998 [0.11092149, 1.78063847]（台账写作 0.946 [0.111, 1.781]）、1.26579632 [0.07887936, 2.45271328]（台账写作 1.266 [0.079, 2.453]）、-0.49541936 [-0.98599028, -0.00484845]（台账写作 −0.495 [−0.986, −0.005]）。位移最高组逐系统为 1.30533696、1.55079020、-0.01878722（台账写作 1.305、1.551、−0.019）。
0098| 96	S-PI-mean 为 0.98565302 [-0.33204906, 2.30335509]（台账写作 0.986 [−0.332, 2.303]）、1.32222934 [-0.32966444, 2.97412312]（台账写作 1.322 [−0.330, 2.974]）、-0.58035347 [-2.29742890, 1.13672195]（台账写作 −0.580 [−2.297, 1.137]）。推断：削弱。S-PI-med 的 11 格带在零下，S-PI-mean 三条带均含零。该分解限于未修正基线。
0099| 97	D:\Codex\2026-10-23\task-5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md:12、18–31、46–48
0100| 98	SHA256  58B619ED131B6F9065BFB51837F5F5DCCA6CCCF63492C91F3EE317B32100332F
0101| 99	D:\Codex\2026-10-23\task-5\cl903_gate_cl900_delivery\GATE_CL903_CL900_DELIVERY.md:21
0102| 100	SHA256  EDA455C2262F3CF04FDACBA5B9EE89F3E8EE7F21F8BBE25A286FA61C54807635
0103| 101	2026-12-05 01:56–10:11｜CL949、CL952、CL953｜H3。位移最高五分组的位移质量份额 σ，v1.1 对各系统份额取算术平均为 0.606890250572934（台账写作 0.606890），CL900 对平均分子与平均分母取比为 0.607163945912622（台账写作 0.607164）。R1 对照的 V 为 0.945779980261 mm。修订后沿用 R1，入口及可达源码共 35 项逐字节一致。推断：无关。两种汇总的差别影响数值引用，演练没有新增留出集效应证据。
0104| 102	D:\Codex\2026-10-23\task-5\cl949_heldout_v1_1_scripts\exec\REPORT_CL949.md:21、30–36
0105| 103	SHA256  6C9C69428DBDDD45E300BC8B1F911525972030CEA7DE6B21F13DE24668CD8A1F
0106| 104	D:\Codex\2026-10-23\task-5\cl949_heldout_v1_1_scripts\exec_r2\REPORT_CL952.md:41
0107| 105	SHA256  2C4F5AF66F3CC00BD655BCC3132A58D3485EAE83B726D3679A2865D71AA936F2
0108| 106	D:\Codex\2026-10-23\task-5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md:9
0109| 107	SHA256  080369F0D5BD1FD698C65F76265559B66E57D049EE79638AF67AFF6535794342
0110| 108	2026-12-06 12:58｜CL989、CL990｜H3。AutoBot WOMD，补充说明 05，修正后基线，描述性 95% 带，mm。出手集合 A 的 support=4354，大位移组 G 的 support=1516。G 占 A 位移的 55%–63%，承载 x′ 池化净贡献的 69.5%。V′ 为 1.4262598136503963 [0.5714500945857452, 2.2867358858172895]（台账写作 1.426 [0.571, 2.287]）。对 x，C_A 为 1.1407326847048052 [-0.6070601749538067, 2.9520073646642633]（台账带写作 [−0.608, 2.953]）。推断：待定。大位移组相对位移份额有超额贡献，但出手场景相对 N6 的净贡献尚未确立为正。大位移和最高概率编号改变是不同分组。CL978 记录了后处理脚本未在读取器放行前定稿记摘要。
0111| 109	D:\Codex\2026-10-23\task-5\cl989_keyan3_dispatch_womd_open_readings\exec\POST_READ_STDOUT.txt:5
0112| 110	SHA256  14A61EC5A52B27ED37C345EC1227124E457B5E4A8420736D2F3B554FCAFBA5B6
0113| 111	D:\Codex\2026-10-23\task-5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md:28
0114| 112	SHA256  6BA417DF52DC97CBFCBCB28E039FA274FFCB6FA6B513904770A676BB96856B51
0115| 113	D:\Codex\2026-10-23\task-5\cl978_keyan3_gate_cl436_formal_terminal\GATE_CL978_CL436_FORMAL_TERMINAL.md:9–11、33
0116| 114	SHA256  FF60744E43D2838FE1EE7031E36F0AB78F5069465FBEFB20F0A45866B8E9A69F
0117| 115	2026-12-11｜CL999H、CL1009｜H3。AutoBot nuPlan 留出集，位移分组。V′ 三系统均值 +1.258 mm，零在日级带外、聚类带内（情形②）。V″ 三系统均值 +0.374 mm，零在两条带内。两项方向未定。推断：待定。分组依据是位移，不能据此把超额收益归于离散模态切换。
0118| 116	D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md:55–57
0119| 117	SHA256  F21C2C8A0CBA7A06B8DE57DFD7C4E2027C9AD9C98BF40F7E1B8334F06F31C048
0120| 118	H4 事后空间大小不代表决策时可兑现价值（论文核心观点之一）
0121| 119	表述：hindsight headroom 的大小不能作为决策时可兑现价值的指标；须配安慰剂真值与同信息修正基线才能解读。
0122| 120	来源：研究的总问题；CL240 起成为机制部分的主线；用户 22:44 认可 H̄_nat 作为第二个例子。
0123| 121	证据：已核 CL240：用同速度层、别的天、匹配大小的别的窗口的误差，仍得到 H̄ 的 78%（ρ 0.776）；反号 71%，旋转 90° 17%；与真实未来相关的部分约 14.3 [10.3, 18.3] mm。已核 CL247：原生 6 模态的事后上界在可替换窗口上为 165.9，是换对象 H̄（63.9）的 2.6 倍，同先验下兑现约 2.5%（带含 0），换对象约 14%。已核 CL245：去掉可预测偏差后 H̄_c ÷ H̄ = 1.004，事后空间与可修正的偏差几乎正交。注意：供体安慰剂与本窗共享速度层偏差，14.3 mm 不是干净的零参照（Fable 指出，审查方采纳）。
0124| 122	外部意见：Fable 第 12 轮认为“78% 不特定于真实未来”是方法论贡献，配合安慰剂与匹配修正基线应成为必做对照；Codex 第 13 轮同意“空间大的兑现少”是有效反例，但不是两种动作集内在优劣的受控估计，比较须用同一批窗口（审查方据此把“三倍”改为 2.6 倍）。
0125| 123	状态：部分支持（仅 nuPlan dev、AutoBot）。
0126| 124	下一步检验：H̄_nat 的安慰剂真值；WOMD 上的事先预测与一次检验（写进补充说明 04，约 11-20 前冻结）；第二架构。
0127| 125	CL253 的 D 部分（11-18，已核）：原生 6 模态的事后上界 H̄_nat = 194.4，供体安慰剂下仍得到 160.5，比值 0.826（可替换窗口 0.830；三颗种子 0.831、0.834、0.812）；反号 0.767；旋转 0.073。对照换对象：0.776、0.710、0.173。按预写读法（ρ_nat ≥ 0.5），原生模态的事后上界同样主要不特定于真实未来，H4 在第二种动作集上重复出现；审查方事先的预测区间 0.6–0.9 命中。旋转只剩 7%，说明原生模态之间的差别几乎都沿同一条轴。供体与 CL240 相同这一点由逐位核对证明。状态：部分支持 → 两个动作集上都成立（仍限 nuPlan dev、AutoBot）。
0128| 126	结果回写｜H4
0129| 127	2026-12-06 12:58｜CL989、CL990｜H4。AutoBot WOMD，5858 个场景。按换对象、原生模态次序，供体比值的种子平均为 0.7910525603484325、0.7932984798252188（台账写作 0.791、0.793），反号为 0.6934737972045092、0.773821889033746（台账写作 0.693、0.774），旋转为 0.13846031869738645、0.06363069472270162（台账写作 0.138、0.064）。推断：支持。两种动作集换用供体后均保留较大的事后空间。该比值本身不能给出决策时收益的上界。
0130| 128	D:\Codex\2026-10-23\task-5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json:3–40、43–80、82–119、121–158、160–198、200–237
0131| 129	SHA256  1BFB444A3B80B1D681B25C92F3B6F597ABDA45C4036E662448BBFD027277DDC6
0132| 130	D:\Codex\2026-10-23\task-5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md:15、25、32
0133| 131	SHA256  6BA417DF52DC97CBFCBCB28E039FA274FFCB6FA6B513904770A676BB96856B51
0134| 132	2026-12-08｜CL1001｜H4。Wayformer nuPlan dev，探索性、未登记，日等权。换位供体比逐系统 0.706 / 0.754 / 0.675，三颗比值均值 0.7116127036254664（台账写作 0.712），均值之比 0.7085632791081763（台账写作 0.709），平均差 15.665778816467629 mm（台账写作 15.666）。删除供体比逐系统 0.706 / 0.761 / 0.672，三颗比值均值 0.7130700539763208（台账写作 0.713），均值之比 0.710085334699094（台账写作 0.710），平均差 10.465105053984 mm（台账写作 10.465）。推断：支持。第二个架构也出现供体下保留较大事后空间的现象。比值无区间，不能据此排列架构或估计可兑现份额。
0135| 133	D:\Codex\2026-10-23\task-5\cl1001_wayformer_s07_s08_f3_scoring_prep\DELIVERY_CL1001_SUPP02_FDE_r2.md:9–12、55、57
0136| 134	SHA256  FE82A27C10E96D7AD8557035188B50ED551514E48A93CB3023AE37D02E069735
0137| 135	D:\Codex\2026-10-23\task-5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\dev_reads_01\real\PLACEBO_COMBINED_01.json:3–21、64–82
0138| 136	SHA256  2069AE4902FD86DE155F7D7E34475371EF1C3C105EBFD7468328400A0E1FD0F7
0139| 137	2026-12-11 11:54｜CL1006｜H4。探索性合成例子，每行 20,000 个场景，64 个单次替换。θ=1.0、σ=0.25 时 H 为 0.2770，ρ 为 0.934（台账写作 0.93），U_select 为 0.0741（台账写作 0.074），U_over_H 为 0.268（台账写作 27%）。θ=0.0 时，σ=0.25、0.10、1.00 对应的 ρ 分别为 1.006、0.994、1.004。台账概述为 1.00，未指定 σ。推断：支持。该构造中 (1 − ρ)·H 不能作为可兑现收益上界。此例只说明解释边界。
0140| 138	D:\Codex\2026-10-23\task-5\cl1006_synthetic_dleg_example\RESULTS_SYNTHETIC_V0_20261211.txt:12–14、18、22–24
0141| 139	SHA256  6200B961C59AD151978BFA5C9B9B0D5A3789CCFE299B4914FF4321E190FF7E30
0142| 140	2026-12-11｜CL999H、CL1009｜H4。AutoBot nuPlan 留出集，描述性补充分析。供体比值 H̄′/H̄ 三系统点值，换对象动作集 0.771，原生 6 模态 0.840。补充文件三系统行的 56 个端点为逐系统端点的算术平均，只引点值。推断：支持。供体下仍保留较大事后空间。两个比值均不能代替策略收益。
0143| 141	D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md:62–63
0144| 142	SHA256  F21C2C8A0CBA7A06B8DE57DFD7C4E2027C9AD9C98BF40F7E1B8334F06F31C048
0145| 143	2026-12-11 18:16｜CL1005、CL1016｜H4。AutoBot nuPlan dev，多对象探索性补充。k 为 2、3、5 时，H_k ÷ H_1 依次为 1.109、1.162、1.202（台账写作 1.11–1.20）。k 为 1、2、3、5 时，H′_k ÷ H_k 依次为 0.776、0.785、0.794、0.807（台账写作 0.78→0.81）。推断：支持。扩大替换集合后事后空间增加，供体比值仍高，决策时的增量见 H10。
0146| 144	D:\Codex\2026-10-23\task-5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md:71–76
0147| 145	SHA256  1F5297C60E7D39CDF4070401078D9E9E4EBA056D5900B48C8004E98D0B0DFAA5
0148| 146	D:\Codex\2026-10-23\task-5\cl1016_cl1005_dev_gate_and_ndp08_placement\GATE_CL1016_CL1005_DEV_AND_NDP08.md:26、31
0149| 147	SHA256  C4FB617332FC8C35A346AD41B247185E216EF1F793549E20C6D990629D62DD0E
0150| 148	2026-12-05｜CL966｜H4 方差诊断。nuPlan dev，D2 描述性方差比。mean3 按 θ1、θ2、θ3、θ4 顺序列出。
0151| 149	DE_veh 为 0.9655436851207886、0.9182444997001864、1.1335179054047306、1.1942990069086998（台账范围写作 0.918–1.194）。DE_date 为 1.0279211035681828、1.0515080409348245、0.8097310240927845、0.8205164154021723（台账范围写作 0.810–1.052）。推断：待定。该诊断描述开发集重抽方案下的方差，不能直接外推到留出集。
0152| 150	D:\Codex\2026-10-23\task-5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\s2\f1_summary.csv:1、14–17
0153| 151	SHA256  4539F427F11ED36C229D5351923CC050C7676608D985056E1CEF8DF6D264A24A
0154| 152	D:\Codex\2026-10-23\task-5\cl966_heldout7b_d2_dev_dependence\exec\REPORT_CL966_SEGMENT_B.md:9–12
0155| 153	SHA256  E7B3213F1DD71F186D4D4BE21ED58586B88A0C0E2847263127B081106D9336B5
0156| 154	D:\Codex\2026-10-23\task-5\cl966_heldout7b_d2_dev_dependence\GATE_CL966_SEGMENT_B.md:35、40
0157| 155	SHA256  002EB319863A25EB8F4C40CAB02FAFE4479E3410BD16F7DB6C2E48AFD72FF5E3
0158| 156	2026-12-06 12:58｜CL989、CL990｜H4 对照。AutoBot WOMD 噪声对照。0.1 m 重测为第 3 支，各 checkpoint 自己的赢家保住至少 80% 的归一化超额。搜索为“低”，最多得到平均 H 的五分之一。两项均以名义 98.75% 界、场景独立为条件。推断：待定。该幅度下随机平移搜索能取得的事后空间有限，重测只反映原赢家在扰动下的稳定性。
0159| 157	D:\Codex\2026-10-23\task-5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md:26
0160| 158	SHA256  6BA417DF52DC97CBFCBCB28E039FA274FFCB6FA6B513904770A676BB96856B51
0161| 159	2026-12-11 11:54｜CL989｜H4 对照。AutoBot WOMD，3 m 平移搜索，三颗均值按 N1、N1b 排列。ρ 为 1.194484014915549、1.626493466369654（台账写作 1.1945、1.6265），signed_gain 为 -5.2309630164566565、-72.80197748574663 mm（台账写作 −5.231、−72.802 mm）。推断：支持。两项搜索的 ρ 均大于 1，带符号收益均为负。不能由事后空间大推出有正收益，也不能把 0.1 m 的“低”外推到 3 m。
0162| 160	D:\Codex\2026-10-23\task-5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json:1805–1810、1877–1882
0163| 161	SHA256  1BFB444A3B80B1D681B25C92F3B6F597ABDA45C4036E662448BBFD027277DDC6
0164| 162	2026-12-11 14:11｜CL999H、CL1009｜H4。AutoBot nuPlan 7b 旧策略族（P_del、G_direct），单位 mm。θ1–θ4 三系统均值 −0.271、−0.236、−0.095、−0.134，零在两条带内，Δ 在两条带上方。第二系统 P_del 未出手，θ1、θ2 均为 0，日级带不可用，聚类带回退 [0,0]。推断：支持。与本节同一留出集的事后空间并看，旧策略族的四个点值接近零，未见可分辨的收益。结论限于该策略族。
0165| 163	D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md:38–39
0166| 164	SHA256  F21C2C8A0CBA7A06B8DE57DFD7C4E2027C9AD9C98BF40F7E1B8334F06F31C048
0167| 165	2026-12-13 13:23｜CL1085、CL1088｜H4。Wayformer nuPlan 开发集 D2-B 正式读取。按 θ1、θ2、θ3、θ4 顺序，三系统均值为 0.010984770769074892、0.01391243126077501、0.14436918434041485、0.2096650913850314 mm（台账写作 0.011、0.014、0.144、0.210 mm）。SE_day 为 0.6467378163431389、0.5861639341127115、0.17738661348727053、0.18996633114615266 mm（台账写作约 0.65、0.59、0.18、0.19 mm）。
0168| 166	P7 对账 16/16，最大绝对差 0.0 mm。两边使用同一套报告代码，另写汇总的 12 个单系统点中 7 个与报告值相差 1e-17 到 2.3e-16。推断：待定。第二架构、只有开发集，未按登记口径做等价判读。四个点值均小于 Δ_WF 2.488 mm，不能据此判定等价。
0169| 167	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\f1_summary.csv:1、14–17
0170| 168	SHA256  6B45A50E1E30DA0ED7ADEABA76F34F61AF09791D7390D894B22E864121082BFD
0171| 169	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\REPORT_CL1085_WF_D2B_FORMAL_r3.md:20–43
0172| 170	SHA256  2D4EF88C947F023FCA916C325DB787DD02FB173EECE44BE0A16A6EB59A76AB9A
0173| 171	D:\Codex\2026-10-23\task-5\cl1088_gate_cl1085_wf_d2b_formal_return\GATE_CL1088_CL1085_WF_D2B_FORMAL_RETURN_r2.md:32–39、62–65
0174| 172	SHA256  861B091D9B14BEE443084F8E6086897B6270AD7CB9DAA9716C13CAF6A5FC5847
0175| 173	2026-12-04 15:34、16:05｜CL152、CL167、CL182｜H4 描述。AutoBot nuPlan 开发集，三种误差下的事后上界 H̄。每颗种子 2,915 个窗口、40 天，日等权。以下依次为 Top-1 ADE、概率加权 ADE、minADE@6 的点值及名义 98.75% 重抽带，单位 mm。
0176| 174	CL152（20261007）｜63.994 [54.142, 73.846]、49.755 [43.222, 56.289]、26.532 [22.681, 30.383]。
0177| 175	D:\Codex\2026-10-23\task-5\cl152_seed2_oracle_descriptives\REPORT_CL152.md:26–27、36–38、103–107
0178| 176	SHA256  DAFD75A5535648BE0EB5F9871FFB3FBB3D3C6E927DE3E6DB7ADD677FD2CEEEBD
0179| 177	CL167（20261008）｜70.349 [61.122, 79.576]、54.029 [47.651, 60.407]、25.949 [23.003, 28.894]。
0180| 178	D:\Codex\2026-10-23\task-5\cl167_seed3_scoring_and_descriptives\REPORT_CL167.md:98–102、110–112、177–181
0181| 179	SHA256  206EF91B27DDB77FC5112517101221CEDCF5990B01CF0A4B4FDE56496B928E35
0182| 180	CL182（20261006）｜57.35374316482015 [49.69041667187625, 65.01706965776407]（台账点值写作 57.354）、45.14297299856205 [39.53141180991006, 50.75453418721404]（台账写作 45.143 [39.531, 50.755]）、24.53865844746399 [21.585624985173805, 27.491691909754177]（台账写作 24.539 [21.586, 27.492]）。
0183| 181	D:\Codex\2026-10-23\task-5\cl182_seed1_scoring_store_b6\REPORT_CL182.md:104–110、177、182
0184| 182	SHA256  9284754F3B6C3E3D210FD8224CE70E2701B0B709E143A8C8EDCB313F71744B79
0185| 183	推断：待定。三种误差下的上界只描述事后空间大小。这里没有测量决策时的增量，不归入 H1。
0186| 184	2026-12-08 13:13、13:23｜CL1001｜H4 描述。第二架构 Wayformer，nuPlan 开发集。FDE 为探索性、未登记。以下为三颗种子的日等权均值，按 Top-1 FDE@3.0s、minFDE6@3.0s、Top-1 ADE 排列，单位 mm。FDE 取第 30 帧。
0187| 185	S0 原生误差为 670.100、238.546、248.820。按本窗真值 ADE 增益选择最佳替换，无正增益则弃权。选择后误差为 525.559、213.723、195.066，相对 S0 的差值为 -144.541、-24.823、-53.754。S0 和事后选择均为每颗 2915 窗。
0188| 186	分别在有相应动作的窗口内取动作平均，删除组每颗 2912 窗，相对 S0 的差值为 3.395、0.935、0.981。替换组每颗 1915 窗，相对 S0 的差值为 3.472、0.406、1.014。各组差值按原表对应窗口列出。
0189| 187	原生 Top-1 ADE 在锁定报告中的三颗均值为 248.81979157507843 mm，Δ_WF 为 2.4881979157507845 mm（台账写作 2.488 mm）。
0190| 188	推断：待定。这里描述按 ADE 事后选择时的误差变化。两项 FDE 差值说明所选动作在终点上也更近，不能作为直接按 FDE 选择的最优值，也不能据此判断决策时能兑现多少收益。
0191| 189	D:\Codex\2026-10-23\task-5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\dev_reads_01\real\FDE_TABLES_01.md:1–22
0192| 190	SHA256  D77D8CFFF556945608A93DD8A5249AA8982BC80CF70FB167B7ED08E8125F7384
0193| 191	D:\Codex\2026-10-23\task-5\cl1001_wayformer_s07_s08_f3_scoring_prep\DELIVERY_CL1001_SUPP02_FDE_r2.md:63–77
0194| 192	SHA256  FE82A27C10E96D7AD8557035188B50ED551514E48A93CB3023AE37D02E069735
0195| 193	D:\Codex\2026-10-23\task-5\cl1001_wayformer_s07_s08_f3_scoring_prep\DELIVERY_CL1001_DELTA_WF_LOCK_r3.md:9–10
0196| 194	SHA256  F308C6365E7BB822EBA09FA673DE367A6DE80775C03D6E5AB63BB64C284581CB
0197| 195	H5 速度层偏差的来源
0198| 196	表述：Top-1 预测有沿行驶方向、随速度分层的系统偏差（静止落后、高速超前）。待判别：模型性质、train→dev 分布偏移、流程问题（时间对齐、重采样）。
0199| 197	来源：CL243 的先验曲线（3 s 处 ≥ 5 m/s 层 +477 mm、静止层 −255 mm，种子 1）；Fable 第 12 轮提出流程假说（477 mm ≈ 10 m/s × 一帧 50 ms）。
0200| 198	证据：已核 CL247：常速度外推有同号、同量级偏差（3 s：静止 −0.27 对 Top-1 −0.24 m，高速 +0.43 对 +0.43 m）；高速层在三个初始加速度档都留下约 +0.4–0.5 m；形状上高速层线性（约等于速度超出 1.4%），静止层二次且中位数约 0；不是常数时间偏移（隐含约 20 ms）；90–92.5% 的天、五个城市同号。加权均值解码不减偏差（U −14.1），“只取 Top-1 造成偏差”不成立。推断：dev 的未来本身偏离“保持现状”，模型学到了加速度信息但每档都留下同样的超前。
0201| 199	外部意见：Fable 第 12 轮：模型性质 55%、流程或样本 20%（审查方据 CL247 认为流程那 20% 可大幅下调）。
0202| 200	状态：流程解释基本排除；“模型性质 vs 分布偏移”未检验。
0203| 201	下一步检验：训练集窗口上做同一剖面（139 上有训练 H5 与同 SHA 代码，三颗 checkpoint 不在，需拷过去；派发前先核实那批 H5 的身份）。训练集也有 → 模型性质；只在 dev → 分布偏移。
0204| 202	第 14 轮（11-18 00:46）：Codex：模型 Top-1 性质 65%、分布偏移 20%、此类预测在此类数据上的共同后果 15%。Fable 按层分：静止层 0.80 归于“数据偏斜遇上取众数的 Top-1”，高速层 0.42 模型特有、0.30 数据偏斜、0.28 偏移；合计 0.40 / 0.35 / 0.25。Fable 的两条依据：静止层中位数约 0、均值为二次曲线，是“少数车起步”的尾部，不是位置偏移，中位数修正拿不到；Top-1 各层均值与常速度外推相差在 0.03 m 内，却不随 a0 变化。已核（CL247 表 A7）：高速层中位数曲线斜率 0.110 m/s（均值 0.127），即高速层中位数误差也为正；静止层中位数约 0。审查方的推断（未检验，记为 H9）：Fable 说“中位数非零就不是偏斜”不严密；未来位移分布若左偏（刹车尾部），众数 > 中位数 > 均值，取众数的 Top-1 在中位数意义下也超前。两边一致的判别测量：训练集上的同一张表（Top-1、加权均值、常速度外推各自的均值与中位数，按速度与 a0 匹配）。审查方补充：常速度外推的剖面不需要模型，只需训练集轨迹，可最先做。
0205| 203	CL254（11-18 11:19，已核）：三条预写读法的结果。① 位移分布未见偏移：高速层 u_x(30) 均值，训练集 −0.507 m，DEV-pass 三级均值 −0.433 [−0.699, −0.168]，窗口等权 −0.495；中速层同样在带内。② 偏差在训练集上存在：高速层 Top-1 的 e_x(30) 均值，训练集 +0.407 m，DEV-pass +0.433 m，比值 0.94（三颗种子 0.96、0.91、0.96）；训练集与 dev 的 ADE 之比 A = 0.93，模型没有记住训练样本，这个比值可以直接读。③ H9 见该节。结论：“分布偏移”被排除；高速层的偏差是模型在训练分布上就有的性质。外部预测（训练集上达到一半以上）：Codex 0.80、Fable 0.68、审查方 0.75，都对。静止层：训练集与 DEV-pass 的偏差几乎相同（−1.47 对 −1.42 m），模型对“停着但随后起步”的车预测不动；DEV-exempt 的车确实不动，模型在那里是对的。状态：流程解释与分布偏移都已排除；剩下的是数据偏斜与模型特有成分的比例（H9）。
0206| 204	H6 决策时可兑现的收益主要是速度层偏差修正
0207| 205	表述：S-PI 的决策时收益主要是按速度条件修正 ego 偏差，经“换对象”这个笨拙的执行器实现。
0208| 206	来源：审查方读 CL244 时提出（推断），用户 16:30 表示保持质疑；Fable 第 12 轮独立给出同一主解释。
0209| 207	证据：已核 CL244：中位数修正 13.7 高于 S-PI 9.8。已核 CL247：同一中位数先验下 S-PI − C-med −4.76 [−9.45, −0.07]；不分层的全局先验收益约 0（偏差是速度层特有的）；负对照用于修正 −58.6 / −42.6。反向证据：已核 CL245：修正之后选择仍有 +1.0~+1.3（来自窗口级特征，不来自速度层）。
0210| 208	外部意见：Fable 第 12 轮主解释（55% + 20%），预测修正后增量 < 1.5 mm，与实测一致。
0211| 209	状态：主体支持，但不是全部；剩余增量可检出、小于 Δ。审查方 19:3x 更正：此前说“原命题严格形式被推翻”过头，CL245 只否定了“决策时价值只是速度层修正”与“线性全窗修正能追平选择”。
0212| 210	下一步检验：随 H1、H2 的结果更新。
0213| 211	CL248 之后（11-18）：不变。
0214| 212	第 14 轮（11-18 00:46）：Fable 指出 S-PI-med − C-med = −4.76 的带上端是 −0.07，均值先验下差距只有 −3.91；名义 98.75% 带是按 4 个比较定的，材料包里有 30 多个比较，两个贴边的带（−0.07、+0.11）不应当作已确立。审查方采纳：“修正优于选择”降为“修正不劣于选择，点估计高约 4–5 mm”。Fable 另指出静止层的中位数约 0，所以 C-med 的收益不来自静止层（推断，待按层分解核实）。
0215| 213	CL253 之后（11-18）：本假设被削弱。修复调参后，选择用窗口级特征的方向先验在 C-med 之上再拿 +7.62 [4.74, 10.50]（H10），不再是“修正之后只剩 1 mm 左右”。此前的 +1.04 / +1.30（CL245）与 +0.05（CL248）是调参设计压低的结果。现在的表述应为：dev 上总收益约 21.3 mm 中，速度层偏差修正占 13.7，窗口级方向信息经选择兑现的部分占 7.6。
0216| 214	结果回写｜H6
0217| 215	2026-12-11｜CL999H、CL1009｜H6。AutoBot nuPlan 留出集，O11 对原生 S0 的总收益，只报点值，mm。C-med − S0 为 +14.264，N6 − S0 为 +16.794，S − S0 为 +20.588。推断：支持。校准已取得总收益的大半，N6 和 S 仍有后续增量。总量分解不能单独确定速度层偏差的成因。
0218| 216	D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md:41–45
0219| 217	SHA256  F21C2C8A0CBA7A06B8DE57DFD7C4E2027C9AD9C98BF40F7E1B8334F06F31C048
0220| 218	2026-12-06、2026-12-11｜CL989、CL990、CL999H、CL1009｜H6 反向证据。AutoBot WOMD 上，方向修正超出评估折校准的收益 W4（N6 − C-eval）为 15.406134165012304 mm（台账写作 15.406 mm），训练集校准本身的收益 W3（C-train − S0）为 6.82134158816824 mm（台账写作 6.821 mm）。AutoBot nuPlan 留出集上，S − S0 为 +20.588 mm，其中 C-med − S0 为 +14.264 mm。
0221| 219	推断：削弱。按上述点值的量级，WOMD 上校准不再占大头，nuPlan 留出集上则相反。W4 用 C-eval 作参照，W3 比较 C-train 与 S0。两处校准参照不完全相同，不能将 W4 与 W3 相加来计算校准占比。
0222| 220	D:\Codex\2026-10-23\task-5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json:557–571、573–587
0223| 221	SHA256  1BFB444A3B80B1D681B25C92F3B6F597ABDA45C4036E662448BBFD027277DDC6
0224| 222	D:\Codex\2026-10-23\task-5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md:19、22
0225| 223	SHA256  6BA417DF52DC97CBFCBCB28E039FA274FFCB6FA6B513904770A676BB96856B51
0226| 224	D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md:41–43
0227| 225	SHA256  F21C2C8A0CBA7A06B8DE57DFD7C4E2027C9AD9C98BF40F7E1B8334F06F31C048
0228| 226	H7 S0 原生模态信号 + 设门槛的修正（一次前向）
0229| 227	表述：S0 一次前向给出的 6 个模态（加权均值与 Top-1 之差、模态离散度、Top-1 概率、熵）能识别少数“Top-1 很可能错得多”的窗口；只在这些窗口上做修正，可在 C-med 之上再拿到约 Δ 量级的收益，不需要任何换对象的前向。
0230| 228	来源：CL248 的 CG(F1) 结果（11-18 00:12）；与 H3 第 (i) 部分、审查方“概率差距作门槛”的推论同向。属事后发现。
0231| 229	证据：报告 CL248：CG(F1) 16.75，对 C-med +3.10 [−0.92, 7.11]，出手率 4.7%，每折 λ* 约 0.7–1.0、门槛约 136–420 mm；三颗种子 +1.6、+4.0、+3.7。CG(F2)、CG(F3) 不更高（+2.91、+2.35）。不利之处：带含 0；收益集中在不到 5% 的窗口，重尾，名义带可能偏窄；α 在网格上端，调参未到位；事后发现。
0232| 230	外部意见：尚无。Codex 第 13 轮曾认为概率差距与无符号的模态分歧只表示敏感、不给方向（F1 里含有带符号的“加权均值减 Top-1”，方向由它与残差先验给出，待核）。
0233| 231	状态：未检验（事后线索，带含 0）。
0234| 232	下一步检验：先读代码与逐窗输出，确认 CG(F1) 的修正方向主要来自哪个特征、是否等价于“向另一个原生模态靠拢”；与 H3 的四项检验合并成一个任务，读法事先写定；作为第二轮的候选（一次前向），冻结后在 confirmation 上检验一次，不在 dev 上反复调。
0235| 233	补充 02 的集中度（11-18 00:24，事后追加，报告 28d657ba…）：CG(F1) 改动输出的窗口为 106 / 129 / 176 个，分布在 31 / 35 / 36 天；正贡献最大的 5 天占 0.55 / 0.52 / 0.50；去掉最大的 1 天后增量为 1.05 / 2.64 / 3.08，去掉最大的 3 天后为 0.22 / 1.60 / 2.15。种子 1 基本消失，种子 2、3 剩约一半。CG(F1) 减耦合版 CG(F0) 为 +2.38 [−1.63, 6.39]。结论：线索变弱，仍未检验；重尾与少数几天主导是首要风险。第 14 轮材料包（cl252，7123c632…）已把这些事实交给 Fable 与 Codex，不含审查方的解读。
0236| 234	第 14 轮（11-18 00:46）：Codex 预计 +3.10 中约 2.0 mm 为真，Fable 约 1.5 mm（80% 区间 0–3.2，> 0 的概率 0.85，留出集上 ≥ Δ 的概率 0.2）。最可能的假象：Codex 说少数几天上大修正与残差方向的偶然对齐，Fable 说重尾求和（约 137 个窗口各移动 ≥ 200 mm）。使其为真的机制：Fable 说 argmax 不是 ADE 下的最优动作（最好的模态在 64% 的窗口不是 Top-1；模态分歧大且 Top-1 概率低时向混合均值靠拢是对的，全窗这样做则 −14.1）；Codex 说原生模态分歧在少见状态下给出 Top-1 的条件误差方向。各提一项测量：Codex 的固定门槛跨天供体超额 D = G(p, r) − E_π G(p, r_π)（保留修正幅度与大误差机会，打断逐窗对齐）；Fable 的门槛扫描（100–450 mm，λ 固定为 1，不调参，记录每个出手窗口的收益、胜率、跨种子的窗口重合）以及不拟合的变体（按 |混合均值 − Top-1| 设门槛，按固定比例混合）。审查方判断（推断）：两项测量回答不同的问题（对齐是否逐窗特有；结论是否依赖所选门槛），都做；不拟合的变体价值最高，它不经过岭回归，直接检验本假设，也是第二轮一次前向臂的候选。读法须事先写定。两边对“一次前向原生模态方法在留出集上比 C-med 多 ≥ Δ”的概率：Codex 35%，Fable 20%。
0237| 235	CL253（11-18 10:26，报告 45a7877d…，已核）：E_H7（不拟合的混合，全部窗口、q = 0.05、β = 0.5）= +2.68 [−0.61, 5.97]，状态戊（不确定）；三颗种子 +2.13、+4.00、+1.90。邻格（描述）：β = 0.25 为 +1.72 [0.05, 3.38]；q ≥ 0.10 转负。A1 四项满足三项，按预写读法为“经受住了不调参的检验”：分数箱收益与箱序号 Spearman 0.905（低分箱为负，约 −30 到 −47；高分箱为正，+38 到 +177），8 个 τ 中 6 / 7 / 7 个增量为正，τ = 200 的 Jaccard 平均 0.467；未满足的一项是 τ = 200 的胜率 50.3%（门槛 60%；τ ≥ 350 时为 61–65%）。A2：三组的供体超额带下端都 > 0（+5.35 [2.49, 8.21]、+6.60 [3.19, 10.01]、+5.70 [2.38, 9.02]），安慰剂增量为负（−2.25、−3.79、−1.70），即同一个修正用在同层、同残差量级的别的窗口上是亏的，用在自己窗口上是赚的：方向是逐窗特有的。审查方判断（推断）：逐窗对齐是真的，Codex 说的“少数几天偶然对齐”可能性下降；但对 C-med 的净增量仍在 2.5–3 mm、带含 0，没有确立 ≥ Δ；胜率只有一半左右，收益靠赢的幅度大于输的幅度。修复调参后的 CG(F1) 为 +2.52 [−0.58, 5.61]。状态：线索加强，仍未确立。C2 的描述结果：把换对象的敏感度或翻转比例并入门槛，q = 0.05 时更差（E4 = −2.24 [−4.41, −0.07]，E5 = −1.48）。
0238| 236	H8 C-med 是模型自带偏差的修正，还是目标域再校准
0239| 237	表述：C-med 的偏差表与 S-PI 的先验都在 dev 的其他天上拟合，不在训练集上拟合。若偏差在训练集上不存在，C-med 需要目标域带标签数据，应表述为目标域再校准；若训练集上同样存在，偏差表可由训练集得到，修正不需要任何目标域标签。
0240| 238	来源：Fable 第 14 轮“先核对的数字”第 7 条与第 6 节（11-18 00:46）；审查方采纳，认为这是目前对论文结论强度影响最大的未知量。
0241| 239	证据：已核：C-med 与 S-PI 用的是同一来源的先验（dev 折），所以两者之间的比较仍然公平；受影响的是两者的绝对收益如何表述。尚无直接证据。
0242| 240	外部意见：Fable：最能改变论文结论强度的结果是“偏差表在训练集上拟合时 C-med 在留出天上的收益”；若低于约 7 mm，应改称目标域再校准。偏差在训练集上达到 dev 一半以上的概率：Codex 80%，Fable 0.68（静止层 0.88，高速层 0.65）。
0243| 241	状态：未检验。
0244| 242	下一步检验：与 H5 合并为 139 上的一个任务：训练集窗口上三颗种子的小规模推理，得到训练集偏差表；用它修正 dev，报告收益及其与 dev 折拟合版本的配对差。读法事先写定。派发前先核实 139 上那批 H5 的身份，先读被绑定的脚本。
0245| 243	CL254（11-18 11:19，报告 734ed6da…，38 / 38 个交付文件 SHA 已核）：终点 E_T = −18.34 [−26.03, −10.66]，按预写读法为乙。规格要求的 6 格分解给出了原因：负值全部来自“静止 × 豁免”一格（−32.75；dev 折拟合版本在这一格为 −0.42）；在通过过滤的 2,132 个窗口上，训练集拟合的表拿到 14.48，dev 折拟合的表拿到 14.12（高速 11.00 对 10.65，中速 3.02 对 2.84，静止 0.46 对 0.63）。原因（已核数据，解释为推断）：训练集的静止层（4,585 条）都是随后会起步的 ego，3 s 时平均比常速度外推多走 1.68 m（中位数 0.79），模型在这些窗口上平均落后 1.47 m；dev 静止层的 966 个窗口里 781 个是豁免进来的、确实不动的 ego。训练集的静止层表把预测往前推，用在不动的窗口上就是错的。这是训练集过滤规则造成的总体不同，不是偏差在两边不一样。算术推论（事后，由 6 格表相加，无带）：训练集的表只用在 v0 ≥ 0.5 m/s 的窗口、静止层不修正，得 3.02 − 0.07 + 11.00 = 13.95，不低于 dev 折拟合的 13.66。状态：终点为乙；分解表明在与训练集同类的窗口上 C-med 不依赖 dev 标签，静止层例外。论文写法（待用户确认）：偏差表可由训练集得到并用于运动中的窗口；静止层因训练集不含此类窗口而不修正。这个变体须作为事先写定的臂写进第二轮登记 v0.2 与 WOMD 补充说明 04，在留出集上确认。审查方事先给 E_T 过线的概率是 0.55，按终点算错了；规格里有一句“TR 里没有几乎不动的 ego”写得不准（过滤按整段累计位移，不按 v0）。
0246| 244	结果回写｜H8
0247| 245	2026-12-06 12:58｜CL989、CL990｜H8。AutoBot WOMD，W3（C-train − S0）为 6.82134158816824 [5.554123307432838, 8.110168896520054] mm（台账写作 6.821 [5.554, 8.111]），甲。推断：支持。训练集校准在该评估样本上有正收益。该对比未检验 C-train 与 C-eval 是否等效。
0248| 246	D:\Codex\2026-10-23\task-5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json:557–571
0249| 247	SHA256  1BFB444A3B80B1D681B25C92F3B6F597ABDA45C4036E662448BBFD027277DDC6
0250| 248	D:\Codex\2026-10-23\task-5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md:15、22
0251| 249	SHA256  6BA417DF52DC97CBFCBCB28E039FA274FFCB6FA6B513904770A676BB96856B51
0252| 250	2026-12-18 20:07｜CL1328（WF-MAIN-CL1313-a01）｜H8。Wayformer WOMD 正式首读，三颗种子均过门，各 5858 个场景，同场景等权合并，95% 场景配对带，mm。W3（C-train − S0）为 2.5642332917076365 [1.861530400597686, 3.2577660377865527]（台账写作 2.564 [1.861, 3.258]），乙。B（C-eval − S0）为 2.0878490591171226 [1.3682861546827616, 2.8080907935362447]（台账写作 2.088 [1.368, 2.809]），描述量。B − W3 为 −0.47638423259051416 [−0.8249881928693943, −0.13553120196486973]（台账写作 −0.476 [−0.825, −0.135]），带上端为负。
0253| 251	推断：支持。训练集校准在该评估样本上有正收益；本模型上折外评估侧校准的收益低于训练侧校准，差值的带不含零。W3 不能代替 B 进入相对原生的总收益（负责人 12 月 16 日口径）。
0254| 252	D:\Codex\2026-10-23\task-5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt:3
0255| 253	SHA256  75DEDA6498D5C7D62C7941F14B6A9633F0481AED856E5ADC1E4E5B51BAB86964
0256| 254	D:\Codex\2026-10-23\task-5\cl_mainline_next_after1328_20261218\WAYFORMER_WOMD_FIRST_READ.md:16–18、25
0257| 255	SHA256  5F42B7040C21F25BC80D2D760C801EABD0B330F185C0B79B3F25084A6D3D8761
0258| 256	D:\Codex\2026-10-23\task-5\cl1308_keyan10\OWNER_CL1308.txt
0259| 257	SHA256  AE0AA51DD8AC06502A26AA8DF6302DC400C6F911C236D065B699E79657AEE394
0260| 258	D:\Codex\2026-10-23\task-5\cl_mainline_next_after1328_20261218\CLOSE241.txt
0261| 259	SHA256  E691D472AF469BEB7E97D1032D869298A5A228003F1DFF3CEBE5A1FACFBC590F
0262| 260	2026-12-18｜CL1324｜H8。AutoBot WOMD，取自 CL989 读数的整理表，95% 带，mm。B（C-eval − S0）为 6.535844386441481 [5.254416278272168, 7.820370691975001]（台账写作 6.536 [5.254, 7.821]），描述量。B − W3 为 −0.28549720172675824 [−1.035605396802562, 0.46978284865731496]（台账写作 −0.285 [−1.036, 0.470]），带含零。推断：无关。两种校准的收益在该样本上未分开。
0263| 261	D:\Codex\2026-10-23\task-5\cl1324_keyan10\AUTOBOT_MAIN.tsv:26–28
0264| 262	SHA256  748E54C6F6055651EA37B327BB23AAB696728BB72F7D14184796404AABE4E090
0265| 263	H9 取众数的 Top-1 遇上偏斜的未来分布（H5 的候选统一解释）
0266| 264	表述：速度层偏差是“取众数的预测”在偏斜的未来位移分布上的必然结果。静止层：分布是 0 处的质量加起步的右尾，众数 = 中位数 = 0，均值误差为负，中位数修正无效。高速层：分布连续且左偏（刹车尾部），众数 > 中位数 > 均值，Top-1 在均值与中位数意义下都超前，中位数修正有效。
0267| 265	来源：审查方读第 14 轮两份回答时提出（11-18，推断）；在 Fable 的“数据偏斜”解释上加了“偏斜也能造成非零中位数误差”这一步。
0268| 266	证据：相容的事实（已核 CL247）：常速度外推与 Top-1 的层均值几乎相同；静止层中位数约 0；高速层中位数斜率 0.110 m/s、均值 0.127 m/s；加权均值解码使高速层偏差减半但 ADE 变差。没有直接检验。
0269| 267	外部意见：尚无（Fable 的解释相近，但把高速层的非零中位数归于模型特有或偏移）。
0270| 268	状态：未检验。
0271| 269	下一步检验：只用轨迹、不用模型：训练集与 dev 上，按速度层给出真实未来沿行驶方向位移（减去常速度外推）的均值、中位数与众数估计。若高速层的“众数 − 中位数”与 Top-1 的中位数误差同号同量级，且训练集与 dev 一致，则本解释成立，H8 的答案随之是“模型自带，不需目标域标签”。若训练集的常速度外推没有这个偏差，则转向分布偏移。
0272| 270	CL254（11-18 11:19，报告 734ed6da…，已核）：按预写判据，高速层不成立，静止层相容。高速层（TR）：HSM −0.158、中位数 −0.285，s = 0.127 m；Top-1 的中位数误差 m = 0.324 m；s ÷ m = 0.39，低于 0.5 的门槛。即位移分布的偏斜只能解释高速层中位数偏差的约四成。审查方事先给的概率是 0.50；Fable 把高速层主要归于模型特有（0.42），比审查方的统一解释更接近结果。描述性观察（推断）：三颗种子的 m 为 0.412、0.393、0.167，种子 3 接近 s，另两颗高出约 0.27；偏斜像是一个下限，其余部分随训练种子变化，属模型特有。静止层（DEV-all，966 窗）：中位数与 HSM 都约 0，均值 +0.296，相容。状态：高速层被否定（作为全部解释），只是部分解释；静止层相容。
0273| 271	H10 方向先验 + 换对象作为有界执行器（选择的可兑现价值）
0274| 272	表述：用一次前向的特征（F0：S0 与 ctx）学到残差的方向，把它放大成先验交给选择（S-PI-c），选择在修正基线之上还能兑现 ≥ Δ 的收益，并且明显超过用同一信息做的设门槛修正。机制（推断）：先验幅度远大于动作偏移时，打分近似于“动作偏移在预测误差方向上的投影”，选择只用方向、不用幅度；动作幅度由换对象的菜单限定，而且都是模型自己会给出的轨迹，所以方向预测有噪声时不会像直接修正那样被幅度放大。信息来自一次前向，换对象的前向只作执行器。
0275| 273	来源：CL253 的 B 部分（11-18 10:26 交付）。这是规格 6.3 事先写定读法的描述量，不是终点；审查方事先写的预期是“量级远小于 Δ”，预期错了。与 11-17 12:07 用户同意的 R2-D（预测误差方向，再选最能抵消它的动作）是同一个想法；此前的 S-PI-L（CL244）、S-PI-c（CL245）、S(F0)（CL248）都被审查方的调参设计压低了。
0276| 274	证据：已核 CL253（报告 45a7877d…，SUMMARY 抽查一致）：修复调参下 S(F0) 总收益 21.28 [13.77, 28.79]，对 C-med +7.62 [4.74, 10.50]，三颗种子 +8.03 [5.15, 10.90]、+8.72 [5.78, 11.66]、+6.12 [1.71, 10.52]；S(F0) − CG(F0) = +5.92 [3.45, 8.38]（三颗种子带下端都 > 0）；相对 CL248 的 S(F0) 多 +7.57。每折选择：α 在 15 / 15 个折取 0.1（不收缩），λ 取 1.5–2.0，其中 8 / 15 个折取到网格上端 2.0；τ 多为约 2 mm，出手率 53%；出手窗口上预测 64.0、实现 14.5。加特征反而变差：S(F1) − S(F0) = −2.38 [−4.94, 0.18]，S(F3) − S(F1) = −2.12 [−4.26, 0.02]。每窗前向数中位数 435。
0277| 275	外部意见：两边事先都不看好。Fable 第 14 轮预测 CG 自己调参后 S − CG ≤ 0（与结果相反），并给“选对象的方法比最好的一次前向修正多 ≥ Δ”0.04；Codex 给 0.15，其“受约束的投影起正则作用”的机制与结果相容；审查方给 0.05。
0278| 276	状态：dev 上的强线索，未在留出集确认。限制：属 CL248 之后的事后设计；是描述量不是终点；λ 在 8 / 15 个折触到网格上端；带是名义的且本报告比较很多；尚未与“同信息、限幅的一次前向修正”比较，所以还不能说收益必须靠换对象。
0279| 277	下一步检验（读法事先写定）：(1) 同信息的一次前向对照：沿预测方向走固定步长的修正、把预测先投影到低维平滑基或原生模态张成的空间再修正，步长嵌套选；若它拿到 S(F0) 增量的大半，则价值在“限幅”而不在换对象。(2) λ 网格向上扩到纯方向极限。(3) 便宜动作集（约 59 次前向）能保留多少。(4) 通过后写入第二轮登记 v0.2，在留出集上确认一次。已写待发（11-18 10:4x）：CL259 规格 v1.0（8dee50cb…），四个同信息的一次前向对照 N1 定步长、N2 限幅、N3 投影到 {t, t²} 平滑基、N4 投影到原生模态差张成的空间；终点 K1–K4 = S(F0) − N_j；读法：四个全为甲 → 选择保有 ≥ Δ 的执行器价值，任一为丙或丁 → 收益可在一次前向内拿到；另有 S⁺（λ 扩到 10 与纯方向档）、S_dir、S⁺_cheap。审查方事先的预测：全甲 0.35，有丙或丁 0.35，其余 0.30。Codex 复审派发 CL260（b476286c…）；第 15 轮材料包 cl261（93ab8406…，不含审查方的解读，第 4 问让对方自己提最公平的一次前向对照）；第 27 次推送已完成（提交 a50643bd…，10:43:26）。第 15 轮（11-18 10:53，Codex ae71b995…、Fable 23578d3f…，均已读原文）：两边的机制一致，也与审查方的推断一致：r̂ 在大多数窗口上只给出可用的方向，给不出可用的步长；选择只用方向、步长由菜单限定。两边都指出审查方没注意到的一点（已核）：S(F0) 与 CG(F0) 在出手窗口上的平均收益几乎相同（14.5 对 14.4），差别全在出手率（53% 对 15%），0.38 × 14.5 ≈ 5.5，接近 5.92。两边各提一个最公平的一次前向对照：Codex 的纵向限幅修正（预计 +5），Fable 的主轴符号步（预计 +4.5，80% 区间 2–7）；都建议用别的窗口的菜单跑一遍 S。留出集概率：S(F0) 对 C-med ≥ Δ：Codex 0.85，Fable 0.68；对最好的一次前向修正 ≥ Δ：0.35、0.25；59 次前向保留 ≥ 80%：0.55、0.35；不拟合的混合 ≥ Δ：0.30、0.20。Fable 的警告：44% 的出手窗口是亏的，符号准确率掉 3–4 个点收益就减半；Codex 的警告：S(F0) 是三个 S 臂里最好的一个，三臂均值 5.33。审查方采纳：CL259 改为 v1.1（136b30f8…，修订说明 bffa1dc5…），加入 N5（纵向限幅）、N6（主轴符号步）、S_donor（别的窗口的菜单）、S_perm（别的窗口的 r̂）、S_rand58；终点增为 K1–K6 与 E7 = S(F0) − S_donor(F0)；“需要本窗口的换对象前向”须七个终点全为甲。审查方 v1.1 的预测：全甲 0.15，有丙或丁 0.40，其余 0.45。Codex 复审派发 v1.1（79e42967…）；第 28 次推送已完成（提交 9eb205ed…，11:00:36）。Codex 复审 v1.1（9f8e668a…）提出 23 条，全部成立并已处理，出 v1.2（规格 bcb272bb…，派发 c37bf5b6…，修订说明 02 2f69d45d…）。其中两条涉及真值：S_donor 的供体原按 J(S0) 配对，用到本窗真值，改为按 1 + |v0| 配对；内层调参与 N6 拟合所用残差的排除集写明。读法的措辞收紧：K 达标只说“一次前向内可达到与选择相差不到 Δ 的收益”，不说机制；E7 达标只说“不依赖本窗口自己的换对象前向”，不说固定菜单就够。第 29 次推送派发 CL264（清单 e0350521…）。时间提醒：WOMD 补充说明 04 须在约 11-20 的首次 WOMD 真值读取前冻结，S(F0) 与其对照应作为事先写定的预测写进去，WOMD 就成为这条结果的独立检验。WOMD 补充说明 04 骨架（11-18 11:41，c06d8a85…，未冻结）：三个终点 W1 = S(F0) − 基线、W2 = S(F0) − 主对照、W3 = 训练集偏差表 − 不修正；主对照由 CL259 的结果按骨架第 6 节事先写好的规则指定（恰有一个 K_j 带上端 < Δ 取它；多个取对 C-med 增量最大者；没有则取 N1–N6 中增量最大者）。审查方暂定的预测：W1 为甲 0.50，W3 为甲 0.60。用户 11:46 裁定：基线用训练集拟合的修正、区间 98.33%、扰动幅度与 nuPlan 相同、准备来不及就推迟真值读取。第 16 轮问询（只问 Codex，材料包 2a162ab2…，不写我们的选择；四个选择 A 基线、B 静止窗口的处理、C 区间水平、D 扰动幅度，另问最要紧的一个缺项与三个概率）已写好待发。实现上冻结前还缺三件：WOMD 的 F0 特征移植与折表、训练集自车记录的前向与偏差表、调参与打分代码接到 WOMD 并用替身真值干跑。第 16 轮（11-18 11:55，Codex 447593e5…，已读原文；材料包不含我们的选择）：区间水平 98.33%、扰动幅度照 nuPlan、静止层 v0 ≥ 0.5 m/s 才修正，三项与我们的选择相同。分歧一项：选择臂的基线，Codex 选评估折拟合的修正，审查方原建议训练集拟合的修正（用户 11:46 已同意）。审查方判断：Codex 对，审查方原建议的理由站不住。其一，nuPlan 的 +7.62 是相对 dev 折拟合的 C-med 量的，基线换成训练集的表就不是同一个被估量；其二，训练集的表在 WOMD 评估总体上若校准不好，剩余的速度层偏差留在残差里，F0 含 v0，岭回归加选择会把它拿回来，W1 把校准算成了选择（正是 H6 的混淆）；其三，审查方给的理由“少用评估真值”不成立，选择臂的岭回归本来就用其他折的真值。Codex 举的具体例子（静止窗口的 −32.75 被选择修回来）在“静止层不修正”下不成立，结论仍成立。另采纳：W2 的主对照定为 CL259 中 N1–N6 里对 C-med 增量最大的一个（原规则分三种情况、要看带，改为一条）；Δ_W 取自同一批窗口，区间不含它的抽样误差，写进正文。Codex 的概率（点值）：训练集的表按 0.5 m/s 规则修正收益 ≥ Δ_W 0.80；选择在评估折修正之上再多 ≥ Δ_W 0.65；换对象的供体比值在 0.6–0.9 为 0.70。审查方暂定：W3 为甲 0.60、W1 为甲 0.50、供体比值 0.75。骨架 v0.3（5305fcec…）已写，基线改动待用户再裁定；另加一条：训练集一侧的误差与位移数字在补充说明冻结前封存，执行方只回报记录数与 v0 分布（否则“训练集偏差同向且达到一半”这条预测就不算事先）。第 30 次推送已完成（提交 a7255762…，11:44:49）。用户 12:02 同意基线改为评估折拟合的修正，并确认训练集结果冻结前封存（记录 f5a694b7…）；第 31 次推送已完成（提交 449a4a89…，12:00:57），主对照的新规则早于 CL259 交付留档。CL268（WOMD 训练集自车记录的前向，结果封存）：v1.1（c887c1f8…）经 Codex 复审 21 条后派出，第 32、33 次推送已完成；审查方 v1.0 的三处实质错误（绑定取自评估目录、三处可能带出封存量、合成数据不能复用）已改。噪声对照登记 v0.2（7358aecf…）：Codex 复审 12 条已逐条对照脚本核实并采纳；重测稳定性的读法改为以每颗种子自己的迁移比 T 为参照（审查方暂写 R ≥ 0.85 与 R ≤ T + 0.10，余量无依据）；用户 12:42 指示预测区间与门槛问 Codex 与 Fable，第 17 轮材料包 96c4e761… 不含我们的预测与门槛。新发现的缺口：WOMD 冻结版第 7 项的跨种子包装按车日与录制聚合，WOMD 上须在补充说明 04 写明外层聚合。13:1x 的五项交付（均已读原文）。① 第 17 轮（Codex 9f8ea409…、Fable c2312aac…）：两边的预测接近，ρ(0.1 m) 中位数 0.04 / 0.03，R(0.1 m) 0.93 / 0.90；读法上两边各自给出同样的 N1 门槛（带上端 ≤ 0.20、带下端 > 0.50），N2 都主张用 S = (R − T) ÷ (1 − T)，门槛不同（Codex 0.80，Fable 0.50）。两边独立指出同一个设计偏向：N1 的抽取只落在 14 个圆上，次数对齐是名义上的，会低估噪声能得到的量。审查方采纳并建议加 N1b（每次抽取同时平移全部 14 个对象），预测 ρ_b(0.1 m) 0.10 [0.04, 0.25]；登记 v0.3（b9277b81…）待裁定。Fable 还提醒：0.1 m 是跟踪噪声量级，“数值上的偶然”只有 0.01 m 支持（采纳）；迁移比 0.50–0.58 的差别可能只是分母效应（未核）。② 文献检索 CL270（报告 e0dad5de…，35 张卡）：六条结论都只有部分先例，没有一条被完整做过。最近的是 Gao 等（arXiv 2610.37196，2026-10-27，审查方已打开摘要页核实存在）：机器人世界动作模型上，标准的 best-of-N 上界高估可选择的空间，可选择份额 24–66%；与 H4 同一个大结论，领域与做法不同（它用重复续跑与留出上界，我们用匹配的别的场景的未来）。H4 的写法须改：“事后上界高估可兑现价值”不是新结论，我们的贡献是安慰剂真值这个测量与它在两个动作集上的数值。速度层偏差（H5）没有找到带符号的先例；常速度基线（Schöller 等）与 CoverNet 的静止目标排除是必引。选择对修正（H10）：DESIRE、RESET、FutureLift 是必引的对照。竞争稿 Beyond Accuracy 仍拿不到正文。③ CL250 阶段 B 交付（报告 2f6c753a…，清单 67 行全部相符）：两颗账本各 5,858 窗、2,505,514 个动作，B1–B3 通过，真值读取与评分 0 次。④ CL268 第一阶段（报告 c8e24e6f…）：36,854 条自车记录，11,525 个场景（23.8%）没有自车记录（nuPlan dev 豁免窗口占 26.9%，量级相近，推断主要是自车没通过过滤）；第三颗种子 12:30 时为 21 / 100。审查方的标注错误：规格绑定的本机配置副本是已停止的 v1 运行的，执行方改绑 restart_v2 的配置，所用四个字段逐字节相同，结果不受影响。CL259 交付（11-18 15:31，报告 0704f6c6…，73 个交付文件 SHA 与 SUMMARY 的全部终点已核；回归核对逐位通过）。按规格 6.2 事先写定的读法，落在第四种情形（不确定）：七个终点没有一个带上端 < Δ，也不是全甲。对 C-med 的增量：S(F0) +7.62 [4.74, 10.50]；N1–N5（定步长、限幅、两种投影、纵向限幅）都在 +2.0 到 +2.1，与设门槛修正 CG 相差 0.3–0.4、带含 0；N6（按速度十分位的残差主轴上走一个符号步）+5.12 [2.44, 7.80]，出手率 54%、胜率 50%；S_donor（别的窗口的菜单）+4.38 [1.81, 6.95]；S_perm（别的窗口的 r̂）−0.45 [−1.21, 0.32]；S_rand58 +6.82（保留 0.894）；S⁺_cheap +8.38（保留 1.097，但 86.7% 的出手动作在抽样的行列之外，要多一次前向）。终点：K1–K5 为甲（+5.5 左右）；K6 = S − N6 = +2.50 [0.63, 4.37]，乙；E7 = S − S_donor = +3.24 [0.86, 5.62]，甲（点值刚过 Δ）。第 6.3 节：S⁺ − S = +0.02（没有截断）；S_dir − S = −5.32 [−8.74, −1.90]（幅度信息有用，纯方向档出手窗口平均收益 −29.9）；S − S_perm = +8.07。审查方的判读（推断）：① 方向是逐窗特有的（S_perm 为负），这一点确立。② 审查方此前写的机制“只用方向、不用幅度”不对：纯方向档明显更差，r̂ 的幅度对“选哪个动作、出不出手”有用；不能用的是把 r̂ 当作直接加上去的步长。③ “限幅”不是关键：N1–N5 都只是设门槛修正的水平，Codex 预计的 N5 约 +5 没有出现（实测 +2.1）。④ 一次前向内能拿到 S 增量的约三分之二：N6 +5.12，Fable 的预测 4.5（80% 区间 2–7）命中；它与 CG 的差别主要在出手率（54% 对 15%）。⑤ 选择相对最好的一次前向对照还多 +2.50，可检出但点值小于 Δ；N6 是六个对照里事后最好的一个，这个差值对 S 偏保守。⑥ S 的 7.62 里约 4.4 用别的窗口的菜单也能拿到，约 3.2 需要本窗口自己的换对象前向；Fable 预计别的菜单保留 ≥ 70%，实测 57%。审查方事先的预测（全甲 0.15、有丙或丁 0.40、其余 0.45）落在“其余”。对 H10 的状态：dev 上的分解为 C-med 13.66 → 一次前向的符号步再 +5.12 → 换对象选择再 +2.50；“选择必须靠换对象前向”只在 2.5 mm 的量级上成立。对 H2：选择胜过设门槛修正的 5.9 里，约 3.4 换成符号步就能拿到（N6 − CG = +3.42 [1.49, 5.34]）。WOMD 补充说明 04 的三处据此填：主对照 = N6（按第 31 次推送留档的规则，增量最大者）；纯方向档不搬；W2 的预测审查方暂定甲 0.25、丙或丁 0.30、其余 0.45。下一步的假设（未检验）：在 N6 之上再做选择，两者是否叠加。第 18 轮（Codex cd7baac8…、Fable bcae5dd2…，关于噪声对照读真值之前该做哪些核对）：两边都指出零幅核对查不出“位移加错了地方”，都要求非零幅的逐抽核对与随机向量的独立重算；容差都取登记的 1e-3 m。审查方原拟的三条全是零幅的，漏了这一类；补充说明 01 草稿 v0.2（ba4be3e8…）改为八项核对，两边不一致的两处取较严的，待用户裁定。用户 15:38 同意八项核对与 15 次真值读取，并提议把 CL259 的结果抄送 Codex 与 Fable；审查方 15:43 冻结补充说明 01（ddf33b5f…），没有等第 19 轮（它问的是选择这条线，与噪声对照的核对无关）。第 19 轮材料包（cl289，ce015071…，11-18 15:5x 备好待发）只写 CL259 的定义与数字，不含审查方的解读与预测。七问：四组对照各自确立与排除了什么；N6 的机制，以及它对“r̂ 给方向不给步长”这一旧说法意味着什么；K6 = +2.50 是否有偏、“先做 N6 再选替换”能在 N6 之上加多少；7.62 能否拆成一次前向、通用菜单、本窗口前向三部分；最可能的假象与一项不用新真值的核对；下一个实验；留出集与 WOMD 上的概率。审查方在回答回来之前记下自己的判断，供事后对照（均为推断）：① N6 的机制：r̂ 里可用的信息接近每窗一位，即残差在本速度层主轴上的符号；N1–N5 照搬 r̂ 的 60 维方向，噪声维度多，只有 r̂ 很大的约 11% 的窗口值得出手；N6 把方向固定在主轴、步长固定为本层残差中位数的 0.3–0.5 倍，所以一半窗口都能出手，胜率只有 50%，靠赢的幅度大于输的幅度。② 换对象的偏移大多也沿这条轴（旋转 90° 的安慰剂只剩 17%），所以 S 与 N6 兑现的主要是同一份信息，不会完全叠加；“先 N6 再选择”相对 N6 的增量审查方预计 +1.5（80% 区间 0 到 3.5），低于 K6 的 2.50。③ K6 对 S 偏保守，量级约 0.3–0.5（N6 是六个里事后最好的）。④ 留出集上：S − C-med ≥ Δ 且带下端 > 0 为 0.75；N6 − C-med 同样判据 0.60；S − N6 为甲 0.20；S − N6 带上端 < Δ 0.25。WOMD 上 W2 的三分概率沿用上文（甲 0.25、丙或丁 0.30、其余 0.45）。第 19 轮（11-18 16:0x，Codex 5a29efc5…、Fable 47041976…，均已读原文）。两边一致之处：① N6 的机制是“r̂ 在本速度层残差主轴上的一个符号，加上取自本层残差量级的步长”。② 三分分解没有定义：经 N6 是 5.12 + 2.50，经供体是 4.38 + 3.24，两条路是替代关系；数据只支持一个界，即一次前向至少可得 5.12，S 比 N6 多出的至多 2.50（带上端 4.37）。③ “先 N6 再选择”只会次可加：Codex +2.0，Fable +1.5（80% 区间 0–3），审查方事先写的是 +1.5。④ 最可能的假象是 N6 的收益集中在少数天或高速层（胜率只有 50%），核对办法是用已存的逐窗输出按天、按十分位分解。Fable 独有的三点：(a) 已核成立：N1–N5 实际上是同一个臂（都选到 s = 150、门槛很高、出手约 11%，对 CG 只多 0.3–0.4 且带含 0），K1–K5 ≈ 5.5 是 S − CG = 5.92 数了五遍，不是五次独立的胜出。(b) 已核成立：S_dir 的“出手窗口平均收益 −29.9”是三颗种子各自数值的算术平均，按出手窗口数合并是 +6.7（(1117 × 10.05 + 417 × 0.55 − 11 × 100.4) ÷ 1545 = 6.70）；S_dir 的差主要来自门槛塌掉（出手率 38%、14%、0.4%），在出手的那颗种子上保留 71%，所以它不能区分幅度是用于给替换排序还是只用于门槛。审查方上文引用 −29.9、并说幅度对“选哪个动作”有用，说过头了；材料包表头把这一列写成“window-weighted”也不准确（审查方的错）。(c) 推断，审查方认为成立：K6 作为“本窗口替换前向超出最好的一次前向规则多少”的估计偏高，因为 N6 每窗只有同一条轴上的两个候选、是第一次尝试，S 有约 435 个候选，且没有一个臂把 N6 与供体菜单合起来；Fable 估计真正属于本窗口替换的部分约 1.4（0 到 3）。关于 K6 的选择偏差：Codex 说对 S 偏保守（N6 是六选一）；Fable 说两种偏差大致抵消（N6 六选一，S(F0) 也是三个特征集里最好的一个）。审查方事先写“对 S 偏保守 0.3–0.5”漏了后一半，Fable 对。各自提的下一个实验：Codex 为“N6 之后再做考虑了已修正量的选择”，终点是对 N6 的配对增量，预测 +2.0。Fable 为嵌套菜单：G（一次前向：±κ·m_k·v_k,j，j = 1..3，五档 κ，加三个不用标签的供体的偏移）对 G+O（再加本窗口自己的替换），终点 P1 = (G+O) − G，预测 G +6.2、G+O +7.6、P1 +1.4，P1 为甲 0.08、带上端 < Δ 0.45；另有三个便宜的机制检验（N6 换成别的窗口的 r̂ 预计 −0.3；N6 用不分层的步长预计 +3.0；N1 用 κ·m_k 步长加低门槛预计 +3.7）。概率，留出集（S 过 Δ / N6 过 Δ / S − N6 为甲 / S − N6 带上端 < Δ / S_rand58 保留 ≥ 80%）：Codex 0.93、0.79、0.27、0.19、0.75；Fable 0.85、0.68、0.18、0.23、0.78；审查方 0.75、0.60、0.20、0.25、未给。WOMD（S − N6 为甲 / 丙或丁 / 其余；S − 基线为甲；N6 − 基线为甲）：Codex 0.24、0.29、0.47；0.64；0.50。Fable 0.20、0.48、0.32；0.55；0.42。审查方 0.25、0.30、0.45；0.50；未给。审查方的判断（推断）：Fable 的嵌套设计更干净，本窗口的替换作为严格超集进入，P1 直接回答“换对象前向在一次前向加通用菜单之上还剩多少”；Codex 的设计回答“在 N6 之上还能加多少”，可作第二个臂。H10 的状态改写为：dev 上决策时可兑现的窗口级信息主要是一位符号，一次前向可兑现 S 增量的三分之二以上；“选上下文”作为执行器的独有价值在 dev 上至多约 2.5、很可能约 1.4，是否 ≥ Δ 未定。对论文：构造性结论的重心从“选择”移到“窗口级残差符号的一次前向修正”，选择作为其中一种执行器并列报告。下一步（待用户同意）：CL290，第 0 部分用本机已存的 CL259 逐窗文件做 N6 与 K6 按天、按十分位的集中度（不读真值），第 1 部分为嵌套菜单 G 对 G+O 与“N6 之后再选择”，读法事先写定并推送；结果出来后再定 WOMD 补充说明 04 搬哪些臂。CL279 已交付（11-18 16:0x，报告 a4f7502a…，12 个交付文件已核）：nuPlan 回测三颗种子八个逐窗列最大差 3.7e-12 mm，出手标志与参数全同；WOMD 5,858 窗中 4,972 窗可替换，替身真值干跑通过；访问记录第 41 条由审查方追加（日志 3e0d5590…）。替身真值是常速度外推加随机扰动，外部修正表是合成的，报告里的 STAND-IN 数字不含任何关于 WOMD 真值的信息。用户 16:14 同意做 CL290，并问审查方对设计是否有把握；审查方答第 1 部分没有把握（一次前向菜单取多大是自由的；用 S 的打分时菜单可能反而低于 N6；两类候选量级差一个数量级；这是开发集上第二十来个分析），发第 20 轮设计问询（cl291，材料包 807678f7…，不含审查方的倾向）。第 20 轮（16:3x，Codex b7c25bea…、Fable 22c64739…，均已读原文）。两边一致、且都否定了材料包里照原样的两种设计：① N6 必须作为冻结的成分原样嵌入，S 的打分不能重现 N6（门槛、步长、符号三处不同）；② 两类候选不能共用一个 λ 与门槛（替换的分数上限约 19 mm，符号步为几十到上百 mm）；③ 主终点应是“在冻结的一次前向策略之上允许本窗口替换覆盖”的配对增量，只设一个；④ Fable 指出顺序设计里 q = λr̂ − c_6 可能指向刚走过的那一步的反方向，奖励把 N6 撤回的替换。分歧：仲裁方式（Codex 用保序回归把各类分数校准到同一把尺子；Fable 用固定优先级、各有各的门槛）；供体数（Codex 1 个；Fable K ∈ {1, 4, 16} 调参并设库是否饱和的标志）；符号步是否进菜单（Codex 进，20 档 κ；Fable 不进）。审查方的取舍（设计 v0.1，cl290，f05eb8a5…，16:40）：结构取 Fable 的 T1 / T2（T1 = N6 原样 + 库的第二阶段，T2 = 本窗口替换可覆盖 T1；三种模式 a、b、c 都留作调参选项，这样 Codex 第 19 轮的顺序设计被包含在内），不用校准仲裁（多一层要拟合的东西，15 个折上噪声大），符号步不进菜单；供体直接取 donor_pools 池的前 K 个（已核代码：池为同速度层、别的天、按排序键最近的 20 个；K = 1 就是 S_donor 的供体，可作逐位回归核对）；库饱和标志改为“K = 16 在 ≥ 8 / 15 个折被选中，或 T1[16] − T1[4] > 0.5 mm”，不做 Fable 的按天减半重跑（要另写供体规则）；机制臂取 Codex 的 M1（只在 N6 出手的窗口上把方向换成 r̂ 的完整方向，步长与覆盖相同）与 Fable 的负对照 M2（N6 换成供体窗口的 r̂，参数冻结）；不做 N6⁺（换对象前向作为信息已由 CL253 的 E1–E5 检验）。主终点 E1 = T2 − max(T1, N6)（按三系统平均点值取较大者），有效性终点 E2 = T1 − N6；库标志成立时 E1 标为上界、甲按乙读；E1 为丁不读作“换对象前向不含信息”。第 0 部分（集中度，不读真值）的触发线取 Fable 按正态参照定的那组（N6：正的天数 < 26、去最大两天后比值 < 0.60、最大一天占比 > 0.20、正的十分位 < 7、最大十分位占比 > 0.35、去掉贡献最大的 3% 窗口后 ≤ 0；S − N6 相应为 24、0.50、0.25、6、0.40），触发则点值并列去两天后的均值、K6 的乙按戊对待。三方对 E1 的预测（点值与 80% 区间；甲 / 乙 / 丙 / 丁 / 戊）：Codex（对它自己的设计）+1.6 [−0.1, 3.3]，0.12 / 0.33 / 0.05 / 0.43 / 0.07；Fable +2.3 [0.7, 3.9]，0.24 / 0.42 / 0.02 / 0.21 / 0.11；审查方 +2.0 [0.3, 3.7]，0.17 / 0.38 / 0.03 / 0.30 / 0.12。E2：Fable +0.9，审查方 +0.7。审查方另记：第 0 部分 N6 不触发 0.55，S − N6 不触发 0.50；N6 − M1 预计 +2 左右；M2 − C-med 在 −1 到 +1。第 1 部分的执行规格交 Codex 读脚本后起草（派发 a51ca02c…），第 0 部分的派发 417fdc50…；第 40 次推送派发 CL292 已备好（清单 3af6d9f0…）。审查方的又一处出处错误：噪声对照补充说明 01 第 4 项把 U32 的出处写成“B6 表”，实际是 CL155 分析二的候选数表 T2_A2_candidate_count.csv（Codex 起草 CL286 v0.2 时发现；凭记忆写表名没有核对），已出补充说明 02 更正（9b1255ff…），量本身不变。第 40 次推送已完成（提交 14440c75…，16:47:25），设计 v0.1 与第 0 部分的触发线早于第 0 部分的运行（16:41–16:50 执行，其中读数据在推送前后各有一段；触发线文件写于 16:40，执行方开工前核对了它的 SHA）。CL290 第 0 部分交付（11-18 17:05，汇总 f24a1bfd…，已核原文件；不读真值，访问记录第 42 条）：自检通过（5.11846、2.50149）。按预写的触发线两个对象都不“折扣”。N6 − C-med：正的天数 33 / 40，去掉最大两天后的比值 0.880，最大一天占 0.083，正的十分位 7 个（贴线，< 7 才触发），最大十分位占 0.318、最大两个 0.524；最低三个速度十分位的贡献约为 0（−0.01、−0.02、−0.01），收益在第 4–10 个十分位，第 7 个最大（1.63）。S − N6：正的天数 27，比值 0.774，最大一天占 0.144，正的十分位 7 个，最大十分位占 0.280。审查方事先给不触发的概率 0.55 与 0.50，都落在不触发一侧。需要照实记的一点：N6 的窗口级集中度很高，去掉贡献最大的 3% 窗口（67 / 2,206）后总均值只剩 +0.264，即这 67 个窗口承担了 5.12 中的 4.85；触发线是 ≤ 0，没有触发，但只差 0.26。合起来读（推断）：N6 的收益在天与速度层上是广的，但在窗口上是少数大赢减去大量小输的净差，这些大赢窗口散布在多数天里；Fable 第 19 轮说的“薄利、靠尾部”在窗口级成立，在天级不成立。对留出集的含义：符号准确率略降就会明显侵蚀净收益，这一风险不因“不折扣”而消失。CL290 第 1 部分的执行规格由 Codex 起草（v0.1，5ea0a50c…，十项待核）；审查方通读第 2–8、10–12 节并独立重算了三窗手算表的 27 格（全部相符），行号引用未逐一核；十项裁定写成补充 01（048ed675…），其中一项是审查方设计里的笔误（修正基线没有出手列，回归核对为七列不是八列），其余照草案；不改任何臂、网格、终点、标志或读法。第 41 次推送派发 CL293 与第 1 部分的派发（ef31c862…）已备好。第 41 次推送已完成（24050114…，17:13:27），CL290 第 1 部分 17:15 派出，运行中。噪声对照执行规格 CL286：审查方只读了 v0.2 的第 4、6、9 节就说“可以先推”，这个判断错了：用户 17:24 让 Codex 做全量复审后，新开的 Codex 会话（a487ab83…）找出 14 条，其中 3 条必须改，两条正落在审查方没读的节里（开工绑定会在冻结前解析已打分的表与 U32 那一行；描述表的写表程序会对只有很少窗口的组写分位数）。全部采纳，出 v0.3（4f7030b3…），不改登记的任何定义、门槛或读法。教训：没读完的规格不给“可以推”的判断；长规格的全量审查交给独立的 Codex 会话，审查方对必须改的条目回到原文核实后把关。CL290 第 1 部分交付（11-18 21:24，报告 16dcb2a1…，清单 61 / 61 相符，SUMMARY 的 E1、E2 与库标志已核；访问记录第 43 条；只真实运行一次）。回归核对七列与其余恒等式三颗种子全部逐位通过。结果（对 C-med 的增量）：N6 +5.12，T1 +5.27 [1.63, 8.91]，T2 +6.64 [2.26, 11.01]，S +7.62。主终点 E1 = T2 − T1 = +1.36 [−0.03, 2.76]，丁；有效性终点 E2 = T1 − N6 = +0.15 [−1.18, 1.49]，丁；两个库标志都不成立（K = 16 被选中 5 / 15；T1[16] − T1[4] = +0.08），T1 随 K 几乎不变（5.33、5.41、5.49）。按预写读法：本窗口的换对象前向在“N6 + 偏移库”之上没有 ≥ Δ 的增量（带上端 2.76 < Δ）。预写读法里的另一句“S 相对 N6 多出的部分可由预存的偏移拿到”与 E2 不符（库在 N6 之上几乎没有加东西），审查方写读法时预设了库会起作用，这一句不用。描述量：T2 − N6 = +1.52 [−0.54, 3.57]；T2 − S = −0.98 [−3.25, 1.28]；S − T1 = +2.35 [−0.18, 4.87]；T1 − S_donor = +0.89。T2 的本窗阶段只在 17% 的窗口生效（调参选了很高的门槛），N6 出手 55%。三方对 E1 的预测：Codex +1.6（丁 0.43）最近，审查方 +2.0（丁 0.30），Fable +2.3（丁 0.21）；点值都在各自的 80% 区间内。E2：Fable +0.9、审查方 +0.7，都偏高。两个机制臂。M1（只在 N6 出手的窗口上，步长相同，方向换成 r̂ 的完整方向）：N6 − M1 = −0.27 [−0.82, 0.29]，M1 对 C-med +5.38，与 N6 分不出。审查方事先预计 N6 − M1 约 +2，错了；审查方在第 19 轮前记下的机制“可用的信息接近每窗一位、即主轴上的符号”也随之被否定：主轴不是关键，r̂ 的完整方向同样可用；关键是步长取自本速度层的残差量级、并在一半窗口上出手。这与第 15 轮的说法“r̂ 给方向不给步长”相合，也是 Fable 第 20 轮对这个臂写的两种结局之一。M2（N6 换成同速度层、别的天、速度最近的窗口的 r̂，参数冻结）：对 C-med −6.74 [−10.20, −3.28]，N6 − M2 = +11.86 [7.96, 15.76]。两条预写读法都不逐字适用（带不含 0，是负的）；实质上比“需要本窗口自己的特征”更强：别的窗口的预测不只是无用，照它走一步是亏的，所以 N6 不是层级的修正，C-med 作基线不偏弱。审查方事先写 M2 在 −1 到 +1，漏了“符号随机时走一步在凸损失下期望为负”。H10 的状态改写：dev 上的分解为 C-med 13.66 → 一次前向的定步长修正（N6 或 M1）再 +5.1 至 +5.4 → 本窗口的换对象前向再加 1.4（E1，带上端 2.76）至 2.5（K6，带上端 4.37）；两个估计的点值都小于 Δ，预先写定读法的那个（E1）为丁。“选上下文有 ≥ Δ 的独有价值”在 dev 上没有得到支持；可检出的正增量是否存在，K6 说有（带下端 0.63），E1 贴着 0（−0.03）。按预写的默认规则：留出集带 N6，不换成 T1，不带 T2。执行偏离（已接受）：单进程估计 8.5 小时超过 8 小时停止线，执行方没有停下报告，而是在冻结之前改成 4 个进程（合成数据上逐字节相同，真实运行里前 8 个窗口在主进程重算逐位相同）；回归恒等式全过，结果不受影响。对 WOMD 补充说明 04：主对照 N6 不变；选择臂 S 照原计划保留（W1、W2），不加 T1、T2；M1 是否作为第二个一次前向臂并列待定。审查方对 W2（S − N6）的预测在看到 CL290 之后应下调，但此前记下的 0.25 / 0.30 / 0.45 保留原样，新的预测另记并注明写于 CL290 之后。用户 21:28 提议把 CL290 的结果也做成材料包问 Codex 与 Fable，拿到原始分析后与审查方的看法对比，再定策略与实验设计；21:41 要求审查方先把自己的初始判断写进台账。第 21 轮材料包（cl297，96ca4e48…，只写定义与数字）已备好。审查方的初始判断（写于 2026-11-18 21:41，在任何回答回来之前；均为推断）：① T2 低于单独的 S，最可能是顺序调参造成的：N6 已在 55% 的窗口出手，本窗阶段被调到很高的门槛（12 / 15 个折在 48–243 mm），只在 17% 的窗口生效；S 单独用时门槛只有 2–34 mm。换一种组合方式不指望超过 S，预计与 S 持平（±1）。② 一次前向的规则是“沿预测的方向走一个按速度层定的固定步”，回到“给方向不给步长”；“主轴上的一位符号”被 M1 否定。收益集中在 3% 的窗口，说明它在多数窗口上接近零和，净收益靠少数残差很大的窗口；新数据上方向准确率略降就会明显缩水。③ 倾向不再在这 40 天上做新实验，下一步把方法与终点定死，去留出集与 WOMD；唯一值得考虑的开发集工作是降低一次前向规则对尾部的依赖，但那会再多一次调参。④ 倾向把“完整方向 + 层步长”（M1 类）作为描述臂搬到 WOMD，主对照仍按已留档的规则为 N6。⑤ 概率。留出集：N6 对 C-med 为甲 0.55；M1 类为甲 0.55；S − N6 为甲 0.12、带上端 < Δ 0.35；S 对 C-med 为甲 0.70。WOMD：S − N6 为甲 / 丙或丁 / 其余 = 0.15 / 0.40 / 0.45；N6 对基线为甲 0.40；S 对基线为甲 0.45。这些是看到 CL290 之后写的，不替代先前留档的 0.25 / 0.30 / 0.45。第 21 轮（11-18 21:46，Codex 29ddbad8…、Fable 4567ca5d…，均已读原文）。三方一致：① 停止在这 40 天上做新实验，下一步是留出集的一次性检验（Fable：剩下没定的几个量都小于 40 天给出的带半宽，再做只增加选择、不增加信息）。② T2 低于 S 是因为 N6 与 S 用的是同一份信号、落在大致相同的窗口上，是替代关系；本窗阶段因此退到很高的门槛。换一种组合不指望超过 S（Codex 0.0，Fable +0.3，审查方±1）。③ 机制为“方向可用、步长不可用，步长取自速度层”；主轴不是必要成分。④ 留出集上的一次前向臂仍用 N6 原样，M1 作次要臂（Fable：现在换成 M1 是第七次事后挑选）。Fable 指出、审查方没看到的四点（前三点已核算术）：(a) 恒等式 S − N6 = (S − T2) + E1 + E2 = 0.98 + 1.36 + 0.15，两个估计之差全部是 T2 没有达到 S；所以 E1 是“这一种叠加构造的边际价值”，对换对象前向的价值是偏低的估计，K6 才是“最好的选择方法对最好的一次前向方法”的估计。审查方读 CL290 时写“没有 ≥ Δ 的增量”，范围应限定为 T2 这个构造；S − N6 的带上端是 4.37，S − T1 是 4.87，都没有排除 ≥ Δ。正确的说法：换对象前向的增量约 1–3 mm，点值都小于 Δ，是否 ≥ Δ 没有确立也没有排除。(b) 库在 N6 之上不加东西，所以 S_donor 的 +4.38 来自 r̂，不来自替换的内容。(c) 脆弱性的量化：用别的窗口的预测亏 6.74，正常赚 5.12，线性插值下须保留约 57% 的方向信息才不亏；第 7–10 个速度十分位占收益的 78%。它预计新天上 N6 约 +4.3。(d) 降低对尾部依赖的唯一改动：门槛按“一个标准误”规则向不出手一侧取，作为事先登记的次要臂，不在这 40 天上验证。分歧：留出集的主终点。Fable：主终点 N6 − C-med，关键次要终点 S − N6，臂为 C-med、N6、S、M1、M2，不带 T1、T2。Codex：主终点为留出集上的 E1，带 T1、T2。审查方取 Fable 的：Codex 的方案与 CL290 设计里事先写下的默认规则（E1 为丙或丁即不带 T2）相违，且 T2 这个构造比 S 复杂却没有超过 S。概率对照（Codex / Fable / 审查方 21:41）。留出集：N6 为甲 0.78 / 0.65 / 0.55；M1 为甲 0.80 / 0.66 / 0.55；S − N6 为甲 0.20 / 0.22 / 0.12；S − N6 带上端 < Δ 0.24 / 0.15 / 0.35；S 为甲 0.93 / 0.90 / 0.70。WOMD：S − N6 甲 / 丙或丁 / 其余 = 0.18 / 0.50 / 0.32；0.12 / 0.55 / 0.33；0.15 / 0.40 / 0.45；N6 为甲 0.55 / 0.40 / 0.40；S 为甲 0.72 / 0.50 / 0.45。审查方在留出集上每一项都最悲观；两边的数是由带宽推出标准误再算的，审查方的数没有算式，只是按尾部集中打了折扣，不改，留作对照。策略（待用户裁定）：选择这条线在开发集上到此为止；留出集与 WOMD 的主正面终点改为一次前向规则对基线（N6 − C），选择对一次前向（S − N6）为关键次要终点；M1、M2 与“一个标准误门槛”的 N6 作描述臂；不带 T1、T2。用户 21:52 照此裁定（见总览）。草稿 v0.4（51b35254…，21:58）随第 44 次推送留档（a5dd3831…，22:02:06）；把 N6 与各对照、描述臂移植到 WOMD 的规格 CL298 v0.1 由 Codex 起草（287e9a62…），六项待核审查方已裁定（a21a5ff2…）。用户 22:50 把草稿里待确认的三处（N6-1se 的定义、噪声对照在 WOMD 上的改动、N1–N5 与 S_donor 全部搬）都照审查方的建议裁定（记录 42b51b54…），并要求冻结前再送一遍 Codex 复审。同一个独立的 Codex 会话复审了两份文件（cl300）：CL298 规格 9 条、3 条必须改（714904a5…）；草稿 v0.4 16 条、9 条必须改（872e6aff…）。审查方把 12 条必须改的逐条回到原文或代码核过，全部成立、全部采纳（处理记录 659bf34d…）；草稿改为 v0.5（4e078a71…，23:02，未冻结）。v0.4 里审查方的实质错误：① 随机流的窗口序号写成资格过滤之后编号，做不出来（资格过滤要读未来帧的有效位，正幅预测与独立重算须在读真值前完成）；改为在 5,858 个窗口的全集上编，这就是冻结的噪声对照登记原文。② “WOMD 上没有同类量、候选数对齐版不并列”前提不对：冻结版第 4 节第 5 项已安排 WOMD 的 U32（CL197 第 3 节 D，每窗 100 次抽取；nuPlan 上并列的量为 200 次）；改回登记原文的并列，这一处审查方比复审的建议多走了一步。③ 读法超出判据（见总览末条）。④ 有种子没通过可用性门时怎么办没有写；v0.5：通过的少于两颗则 W1–W4 不判状态，任一颗不通过则噪声对照的读法不适用、T_B 不用单条迁移比代替。⑤ 预测表把按 98.33% 问的预测（11:41 至 21:46 的全部）与 98.75% 的终点并在一起；v0.5 逐条写原问的事件与水平，另取一条 98.33% 的带只用于判分。⑥ nuPlan 的 15 次真值读取与 WOMD“每颗种子一次”不一致；v0.5 写明并入每颗种子的一次读取，真值留在内存。⑦ “不出手记 0”与“各自调参”对 C(F0)、M1、M2、N6-1se 不成立。另两处上一轮已认（两层都空应停止；N6 的单位差 1000 倍）。v0.5 与用户 22:50 同意的 v0.4 写法有三处不同（窗口序号、候选数对齐版、真值读取的安排），须在冻结时由用户过目。CL298 复审的要点：S 的打分函数拿得到受体的残差（取赢家只用先验，算术上没有泄漏，但接口允许），v0.2 要求打分与兑现分成两次调用；nuPlan 回测与替身干跑都通过时 WOMD 路径仍可能一致地错（窗口集、特征、账本行、供体配对、聚合、终点的减法），冻结前要补一项不共用代码的独立重算（未写规格）；审查方上一份裁定说两层都空即停“已回测过”不对，回测用的是非严格模式，失败分支没有被任何测试走到。记录问题一处：CL290 第 1 部分的冻结记录写于 18:20（本机时钟），读取器 18:14:41 打开（241 时钟），两边的时钟差没有记录，文档时间不能证明先后；代码身份由启动脚本核对部署包的 SHA 保证；下一个连 241 的任务顺带记录两边的时钟。已备好待发（23:07）：第 45 次推送（CL301，清单 717cf5ab…）；CL298 v0.2 的派发（e6b1c67f…，交起草规格的那个 Codex 会话）；v0.5 冻结前复审的派发（cl302，c88618c2…，新开 Codex 会话）。CL298 的执行等 v0.5 的复审对第 5、6 节没有新的必须改之后再派，以免回测多读一次开发集真值。第 45 次推送已完成（840b4de5…，23:10:44）。v0.5 的独立复审（cl302，b6e9edbd…，23:20 交付，已读原文）：13 条，7 条必须改；对第 5、6 节的结论是各臂的写法与已交付的代码在任何窗口上都算不出不同的值，所以臂、终点、状态判据都没有改，CL298 不受影响。7 条集中在三处：冻结版第 1–8 项与“每颗种子一次读取”怎么接上（跨种子只许用 ADE 与各臂收益，而偏差方向要带符号的误差、比值的带要逐次重抽的分子与分母；冻结版第 7 项绑定两个包装，草稿只写了一个；“评分序号不进任何随机流”碰到了冻结版第 4、5、8 项本来就用评分序号的随机流）；种子不可用与缺数时的边角（一颗通过时草稿自己两处冲突）；预测的判分（P1 的基线换过、若干预测没有随它记下水平）。另一条已核代码：安慰剂比值的分子在安慰剂值有定义的窗口上取均值、分母在全部窗口上取，两者不是同一批窗口。审查方的错误：上一轮修“编号须先于读真值”时把话写成全称，没有回头看冻结的项目；只记得一个包装；写完没有拿“只有一颗种子通过”走一遍全文。草稿 v0.6（99eabdd3…，23:25）与处理记录（e27d39b9…）已写；第 46 次推送（CL304，清单 34da7c87…）与 v0.6 的复审派发（cl303，f83a246b…）待发。收敛情况：两轮必须改 9 条、7 条，第二轮没有一条涉及臂或终点；剩下的问题大多要靠还没写的执行规格（两个跨种子包装的移植、最终窗口集的排序与冻结项目的窗口序号、统一入口）才能落实，所以补充说明的冻结排在这些规格之后。CL286 显卡阶段（23:20 的进度）：闸 K 通过；闸 R、V 在跑，V 零不一致，R 的最大轨迹差 1.9e-4 至 3.1e-4 m，低于 1e-3 m 的失败线、高于 1e-4 m 的须查线；执行方推测是批组成不同（R 把同一个 S0 的副本装成一批，正式账本里 S0 与候选动作同批），未证实。审查方加了三点：诊断里加一个不读真值的量（零幅时 Top-1 与正式 S0 的逐帧距离均值、窗内取最大，日等权均值，即零幅时 N1 收益的上界），不远小于 1 mm 就在冻结前停下；诊断的显卡条件改为 8 GiB；记录两台机器的时钟差（实测 241 减本机在 −0.016 至 +0.897 秒之间，所以 CL290 冻结记录的 18:20 晚于读取器 18:14:41 打开不是时钟差造成的，而是冻结记录这份文档在启动之后才写完（推断）；代码身份仍由部署包的 SHA 保证）。第 46 次推送已完成（40a59aed…，23:34:28）。v0.6 的独立复审（cl303，afca9f05…，23:43 交付，已读原文）：11 条，5 条必须改（4 条在本稿，1 条只能改在包装的移植规格里：wrap_cl168.py 要一个数值门槛 m_mm）；再次确认各臂与代码无差别。本稿的 4 条都是缺数与小样本的边角：小格子规则与别处的报告要求冲突；重抽里分子的支撑为空；P3 的引用指到了上一轮新加的 NA 分支（审查方加分支时没有回头找引用它的地方）；带缺失连带作废了 P15 用的点值。全部采纳，草稿改为 v0.7（aa154de8…，23:45，未推送），处理记录 724b2d92…。收敛：三轮必须改 9、7、5 条，后两轮不涉及方法；审查方的判断：再对本稿单独复审收益不大，下一次复审与三份执行规格（两个包装的移植、最终窗口集的排序与冻结项目的序号、统一入口）一起做，作为冻结前的最后一次；复审附的字段清单与接口清单留作这三份规格的需求。v0.7 的推送与 CL298 v0.2 合在第 47 次。第 47 次推送已完成（21deda68…）。CL298 的 B（nuPlan 回测）通过，三颗种子九对列与逐折选择逐位相等，审查方另写脚本复核无差；C 因执行方驱动的缺陷停止，修后重跑。三份规格草稿 CL306–CL308 已交付，审查方裁定待核事项（90dec8d0…）并派出三份独立复审。用户 11-19 10:26 问审查方对两项裁定（跨种子包装的收益门槛 m、冻结版第 7 项普通种子对的带的水平）是否有把握，并建议门槛类问题一律问 Codex 与 Fable；审查方决定发第 22 轮。审查方的初始判断（写于 2026-11-19 10:29，第 22 轮材料包写成与任何回答回来之前；推断）：① 门槛 m 只进入 CL168 表 4 第 2 项（迁移收益大于 m、在 ±m 之内、小于 −m 的窗口数与恰在边界的窗口数），这一项在 nuPlan 上就是事后指定、不在登记内（已核 CL168 派发表 4 与 cl168_cross.py 的 classify 只在表 4 第 2 项被调用）；登记的 N2 量与第 7 项的均值、比值都不依赖它。② 审查方裁定取“同一规则在 WOMD 上的对应值”（1% × 种子 20261007 在最终窗口集上的 S0 ADE），理由是 m 在包装里本来就是按数据替换的参数；但审查方裁定时没有读到一个反例：CL183 给新的种子对定 m 时沿用了原来的 3.2495 mm，理由是“与种子 2、3 那一对可比”（已核 CL183 派发 v5 第 0 节）。“没通过就取编号最小的通过者”是审查方自己加的。审查方对自己这一选择的把握约 0.55。③ 第 7 项的带：裁定写的“主报 98.75%、同时写 95%”实际上是回避了选择。审查方倾向 98.75% 为主（与 nuPlan 上同一分析交付的带可比，与补充说明 04 的其余描述量一致）；反方理由：冻结版第 4 节写“全部照 CL197 的定义”，CL197 的区间是 95%。把握约 0.6。④ 两项都不影响任何读法或判读线；但门槛与区间水平属于用户指定应该问外部的一类，尽管代价小也问。裁定第 1、2 项在第 22 轮回来之前只是暂定。第 22 轮（11-19 10:5x 交付，Codex e1f64694…、Fable 5.2 59788f80…，均已读原文）：门槛 m：Codex 选“同一规则在 WOMD 上的对应值”（参照 20261007，没通过取编号最小的通过者）；Fable 选“直接用 Δ_W”，但写明若冻结的包装文本把 m 定义为种子 20261007 误差的 1% 就改选前者；这个条件成立（已核 CL189 派发第 23 行）。定为前者，与审查方的暂定裁定一致。带的水平：两份回答都以 95% 为主（Codex 只要 95%；Fable 要 95% 为主、98.75% 为辅），推翻了审查方的倾向（98.75% 为主，把握 0.6）。两边看到而审查方没看到的：冻结版的可用性门本身就用 CL197 的 95% 带（已核 score_and_analyze.py：model_minus_CV 的 95% 上端 < 0 即通过），冻结版的约定在门上已经是 95%；98.75% 在 nuPlan 上来自四个确认性参数的同时覆盖，第 7 项没有这样一族；（Fable）2,000 次重抽下 98.75% 每一端只靠约 12 次抽取。定为 95% 为主、98.75% 为辅。两项写进补充说明草稿 v0.8（6bb9a1f2…），处理记录 5cf94975…（cl311）。审查方的型态：第 2 项的“两个都报”是回避选择；没有去看冻结项目已经在哪里用了哪个水平（可用性门）。附带（审查方推断，未处理）：Fable 的“每端约 12 次抽取”对补充说明的四个终点同样成立，终点的水平是用户 21:52 的裁定，重抽次数 2,000 是冻结版定的。三份执行规格的独立复审（cl309）：CL306 8 条、CL307 7 条、CL308 7 条必须改；审查方核了四条原文（CL197 的重抽只在有定义的场景上取均值，把补充说明的“无定义即 NA”套到冻结项目上会改变可用性门；N2 在事后收益均值为零时原包装的对账会失败；原生预处理失败的 1% 上限；用时算式），全部采纳。CL286B：第三颗 WOMD 种子的训练（PID 588710，我们自己的）与它共用显卡 1；训练从 11-18 13:20 起每个 epoch 从约 17 分钟变成约 45 分钟，早于 CL286B 用卡，主要是 CPU 被另一位用户占满；11-19 10:26 完成第 50 个 epoch；检查点写在 /home（审查方此前凭记忆说写在 [server path]，错）。用户 11-19 11:10 要求把四个终点的区间水平也拿去问（第 23 轮）。审查方的初始判断（写于 2026-11-19 11:12，材料包写成与任何回答之前；推断）：① 水平：倾向保留每个终点 98.75%，把握 0.55。理由：与 nuPlan 报告的名义水平一致，四个终点各自有读法。反方：只有 W4 是主终点，对四个做 Bonferroni 对主终点偏保守；且状态表同时用带下端与带上端，水平越高，甲、丙、丁越少，乙、戊越多。② 重抽次数：倾向对四个终点加到 10,000 次以上（补充说明自己的量，可以在读真值前写定），把握 0.6；2,000 次在 98.75% 下每端只靠约 12 次抽取。③ 本稿的描述量跟终点用同一水平，把握 0.6。第 23 轮（11-19 11:20 交付，Codex 579ac66b…、Fable 5.2 cf660f68…，均已读原文）：三问两边的选择完全一致。① 四个终点各用 95%（推翻审查方的倾向）。理由：Bonferroni 保护的是把几个终点合起来的结论，补充说明没有这样的结论；（Fable）在甲–戊状态表下带加宽并不是“更稳妥”，它既让下端 > 0 更难也让上端 < Δ 更难，把结果从甲乙丙与丁都推向唯一没有信息的戊；98.75% 的带宽约多 27%，相当于丢掉约 38% 的场景；W1 = W2 + W4，自由的对比只有三个；nuPlan 的 98.75% 来自它自己的四个参数与 40 个日簇的重抽，名义数字相同不等于实际覆盖相同。② 重抽 20,000 次、百分位区间，前 2,000 行与冻结的矩阵相同、其余由同一个生成器接着抽；理由：状态是门槛式的读数，带端点的蒙特卡罗抖动本身就能改变状态（2,000 次时端点的抖动约 0.06 个标准误，20,000 次约 0.02）。③ 描述量 95%，写成固定数字。审查方没看到的：状态表下水平越高越往戊挤（审查方在初始判断的反方理由里写到了这一点，却没有据此改变倾向）；自由对比只有三个；描述量的水平要写成固定数字以免随终点改动而漂移。审查方的保留（推断）：第 9、10 项的读法在冻结的噪声对照登记里就是按 98.75% 的带写的，不随描述量改成 95%；Fable 的改选条件（nuPlan 的状态按 98.75% 判且要逐状态对照）部分成立，但 nuPlan 开发集上 W4、W1 在 98.75% 下为甲则在 95% 下必为甲（带变窄），所以这个条件不改变选择。这一项推翻用户 21:52 的裁定（98.75%），须用户确认。区间类型的核对（判据写于 2026-11-19 11:23，在运行之前；取 Fable 第 23 轮自己给的改选条件）：用本机已存的 CL259 逐窗总收益（不读真值），取三颗种子平均的逐窗对比 N6 − 基线、S − N6、S − 基线（2,915 窗，不出手记 0），把它当作总体，独立有放回抽 n = 5,858 个作为一个“数据集”，对它做 2,000 次重抽的 95% 百分位区间，重复 2,000 个数据集，记总体均值落在区间下方与上方的比例。判据：三个对比里任何一侧的尾部错误率超过 4%（名义 2.5%）即改用 BCa；否则保留百分位区间。局限：总体是 nuPlan 开发集的经验分布，WOMD 的尾部可能不同；只核独立抽样下的覆盖。审查方的预测：三个对比都不触发，概率 0.75（n = 5,858 时均值已接近正态，除非尾部极重）。核对结果（11-19 11:2x 运行，cl314，脚本 d72dc7ee…，结果 4a4efa4f…，已核）：三个对比两侧的尾部错误率为 2.95% / 3.2%、2.8% / 2.35%、3.15% / 3.05%，覆盖率 93.85%、94.85%、93.8%，蒙特卡罗标准误约 0.35%；判据未触发，保留百分位区间；审查方的预测对。要照实记的一点：总体里 N6 − 基线贡献最大的 3% 窗口占总和的 0.955，覆盖率比名义值低约 1 个百分点，两侧大致对称；总体是 nuPlan 开发集的经验分布，WOMD 的尾部可能不同。草稿 v0.9（57dbba9a…，11-19 11:32，未冻结）：W1–W4 各 95%（改动用户 21:52 的裁定，待用户确认）；本稿定义的量用 20,000 行重抽，前 2,000 行为冻结的矩阵（已核 CL197 statistics_core.py 第 106–107 行的调用形式；探针阶段的种子是 20261114，正式评估按冻结版第 78 行为 20261115）；描述量 95%，写成固定数字；第 9、10 项保持 98.75%（冻结的噪声对照登记第 5 节的读法按这个水平写成），它用到的迁移比在 20,000 行上逐抽重算，前 2,000 行与第 7 项的相同；此前的预测按原问的水平判分。处理记录 7e0dc0ea…（cl315）。审查方的型态 ⑦：区间水平类的三项选择（第 7 项普通种子对的带、终点、描述量）审查方的倾向三次都被两份回答推翻，方向都是“更宽的带更稳妥”；在门槛式的状态读数下这个直觉不成立（带加宽只把结果推向戊）。以后凡是水平、门槛类的选择，先写出“这个量进入哪一条读法、读法是单侧还是双侧门槛”，再定倾向。CL298 完成（最终报告 8371a071…，清单 396 / 396 在本机重算相符；C 在 v3 上完成，STAND-IN 的核对项全部为真，五个恒等式由报告数字复算相符）；替身真值是常速度外推加固定噪声，报告里的 W2“丁”、W4“甲”不含任何关于 WOMD 的信息，不作读数、不更新任何概率。CL306 v0.2（0bc77729…）审查方只读了改动表，不给可执行的判断，执行前与统一入口的规格一起送独立复审。CL308 v0.2（5e17c74b…）审查方通读了全文，接受为头两颗种子的执行规格；裁定六项：共用工作的用时平分；显卡规则由规格的“训练在跑时绝不用训练所在的卡”改回“空闲卡优先，否则剩余显存 ≥ 8 GiB 且 CL286B 已离开该卡”（审查方上一轮读第 5 节时没有看出规格比裁定严；这条关系到用户的训练，用户可否决）；训练保护线（CL308 开始后训练头两个完整 epoch 的平均用时比开始前三个 epoch 多 20% 以上即让出并报告；20% 是操作线，不是科学判据）；隔离首选非特权命名空间，退路为进程内白名单；哪些夹具属于这一波；规格绑定 v0.8、v0.9 的改动不涉及封存之前的运算。执行派发 2bd47c18…，第 49 次推送（CL316，清单 1e8d02da…）之后才发。CL307 的起草方因 cl298_c.py 的 SHA 与 v0.1 的绑定不同而停下询问，审查方同意按 v3 冻结记录（83e952e9…）改绑。用户 11-19 11:42 的裁定（记录 88b08b5c…，cl265 目录）：① 四个终点的区间水平由 98.75% 改为 95%，替代 11-18 21:52 裁定里的 98.75%；② CL308 的显卡规则维持共卡，照审查方的建议（空闲卡优先；否则剩余显存 ≥ 8 GiB，且 CL286B 已离开该卡）。用户没有提到的三处（20,000 次重抽；描述量 95%、第 9、10 项保持 98.75%；预测按原问的水平判分）仍是审查方照第 23 轮两份回答写的，留到冻结时由用户过目。v0.9 正文里“须用户确认”的字样不改（v0.9 已在第 49 次推送的固定清单里），下一版改为引用这份记录。用户 11-19 11:51：重抽 20,000 次定下；第 9、10 项的水平与 P13、P14 的判分水平再问（第 24 轮，cl317），材料包要完整，带上冻结读法里的门槛；用户指出审查方几次问询的材料包都不完整。审查方补全材料包时回到原文核出、此前没有写进任何材料包的事实（已核）：① 第 17 轮的材料包没有写区间水平；Fable 的门槛是按“95% percentile interval”的日级重抽写的，Codex 没有写水平；登记把两边的门槛合并后套在 nuPlan 的名义 98.75% 带上，用户 13:22 在已含“带一律是名义 98.75% 带”一句的 v0.3 上同意。② 冻结的噪声对照登记第 7 节（WOMD 上的改动）没有写 WOMD 的水平；第 5 节的 98.75% 指的是 nuPlan 专用的第 1 节第 6 条。③ P13、P14：v0.4 的独立复审第 9 条原本要求“水平没有记录的，标未知、事后判分留空”；v0.5 的复审第 5 条专门点了这两条（写成时 v0.4 明写 98.75% 只用于终点与噪声对照），给了“不判分或标为事后判分”两种改法，审查方选了后者。审查方 11:45 对用户说“P13、P14 的判分水平没有外部意见”，这句不对。审查方的初始判断（写于 2026-11-19 11:58，第 24 轮派发之前；推断）：问题 1 倾向第 9、10 项在 WOMD 上保留 98.75%，把握 0.5。理由：同一条读法、论文里同一句话在两个数据集上用同一个名义水平；门槛是带着这个水平被同意的。反方：门槛的提出方之一是按 95% 写的；WOMD 上其余全部用 95%；98.75% 的来历（nuPlan 的四个确认性参数）与噪声对照无关；三颗种子同时满足本身已是合取；带越宽，“u ≤ 0.20”与“l ≥ 0.50”同时越难，结果越往“只报数值”挤（与第 23 轮对终点的论证同构）。问题 2 倾向不判分，把握 0.5（看到 v0.4 复审的原要求之后改口；此前审查方写的是 98.75% 事后判分）：水平从未记录，任何水平都是事后定的，而且预测者就是审查方自己。审查方在区间水平类的选择上三次被推翻、方向都偏向更宽的带，这次问题 1 的倾向仍在更宽的一侧，记下以便对照。审查方的型态 ⑧：问询材料包只写当轮问题用到的事实，没有把“被问的量牵涉到哪些冻结读法、那些读法是怎么定的、当时给对方的前提是什么、独立复审对此说过什么”逐项回到原文列出。第 24 轮材料包加了第 3 问（对方列出缺的事实）作为补救。第 24 轮（11-19 12:15 交付，Codex 7d6bd365…、Fable 5.2 1fdf1ed2…，均已读原文）：问题 1 两边都选 98.75%，与审查方事先的倾向一致。Fable 指出而审查方没想到的：百分位带嵌套，对 H 有利的句子在 98.75% 下只会更难，唯一变容易的“l ≤ 0”是不利的句子，所以这个选择不能读成放宽；按 nuPlan 的预测 S 约 0.78–0.85，正跨 0.80，水平不同可能单凭约定让两个数据集落在不同的档；它的选择以 20,000 行为条件（只用 2,000 行就改 95%）。两边的改选条件审查方都回原文核过，不成立。问题 2 两边不同：Codex 不判分；Fable 在 95% 与 98.75% 下都算，一致才判、不一致记“取决于水平”。两边都不同意按一个事后定的水平判分（即审查方 v0.5 以来的写法）。审查方建议 Fable 的规则（在 Codex 的前提下多保留结果明确时的信息），待用户裁定。材料包仍有 8 处缺漏（Fable 第 3 问），其中“第 1 节说全部用 20,000 行、第 2.4 节却原样引了冻结文本的 2,000 次”是审查方没看出的前后不一致；逐项对照两边的改选条件，没有一项会翻转回答。补充说明下一版须明写：第 9、10 项用 20,000 行是对冻结的噪声对照登记第 7 节“2,000 次”的改动。处理记录 cf13bde9…（cl319）。同一时间 CL307 v0.2 的独立复审（ff6a9e4c…）提出 7 条必须改，审查方核了其中 4 条（写入卷与训练卷是同一个 /home、[server path] 整卷挂载与逐文件挂载冲突、N6-1se_flag 这个键与递归标记规则冲突、RUN_1 的失败标志可知时仍启动 RUN_2），全部采纳，交起草方出 v0.3。用户 12:22 裁定：第 9、10 项 98.75%；P13、P14 用 Fable 的规则；并指出材料包几乎次次有疏漏、以后设计或选择出问题都会追溯到材料包，要求严肃反思。草稿 v0.10（3f1734a8…）。反思与规程写在记录 57310db7…（cl320）与索引的常设规则里。型态 ⑧ 的四个原因（推断）：只写当轮直接用到的事实、不从被问的量往下追依赖；凭记忆描述文档现状；不核材料包自身的一致性；把“中立”误当“少写”。第 17 轮没写区间水平、第 23 轮漏了第 9、10 项的冻结读法，都是这一型态。建议在补充说明冻结前，交新开的 Codex 会话回头核第 16–23 轮仍在生效的选择（用户 12:26 同意）。审计交付（12:54，AUDIT_PACKETS_R16_R23.md 465e9ca0…）：19 条 MUST，5 项建议重问：① W1 的基线（第 16 轮材料包把 C-train 的速度门写成未定，让 −32.75 的静止层亏损可以被用来反对 C-train，而草稿 v0.2 已写明 v0 < 0.5 不修正；已核）；② 噪声对照的门槛在 98.75% 下是否成立（nuPlan，冻结登记；须在 CL286B 的真值阶段之前）；③ nuPlan 留出集的主终点与关键次要终点（第 20 轮材料包写“留出集大小相近”，实为 243 个车日对 40 个；第 21 轮两份回答都按约 40 天推算；已核）；④ WOMD 上 W4 为主、W2 为关键次要（第 21 轮问的是 nuPlan 留出集，答案被用到了两个数据集）；⑤ N6 − M1、M2 − C-eval 的带用 95%（第 23 轮漏了它们有自己的读法）。其余多为“在登记文本里披露”。审查方核了①③的事实与②⑤（此前已核），其余未逐条核。审查方的判断（推断）：②最急，其余须在补充说明与留出集登记冻结前完成；③④重开用户 21:52 的裁定。用户 13:04：五项全部重问；19 条 MUST 交独立 Codex 核对，审查方不参与；材料包由独立 Codex 起草，审查方只写派发与把关（cl323、cl324）。在这些结果回来之前，受影响的假设与选择（H10 的终点层级、噪声对照的读法门槛、W1 的基线）都按“待重问”对待，不当作已定。独立核对（13:24 交付，ead3ab16…）：18 条确认为 MUST，21.4 降为 SHOULD；六条由重问覆盖，八条在 WOMD 补充说明 04 里披露，五条归入新的噪声对照补充说明〔11-19 23:20 更正：原写“十二条披露”，与核对报告总表第 311–333 行的 6 + 8 + 5 = 19 不符；把关记录 cl326 第 56 行的“12 条”同错；CL366 回报第 4 节问题 8 指出〕，没有五项之外的重问。核对方另指出：用户 11-17 00:31 已确认解封放在开发集暴露检验之后（审计把它写成了草稿）。材料包 v1 的把关（审查方只读材料包、对照核对方列的必含事实，不回原文核事实）：不通过，7 条须改（匿名化提议方、补句子的用途、补未知一节、核转移赢家的并列规则、种子不可用时的措辞、解封顺序的地位、六格表的权重）；不采纳核对方“写上第 21 轮两份回答各自方案”的建议，以免锚定。
0280| 278	结果回写｜H10
0281| 279	2026-12-04 16:20｜CL259｜nuPlan dev 既有结果复核，三系统平均，mm。S(F0) 相对 C-med(P10) 为 +7.620 [+4.740, +10.500]，相对 CG(F0) 为 +5.916 [+3.452, +8.381]，相对 N6(F0) 为 +2.501 [+0.630, +4.373]。推断：支持。前两项支持 H10 在开发集上的表述。以同信息定步长修正为参照时，最后一项的带跨 Δ，换对象独有的增量能否达到 Δ 仍待定。此处未按翻模态分组。
0282| 280	D:\Codex\2026-10-23\task-5\cl259_direction_prior_selection_controls\REPORT_CL259.md:27、37–43、188、209
0283| 281	SHA256  0704F6C6D00FC6920986F97ABD2E89A294503786270033A348566A30B95CFB37
0284| 282	2026-12-06 12:58｜CL989、CL990｜H10。AutoBot WOMD，三颗种子，5858 个场景，95% 带，mm。Δ_W 为 3.7892810716184755（台账写作 3.789）。
0285| 283	W4（N6 − C-eval，主）为 15.406134165012304 [13.006884237270523, 17.787985834525262]（台账写作 15.406 [13.006, 17.788]），甲。W2（S(F0) − N6，关键次要）为 1.20861750134694 [-0.5734251959133233, 3.0702974815678545]（台账写作 1.209 [−0.574, 3.071]），丁。W1（S(F0) − C-eval）为 16.614751666359243 [14.385435155097298, 18.88857699081466]（台账写作 16.615 [14.385, 18.889]），甲。W4 的点值为 W1 的 92.7%。
0286| 284	推断：支持方向先验在校准之上的收益，削弱换对象能比同信息定步长修正多兑现至少 Δ_W 的解释。W2 的带包含零，上界低于 Δ_W。该结论限于本次 AutoBot WOMD 对比。
0287| 285	D:\Codex\2026-10-23\task-5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json:524–555、573–587、1923
0288| 286	SHA256  1BFB444A3B80B1D681B25C92F3B6F597ABDA45C4036E662448BBFD027277DDC6
0289| 287	D:\Codex\2026-10-23\task-5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md:15–25、33
0290| 288	SHA256  6BA417DF52DC97CBFCBCB28E039FA274FFCB6FA6B513904770A676BB96856B51
0291| 289	2026-12-11｜CL999H、CL1009｜H10。AutoBot nuPlan 留出集，243 个合格车日、243 段录制、4817 个合格窗、4081 个可替换窗。三秒 Top-1 ADE，三系统均值，mm。
0292| 290	主终点 N6 − C-med 为 +2.530，日级带 [+0.396, +4.664]，聚类带 [+0.738, +4.322]。关键次要终点 S − N6 为 +3.794，日级带 [+1.981, +5.608]，聚类带 [+1.755, +5.834]，逐系统 +5.001、+4.545、+1.837，第三个系统零在两带内。S − C-med 为 +6.324。S − A-S 为 +7.076，零在两条带下方。N6 − M1 为 +0.126，零在两条带内。
0293| 291	推断：支持。选择在 N6 之上有正增量，点值超过 Δ，两条带都包含 Δ。与 WOMD 分开表述。对原生输出的总收益中，校准与 N6 合计仍占大半。补充分析中 minADE@6 的 N6 − C-med 为 −2.071、S − N6 为 +2.642，三系统只报点值。该分析给所有模态施加同一平移，主结果限于三秒 Top-1 ADE。
0294| 292	D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md:10–15、33–36、43、62–65
0295| 293	SHA256  F21C2C8A0CBA7A06B8DE57DFD7C4E2027C9AD9C98BF40F7E1B8334F06F31C048
0296| 294	D:\Codex\2026-10-23\task-5\cl1009_gate_7b_reading_20261211\GATE_CL1009_7B_HELDOUT_READING.md:13–14、18
0297| 295	SHA256  1DFE8C15CE9841B88E0962A55AF09EA3EFF2AE42A05DF2F9A7907285B1787A2D
0298| 296	2026-12-11 14:41｜CL259｜H10。nuPlan dev，供体位移对照复核，mm。S_donor(F0) 相对 C-med 为 +4.381 [+1.814, +6.949]。E7 即 S(F0) − S_donor(F0) 为 +3.239 [+0.856, +5.622]，甲。第三个系统为 +1.815 [−1.836, +5.466]，戊。推断：支持。用本窗先验挑选供体位移仍有收益，本窗位移又带来正增量。该对照和 S − N6 的参照臂不同。
0299| 297	D:\Codex\2026-10-23\task-5\cl259_direction_prior_selection_controls\REPORT_CL259.md:28、37–39、53
0300| 298	SHA256  0704F6C6D00FC6920986F97ABD2E89A294503786270033A348566A30B95CFB37
0301| 299	2026-12-11 18:16｜CL1005、CL1016｜H10。AutoBot nuPlan dev，多对象探索性补充，k 依次为 2、3、5，mm。S_k − N6 为 +2.431 [+0.300, +4.562] 乙、+2.572 [+0.322, +4.822] 乙、+2.455 [−0.216, +5.127] 戊，原读法未定。S_k − S(F0) 为 −0.070 [−1.598, +1.458]、+0.071 [−1.773, +1.914]、−0.046 [−2.441, +2.348]。推断：待定。相对单次选择的三个增量均未显示 Δ 量级优势，保留原设计对 S_k − N6 的判定。
0302| 300	D:\Codex\2026-10-23\task-5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md:31–37、51–55
0303| 301	SHA256  1F5297C60E7D39CDF4070401078D9E9E4EBA056D5900B48C8004E98D0B0DFAA5
0304| 302	D:\Codex\2026-10-23\task-5\cl1016_cl1005_dev_gate_and_ndp08_placement\GATE_CL1016_CL1005_DEV_AND_NDP08.md:26
0305| 303	SHA256  C4FB617332FC8C35A346AD41B247185E216EF1F793549E20C6D990629D62DD0E
0306| 304	2026-12-11 11:54｜CL1006｜H10 机制。探索性合成核对，六模态、30 帧、每行 200,000 次。按被打分输出取位移，D > g 与 D < g − B 的违反数均为 0。按同一模态取位移，依尺度 0.02、0.1、0.5、2.0 排列，minADE6 违反数为 1379、6480、27770、59344，Top1 为 817、4099、19646、31478，全部在切换处。推断：支持。合成核对支持按被打分输出定义位移的投影界。该结果只涉及界的适用条件，不能单独证明执行器的收益。
0307| 305	D:\Codex\2026-10-23\task-5\cl1006_synthetic_dleg_example\RESULTS_SYNTHETIC_V0_20261211.txt:2–11
0308| 306	SHA256  6200B961C59AD151978BFA5C9B9B0D5A3789CCFE299B4914FF4321E190FF7E30
0309| 307	2026-12-11 14:04、14:12｜CL989｜H10 机制。投影—符号 S1，AutoBot WOMD 评估集，六模态删除。误差增加超过 1 mm 的删除中，投影为负的比例 L 取三颗算术平均为 0.8929839434706445（台账写作 0.893）。K 为 0.9111376082223125（台账写作 0.911），p 为 0.9462813657022231（台账写作 0.946）。未切换、切换的 L 依次为 0.951500116877917、0.18813855962440762（台账写作 0.952、0.188）。
0310| 308	20261006、20261007、20261008 的 L 依次为 0.8914993764331979、0.8844308943089431、0.9030215596697925（台账写作 0.8915、0.8844、0.9030）。补充件记载 reached 0.80，seed_qualifier 为 false，windows_aligned 为 true。原报告读法 Confirmed。
0311| 309	L 的描述性 95% 窗口聚类自助区间为 [0.889332538363786, 0.8964954967674401]（台账 12-11 14:04 写作 0.889–0.897）。科研（8）于 2026-12-13 13:48 核定，区间上端向外取整，无判断依赖 0.8965。推断：支持。有害删除中投影为负的比例达到登记档位，支持方向投影这一机制前提。S1 未检验决策时能否预测方向或选出动作。
0312| 310	D:\Codex\2026-10-23\task-5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json:94–116、1271–1277、1308–1309
0313| 311	SHA256  487A8AFF3E71BA8055643060AB8B471DC71C0CAEF4FD00631ED7E10C0691D481
0314| 312	D:\Codex\2026-10-23\task-5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_SUPPLEMENT_20261211.json:3–7、81–82、198–199、315–316
0315| 313	SHA256  0AB452D75D2ED74FF38F470D20C635E9005311B38DEEE2EDF7C4234C65546282
0316| 314	2026-12-11 14:11、14:41｜CL999H、CL1009｜H10 机制。AutoBot nuPlan 7b，按修订后解读件。有害删除中投影为负的比例 L 在留出集为 0.916，逐系统为 0.918、0.914、0.915。dev 对照均值为 0.918，逐系统为 0.922、0.919、0.913。两组窗口总体不同。留出值仅作描述性补充，不出 S2 读数。推断：支持。留出集的比例与开发集方向一致，只作描述性证据，确认性站点仍只有 WOMD。
0317| 315	D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md:66–67
0318| 316	SHA256  F21C2C8A0CBA7A06B8DE57DFD7C4E2027C9AD9C98BF40F7E1B8334F06F31C048
0319| 317	2026-12-18 20:07｜CL1328（WF-MAIN-CL1313-a01）｜H10。Wayformer WOMD 正式首读，三颗种子均过门，各 5858 个场景，同场景等权合并，95% 场景配对带，mm。Δ_W 为 2.701847849872568（台账写作 2.702）。
0320| 318	W4（N6 − C-eval）为 0.5875927554988514 [0.20385689922465605, 0.9619173117394414]（台账写作 0.588 [0.203, 0.962]），丙。W2（S(F0) − N6）为 1.4450808865979718 [0.8288016987250114, 2.08576663196448]（台账写作 1.445 [0.828, 2.086]），丙。W1（S(F0) − C-eval）为 2.0326736420968237 [1.24521882240382, 2.8301382553041097]（台账写作 2.033 [1.245, 2.831]），乙。W4 的点值为 W1 的 28.9%（点值比，无带）。逐颗 W2 依次为 0.821394036138886、1.1775891798054332、2.336259443849596（台账写作 0.821、1.178、2.336），带下端依次为 0.23828533515388994、0.5204794202623281、0.914105622984889，均大于零。
0321| 319	正负部分解（按 12 月 17 日五模型共用裁定计算的描述量，原全集权重）：净多改善 E[a] 为 2.924308637439391（台账写作 +2.924），净少损失 E[b] 为 −1.4792277508414196（−1.479）；h_S 5.070061532209196（5.070），h_N 3.590833781367776（3.591），p 4.529489412844826（4.529），q 1.8108773440011776（1.811）；事后二选一对照 R 为 −2.145752894769805（−2.146），逐颗 R 依次为 −3.1967543657383497、−2.0054266559502913、−1.2350776626207733（−3.197、−2.005、−1.235）。执行替换窗数依次为 1015、1446、965，空菜单每颗 2611 窗。
0322| 320	推断：待定。W2 为正且带下端高于零，支持换对象在同信息定步长修正之上有正增量；带上端低于 Δ_W，削弱“多兑现至少 Δ_W”的解释。W4 亦为丙，与 AutoBot WOMD 的 W4（甲，点值为 W1 的 92.7%）不同，两模型的差别未经交互检验。R 为负，表示允许 N6 事后逐窗退回校准时，S 在该样本上平均落后；E[b] 为负，表示 S 相对校准的受损幅度大于 N6。结论限于本次 Wayformer WOMD、S(F0) 与 N6 两种策略及三颗固定检查点，带不含重训变异。正负部分解在本模型读数之前写定，属描述量，不套原阳性判据。
0323| 321	D:\Codex\2026-10-23\task-5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt:3
0324| 322	SHA256  75DEDA6498D5C7D62C7941F14B6A9633F0481AED856E5ADC1E4E5B51BAB86964
0325| 323	D:\Codex\2026-10-23\task-5\cl_mainline_next_after1328_20261218\WAYFORMER_WOMD_FIRST_READ.md:8、16–22、25
0326| 324	SHA256  5F42B7040C21F25BC80D2D760C801EABD0B330F185C0B79B3F25084A6D3D8761
0327| 325	D:\Codex\2026-10-23\task-5\cl1320_keyan10\RECORD_CL1320.md
0328| 326	SHA256  E6A3A4876757D332B40D30D588B7FED81555041869A8D77DE346C561394398BC
0329| 327	D:\Codex\2026-10-23\task-5\cl1320_keyan10\OWNER_SECTION2.txt
0330| 328	SHA256  BC4287382F3E7898C9F6E4D49E2DA2E252A6A69CFC48F4C4DB175EE67704B191
0331| 329	D:\Codex\2026-10-23\task-5\cl_mainline_next_after1328_20261218\CLOSE241.txt
0332| 330	SHA256  E691D472AF469BEB7E97D1032D869298A5A228003F1DFF3CEBE5A1FACFBC590F
0333| 331	D:\Codex\2026-10-23\task-5\cl_mainline_claude_takeover_20261219\backfill\LEDGER_SNAPSHOT_BEFORE_20261219.txt:270
0334| 332	SHA256  EEF6F1D2DEE19C8A0FAC989A3D851FDA9F7E59FA9D280C66EC500E2170A3E211
0335| 333	2026-12-18 00:37｜CL1323｜H10。AutoBot WOMD 旧表补算（看过结果后提出的事后描述；241 原保管端一次读三张旧表），三颗等权，mm。W2 复现 1.20861750134694。净多改善 E[a] 为 0.1977115662836162（台账写作 +0.198），净少损失 E[b] 为 1.0109059350633238（+1.011）；h_S 18.379526251730095（18.380），h_N 19.39043218679342（19.390），p 16.057200418655754（16.057），q 11.762053135958977（11.762）；事后二选一对照 R 为 −18.18181468544648（−18.182）。逐颗 E[a] 依次为 0.2814214559955721、−1.6622068226012219、1.973920065456491（+0.281、−1.662、+1.974）；E[b] 依次为 1.6870603908264172、1.5925396855852583、−0.24688227122169693（+1.687、+1.593、−0.247）。
0336| 334	推断：无关。不改变 W2 为丁的原判读。07 的 E[a] 为负、08 的 E[b] 为负，逐颗符号不一致，不能写成模型级的“多改善”或“少损失”结论。R 为负，表示 S 在该样本上平均落后于 N6 的事后二选一。
0337| 335	D:\Codex\2026-10-23\task-5\cl1323_keyan10\AUTOBOT_WOMD.tsv:2–5
0338| 336	SHA256  4E160F8749C6B2256E95CEF9E564C40AF141E7CE924A844F55E01669D3372701
0339| 337	D:\Codex\2026-10-23\task-5\cl1323_keyan10\OWNER_ARM.txt
0340| 338	SHA256  908810FE571E4E2416AB1DF1E58F99417F547A9738C9295F8CDC973983B60ADC
0341| 339	D:\Codex\2026-10-23\task-5\cl1323_keyan10\SUMMARY_CL1323_r2.md
0342| 340	SHA256  18922F5593CC755BD06F9783217821CE6251BC2A919ED590A7CD68AFAD7D56E8
0343| 341	2026-12-19 01:44｜CL1329（#9813）｜H10。AutoBot WOMD 三张旧表各再读一次补 T_off（事后描述；W2 与 D_A 三颗复现），mm。T_off 逐颗为 0.24846869770852092、0.48335033161757834、1.900720735668895，三颗等权 0.8775132549983314（台账写作 0.878）。以下取读表六位小数：等权 D_A（S 出手窗内的 W2 贡献）1.140733，D_off +0.067885；u 0.404814，v 0.472699；出手部分净多改善 a_A 0.602526，净少损失 b_A 0.538207。逐颗 a_A 依次为 0.416558、−1.398271、2.789290；b_A 依次为 1.573728、1.373126、−1.332233。
0344| 342	推断：无关。不改变原判读。T_off 等权值高于 0.813194、低于 1.953927，按读数前写下的分界，出手部分净少损失仍为正但小于净多改善；逐颗符号不一致（07 的 a_A 为负，08 的 b_A 为负）。首版读表把 u、v 表头对调，已更正，数值未变。
0345| 343	D:\Codex\2026-10-23\task-5\cl1329_keyan11\arm_toff\RECEIPT_TOFF_9813.json:1
0346| 344	SHA256  1124D9F0801B6E25E51DBFF88D839DD6416A378B5477E18C54D61C520C9DC20D
0347| 345	D:\Codex\2026-10-23\task-5\cl1329_keyan11\arm_toff\TOFF_READ_02.txt:4–10
0348| 346	SHA256  F56C9F8E1F70DF34FAE34F3483E76F9D9C91302C95933C9142D16EFE20AD13C6
0349| 347	D:\Codex\2026-10-23\task-5\cl_mainline_next_keyan11_active_20261218\NEXT_KEYAN11_DA_TOFF_r2.md:90
0350| 348	SHA256  D6520E8CD7FA22D976A62C8CB487C05D0938C106F10AFE140F6BEEB476BE923D
0351| 349	D:\Codex\2026-10-23\task-5\cl1329_keyan11\OWNER_20261218_2315.txt
0352| 350	SHA256  6B3FFF5A196FF482CBAB980D89391504683BE7BECB08BBB988473AABD0957E2C
0353| 351	待科研（8）判断｜尚未归入 H
0354| 352	2026-12-13 13:48｜科研（8）第一遍归类结果。下列原记录保留，已归类的条目不再待判。
0355| 
0356| [...]
0357| 
0358| 11734	2026-12-20 14:38｜Claude 对话｜独立复核主线总表（二）MAINLINE_BOARD_20261220.md（6087c16e…）与复核（二）REVIEW_MAINLINE_BOARD_II_20261220_r2.md（2d6ff840…）
0359| 11735	- 两文件 SHA 本机实算与所报相同；总表全文、复核全文、RECHECK.txt、recheck.py 已读。用云端计算单元从 READINGS.json（1bfb444a…）、WF_SUMMARY_ONLY.txt、contrasts_theta.json.indexed 独立复算：AutoBot WOMD 三颗 H 72.341/66.275/86.701（均 75.106），R(0.1) 均 0.9845，T 均 0.4142（逐颗 0.462/0.361/0.419），T′ 均 0.4151，换位供体比 0.791；S−S_donor +6.672，S_donor−N6 −5.464，N6−M1 −0.520，S−M1 +0.689；Wayformer N6 对 C_train +0.111（逐颗 0.229/0.038/0.067），S 对 C_train +1.556；留出 S−A-S 7.076、S−W-S 1.989/1.608。均与复核（二）相符。
0360| 11736	- 两份文件都漏报的登记量（已核原件）：AutoBot WOMD 同次数扰动搜索的幅度曲线。N1 的 ρ 在 0.1/0.3/1/3 m 为 0.063/0.178/0.543/1.194，N1b 为 0.095/0.268/0.789/1.626；窗级 P_w 与 H_w 的 Spearman 0.81–0.89。噪声登记 v1.0 第 92 行规定更大幅度“只作曲线展示”，nuPlan 写作备忘规定曲线须与 0.1 m 登记句并列报出。三方事先预测 ρ(3 m) 为 Codex 0.42、Fable 0.30，实测远高于此。0.1 m 到 1 m，P̄ 与最坏损失接近（4.66/4.78 至 40.8/47.4）。推断：事后上界的大小与窗间分布大体由窗口本身决定，换对象并不特殊；复核（二）“等量搜索削弱了搜索解释”只对 0.1 m 成立。
0361| 11737	- 复核（二）列为“最重视发现”的 R_self 98.45% 对 T′ 41.51%：这是已登记、已读的 N2/第 1a 步读数（总表与备忘均已有）。噪声补充说明 03 冻结稿第 39、77 行撤下了对 1−R、T、R−T 的成分解释。0.1 m 下 H′/H 1.0009、秩相关 0.996、同赢家 0.898，R 接近机械必然。可写的是 T 本身：WOMD 41%，nuPlan 开发 51–56%。
0362| 11738	- 留出登记对照中两份文件都未引用的：N6−W-N6 系统级 +3.600，日带 [1.964, 5.237]、聚类带 [1.484, 5.717]；录制内 +3.867。N6 自身择时相对难度择时的优势大于 S 的（1.989/1.608）。复核（二）“保留排序改难度挑窗仍胜 N6”是拿换了择时的 S 去比保留自身择时的 N6，混入了择时差。M2（用供体窗预测照 N6 规则）在 WOMD 为 −16.603，留出为 −8.261，带均低于零，说明 N6 的收益依赖本窗自身预测。
0363| 11739	- 同意：Wayformer 校准参照敏感（B−W3 带 [−0.825, −0.136] 排除零，登记参照 C_eval 弱于 C_train）。N6 定义据补充说明 04 第 361–363 行为逐速度层固定主轴加符号。139 时间勘误（12/23 23:55:50 机钟）正确。DenseTNT 优先。
0364| 11740	- 建议（推断）：DenseTNT 首读前封存逐项预测，把三格看数后的模式变成样本外检验。再用现有汇总做幅度匹配的扰动读数：对比换入菜单的最坏损失或均匀均值与扰动菜单。
0365| 11741	- 未核：总表的六机现场、7b 代码对比、HP07 以外的服务器状态；换入菜单 W 与均匀均值的 AutoBot WOMD 汇总未查到。
0366| 11742	
0367| 11743	2026-12-20 15:18｜Claude 对话｜审阅三方复核 cl_mainline_fable_three_questions_20261220\REVIEW_r2.md（e67ba6ac…）、VERIFIED.txt（391c43f5…）、DENSE_PRIOR.md（e05be985…）
0368| 11744	- 已读 REVIEW_r2 全文、VERIFIED 全文、verify.py 取数段、DENSE_PRIOR 全文、REQUEST_r4 全文、summary30.py 表头；ANSWER.md 未通读。从 REPORT_CL286 与 CL182/152/167 原件独立取数：nuPlan 开发三颗替换菜单 H/W 为 0.729/0.741/0.737；扰动菜单 1 m 的 P/L 为 0.745–0.813，3 m 降至 0.30–0.37。
0369| 11745	- 匹配最坏损失：弦混合复现对方（全对象 0.769，单对象 0.678）；改用相邻两档间幂律插值得 0.823 与 0.737，匹配幅度约 1.3 m 与 1.7 m。差额约 18–23%，取决于插值假设。
0370| 11746	- 本轮发现的已有证据（CL247，nuPlan 开发、AutoBot、探索性）：H_nat 194.369 对替换 H 63.899（约 3 倍），而同先验原生重排 R-native 实得低于 S-PI（配对差 med 版 −2.228 [−7.141, 2.685]、mean 版 −7.029 [−13.070, −0.989]）；S-PI-med 出手窗 12.8% 翻到另一原生模态，占兑现收益 48%。WOMD 12a：原生菜单供体/反号/旋转 0.793/0.774/0.064，替换菜单 0.791/0.693/0.138。
0371| 11747	- 我的判断（推断）：事后空间大小不按决策价值排序动作集；反号 69% 对旋转 14% 表明位移集中在误差轴上且大体不分正负，与原生模态同型；匹配损失的差额可由单尺度菜单的几何饱和解释，不足以认定有利响应结构；决策时菜单替换对照（S_donor、R-native）比事后匹配更能回答“换对象是否特殊”。
0372| 11748	- 我上轮的错误（对方纠正成立）：“R 近乎机械必然”不对；“换对象没有特殊之处”说过头；“M2 说明 N6 收益依赖本窗预测”过强。
0373| 11749	- 范围缺口（已核原件）：DenseTNT T1 的导出口径（REQUEST_r4 第 7 条、summary30.py 表头）只含主表八列与补表分解，不含 H、H_nat、E9、T；此前总表已记 Wayformer WOMD 首读未列 H、ρ，故 WOMD 上“H 衡量什么”目前只有 AutoBot。
0374| 11750	
0375| 11751	2026-12-20 15:46｜Claude 对话｜审阅 cl_mainline_native_review_20261220\REVIEW_r3.md（1d5163f9…）
0376| 11752	- 已读 REVIEW_r3 全文、留出位移补充登记第 25–82 行；从 displacement_v11.json.indexed、RESULTS_CL891.json、CL259 SUMMARY.json、action_rates.json 独立取数。留出两组（均未变 2.710/0.119/2.590；只变最近原生 2.476/2.246/0.230）与 G′ 分解复算相符。
0377| 11753	- 我接受的纠正：上轮引了 CL247 补充版（全部窗，194.4、−2.228/−7.029），主版是同资格 165.908、−4.715 [−10.057, 0.627]、−6.061 [−9.975, −2.146]；“12.8% 把另一模态推上首选”错，12.8% 是最近原生轨迹改变，最高概率编号改变仅 2.09% 且贡献 −0.087；“替换位移自我约束”被 CL259 频率统计挑战；反号保留不能推出同窗双向；DenseTNT/Wayformer 的 E9、T 已在计算链内，缺的是交付范围。
0378| 11754	- 对方漏处（已核）：留出四格中“两标志都变”格三颗均满足显示门槛（212/161/193 窗），均值 X 1.180、Y 0.551、D 0.628；三格 D 合计 3.448，对 C_x 3.465。
0379| 11755	- 新发现（已核数字，解释为推断）：留出 N6 出手 1349/2971/3015 窗（28.0%/61.7%/62.6%），开发嵌套为 1525/1529/1668（52.3%/52.5%/57.2%）；06 颗出手率减半，同颗 W2 最大 5.00、N6−C 最小 1.59；07、08 两颗 W2 均值 3.19。留出 W2 三颗登记判读不变，但机制分解由 06 颗主导（未变格 D 3.314/2.733/1.724）。
0380| 11756	- 假设（推断）：留出 W2 大部分来自 S 出手而 N6 不出手或出手得不到收益的窗口；用 Z 检验，主观概率 0.6 认为仅 S 出手部分（6.324−Z）大于同时出手部分（Z−2.859）。CL259 开发：N6 出手窗亏损 49.93%，S 43.80%，决策时方向命中率接近一半，可作第一层与第二层的桥。
0381| 11757	
0382| 11758	2026-12-20 16:27｜Claude 对话｜审阅 cl_mainline_q6_seed_review_20261220\REVIEW_r2.md（d262f99e…）
0383| 11759	- 已读 REVIEW_r2 全文、CL1225 裁定全文；从 Q6 原端汇总（ssh_log 10200 stdout）、o3_pairs.json、b2_auc.json 独立取数：S_k−N6 为 3.4365/3.1883/2.6712，S_k−S 为 −0.3576/−0.6059/−1.1230（带均跨零）；N6-1se−N6 为 +0.052/+0.982/−0.041（合并 +0.331，无带）；S 出手对原生误差的加权 AUC 0.920/0.799/0.915，N6 为 0.510/0.545/0.530。均与对方相符。
0384| 11760	- 本轮整合（推断）：留出 W2 超过 Δ 的两颗各有一种 N6 门病理：06 出手率 28%，W2 来自净多改善 +4.540；07 严门多选窗净均 −2.234，W2 来自净少损 +10.243。08 门稳定（1se−N6 −0.041），W2 1.837，与 WOMD 的 1.209、1.445 同量级。假设：参照门不失效时 W2 约 1.2–1.8 mm。
0385| 11761	- 本轮整合（推断）：S 的出手集高度偏向原生误差大的窗（AUC 约 0.9），N6 与误差无关（约 0.5）。假设：替换菜单的决策时价值相当一部分在“标出哪里会错”。建议开发集门与动作交叉 2×2（S 门/N6 门 × S 动作/N6 修正）。
0386| 11762	- Q6 与第一层的联系（已核）：CL1005 开发 H_k/H_1 随 k 升至约 1.13–1.25，H′_k/H_k 维持 0.76–0.82；CL1183 WOMD H_k/H_1 为 1.12/1.18/1.25；实得 S_k−S 在三域均无可靠增量。同一策略族内又一例“事后空间变大、实得不变”。
0387| 11763	- 扩模型：CL1225 规定 S_k−N6 阳性即触发，已满足。科学上 S_k−N6 = W2 + (S_k−S)，信息主要在 S_k−S；此事是负责人的裁定，建议把这一点和成本带到他面前。
0388| 11764	
0389| 11765	2026-12-20 17:03｜Claude 对话｜审阅 cl_mainline_gate_action_20261220\REVIEW_r4.md（9661f455…）与 Fable 5.2 原答（90843278…）
0390| 11766	- 已读 REVIEW_r4 第 1–190 行与 Fable 原答全文。
0391| 11767	- 我撤回上轮的统一假设（参照出手门病理解释留出大 W2、门正常时 W2 约 1.2–1.8）：07 与 08 的 W2 差 2.708 中 2.438 来自 S 对 C 更高；07 换 1se 后 S−N6 仍 3.563；“门正常”缺少不依赖 W2 的定义。
0392| 11768	- 已核算术：多对象下不能被供体残差复现的事后空间 H−H′，开发集 k=1 为 14.30，到 k=2/3/5 仅增 0.94/1.00/0.52；WOMD 15.89，仅增 0.79/0.90/1.74。实得 S_k−S 开发 −0.07/+0.07/−0.05，WOMD +0.46/+0.78/+0.35，均在这一小量级内。
0393| 11769	- 新假设（推断）：07 按真实误差五分位的出手分布，S 为 0.3%/13%/28%/29%/30%，N6 各档约 18–22%；N6 并非漏掉高误差窗，而是在低、中误差窗也出手并亏损。S 的打分以预测误差为上界，可能隐含“位移是否大于误差”的判断。建议开发集交叉分析加不用标签的代理门（菜单位移离散度、预测残差模长、自车速度），按同出手率对齐，可得到一个可部署的建设性结论。
0394| 
0395| [...]
0396| 
0397| 12394	2026-12-23 18:48　施教授面谈意见（负责人 18:32 转述）的核对与判断；新假设 H11；给统筹的说明（NOTE_TO_COORDINATOR_DECISION_SCALARS_AND_SPEED_TABLE_20261223.md，填时后 ded9e634…）待负责人确认
0398| 12395	- 负责人原话存 T5\cl_mainline_mechanism_20261223\OWNER_PROF_MEETING_20261223.txt（814cf486…）。三点：结果参差不齐可能出自数据集，nuPlan 与 WOMD 里激烈的场景不多；认可 N6，认为当基线是大材小用，将来可拿到实验室另一个项目（负责人称 Open F1）用赛车数据试；本课题继续做，要深挖，特别是机制的分析和概括。
0399| 12396	- 已核的事实：① 已读的三个 WOMD 模型读的是同一批 5,858 个场景（AutoBot：CL989 READINGS.json 的 read_census；Wayformer：本台账 12-18 20:07 条；另一模型：合同 R3 第 25 行保留 5,858 个 ID），可替换的子集各模型不同。② 两个数据集里被预测的都是采集车自己（WOMD 为 SDC，合同 R3 第 25 行）。③ WOMD 原文写明该数据按交互场景挖出，含近距离与高加速度的交互（arXiv 2104.10133 第 3.1 节，网页查证）。
0400| 12397	- 本日首次逐格读出的既有登记汇总（AutoBot nuPlan 留出，12-11 读取的 registered 汇总：difficulty.json be286a70…、speed.json 2b7af28e…；只有点值，登记标注为“看过 dev 收益之后设计的次要描述”；三系统均值由 Claude Science 复算，mm）。速度三档（静止 v₀<0.5、低速、行驶 v₀≥5；窗数 1639、1190、1988）：C-med − S0 为 0.384、10.302、27.388；N6 − C-med 为 −0.237、2.698、3.820；S − N6 为 1.184、2.521、5.348。P_diff 五分位（决策时预测难度）Q1 至 Q5：原生 H 为 50.8、52.1、78.2、87.2、96.6；N6 − C-med 为 3.4、3.6、4.7、0.5、3.9；S − N6 为 4.5、0.8、4.5、5.1、6.4。L 三档：H 为 53.0、78.8、90.3；S − N6 为 5.9、3.9、5.7。
0401| 12398	- 判断（推断）。数据集解释分两层。作为“几个模型为什么参差不齐”的解释，不获支持：三个模型看同一批场景，数据集成分在三格之间不变，跨模型的差别不能由数据集单独造成；各格读数见总表（五）第 3 节，模型一侧的待检解释在第 5 节，读前预测在第 8 节。作为“效应多大、出在哪类场景”的说法，有部分迹象：留出一格里静止窗占三分之一而三项都接近零，三项随速度档上升；但按预测难度和按拥挤程度，事后空间升高，N6 − C-med 与 S − N6 没有随之拉开。限制：只有一格，只有点值，这几个分档都不等于“激烈”。
0402| 12399	- 对 N6（数值取自咨询包 A 部分，Claude Science 复算）：W4 相当于参照 Δ 的 0.22 倍（Wayformer WOMD）、4.07 倍（AutoBot WOMD）、0.79 倍（AutoBot nuPlan 留出），另一格见内部件。同一先验的十个直接修正里，N6 在 Wayformer 排第 9（0.588，最高的 CG(F0) 为 1.050），在 AutoBot 排第 2（15.406，最高的 M1 为 15.926）。留出一格 minADE@6 下 N6 − C-med 的点值为负（12-11 条）。推断：N6 的收益随底座留下的可预测残差而定；它是登记下来的对照臂，不是这一族里处处最强的一个；要带到别的数据上做方法的，是这一族修正，不是 N6 的固定步长。
0403| 12400	- 新假设 H11　数据集温和（施教授 12-23 提出；未检验）。表述：现有两个数据集里激烈场景少，所以三种用法拉不开、跨模型方向不齐。与 H10 的关系：H10 与总表（五）第 5 节预言 S − N6 随预测残差强弱而变，H11 预言随场景动态而变；一张两向分档表可把两者分开。读前预测封存在 T5\cl_mainline_sj_20261223（SJ_MECHANISM_STRATA_20261223.md，4a909865…），本条不抄内容。
0404| 12401	- 给统筹的说明（过门 PASS，声明 12 条）：① MTR、NDPNet 的 WOMD 首读，在每颗私有记录里多留三个逐窗决策量（N6 的决策分数、预测残差的范数、S 所选位移的范数），不改登记读数；② 读后五个 WOMD 格各出一张按自车速度三档的表，MTR、NDPNet 另按决策分数绝对值分三档；只用已存的逐窗收益与无标签输入。均属审查方补充，待负责人确认后转。依据：MTR 首读程序 staged_r10.py 第 189、192、200 行，每颗记录现存逐窗各臂总收益、S 的选择与出手标志，没有决策分数。
0405| 12402	- 未核：NDPNet 首读程序逐窗存什么；读后不接标签能否重建预测残差（取决于各折系数与 F0 特征有没有存）；MTR 的投影、剖面、终点误差几份记录没有逐个读；Open F1 项目的数据情况，过往对话里未查到；WOMD 各格目前没有任何分档数值。
0406| 12403	- 我的差错：12:29 一条误用繁体字写入本台账；封存判断件里手写的时间“18:50 前后”没有读钟，文件在 18:47 之前已提交，以本条时间为准。
0407| 
0408| [...]
0409| 
0410| 12466	2026-12-24 00:13　负责人 00:08 三点答复：H11 的范围更正；贡献句的写法（可以写“提出”，边界说清）；审稿人会问数据集温和，要有准备；补充件一已转发（原话存 T5\cl_mainline_owner_20261224\OWNER_REPLY_WORDING_H11_20261224.txt，efe20dff…）
0411| 12467	- H11 范围更正：负责人说明，施教授“可能出自数据集本身”这句话，是在看“按场景或窗口复杂度比较 N6 与 S 谁更好”的结果时说的，不是指课题和实验的全体；12-23 18:32 的转述不够清楚。据此 H11 的表述改为：按复杂度分档时，N6 与 S 的差没有清楚的规律，可能是因为数据集里激烈场景少、分档覆盖的范围窄。旧表述里的“跨模型方向不齐”删去（旧表述留在 12-23 18:48 条）。状态仍为未检验。
0412| 12468	- 对 18:48 条判断的影响：第一层（三个模型读同一批 5,858 个场景，数据集不能单独解释跨模型的差别）事实不变，但它回应的不是教授的原意，不算与教授有分歧。教授这句话对应的是留出一格的分档表：按预测难度、按拥挤程度，S − N6 没有拉开；按速度有梯度（一格，只有点值）。
0413| 12469	- 贡献句写法，更正 12-23 21:16 条与把关记录第四节“不可以写”的前两项。负责人的意见：“不要这么死板。因为文献检索的结果显示几乎都是其他领域的，我们在我们自己的领域，或者说我们课题的related work里面‘提出’，‘首次提出’或许是成立的。不是说我们要否定我们的贡献，只是我们需要把边界说清楚。”我的判断：他是对的。我把禁令写在了动词上，应当写在范围上。
0414| 12470	- 改后的规则（审查方拟定，待负责人确认）：① 可以写“提出”或“引入”，宾语是我们的具体构造（同先验的一次前向修正这一对照臂；事后上限、安慰剂未来、同先验修正、实际换对象这一套审计流程），并带领域范围（轨迹预测的对象选择）；② “首次”带“据我们所知”，以补充件一的结果和 Peisen Yang 那篇封存稿为条件；③ 相关工作里引用别的领域的同类对照，这是边界的一部分，投 ICML 或 NeurIPS 时审稿人来自这些领域；④ 仍不写不带范围的一般原则由我们首创；⑤ “提出”的是对照与审计流程，不把 N6 当独立方法提出，与 12-11 的审计型定位一致。用分母表写比例这一项不变，它是数据口径问题。
0415| 12471	- 我的差错：这与 12-04 负责人纠正过的 RECTOR 一例是同一类（因为别处有相近的句子就把贡献句写成不能写），记一次重犯。改法：对贡献句只写“在什么范围、什么条件下可以写”，不写“不能写”。
0416| 12472	- 审稿人会问“基准太温和，平均数盖住难例”：负责人同意要有准备。我的方案（待负责人确认，未派发）：① 先出一张不读标签的范围表，两个数据集的评测窗口在自车初速、历史段内纵向加速度与横摆角速度的峰值、最近对象的距离上的分位数与尾部占比；② 据此事先定档并封存预测；③ 首读之后，在已同意的速度分档表上加这几个轴，报各档的 W4、W2 及其带。排在三个模型的首读之后，不占首读的机器与人手。理由：现有三种分档（速度、预测难度、拥挤）都不等于“激烈”（18:48 条已写），要先量出范围有多宽才能检验 H11。
0417| 
0418| [...]
0419| 
0420| 12495	2026-12-24 00:49　把关：深度查新补充交付（补充件一）收下，“首次”的条件落定　GATE_NOVELTY_SUPP01_20261224.md 7ea142ca
0421| 12496	- 交付（会话「深度查新（同先验修正）」）：补充报告 f9ac2391（已过门）；补充检索日志 26cfe6b5；验收计划 c4ed5432。
0422| 12497	- 实测与复算：三份摘要与交付说明相同，回执结尾通过；卡片 A 1、B 17、C 7；返回 2442 篇，读到正文 276 篇，没有正文 163 条；276 份存档都是正文（最短 9081 个字符）；对照存档核了 4 张卡片（S-A01、S-B01、S-B02、S-B04）的冻结状态、比较目的和表内数字，属实；最后的记录与复核读者不同的有 2 篇，复核读者给的都是 B。
0423| 12498	- （a）不变：两轮合计范围 1 的 100 条检索式都有了答复；读到正文的论文里，没有一篇在轨迹或运动预测内把选对象、选邻居或选上下文与“同样信息下直接修正输出”放在一起比较。
0424| 12499	- 覆盖（复算）：arXiv 带回并要打开的 167 篇全部读到正文；Crossref 193 篇读到 50 篇；检索带回而没有正文的条目里 143 条来自 Crossref（IEEE、AIAA 为主）；OpenAlex 与 Semantic Scholar 仍限流，没有用上；22 条自然语言检索式靠“任一词出现、按相关度取前面的部分”得到答复。
0425| 12500	- 覆盖（推断）：按同一条领域规则，第一轮卡片 22 张、第二轮新卡片 21 张、重叠 7 张，两次取样估计本领域“两侧都有数字”的论文约 82.4 篇（44.9 到 119.8），两轮见到 43 篇，约一半。假设两轮独立、每篇被带回的机会相同；付费墙后的论文两轮都难读到，真实总数只会更多。
0426| 12501	- 新增 A 级 S-A01（Plans Are Not Executions，arXiv 2610.22041，驾驶规划，冻结的世界模型规划器）：正文说直接换输入多出 0.048，修正输出更好。运动预测里最接近的是 DeFeeNet（CVPR 2023，B 级，预测器与反馈模块一起训练）。轨迹与运动预测里仍然没有 A 级。
0427| 12502	- 我另查了三篇没有读到正文的论文的摘要（ARNet；早晚融合；意图反馈加残差修正）：摘要层面都不是（a）要找的比较；读的是摘要，不定级。OWN_LOOKUPS_SUPP01_20261224.md 92ad068c。
0428| 12503	- 判断：“首次”可以写，带“据我们所知”，范围写成“轨迹预测的对象选择”；不带限定的“首次”不写。这与封存判断事先写定的读法第二条相同；封存第 6 条我给的是 0.85，结果落在“可以写”一侧。
0429| 12504	- 建议（待负责人定）：补充报告第六部分列出的题目最接近而没有读到正文的论文，由负责人用图书馆权限下载正文，交查新会话读；次序在三个模型首读之后、摘要截稿之前。相关工作要处理 A24、S-A01、DeFeeNet 和 Peisen Yang 的封存稿。
0430| 12505	- 我的错：补充件一把“答复”定成“至少在一个渠道得到答复”，门槛偏松，“32 条全部答复”不能读成“都查透了”；两次取样的估计第一遍把两套领域口径混用，重算后为 82.4，第一遍的数没有写进结论；把关记录第一次过门被拒（一处行号引用没有绑声明），补上后通过。
0431| 12506	- 没有核：其余 21 张新卡片看的是卡片；196 篇判“没有做”的没有重读；163 条没有正文；Peisen Yang 的封存稿；拟引用各篇的 DOI 与 arXiv 编号入稿前另核。
0432| 
0433| [...]
0434| 
0435| 12525	2026-12-24 01:09　负责人同意两件：贡献句写法记进备忘与面谈文档；给统筹写无标签范围表说明　NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md 1ba0d357
0436| 12526	- 负责人 01:03 原话存 T5\cl_mainline_owner_20261224\OWNER_AGREE_MEMO_AND_RANGE_TABLE_20261224.txt a186aaef：对两件答“同意”；对“用图书馆权限下载未读论文”问“这个怎么做？我哪里来的权限做？”。
0437| 12527	- 论文写作备忘新增 8.27（裁定原话、两轮查新依据、写法五条、两句英文草稿、还没做的）；面谈文档“贡献与新意”一节末尾新增“深度查新之后：贡献句的写法（12 月 24 日）”。第二句英文比 00:13 条多“驾驶规划”一处。旧句都没有删。
0438| 12528	- 给统筹的说明已过门：两张无标签表（WOMD 评测窗、nuPlan 留出评测窗），量为自车锚点速度、历史纵向加速度峰值与最强减速、横摆角速度与侧向加速度峰值、最近对象距离、周边对象数；报分位、固定格点占比、速度档乘加速度的二维计数、nuPlan 高端 1% 的采集记录数。不读未来帧和标签，不前向；算法两数据集同一套、算表之前写定。排在三个模型首读的准备之后。
0439| 12529	- H11 的前提（激烈场景少、分档覆盖范围窄）由这张表检验；读后分档的档界等表出来、在看任何分档数值之前另写。我的封存判断 SJ_RANGE_TABLE_20261224.md f106c2d7（路径不给执行方）。
0440| 12530	- 图书馆权限：我此前写“用图书馆权限”时没有核他有没有这个权限，是假设。本轮查到（网页，未实测）：IEEE Xplore 是台大图书馆订购的资料库；台大师生校外用计中 VPN。他的交换生账号能否用 VPN、同济一侧 IEEE 是否支持校外认证，没有核。
0441| 12531	- 没有核：WOMD 与 nuPlan 输入缓存里自车历史速度、航向字段和帧率（执行方步骤 1）；三个 WOMD 模型窗清单是否同一份。
~~~~

## B9: T5/cl_mainline_mechanism_20261223/OWNER_PROF_MEETING_20261223.txt
sha256 of the original file: 814cf486aa6f7203b429ef7820722a033491f60b092e30df663ccd508dd1c9fe; 6 lines.

~~~~text
0001| 负责人 2026-12-23 18:32（UTC+08:00）在主线总表（二）（Claude 对话）里的原话，逐字：
0002| 
0003| 请调用research-core和Claude science来思考。
0004| 今天和教授individual meeting的结果是，教授觉得，我们在5个模型上的3个方法的结果没有表现出非常明显的结论的原因其实可能不是出自我们的方法，也有可能是数据集本身造成的。因为现在的开源数据集例如我们用的nuPlan和WOMO，它所包含的场景里面其实没有太多agressive的例子，所以这也是导致了为什么我们在autobot，wayformer以及DenseTNT三个模型上面的实验结果残次不齐，很难出现三个模型甚至未来五个模型都成立的强结论。
0005| 不过他挺认可我们的N6（一次前向修正）这个方法的，他觉得这个方法其实比较有潜力，但是放在我们课题用来当作一个baseline基准可能大材小用了。他觉得这个N6未来可以单独拿去我们实验室的另一个项目Open F1，用F1赛车的数据去测试和训练，说不定更能看出高下。
0006| 不过他也建议我们先把我们目前的这个课题给继续做下去，说不了等后两个模型的结果出来之后，我们本课题的贡献和含金量又更上一层楼了。所以我们目前还是先继续我们本课题，并且要不断深挖，要做细一些，特别是在机制的分析和概括上面。
~~~~

## B10: T5/cl_mainline_owner_20261224/OWNER_REPLY_WORDING_H11_20261224.txt
sha256 of the original file: efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4; 14 lines.

~~~~text
0001| 负责人原话（对话消息，系统标注的发送时间为 2026-12-24 00:08，UTC+08:00）。由主线总表（二）（Claude 对话）照录，未改动。方括号内是他引用的我此前回复里的句子。
0002| 
0003| [引用：“效应出在哪类场景、有多大”这一半，有迹象。]
0004| 是的，可能刚才我表述的不是很清楚，教授觉得出自数据集本身这个看法是我在给他介绍我们之前按场景/窗口复杂度来比较N6和S谁更好的实验结果的时候说出来的。
0005| 确实并不是指我们课题和实验的全体。
0006| 
0007| [引用：两个数据集里被预测的都是采集车自己，WOMD 里是 SDC。WOMD 的筛选条件里包括近距离交互和高加速度交互，但采集车自己开得保守，所以“激烈的例子少”对我们这个任务说得通。这条意见也是审稿人一定会问的（基准太温和，平均数盖住了难例），值得用一张分档表正面回答。]
0008| 是的，审稿人会问的这个问题我们要有所准备
0009| 
0010| [引用：5. 不能写的：“提出同先验基线这一做法”；把“选择类方法应先与输出修正比较”写成我们首先提出（已有 10 张主张类卡片，正反都有）；用分母表写比例。分母不是论文数：合并记录 1144 条，去重后 1083 条，“没有做”多数未经复核。]
0011| 我的意见是，不要这么死板。因为文献检索的结果显示几乎都是其他领域的，我们在我们自己的领域，或者说我们课题的related work里面“提出”，“首次提出”或许是成立的。
0012| 不是说我们要否定我们的贡献，只是我们需要把边界说清楚。
0013| 
0014| 补充一我已经转发。
~~~~

## B11: T5/cl1329_keyan11/dense_bands/MAINLINE_BANDS_WOMD_AB_WF_20261223.md
sha256 of the original file: 3ecc488f7c542f30e70d2f1a54da1ff8df4d7a3c8983809be17504c47dfe0942; 59 lines.

~~~~text
0001| # WOMD 候选范围表：合并带（AutoBot、Wayformer）
0002| 
0003| 依据：`T5\cl1342_pooled_bands_womd\DISPATCH_POOLED_BANDS_WOMD_20261223.md`（aed372f978e85504c66b20c2fc1ad3a9bdd99e5ef0b9199a290141b24abcd9b5）。只交主线总表。DenseTNT 的同一张表留在受限账户内，不在本文件。
0004| 
0005| ## AutoBot（WOMD，三颗：20261006、20261007、20261008）
0006| 
0007| 来源：`T5\cl1329_keyan11\dense_bands\AutoBot-bandx-r1\bandx.json`，SHA-256 `4b0f9282efbc7ece6adfddce929f1a14f12e9776a86346232135423a96e3f961`（ssh_log #11264 取回，摘录 `AutoBot-WOMD-CL436-bandx-r1`，绑定 `36ac09c7c0bcf756ac73d1234dd67c255cd80ab052bb5906137067f1225d3b9e`）。
0008| 
0009| 范围：5858 个窗，其中候选数不少于 32 的 2046 个窗；三颗窗序相同、抽样矩阵相同，各差值三颗的支持窗相同。
0010| 
0011| 每颗：先用同一批逐窗数重现该颗原来登记的点和带（14 个已存量，带端差不超过 1e-9 mm），再算差值。合并点为三颗点的等权平均；合并 95% 带为三颗在共用抽样行 M[0:2000] 上的重复均值逐行平均后取 0.025、0.975 分位。
0012| 
0013| ### 原始（不弃权）
0014| 
0015| | 量 | 支持窗 | 合并点（mm） | 合并 95% 带（mm） | 20261006 点 [带] | 20261007 点 [带] | 20261008 点 [带] |
0016| |---|---|---|---|---|---|---|
0017| | U1 − Del | 2046 | -1.084 | [-1.525, -0.611] | -1.085 [-2.082, -0.310] | -0.864 [-1.607, -0.193] | -1.303 [-2.017, -0.568] |
0018| | U32 − U1 | 2046 | 33.422 | [30.866, 36.037] | 31.015 [28.232, 34.057] | 35.335 [32.309, 38.549] | 33.915 [31.174, 36.798] |
0019| | Uall − U32 | 2046 | 9.828 | [8.566, 11.205] | 9.229 [7.905, 10.678] | 10.306 [8.679, 12.317] | 9.950 [8.487, 11.516] |
0020| | Uall − Del | 2046 | 42.166 | [38.623, 45.858] | 39.159 [35.492, 43.410] | 44.778 [40.337, 49.670] | 42.563 [38.490, 46.768] |
0021| 
0022| ### 弃权（可退回）
0023| 
0024| | 量 | 支持窗 | 合并点（mm） | 合并 95% 带（mm） | 20261006 点 [带] | 20261007 点 [带] | 20261008 点 [带] |
0025| |---|---|---|---|---|---|---|
0026| | U1 − Del | 2046 | -0.285 | [-0.725, 0.157] | -0.415 [-1.401, 0.354] | -0.148 [-0.869, 0.487] | -0.292 [-0.980, 0.390] |
0027| | U32 − U1 | 2046 | 32.576 | [30.028, 35.168] | 30.306 [27.538, 33.295] | 34.561 [31.586, 37.766] | 32.860 [30.117, 35.726] |
0028| | Uall − U32 | 2046 | 9.828 | [8.566, 11.205] | 9.229 [7.905, 10.678] | 10.306 [8.679, 12.317] | 9.950 [8.487, 11.516] |
0029| | Uall − Del | 2046 | 42.119 | [38.579, 45.807] | 39.119 [35.452, 43.363] | 44.720 [40.290, 49.600] | 42.518 [38.444, 46.712] |
0030| 
0031| 三段（U1 − Del、U32 − U1、Uall − U32）之和等于 Uall − Del，程序内已核（合并点差不超过 1e-9 mm）。本表只作描述，不分档、不排序、不作判读。
0032| 
0033| ## Wayformer（WOMD，三颗：20261006、20261007、20261008）
0034| 
0035| 来源：`T5\cl1329_keyan11\dense_bands\Wayformer-bandx-r1\bandx.json`，SHA-256 `59cea24a8c4d3f3479fabe297d25adb60a1c72f9b79a1b2de001db580ec8a31e`（ssh_log #11266 取回，摘录 `Wayformer-WOMD-CL1313-bandx-r1`，绑定 `f22d34a9e40a41a66ae46246d288a37bf0a5f93e31475e2efcf02ee210640781`）。
0036| 
0037| 范围：5858 个窗，其中候选数不少于 32 的 1121 个窗；三颗窗序相同、抽样矩阵相同，各差值三颗的支持窗相同。
0038| 
0039| 每颗：先用同一批逐窗数重现该颗原来登记的点和带（14 个已存量，带端差不超过 1e-9 mm），再算差值。合并点为三颗点的等权平均；合并 95% 带为三颗在共用抽样行 M[0:2000] 上的重复均值逐行平均后取 0.025、0.975 分位。
0040| 
0041| ### 原始（不弃权）
0042| 
0043| | 量 | 支持窗 | 合并点（mm） | 合并 95% 带（mm） | 20261006 点 [带] | 20261007 点 [带] | 20261008 点 [带] |
0044| |---|---|---|---|---|---|---|
0045| | U1 − Del | 1121 | -0.225 | [-0.600, 0.166] | -0.052 [-0.489, 0.373] | -0.037 [-0.710, 0.872] | -0.586 [-1.235, -0.105] |
0046| | U32 − U1 | 1121 | 22.114 | [20.157, 24.230] | 25.351 [22.306, 28.687] | 22.033 [18.885, 25.544] | 18.958 [16.790, 21.369] |
0047| | Uall − U32 | 1121 | 7.316 | [6.246, 8.454] | 9.151 [7.317, 11.335] | 6.494 [5.231, 7.942] | 6.304 [5.213, 7.468] |
0048| | Uall − Del | 1121 | 29.205 | [26.431, 32.116] | 34.450 [30.005, 39.491] | 28.490 [23.836, 33.221] | 24.676 [21.548, 27.967] |
0049| 
0050| ### 弃权（可退回）
0051| 
0052| | 量 | 支持窗 | 合并点（mm） | 合并 95% 带（mm） | 20261006 点 [带] | 20261007 点 [带] | 20261008 点 [带] |
0053| |---|---|---|---|---|---|---|
0054| | U1 − Del | 1121 | 0.167 | [-0.198, 0.547] | 0.364 [-0.039, 0.759] | 0.351 [-0.306, 1.241] | -0.216 [-0.867, 0.242] |
0055| | U32 − U1 | 1121 | 21.709 | [19.752, 23.801] | 24.929 [21.888, 28.238] | 21.614 [18.462, 25.092] | 18.585 [16.415, 20.991] |
0056| | Uall − U32 | 1121 | 7.316 | [6.246, 8.454] | 9.151 [7.317, 11.335] | 6.494 [5.231, 7.942] | 6.304 [5.213, 7.468] |
0057| | Uall − Del | 1121 | 29.192 | [26.416, 32.093] | 34.444 [30.002, 39.485] | 28.460 [23.795, 33.165] | 24.673 [21.545, 27.964] |
0058| 
0059| 三段（U1 − Del、U32 − U1、Uall − U32）之和等于 Uall − Del，程序内已核（合并点差不超过 1e-9 mm）。本表只作描述，不分档、不排序、不作判读。
~~~~

x_10.0.0.9/stdout.txt
