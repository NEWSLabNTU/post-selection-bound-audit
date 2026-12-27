# Request for an independent review: design of a second, mechanism-only use of evaluation labels

You are asked to review a design page before it is executed. The step it governs reads evaluation labels a second time and cannot be undone, so the review is asked to find what the authors missed. The materials follow this request. A is the design page (in Chinese; it is the object of review). B is the current integrated results board. C is the frozen analysis contract with the registered endpoints. D and E are the fitting code in which every decision-time arm is defined. F is the owner's wording of the condition under which this step was approved.

## Background

Study. An audit of hindsight ("oracle") selection of which surrounding agents a frozen trajectory predictor is given, under a fixed input budget: a fixed number of agent slots and a single swap of one slot for one unused agent. The error J is the 3-second top-1 average displacement error, in mm. Four predictors have been read on the WOMD evaluation labels once, under registered endpoints (Material C); a fifth is about to be read.

Decision-time arms (Materials D, E). Within one predictor every arm shares one prior design: a ridge regression from a feature vector to the 30 x 2 residual field of the calibrated output C, nested five-fold. Each arm selects its own ridge strength, scale and gate inside the inner folds. Write u = truth - C, rhat for the predicted residual, p = lambda * rhat for the scaled prediction of an arm, rho(x) for the mean planar length over the 30 frames.
- CG(F0), the gated full correction: outputs C + p where its gate fires.
- N6: a fixed step along one axis per speed decile, sign taken from rhat, with a gate.
- S, the selection policy: among the displacements d_a = V_a - P that real single swaps produce in this window (V_a the top-1 output after swap a, P the native top-1) it takes the one with the highest predicted gain under residual p, and outputs C + d* where its gate fires.

Registered endpoints: W4 = N6 - C, W2 = S - N6, W1 = S - C. They have been reported as registered and are not touched by this step.

What changed. The team now takes the family of no-input-change corrections under the same prior design as the reference for selection methods, with CG(F0) as the main comparator, because the unconstrained maximiser of S's own score is the full predicted residual. Per replaceable window, S minus CG(F0) is +0.53, +1.77, +2.73 mm for three predictors and about -80 mm for the fourth (Material B, section 3). These differences mix three things: the restriction of the displacement to real swaps, different abstention, and different selected parameters.

The step under review (Material A). On the four cells already read, with the pinned fitting program, folds and features, compute four things and no more:
1. A matched three-arm comparison at S's selected parameters: (a) real displacement d* with S's gate, which is S; (b) full correction p with S's gate; (c) full correction p with a gate on its own score at the same threshold; and (d) CG(F0) at its own parameters. Report the telescoping split S - CG(F0) = (a - b) + (b - c) + (c - d).
2. Swap after correction: the signed gain a of adding S's original pick d* on top of the output of CG(F0) (and of N6); and, as description, the hindsight best swap on that origin.
3. The exact hindsight bound H_C on the calibrated menu {C} and {C + d_a}.
4. Per window e = rho(u - p), q = rho(p - d*), delta = rho(u - p) - rho(u - d*), with delta tabulated in four bins of q / e. The inequality -q <= delta <= min(q, 2e - q) holds window by window (checked numerically by the team).
Reading rule (Material A, section 7): each quantity entering the outcome table is read per cell from its 95% scene-paired band as positive, negative, or not resolved; no pooling across cells; no adjustment across quantities; it is labelled mechanism analysis, not a registered endpoint.
Controls (Material A, sections 4 and 5): recomputed registered increments must equal the stored first-read tables window by window; the same program first runs end to end on four kinds of constructed labels; exhaustive computation on a small synthetic ledger.
The owner's condition (Material F): the process is to stay clean and no extra scientific question is to be added.

## Questions

1. Identification. For each of the four quantities, say what it identifies and what it does not. In particular: is the split in item 1 well defined, and how much does its reading depend on the chosen path; is arm (c) defined unambiguously; does the quantity a in item 2 support the sentences attached to it in section 7 of Material A?
2. Reading rule. Is the three-level rule adequate for the sentences in section 7? Name a concrete outcome under which it would lead to a wrong sentence in the paper, if you see one. Is the absence of any adjustment across quantities and cells defensible for an analysis labelled as mechanism analysis, and what wording would you require?
3. Pipeline faults. For each pass criterion in section 5 the page lists a fault that would also pass and the check that blocks it. Name faults that pass all listed checks. State for each the smallest additional check.
4. The claim attached to H_C: "where the gain of the direct correction exceeds H_C, no selector choosing on this menu can match it, so the selector question is closed for that cell". Is the inference valid as stated? What must be true of S's output set for it to hold?
5. Second use of labels. What risks does a second pass over labels already read create for the registered conclusions and for the new ones, given the rules in section 8? Is there a wall the page lacks? Is there any item among the four that should not be computed on labels that have been read?
6. Economy. If one of the four items adds nothing that the other three do not already give, say which. The team will not add items beyond the four unless an addition is needed to read one of them; if you think one is needed, say which reading fails without it.
7. Missing facts. List any fact you needed and did not find in the materials.

Please answer each question separately, give reasons, and say where you are unsure. A short verdict line per question is welcome.
