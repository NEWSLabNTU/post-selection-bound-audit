# Request for an independent assessment: how to make this study's evidence stronger

You are asked for an independent scientific assessment. The materials after this request describe an audit of hindsight ("oracle") agent selection for trajectory prediction: five predictors (Wayformer, AutoBot, DenseTNT, NDPNet, MTR), two datasets (WOMD; nuPlan with a held-out split), three seeds each. Material A is the current integrated results board; B is a one-page research logic; C and D are two recent descriptive deliveries computed from stored records without reading labels; E and F are the governing analysis contract and the nuPlan held-out registration; G is an earlier note on putting the hindsight bound and the decision-time policy on one action space.

Target: a top machine-learning venue. The authors' concern is the scientific weight of the results and conclusions, not their wording. Where a claim is not yet supported on a common measurement basis, say which measurement would make it supportable, in preference to proposing a softer sentence.

Constraints you should know: evaluation labels of the four already-read WOMD cells and of the AutoBot nuPlan held-out cell have been read once; per-window and per-action records are stored and can be re-analysed without labels. Not yet read: MTR on WOMD (first read imminent, program pinned), MTR nuPlan (development scoring and held-out), Wayformer nuPlan held-out. A known open issue: for DenseTNT, stored per-action errors and stored trajectories disagree in some windows; analyses that combine the two are on hold.

Please answer each part separately and give your confidence.

1. Strongest defensible paper. From the materials, state the strongest set of claims the present evidence supports, and the single claim you would lead with. Say where the evidence chain is thinnest in weight (too few cells, a baseline that is too weak, a quantity measured on one basis only, an effect that is mechanical).

2. What would add the most weight. Propose, in priority order, the analyses or experiments that would most increase the weight of the conclusions. Separate them into: (a) label-free re-analysis of stored records; (b) quantities that must be captured at the remaining first reads; (c) work needing new label access or new training. For each give what it would establish, the outcome that would be decisive, and a rough cost.

3. Planned analyses. The authors currently plan: (i) one main table for all cells on a common basis (replaceable windows, native origin; shares of the hindsight bound realised by the decision-time policy and by same-information output corrections, with paired bands); (ii) a stronger comparator: one direct correction selected out-of-fold among ten, compared one-to-one with the swap policy; (iii) the share of the hindsight optimum captured by the object the policy actually selects, on the raw menu; (iv) cross-architecture agreement and transfer of hindsight winners on the common windows; (v) a positive control for MTR on its own prediction ledger with planted and blank synthetic truths. For each: does it measure what it intends, what could confound it, how would you redesign it, and what result would change the paper.

4. Mechanism. Material A reports that a few representative output responses recover almost all of the hindsight bound and that the no-op plus the single largest-displacement action recovers about two thirds. Assess this account. Which parts are mechanical consequences of taking a maximum, which are empirical, and what test separates them? Is there a predictive or closed-form account of the hindsight bound from label-free response geometry and error magnitude worth deriving, and how would you validate it across predictors?

5. Baselines. What would a demanding reviewer require of the "same-information output correction" family and of the decision-time selection policy before accepting the comparison between them? Is a composition (swapping on top of the best output correction) needed, and can it be obtained from the stored records?

6. Scope. A senior reader suggested the benchmarks may contain too few aggressive interactions. What can be done inside the existing data to answer this, and what would be needed beyond it?

7. Anything else you would do that is not listed above.
