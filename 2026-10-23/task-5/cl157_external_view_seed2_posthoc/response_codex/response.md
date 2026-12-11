Independent assessment of the seed-2 post hoc packet

Scope: This assessment uses only the specified packet, whose SHA-256 matched the supplied value. I performed no additional analysis, inspected no other research material, and used no network sources. I answer in English following your final instruction. Numerical comparisons below are readings of the supplied tables, not results of new computations.

**1. What the six analyses show, and what they do not show**

My overall reading is that this frozen predictor has substantial, heterogeneous sensitivity to the specified input edits. Hindsight can exploit that sensitivity to improve the evaluated error, and can also find edits that substantially worsen it. The results establish a property of this model, action construction, metric, and development sample. They do not yet establish a useful object-selection method or show that the sensitivity reflects meaningful traffic reasoning.

Table 1 shows neither a uniformly helpful action space nor an isolated winning action in every window. On candidate-eligible windows, the day-equal mean shares of materially positive and negative swaps are almost equal, about 24% each, with about 52% inside the margin. About 70% of eligible windows have a swap improving error by more than the margin. However, near-optimal swaps occupy a small fraction of the action space: among windows with material headroom, the median f_90 is 0.0094 and the median n_90 is four. There is often some redundancy among good actions, but finding an arbitrary beneficial action and recovering most of the oracle gain are different tasks.

The small median best-versus-second-best gap weakens the picture of a universally unique, sharply isolated winner. It does not make selection easy. Several nearly tied actions could share the same outgoing object, and their distinguishing features could be invisible from history. Conversely, narrow near-optimal sets do not prove that prediction is hard: a simple history feature could identify them. These tables describe labels, not their predictability.

Table 2a establishes that access to more incoming candidates expands both favorable and unfavorable hindsight extremes, including on fixed common support. A single randomly sampled incoming candidate still permits substantial headroom because the evaluator chooses the best of 14 outgoing objects, with abstention. This is not the performance of a random swap. The gap between n = 1 and all candidates shows that incoming-candidate choice also matters. Increasing maxima with search breadth is expected by construction; the informative parts are the scale and shape of the increase, not its existence.

Table 2b shows that the absolute opportunity is concentrated in windows where the native predictor has large realized error. In the lowest-loss tertile, even the full oracle gain averages less than the practical margin, while substantial damage remains possible. This is relevant to abstention, but realized S0 loss is unavailable at decision time. Moreover, gain cannot exceed the baseline loss because ADE is nonnegative. Some of this pattern follows from that bound rather than identifying a distinctive mechanism.

Table 3 shows that, along the stated deletion-then-fill path, both steps contribute positively on average to the best swap. Deletion contributes 27.411 mm and filling contributes 36.583 mm to the 63.994 mm mean. Most oracle gain comes from windows where both terms are positive. The selected outgoing slot is also the best deletion slot in roughly 80% of positive-headroom windows. That is meaningful evidence of shared sensitivity to which existing object is removed.

The row and column oracles show that useful hindsight structure remains after averaging over one coordinate of the swap. They do not show that the task separates into two independent decisions, or that history-based policies can recover half the gain. Neither oracle is a decision-time policy.

Table 4 shows partial cross-metric transfer and substantial disagreement. The Top-1-selected action improves both other metrics on average, so its gain is not wholly confined to the chosen score. But the transfers are much smaller than the respective metric-specific headrooms, and many windows worsen on the other metrics. The same-mode oracle retains 54.588 mm of Top-1 gain, so changing the winning mode index is not necessary for most of the aggregate opportunity. This does not establish consistency of improvements across windows or physical adequacy of the trajectories.

Table 5 shows strong concentration across windows and much less concentration across vehicle-days. The top 10% of windows by weighted contribution carry 63.2% of H and 64.4% of W, but no single day determines the mean. The positive median day-level headroom and relatively narrow leave-one-day-out range strengthen the claim that this is not a one-day accident within the sample. They do not supply an uncertainty interval or show independence across days.

Table 6 supplies examples consistent with several mechanisms, including severe deletion damage, large fill effects, mode changes, and large changes without mode changes. It also shows that effects are not confined to incomplete histories or swaps involving distant incoming objects. The legality checks are useful. These deliberately selected extremes cannot establish mechanism prevalence, and legality is not a full implementation audit.

