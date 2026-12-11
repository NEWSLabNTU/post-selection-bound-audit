# CL270: targeted literature search on the mechanism findings (Codex, fresh session, web search on)

You are doing a literature search for a paper in preparation (target: ICML / NeurIPS main track). An earlier audit (2026-11-08) covered prior work on agent selection and input attribution for motion forecasting. Since then the study has produced new findings on a different axis. Your job is to find the closest prior work for each of the claims below, so the authors can cite it, position against it, or learn that a claim is already known.

## Read first (local, read-only)

- `D:\Codex\2026-10-23\task-5\cl112_lit_review\PAPER_CARDS.md` and `CLAIM_OVERLAP_MATRIX.md` (the earlier audit). Do not repeat papers already carded there unless they bear on a claim below in a way those cards do not record; in that case add a short card that says what is new.

Read no other local file.

## Setting, in five sentences

A trained multi-modal trajectory predictor is frozen. Its input holds a fixed number of surrounding agents; an "action" swaps one of them for an agent that was truncated away and re-runs the predictor. The hindsight headroom is the largest error reduction over all swaps, computable only with the future. The study measures how much of that headroom decision-time rules can obtain, and why most of it cannot be obtained. Data: nuPlan (main) and Waymo Open Motion (replication in progress); models: AutoBot (main), Wayformer (planned).

## Claims to search against

C1. **Placebo truth.** Scoring the same set of actions against the future of a different, matched scene still yields about 80% of the hindsight headroom; so the size of a hindsight (oracle, best-of-N) upper bound says little about decision-time value. The same holds for the best-of-6 native-mode upper bound.
C2. **Speed-stratified longitudinal bias.** The Top-1 output of a learned predictor lags the truth for stationary ego vehicles and leads it at speed; a constant-velocity extrapolation shows a bias of the same sign and size; the bias is present on the training split at about the same size (so it is not a distribution shift); subtracting a per-speed-stratum median error, fitted without target-domain labels, removes about 4% of ADE with one forward pass.
C3. **Training-set filtering creates a blind spot.** Training targets are filtered by path length (objects that barely move are dropped), so a bias table fitted on training data is wrong for vehicles that stay stationary; the correction must be withheld there.
C4. **Direction but not step size.** A regression on one-forward-pass features predicts the direction of the residual error usefully but not its magnitude; using the prediction to choose among outputs the model itself produces under input swaps (a bounded menu of model-generated candidates) gains much more than adding the predicted correction to the output, with or without a gate.
C5. **Extra forward passes as information versus as actuator.** Statistics of the swap outputs add no usable information beyond one forward pass; their value is only as a set of candidate outputs to select from.
C6. **Matched one-forward baselines.** Any method that edits or selects the input of a frozen predictor should be compared with (i) a direct output correction using the same information and (ii) a placebo-truth control.

## Where to look (not exhaustive; follow citations)

1. Motion forecasting: systematic or kinematic bias of learned predictors; comparisons with constant velocity ("what the constant velocity model can teach us" and what cites it); longitudinal versus lateral error; calibration or post-hoc correction of trajectory predictors; refinement or re-ranking modules on a frozen backbone; test-time adaptation for trajectory prediction; mode selection / scoring heads; effects of filtering static agents from training targets; stationary-agent performance.
2. Oracle metrics: critiques of minADE / best-of-N / oracle upper bounds; "headroom" analyses in any field that separate hindsight-optimal from achievable gains; winner's curse or maximisation bias over many noisy candidates.
3. Negative controls: placebo outcomes, label permutation across matched samples, negative-control outcomes in machine-learning evaluation; randomised or permuted targets as a specificity check for attribution or intervention methods.
4. Selection versus regression: choosing among model-generated candidates versus regressing a correction (reranking versus refinement, retrieval versus generation, discrete candidate sets as implicit regularisers, projection onto a model's output manifold, trust-region or bounded-step corrections under a noisy direction estimate, sign-based or normalised updates).
5. Input or context selection for frozen models outside driving: in-context example selection, retrieval selection, test-time augmentation selection; papers that report an oracle selection bound together with what a learned selector achieves.
6. Anything from 2026-10-01 onwards on arXiv or OpenReview about agent / context selection, input ablation or counterfactual input editing for trajectory prediction.

## Rules

- Use web search and open the primary source (arXiv, OpenReview, publisher or proceedings page) for every paper you card. A paper you could not open is listed under UNVERIFIED with the reason, never as a card.
- Never invent a citation, an author, a venue, a year or a number. If you are unsure of a detail, write "not confirmed".
- No logins, no accepting terms, no paywalled downloads, no use of any stored credentials. Do not download datasets or code. Do not connect to any lab server.
- Do not run experiments or code. Do not open local files other than the two named above.
- Do not use any workflow skill, sub-agent or multi-agent orchestration.
- Judge overlap on what a paper actually measures, not on shared vocabulary. For each card write out: what is compared, against which baseline, on which data, with which measure.
- Do not soften: if a claim is already established by a paper, say so plainly. Do not inflate either: a paper that mentions an idea in one sentence is not prior art for a measured result.
- Stop when each of C1 to C6 has had at least three distinct search angles tried and the last two angles added no new card, or at 45 cards, whichever comes first.

## Output (write into `D:\Codex\2026-10-23\task-5\cl270_lit_search_mechanism\`, in English)

1. `PAPER_CARDS_MECHANISM.md` — one card per paper: full title; authors; venue and year; URL you opened; one quotation of at most 25 words that supports your reading; what it measures (compared / baseline / data / measure); which of C1 to C6 it bears on; overlap level (ESTABLISHES the claim / PARTIAL / ADJACENT); what remains different in our claim.
2. `CLAIM_OVERLAP_MECHANISM.md` — a table, rows C1 to C6: closest prior; overlap level; the sentence the authors could truthfully write about novelty; the sentence they must not write.
3. `MUST_CITE.md` — at most 15 papers, ranked, one line each on why.
4. `SEARCH_LOG.md` — queries tried per claim and which produced cards; the UNVERIFIED list.
5. `REPORT_CL270.md` — at most 400 words: the three findings that most change how the paper should be positioned, and any claim you judge already known.

Reply with the report text and the SHA-256 of each output file.
