# Literature search brief (round 4, for Gemini Deep Research)

Paste everything below the line into a new Gemini Deep Research session. Save its full report as `D:\Codex\2026-10-23\task-5\cl241b_lit_round4_gemini\REPORT_CL241B.md`.

---

You are doing a broad literature search for a research team. I want breadth across fields and concrete, checkable entries — not an essay. Follow the output format exactly.

## Ground rules (important)

1. **Every entry must be a real, findable paper.** Give title, first author, year, venue, and a working URL (arXiv, ACL Anthology, OpenReview, DOI, or publisher page). If you cannot open a page for the paper during this session, put it in the separate "Unverified leads" list at the end with only its title and where you saw it mentioned. Never fill in details from memory for a paper you did not open.
2. **For each numeric claim, quote the sentence or table caption it comes from** (short quote, under 25 words) so it can be checked.
3. **No narrative synthesis, no introduction, no conclusion, no advice about our project.** Tables and short bullets only.
4. Prefer primary papers over blog posts and surveys. Use surveys only to find primary papers.
5. Cast a wide net across machine learning, NLP, information retrieval, speech recognition, machine translation, operations research, econometrics and robotics. Work from 2015 to 2026, with emphasis on 2022–2026, plus the classic papers where a line of work started.

## Our problem (use it only to judge relevance)

A **frozen** neural predictor (a trajectory-forecasting model for driving) can take at most K = 14 context items (surrounding agents) and by default takes the 14 nearest. At inference time we may make one change: remove one included item, or swap it for one of the L excluded candidates from the same scene (L has median 31, up to 292), giving up to 14 × L possible swaps per scene.

- Choosing the best swap **in hindsight** (using the ground-truth future) reduces the error by about 20% on average, consistently across three independently trained copies of the predictor. Within a scene the swap gains are almost perfectly additive: gain(remove o, add i) ≈ a(o) + b(i), with R² ≈ 0.96. The three copies agree on which scenes have large hindsight gains but barely agree on which swap is best.
- A learned **decision-time selector failed**. It was a small MLP on per-item history summaries (position, velocity, distance, type; no map, no predictor outputs), trained by mean-squared-error regression of each swap's gain on about 1.7 million labelled swaps from 40 recording days, then acting on the top-scoring swap if its score passed a threshold. Held-out realised gain was about 0 (under 1% of the hindsight optimum); the within-scene rank correlation between scores and realised gains was about 0.01; the swaps it chose were predicted to gain +88 mm and actually lost 46 mm. A hand-written closest-approach heuristic also gained about 0.

We are designing stronger selectors and want to know how analogous problems were solved elsewhere, and what failed.

## Five directions

**D1 (your main direction — go broad). Context selection for frozen large models under a fixed budget.**
Choosing in-context demonstrations or retrieved documents for a frozen language model: selectors trained from the frozen model's own feedback (for example EPR, UDR, LLM-R, REPLUG, CEIL, active example selection, influence-based selection); **papers that report the gap between oracle (hindsight) selection and a learned selector**; additivity or linear models of example effects (datamodels, in-context influence, Shapley-style attributions); transfer of a selector across models; negative results where learned selection did not beat simple similarity or random.

**D5 (your main direction — go broad, including older work). Hindsight-oracle gaps and how they are calibrated.**
N-best / lattice reranking in speech recognition and machine translation: the "oracle" hypothesis error rate versus what rerankers actually achieve, and critiques or calibrations of that oracle bound (random-oracle baselines, dependence on list size, placebo bounds). Per-instance algorithm selection and dynamic model selection: "virtual best solver" versus realised selectors. Any field where a hindsight best-of-N bound was shown to overstate achievable gain, and how authors corrected for the number of candidates.

**D2 (main direction). Learning to choose directly instead of regressing every action's value and taking the argmax.**
Offline policy learning with full-information feedback; cost-sensitive classification; empirical welfare maximization; predict-then-optimize / decision-focused learning (SPO+ and successors); top-1-focused learning-to-rank losses; corrections for the winner's curse / optimizer's curse when maximising over many noisy estimates; differentiable subset and top-k selection (Gumbel top-k, perturbed optimizers, SoftSort and similar); learning to defer / selective action with an abstain option. I want the training objective each uses and reported behaviour with heavy-tailed rewards and hundreds of actions per context.

**D3 (secondary — the team has searched this before; report only what is new or directly on point). Agent or context selection in trajectory forecasting and autonomous driving.**
Learned agent prioritisation or relevance filtering under a fixed input budget; any paper that compares a learned selector against the nearest-neighbour rule **and** against a hindsight optimum; selectors trained jointly with the predictor versus added to a frozen predictor; distillation of leave-one-agent-out sensitivity into a selector. Already known to the team (do not re-summarise unless there is a new version): CausalAgents; You Mostly Walk Alone; Selective Social-Interaction via Individual Importance; Super Agents and Confounders; Beyond Accuracy (NeurIPS 2026); RDAR; Snapshot; Co-MTP; ASPILin; HOIST; Refaat et al. 2019 agent prioritization.

**D4 (secondary). Predictability of a model's own error.**
Failure or error prediction for trajectory forecasting and for neural predictors in general; residual-correction models; whether the **direction** of an error can be predicted from inputs; statements and evidence that a well-trained model's residual is unpredictable from inputs it already uses and predictable only from information it does not see.

## Output format (follow exactly)

**Table per direction** (D1 and D5: up to 20 rows each; D2: up to 15; D3 and D4: up to 8 each), columns:

| # | Paper (title, first author, year, venue) | URL | Frozen model? budget / number of candidates | What the selector sees | Supervision signal and training objective | Realised result vs oracle or vs simple baseline (with a short quote) | Reported failures or limits | Opened this session? (full text / abstract only) |

**Then three short lists:**
1. *Oracle-versus-learned gaps*: every paper above that reports both a hindsight-optimal number and a learned-selector number, as "paper — oracle X, learned Y, baseline Z (metric)".
2. *Negative results*: papers where learned selection failed to beat a simple rule, one line each.
3. *Unverified leads*: titles you saw mentioned but could not open.

Do not add any other sections.
