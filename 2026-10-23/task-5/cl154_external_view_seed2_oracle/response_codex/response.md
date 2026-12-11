1. **What the results show, and what they do not show**

My reading is that this frozen predictor is substantially sensitive to which surrounding objects occupy its limited input. Hindsight can exploit that sensitivity in both directions. The mean best improvement is 63.99 mm, about 19.7% of the baseline mean, while the mean worst deterioration is larger, at 86.32 mm. With the stated common aggregation, the swap oracle would reduce mean Top-1 ADE from 324.95 to 260.96 mm. These are meaningful changes relative to the registered margin and much larger than the reported numerical variation.

This is not evidence that replacing nearby objects with farther objects generally helps. Uniform random replacement is slightly harmful on average. The boundary replacement also has a slightly negative mean, with substantial variation. The native rule therefore leaves exploitable hindsight opportunities, but these results do not establish a generally superior replacement rule.

The strongest supported conclusion is an existence claim about this model, action space, seed and development sample. The results do not yet establish that useful actions can be identified from history, that the effect transfers across training seeds or data splits, or that it improves driving safety or closed-loop performance. They also do not establish that truncation is the principal cause of prediction error.

The near-universality of positive headroom among eligible windows is less impressive than it first appears. Each window offers many opportunities to find a positive change, and the reported count uses zero rather than a practical threshold. A maximum over hundreds of correlated alternatives can be positive almost everywhere even when actionable structure is weak. This is real hindsight headroom, not necessarily numerical noise, but its prevalence is not evidence of learnability.

2. **Where the headroom probably comes from**

The most plausible working account is a mixture: removing certain included objects changes the predictor beneficially, and the identity of the inserted object provides further opportunities to change its trajectories and probabilities. Some changes may reflect useful interaction information; others may be fortuitous perturbations of an imperfect predictor. Searching many alternatives against the realized future amplifies both mechanisms. The current summaries do not identify their relative contributions.

The deletion results make a pure “the predictor only needs a missing relevant object” account inadequate. Removing information alone can help substantially. Conversely, swaps appear to offer considerably more headroom than deletion, subject to resolving their aggregation scopes. That suggests insertion offers additional options; it does not show those options help because they contain causally relevant information. An inserted object can also act as a model perturbation.

Several quantities narrow the possibilities:

- Numerical repeatability and the small tested batch and permutation effects make ordinary numerical instability or simple slot ordering an implausible explanation for the aggregate effect. They do not validate every aspect of the replacement implementation.
- Same-Top-1 headroom of 54.59 mm shows that a change in the winning mode index is not necessary for most of the effect. The loss from restricting the oracle to same-mode swaps is 9.40 mm. This differs from the approximately 12.86 mm contributed by windows whose unrestricted winner switches modes: those windows can still have beneficial same-mode alternatives.
- The small probability gaps in switching windows are consistent with sensitivity near a ranking boundary. Without comparison to non-switching windows, they do not establish enrichment or a complete explanation.
- Headroom under probability-weighted ADE and minADE shows that the phenomenon is not confined to the Top-1 ranking operation. However, those are separately optimized oracles. They do not show that the Top-1-optimal actions improve the other metrics.
- Increasing headroom with candidate count is consistent with a larger search space, denser or more complex scenes, or more useful excluded information. It does not distinguish these explanations.
- Boundary swaps show that nearly equal distance rankings need not imply interchangeable model inputs. Their heavy-tailed effects do not, by themselves, show that the distance rule is generally defective or that nearby ranking boundaries are uniquely unstable.

Alternative accounts that remain compatible with the numbers include distractor removal, missing interaction information, sensitivity to occupancy or input-distribution changes, and largely unpredictable perturbations selected retrospectively. The almost unchanged combined oracle does not resolve these accounts: a large swap action set can approximate favorable deletions by inserting objects with little additional influence.

3. **Further analyses of the existing action table**

All the following should be identified as post-result analyses. I would prioritize analyses that could change the interpretation or the policy design.

**First, reconcile supports and aggregation, then examine paired oracle differences.** Recompute the registered quantities from an explicit ledger of eligible windows, no-action values, recording weights and day weights. Compare swaps, deletions and their union on exactly matched supports. If swaps retain a large advantage over deletions, insertion contributes opportunities beyond removal. If much of the apparent difference is a denominator effect, the mechanistic interpretation changes materially. The combined-oracle numbers particularly need the clarification described in answer 6.

**Second, decompose the winning actions, not just the separately optimized means.** For each swap, write its gain as deletion gain for its outgoing object plus the incremental gain from inserting its incoming object. Summarize these components for the swap winner, and compare that winner's outgoing object with the best deletion. Also examine incoming-object variation while holding the outgoing object fixed, and outgoing-object variation while holding the incoming object fixed.