**2. The most plausible account of headroom and worst loss**

The strongest account supported by the packet is a combination of heterogeneous model sensitivity and hindsight optimization over many correlated edits. Some windows are quite insensitive at the practical scale. Others offer both large improvements and large failures. The oracle picks the favorable tail after observing the future, while W picks the unfavorable tail. A near-zero random-swap mean alongside large H and W is entirely compatible with this account.

There appear to be at least two operational routes to improvement: removing an existing input whose presence or associated representation adversely affects this model's realized prediction, and adding an input that changes the resulting prediction favorably. The deletion alignment in Table 3 supports the first route; the positive average fill term and candidate-budget curves support the second. I would not translate these into claims that the outgoing objects are objectively irrelevant or that the incoming objects supply causally necessary information.

The extreme worst-loss examples often show most of the loss already occurring at deletion, with filling doing little to repair it. Some extreme best swaps are instead dominated by filling. This is a useful asymmetry to investigate, but Table 6 is insufficient to assert that it describes the full population. The packet has a population-level decomposition for the best swaps, not the corresponding decomposition for the worst swaps.

The following simple accounts are weakened:

- Pure numerical jitter: the aggregate effects and extreme cases are far larger than the reported 0.28 mm batch-composition difference. This does not make tiny positive gains or close action rankings numerically robust.
- Pure Top-1 mode switching: substantial same-mode headroom remains, and improvements transfer positively on average to the other metrics.
- Pure deletion benefit: the average fill term is substantial and broader incoming-candidate search adds headroom. However, the fill term is not a direct measure of useful information supplied by the new object.
- Pure incoming-object choice with little role for removal: deletion alignment and the row oracle contradict that simple description.
- A single bad recording day: day-level results and leave-one-day-out values argue against this within the observed sample.
- A uniformly superior replacement rule: random and boundary swaps have slightly negative means, and large harm is possible.

The tables cannot distinguish several more consequential accounts. Improvements might reflect useful interactions with traffic participants, suppression of distracting inputs, incidental perturbations of a miscalibrated predictor, changes in mode probabilities, sensitivity to token positions, or departures from the training input distribution. Several may operate together.

The action definition is particularly important. Removing a slot compacts subsequent objects, and the incoming object is appended at the tail. This changes object membership and potentially the positions of retained objects relative to the native ordering. Without evidence that the implementation is permutation-invariant, the intervention is not a clean test of membership alone. Deletion has a related confound. The boundary swap is valuable here: removing slot 14 shifts no retained objects, yet some boundary swaps have large effects. Thus compaction cannot explain every observed effect, although it could explain part of the broader oracle opportunity.

Finally, searching more actions increases the chance of finding a prediction that happens to align with the realized future. This is not an error in computing the finite-table oracle: that oracle is exactly the stated quantity. It is a reason not to infer recoverable policy value, causal relevance, or out-of-sample benefit from its magnitude.

**3. Definitions, supports, aggregation, and numbers liable to mislead**

I would retain the reported results but attach much tighter interpretations to several of them.

First, f_pos, f_neg, and f_mid are averages of within-window fractions under hierarchical weighting. They are not fractions of the 1,688,922 actions pooled together. Likewise, mean q99 is not the 99th percentile of pooled gains. The window-equal medians and day-equal means answer different questions. They should not be combined as though they describe one common distribution.

Second, the f_90 and f_50 summaries condition on H > m. Their favorable-looking counts exclude windows with little or no material opportunity. They also use a relative threshold: 90% of a gain just above 3.25 mm remains a small absolute gain, whereas 50% of a very large gain may be substantial. Counts and fractions together are useful, but neither is a direct measure of policy difficulty.

Third, the best-versus-second-best gap excludes the no-op action as a competitor. It can be large even if every legal swap is bad. For eligible windows without a material winning swap, it is not a measure of useful selection opportunity. The conditioned relative gap avoids some of this problem but introduces the conditioning just described.

