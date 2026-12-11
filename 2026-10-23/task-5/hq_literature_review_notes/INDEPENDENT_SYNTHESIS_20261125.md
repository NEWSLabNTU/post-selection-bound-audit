# Frozen-trajectory selection | HQ assessment for the project owner
Tier 1 - A mistaken literature comparison could overstate the paper's contribution. Check the cited experiment and metric before drafting.
Action: read-only

## Where the reviews disagree

Gemini foregrounds planner utility and six-of-many subset metrics. Claude also assigns RECTOR to planning. The Codex response locates the decisive experiment in RECTOR Table IX. Under Protocol A the authors hold the six candidates fixed and compare the selected trajectory against the recorded future. Mean selected ADE is 2.953 m under confidence selection, 2.330 m under weighted rules and 2.740 m under lexicographic rules. This establishes a precedent for improved selected-path displacement error in an ego-perspective, open-loop evaluation. The checkpoint was chosen on the augmented validation split. Protocol B supplies oracle applicability and has its own results. The switch fraction and transfer to our selector remain open. [C01][C02][C03] [RECTOR, Tables IX and X](https://arxiv.org/html/2605.25095)

## The experiment I would put at the center of the paper

Hold the predictor weights, scored ego, evaluation windows, future horizon and loss fixed. Compare choosing among the six existing trajectories with changing one observed neighbor and running the predictor again. Record the outgoing ID, compact the retained neighbors and append the specified eligible outsider. The deletion arm isolates removal. Comparing replacement with deletion measures what introducing that donor adds under this ordering. The order control tests sensitivity to moving an original neighbor to the last slot. CausalAgents establishes deletion sensitivity, while Jost and colleagues demonstrate gains from retrospectively chosen social subsets using future-informed attribution. Neither result establishes the performance of our online substitution policy. The exact paired design remains a gap in this bounded search. [C01][C02][C03] [CausalAgents](https://arxiv.org/abs/2207.03586) and [Jost et al.](https://arxiv.org/abs/2604.03463)

Keep the action set, reporting population and compute cost explicit. The comparison acts on swappable windows. The CL247 primary utility extends gains across all 2,915 windows, with zero assigned when baseline is retained. A conditional mean among changed cases has a different denominator. Report actual predictor calls: output selection can reuse existing predictions, while evaluating a substitution uses the observed donor and a new forward pass. Shared windows and prior construction do not establish equal inference cost.

## What the decomposition measures

For each window let b be the baseline winner, s the selected post-intervention trajectory and m the baseline candidate closest to s by trajectory-to-trajectory ADE. Using the same target, frames and loss L throughout, L(b) - L(s) equals [L(b) - L(m)] + [L(m) - L(s)]. The first term measures the change attainable by choosing that original trajectory. The second measures the residual change from that trajectory to the actual output. Pure output reranking gives zero residual because the selected path already exists in the original pool. Record the matching and tie rules. The identity describes geometry and error under an assignment. Internal mode identity would require independent evidence. FutureLift follows the original highest-scoring mode through refinement in section 4.6, Figure 3. It supplies a close precedent for the displacement diagnostic. [C01][C02][C03] [FutureLift, section 4.6](https://arxiv.org/html/2610.22215#S4.SS6)

## Suggested manuscript wording

Prior work has shown that changing the selection rule over a fixed trajectory set can reduce the displacement error of the selected trajectory. We compare output reranking with replacing one observed neighbor and rerunning the same frozen forecaster, then quantify how much of the paired error change is accounted for by selection among the original trajectories and by displacement relative to the closest original trajectory.

This wording describes the comparison before its outcome is known. The literature supports a scoped comparison with the cited protocols. Priority claims and claims that either intervention wins require separate evidence.

## Personal working view for the later discussion

The immediate consequence concerns the introduction and the choice of comparator. The literature warrants revising a broad priority claim now. It gives no reason by itself to change a registered intervention, reopen a result, or infer the direction of our effect. I would anchor the paper in a decision a practitioner actually faces: given a fixed predictor, when does another pass with a different observed neighbor buy something that selecting a different existing output cannot deliver? The appropriate comparison includes both error and the number of predictor calls. [C01][C02][C03]

My first priority would be to distinguish headroom from accessible gain. An offline diagnostic could compare the lowest realized error among the original six with that of the substituted winner on the same scored frames. A substituted trajectory beating all original six on a window is direct evidence that selection from that pool could not reach its realized error there. The converse leaves open the practical difficulty of choosing the best original trajectory online. Ground truth belongs in retrospective scoring. Any extra diagnostic on protected data would require its own permitted scope. I would first check whether existing registered quantities already answer this question.

My second priority would be to explain which part of a replacement matters. On common support, pair full substitution with deletion and with an order control, preserving the ego, donor eligibility, retained tracks and their ordering. If deletion accounts for most of the observed difference, the case for donor selection weakens. If moving an existing track to the end accounts for it, slot or ordering sensitivity becomes a stronger explanation. If a donor adds value beyond both controls across seeds, the case for context choice strengthens. These are proposed interpretations; the literature review supplies none of these outcomes.

My third priority would be an operational comparison. Show the primary all-window paired estimate, the share of windows the policy acts on, and actual additional forward calls for each arm. A conditional gain on a small selected subset can coexist with little population benefit. A future budget-matched analysis could ask how much error each policy removes at a specified average number of extra calls. The budget and retention rule should be set using permitted development material before evaluating the comparison. This is an option for later discussion, outside the current registration unless already covered.

Finally, I would check whether geometric attribution is stable enough to carry the explanation. Record the distance gap between the nearest and second-nearest baseline modes and identify exact ties. Near a tie the total error change is stable by construction while its two components can depend heavily on the assignment. If this ambiguity concentrates in the windows driving the estimated contributions, I would give the paired total greater prominence and describe the decomposition as exploratory. If correspondence is stable across plausible tie handling and the residual is reproducible, a geometric explanation deserves more space. Across models, compare identical supported actions as well as model-native coverage; an action that is unavailable under a shorter history has no conditional effect estimate there.

I would start with the manuscript positioning and existing registered quantities. I would propose additional analyses where the answer can discriminate between the interpretations above and where the access decision allows them. This memo records personal proposals for later joint review; it authorizes no analysis, result access, or design change.

```claims
C01 | sha | lit_reranking_original_answers_20261125/GEMINI_FINAL.txt | eaab69185d30997e117a40fd0fab2a5e61d443332aaf0ac402ea60709bb5dc20
C02 | sha | lit_reranking_original_answers_20261125/CODEX_FINAL.md | 60eab348b2e64867fd36ff6362d86c86d5c975db5ba67ad2da47f79eadfba9ce
C03 | sha | lit_reranking_original_answers_20261125/CLAUDE_FINAL.txt | 544898175313bbcbc99d5166e2ab1c95eea36553e7380696888b462161e7138e
```