If swap winners mostly remove harmful objects and insertion adds little, a deletion or outgoing-object policy deserves priority. If insertion contributes strongly even when deletion is neutral or harmful, incoming-object selection is central. If gains depend strongly on particular outgoing–incoming pairs, independent rankings of objects may be inadequate. None of these decompositions alone establishes semantic relevance or causality.

**Third, measure how broad the useful action set is.** Report within-window fractions of swaps exceeding the practical margin, causing a deterioration larger than that margin, and lying within a fixed tolerance of the oracle. Report best-to-runner-up gaps and gains across action quantiles. Separate a near-optimal set from a merely beneficial set.

Many beneficial or near-optimal actions would make exact winner identification unnecessary and support a tractable policy problem. Isolated winners amid many harmful actions would make the oracle a difficult target and favor conservative selection. Unique floating-point maxima do not distinguish these situations.

**Fourth, control the opportunity count.** Subsample a fixed number of incoming candidates, retaining all outgoing choices, and plot expected best and worst changes against that number on common eligible windows. Where comparing candidate-count strata, also match or condition on available baseline difficulty and motion variables.

If the candidate-count gradient largely disappears, search opportunity explains much of that gradient. If it remains, scene or candidate composition matters. This would refine interpretation, but would not by itself identify which physical interactions matter.

**Fifth, cross-evaluate actions across metrics.** Evaluate the Top-1 winner, same-mode winner, deletion winner and simple alternatives under all three losses, using the same actions and weights. Broad agreement would support a more general prediction-quality improvement. Systematic deterioration in other metrics would narrow the claim to the chosen objective and expose a potential policy tradeoff.

**Sixth, inspect concentration and practical prevalence.** Report gain distributions across windows and days, the fraction above the margin, contributions from the largest-gain windows and days, and leave-one-day, vehicle and date sensitivity where identifiers permit. Use these as supplementary diagnostics, preserving the registered estimand.

Broad support would strengthen the case that this is a recurring phenomenon. Concentration in a few difficult episodes would change the story to a narrower one and make dependence and transfer particularly important. It would not invalidate the registered mean.

Analyses that would mainly add detail include finer boundary-gap bins, more examples of unusual winners, and additional descriptive speed strata. They become consequential if they reveal an implementation problem or motivate a subsequently tested decision-time rule. I would not prioritize a long catalogue of subgroup extrema.

4. **Expectations and design of the policy stage**

I would expect policies to recover materially less than the oracle, but I would not predict a recovery percentage from these aggregates. The large action space and realized-future optimization make a substantial gap plausible. The reported random mean supplies a modestly negative reference. It says little about whether a closest-approach heuristic or learned policy can identify useful structure. Deletion looks like a credible competitive baseline.

I would retain the planned policies and make the following design choices explicit before fitting or selecting them:

- Include the native no-change action. A deployable selector should be able to abstain. Report any forced-action variant separately, so abstention does not obscure action quality.
- Evaluate development performance out of fold, keeping all actions from a window together and grouping related recordings appropriately. Account for shared vehicles, dates and overlapping histories; do not randomly split action rows. If new-vehicle and new-date transfer cannot both be estimated cleanly, state which generalization setting is being tested.
- Align training weights with the day-equal evaluation target. Otherwise, windows with many candidates can dominate an action-level training objective simply because they generate more rows.
- Freeze candidate generation, feature availability, preprocessing, model selection, abstention thresholds and confirmation endpoints before opening the sealed split. Do not use the future-motion stratum as a policy input.
- Use the remaining seeds to distinguish a policy adapted to each predictor from one transferred across predictors. Those are different claims. Three seeds help assess robustness but are not a large sample of training variability.

Report absolute mean gain first, followed by the ratio of mean policy gain to mean matched-support oracle headroom. Avoid averaging window-level ratios, which are unstable when headroom is tiny. Report eligible-window results alongside the registered all-window results, action and abstention rates, gains on selected windows, harmful-action frequency, adverse-change quantiles and performance under the secondary metrics. Clarify how deletion actions in no-swap windows enter the comparison and denominator.

Prediction correlation or winner-classification accuracy is insufficient: the decision rule must achieve positive realized gain. Action labels are highly dependent, and an almost-correct ranking can still select a harmful action.

A convincing positive result would show a frozen history-only policy exceeding the practical margin on sealed data, improving on no change and simple baselines, with reasonable consistency across seeds and groups and transparent adverse tails. A convincing negative result would show that reasonably capable, properly tuned policies fail on held-out data, with uncertainty sufficiently small to rule out the prespecified useful effect. Failure of one architecture, or an interval spanning both zero and useful gains, would be inconclusive.

5. **Claims under low or high policy recovery**