Fourth, Table 2a's own-support columns change population with n. Their changes combine search breadth and support changes; I would use the common-support columns for the search-budget comparison. Even there, n counts incoming candidates, not total actions or forward passes: n = 1 still entails 14 evaluated swaps. The 200-draw averages have unreported Monte Carlo variability. I would trust the broad pattern much more than the third decimal place.

Fifth, Table 2b conditions on an outcome-derived baseline and inherits a hard upper bound on gains. Its strata are explanatory descriptions, not deployable categories. The strata also include different sets of days; their day-equal means need not average back to the common-support mean using window counts as weights. I would not call the low-loss stratum evidence that a history-only policy can identify safe abstention cases.

Sixth, the deletion/fill identity is exact but its attribution is path-dependent. The fill term includes the consequences of moving from the particular deletion input to the filled input; it need not be an intrinsic value of object i. For example, the fifth best-swap extreme has a large negative deletion term and a still larger positive fill term. Calling the fill term a standalone information benefit would obscure that much of it reverses damage from the intermediate deletion. An exact decomposition is not a causal mechanism identification.

Seventh, R and C optimize averages over different coordinates after seeing the future and allow a hindsight abstention. Their ratios to H are not recoverable fractions, independent contributions, or variance explained. In particular, their ratios must not be added. The averages along the selected winner's row and column are also selected summaries, not unbiased prospective performance estimates.

Eighth, Table 4's negative counts use gain < 0, not gain < -m. Small numerical or practically negligible losses can therefore count as failures. They are raw window counts alongside weighted mean gains, and the abstention counts differ by row. I would not rely on these counts as measures of meaningful damage without magnitudes and thresholded rates. Similarly, 2,454 positive-headroom windows is much weaker evidence than the 1,734 windows exceeding m.

Ninth, preserving the Top-1 mode index does not necessarily preserve a semantically identical maneuver. The winning trajectory can change substantially while retaining its index. Also, the same-mode oracle is allowed to choose another action; its difference from the unrestricted oracle is not the total contribution of the original mode-changing winners. There is no contradiction between that difference and the statement that mode-changing winners carry 20.1% of H.

Tenth, Table 5 ranks weighted contributions c_w, not raw H_w or W_w. A window can rank highly partly because the hierarchical aggregation assigns it more weight. This is the right ranking for explaining the reported mean, but it is not a pure ranking of severity or frequency. Leave-one-day-out stability is a sensitivity check, not a confidence interval, especially if days share vehicles, routes, or conditions.

Finally, I would clarify the support of the 32.27 mm best-deletion figure. Section 2 describes it as applying to windows with candidates, whereas Table 4 gives 32.268 under support (ii), with ineligible windows contributing zero. These may refer to eligibility for the action rather than the denominator, but the current wording invites conflicting readings. I would not make a precise swap-versus-deletion recovery claim until the denominator is explicit.

The reproduction checks increase confidence in the arithmetic, particularly Table 5 and the confirmed portions of Table 2b. They do not independently verify all six tables, the construction of the original action inputs, or the scientific interpretation. I see no basis in this packet to reject the headline H and W as descriptive quantities; I see several reasons to reject stronger interpretations of them.

**4. Implications for the policy stage**

I would proceed, but make the central question prospective: can a policy using only history achieve a positive net improvement, with an acceptable distribution of harm, on unseen vehicle-days and then the sealed confirmation split?

Before policy comparisons, I would freeze the following:

- The exact action space, treatment of invalid-current-frame candidates, slot ordering, tie handling, and no-op option. A swap-only policy and a policy allowed to delete have different oracle ceilings. If a combined policy can choose either, its ceiling must be computed for that union rather than assumed to be H.
- The primary metric, practical margin rule, aggregation hierarchy, confirmation population, and policy-selection criterion. Keep registered quantities intact and label additional criteria as specified after seeing this packet.
- A fair computational budget. Each policy must choose from history before its one predictor call. It cannot run 14 candidate forecasts, inspect realized S0 loss, or use oracle mode-change labels to decide. Offline evaluation can compute counterfactuals without making them inputs available to deployment. If a design needs an additional S0 forward pass at decision time, that is a different budget and should be declared.
- A history-only abstention mechanism whose threshold is selected within development training folds. A fixed no-op baseline is essential. Optional margin-sensitive training targets could discourage chasing tiny positive labels, but that choice must be validated inside development rather than tuned on confirmation.