If recovery is low, the paper can claim that this predictor has substantial hindsight sensitivity to input selection, while the tested history-only policies recover little under the evaluated conditions. If uncertainty supports it, the paper can exclude practically useful mean gains for those policies in that setting. The distinction between available hindsight gain and accessible decision-time gain could itself be a useful result.

It could not claim that input selection is intrinsically unlearnable, that all history-based policies must fail, that nearest-object selection is optimal, or that excluded objects contain no useful information. Failure could reflect inadequate features, policy capacity, optimization, sample size or distribution shift. It would also not show that the oracle gains were fictitious; it would show that the tested methods did not reliably capture them.

If recovery is high and confirmed, the paper can claim that decision-time selection improves the evaluated frozen predictor over its native rule and captures a stated fraction of its enumerated oracle headroom. Replication across training seeds would strengthen that claim.

It still could not claim general superiority across architectures or datasets, identify the causal importance of selected objects, or infer improved closed-loop safety from ADE alone. It should compare with deletion and the simple heuristic before attributing the benefit specifically to learned selection. The oracle is a ceiling only for the specified per-window action set and objective; it is not a ceiling for multiple swaps, retraining, larger inputs or other interventions.

6. **Potentially misleading definitions or tables**

The most urgent issue is the support of the deletion and combined quantities. “Counted only in windows that have truncated-out candidates” could mean zeroing other windows under the original weights, or excluding them and renormalizing at one or more aggregation levels. These are different estimands.

If 32.27 and 36.88 use the same original weights, with the former zero outside candidate-bearing windows, deletion headroom outside those windows contributes 4.61 mm. If the combined oracle permits deletion in all windows, its improvement over the swap oracle must then be at least 4.61 mm, whereas the table reports only 0.03 mm. Under those assumptions the numbers cannot all be correct. Different supports or renormalization could resolve this, so I would request clarification rather than declare a numerical error. In particular, state whether the combined oracle is restricted to candidate-bearing windows.

Other likely reviewer concerns are:

- Boundary eligibility covers 2,349 windows, whereas 2,455 have legal swaps. Explain the missing 106 windows and whether their exclusion is informative.
- Explain how the boundary-gap subgroup means relate to the overall boundary mean. All three subgroup means are more negative than the overall mean. Hierarchical reweighting can produce this, so it is not automatically an error, but window counts are not sufficient to reconstruct these averages.
- State whether every window has 14 actual in-set objects, how padding and invalid histories affect legal actions, and what “remove” means for an empty slot if such cases exist.
- The 98.75% bands are explicitly uncalibrated, which is appropriately disclosed. Their precise nominal level nevertheless risks suggesting formal multiplicity control or reliable coverage. State why that level was chosen and do not use exclusion of zero as a confirmatory significance claim.
- Reported marginal bands do not provide uncertainty for paired differences such as swap versus deletion. Those comparisons need paired analyses with matched weights and supports.
- The boundary maximum of 945.1 mm and median of 1.44 mm make the mean absolute change easy to overgeneralize. “Typical boundary sensitivity” would be a misleading description of the mean alone.
- Keeping the same mode index does not keep its trajectory fixed. Explain mode correspondence across inputs, especially if mode labels are exchangeable. The same-mode result rules out a necessary index switch, not all multimodal effects.
- Worst loss is an adversarial hindsight quantity, not the expected harm of a policy. Likewise, oracle headroom is not expected benefit. Comparing the two does not establish deployment risk or utility.
- The future-motion stratum is acceptable as labeled description, but cannot justify a decision-time exclusion rule. The usability check supports basic predictor competence, not broad representativeness or competitiveness.

Finally, keep the margin's defining rule fixed when the other seeds arrive. Distinguish the preregistered percentage rule from the later numerical value, and specify which baseline and seed aggregation determine that value.

7. **What else is missing**

The central missing bridge is whether actions have stable, decision-time-predictable value. Two inexpensive diagnostics would help once the other seeds arrive: evaluate the action chosen by one seed on the other seeds, and examine overlap of practically good action sets across seeds. Transfer would support shared structure in selection value. Poor transfer would suggest model-specific sensitivity, although it would not rule out a useful policy trained for each frozen model.

I would also inspect the largest gains and losses against the recorded action definitions, validity masks and histories. The current sanity checks are useful, but extreme cases deserve an implementation audit before they anchor the scientific narrative. This is verification, not a reason to remove inconvenient observations.

The work would benefit from stating its intended contribution precisely: an audit of input-selection sensitivity, a practical selector for a frozen predictor, or an explanation of which objects matter. The first is already supported within the development setting. The second depends on the policy stage. The third requires evidence beyond hindsight improvement and object selection frequencies.

My overall judgment is that these are promising audit results and a good reason to run the policy experiment. They are not yet evidence of an operationally useful selector or a settled explanation of why selection matters. The most valuable next step is to connect a clearly defined, matched-support oracle to a frozen history-only policy evaluated honestly on unseen data.