I would include the planned random, closest-approach, learned-gain, and deletion baselines, and make their outgoing-object rules explicit. A closest-approach heuristic that picks an incoming object is incomplete until it also specifies what to remove. Useful simple comparators include the native no-op and the stated boundary swap. A row-first or deletion-guided model could test whether the outgoing-choice structure is exploitable, but its deletion scores at decision time must themselves come from history, not extra predictor evaluations or future labels.

The learned policy should be assessed on the action it actually selects and the resulting net gain. Low average prediction error over all actions is not enough: selection focuses on extreme predicted gains, where systematic overprediction can be especially damaging. Likewise, learning a single exact argmax label may waste the near-tie structure. A gain-ranking or regret-sensitive objective that tolerates near-optimal alternatives is worth considering, without assuming it will work.

All labels from a window must remain in the same fold. Outer vehicle-day folds should estimate performance; feature choices, hyperparameters, abstention thresholds, and model selection should occur within the corresponding training data. Using the same out-of-fold scores repeatedly to choose among many designs still creates selection optimism. If vehicle-days share a vehicle or other persistent characteristics, decide whether the scientific target is new days or new vehicles and use the appropriate grouping. The packet does not resolve that issue.

For each policy I would report absolute day-equal ADE and net gain relative to S0 first. Then report the ratio of aggregate net gain to the matched aggregate oracle ceiling, keeping negative gains in the numerator. Avoid a mean of per-window recovery ratios, which becomes unstable when H is tiny or zero. Report all-window results as primary and eligible-window results separately, with explicit weighting and coverage.

I would also report abstention frequency; rates and magnitudes of gains above m and losses below -m; the distribution of selected-action harm, including a prespecified upper-tail summary; and the secondary metric changes. A positive mean alone could hide damaging regressions. W describes possible damage from an adversarial hindsight choice, not the probability or expected harm of the deployed policy, so it cannot substitute for selected-action risk measurements.

Uncertainty should respect the grouping and dependence structure, and per-seed results should be visible. With only three predictor seeds, seed variability will remain imprecisely characterized. Specify whether policies are trained separately for each predictor or expected to transfer across predictors; these are different claims. Freeze the final confirmation procedure before opening the sealed split.

I would avoid presenting the hindsight S0-loss tertiles as an actionable gate, treating same-mode selection as automatically implementable in one pass, treating row/column oracles as baselines a real policy can achieve, or repeatedly selecting policies on confirmation results.

**5. Further analyses of the existing table that could change the conclusions**

I would prioritize a short list of discriminating analyses rather than continue generating descriptive slices.

First, compute matched per-window oracle envelopes for swaps, deletion, and their union, all including no-op and using identical aggregation. Report how often and by how much the best swap exceeds the best deletion, and the reverse. Existing averages and the decomposition at the selected swap do not answer this. It could change the conclusion about whether optimizing incoming objects is worth the added policy complexity.

Second, examine joint metric outcomes at practical thresholds. For instance, measure the best Top-1 gain available when neither secondary metric may deteriorate beyond a prespecified tolerance, and compare it with the unrestricted oracle. This would be a diagnostic hindsight frontier, not a deployable constraint. If most Top-1 headroom survives, the case for broadly useful error reduction strengthens; if it collapses, the interpretation becomes much more metric-specific. Table 4's means and negative counts cannot decide this.

Third, decompose worst-swap losses over the full population and compare them with best-swap decompositions. Quantify how much deletion damage is repaired or amplified by filling. The extreme rows suggest an asymmetry, but a full analysis could overturn it and alter whether a deletion-oriented policy is sensible.

Fourth, examine the within-window action matrices for structure that matters to restricted policies. Separate row effects, column effects, and residual interaction under an explicitly stated weighting, and compare relevant restricted oracle values. Also ask whether near-optimal swaps span several outgoing objects or mostly reuse one outgoing slot. This could distinguish a largely separable search problem from one that requires matching particular incoming and outgoing objects. It would still not identify a physical mechanism or establish history-based learnability.

Fifth, test robustness of the descriptive conclusion to concentration and numerical scale. Retain the registered mean, but show prespecified descriptive trimming or contribution curves, raw-gain concentration alongside weighted concentration, and margin-based rather than merely positive labels. This could determine whether the apparent breadth of opportunity mostly reflects tiny gains while its practical magnitude depends on a narrow tail. Do not redefine the target population by discarding difficult cases after seeing them.

A useful restricted-action comparison is an oracle over incoming candidates with outgoing slot fixed at 14. That action family avoids shifting retained objects. If it retains substantial headroom, it further weakens an explanation based entirely on compaction. If it loses most headroom, that would not prove an ordering artifact: it also prevents removal of potentially important slots. The existing table cannot cleanly isolate those two explanations.

The highest-value next evidence is ultimately the honest cross-fitted policy performance, which additionally uses the history inputs listed in section 5. No rearrangement of outcome labels alone can establish that they are predictable from history. Likewise, changing the seed requires new enumeration, and direct tests of order invariance or alternative tensor constructions generally require new model runs. I would state these limits rather than promise that further table analysis can resolve them.

**6. What a paper can responsibly claim**

A defensible statement would be:

“For one trained AutoBot predictor on the development sample, exhaustive evaluation of the specified single-swap input interventions revealed substantial hindsight variation in ego forecasting error. The registered day-equal Top-1 oracle improvement was 63.99 mm, while the worst-swap deterioration was 86.32 mm; a uniform random swap had mean gain -1.45 mm. Exploratory analyses found material oracle improvement in about 70% of candidate-eligible windows, strong concentration of total gain and loss across windows, contributions from both deletion and subsequent filling along the defined intervention path, and partial but incomplete transfer across error metrics. Substantial oracle headroom remained when the Top-1 mode index was held fixed. These results characterize sensitivity and hindsight opportunity; they do not demonstrate recoverability by a decision-time selection policy.”

I would distinguish the registered definitions from the six exploratory analyses explicitly, including the fact that they were selected after the headline results were known. The latter can support hypotheses and motivate prespecified follow-up. They should not be presented as independent confirmation of a mechanism.

I would not claim that nearest-neighbor selection is generally inferior, that the oracle gain is a deployable improvement, that the model has identified the truly relevant traffic participants, that roughly half the gain is recoverable through one-coordinate selection, or that the observed ADE changes imply improved driving safety. Even a successful selection policy would establish performance for a particular frozen predictor and evaluation distribution before supporting broader claims.

The two additional predictor seeds would test dependence on training randomness. A sealed confirmation sample would test generalization of the frozen procedure. These are complementary checks, not substitutes. If the present sample is the only evidence available at publication, the paper should remain a descriptive oracle/sensitivity study with exploratory mechanism analysis.

**7. Other issues the authors may be missing**

The most important missing distinction is between improving this predictor's realized error and selecting objectively more informative scene content. A policy can improve a frozen, imperfect predictor by compensating for its weaknesses. That is a legitimate engineering result, but it is a different claim from discovering which objects matter to the actual future.

The packet also leaves the meaning of “different choice of 14 objects” somewhat broader than the implemented experiment supports. It exhaustively searches single replacements of the native set under one ordering convention. It does not exhaust all 14-object sets, multiple simultaneous swaps, alternative orderings, or other input budgets. H is an upper bound for the specified one-swap policy class with abstention, not a universal ceiling on object selection.

There is a further gap between numerical and practical significance. The 1% margin is valuable because it was registered and is above the reported numerical variation. It does not independently establish operational importance. The average oracle gain is about 6.4 cm of ADE over the evaluated horizon, while some selected extremes exceed a meter. Both the average scale and the tail deserve interpretation, but neither directly measures collision risk, planning quality, or interaction correctness.

The 460 windows without legal swaps are part of the primary evaluation population and constrain overall policy benefit. Their zero contribution to H does not establish that their predictions are accurate or insensitive to every possible input edit. It only says that the particular swap action family is unavailable there.

Finally, a null policy result would still be informative. Large hindsight headroom can coexist with little recoverable history-based signal, particularly when future realization and metric-specific selection drive the oracle advantage. The study should preserve that possibility as a legitimate outcome. At present, the evidence justifies carrying out the policy experiment; it does not justify expecting it to succeed.
