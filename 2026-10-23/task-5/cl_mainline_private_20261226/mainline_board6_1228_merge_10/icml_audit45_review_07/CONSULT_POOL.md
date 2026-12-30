# Independent scientific review of a pooled residual control for discrete agent selection

Tier 1 - This is a reversible scientific discussion. An error could lead to a mistaken mechanism claim. It can be revisited using the supplied definitions and synthetic examples. [C01][N01]
Action: none

This is a confidential methodological consultation in English. Please answer in English, with independent derivations, small numerical checks and decisive counterexamples as warranted. Do not invoke tools, access private data, contact anyone, or propose operational changes outside this scientific question. You may provide explicit proofs and results without disclosing hidden reasoning. [N01]

## Research question

We study five frozen motion forecasters. The input preprocessor can swap one included neighboring agent for an excluded one. Each legal swap produces one complete candidate trajectory. There is no framewise splicing. We audit the gap between hindsight optimization, feasible decision policies, and direct output correction. A proposed post-first-read supplement asks who wins when both sides can use empirical residual scenarios. What exactly is learned by adding a common, recentered error law as a control? Does the design separate a change of scoring function from the actual benefit of choosing donor residuals by speed? This is a one-pass opportunity if later approved. We favor discriminating comparisons over expanding the protocol. [C01][N01]

Write u=y-C for the realized residual from the calibrated origin and d for the full swap displacement. L is the mean of the 30 planar Euclidean norms, in mm. G(d)=L(u)-L(u-d) is realized gain. The legal menu is fixed at decision time. Abstention gives zero, handled by a separate strict gate. With expected loss J_Q(d)=E_Q L(t-d), one arm W selects d_Q minimizing J_Q among swaps, breaking ties by original menu order. It acts if J_Q(0)-J_Q(d_Q)>tau. A direct arm R takes the unconstrained framewise geometric median of its scenarios and uses the same gate principle. A third arm B uses a speed-matched borrowed menu. The original point-based swap and correction are S and CG. Each main arm has the same opportunity to tune ridge penalty, prior scale, kappa in {0,1}, and gate via nested fivefold cross-fitting on training outcomes. A utility tie within tolerance favors kappa=0, then inherited order. Arm-specific tuning can yield different centers and gates. Primary F1=W-R. Also F2=W-S, F3=R-CG, F4=W-B, I=F2-F3, hence F1=(S-CG)+I using common support. Existing diagnostics compare W to executing W's own median on W's action mask. These comparisons are in held-out realized gains, larger is better. [C01][N01]

For W's fixed selected recipe in one seed and outer fold, p_i is a fitted point residual. Donor residuals e_j=u_j-p_j come from eligible training folds only. Target outer and current inner folds are excluded from donor calibration and prediction, and a donor's prior also excludes its own fold even upstream. For each target i form Q_i from t_ij=p_i+kappa e_j at the 201 closest speeds in this donor library, deterministic key ties. A 101 odd-rank sensitivity run reselects full arms. Let b_i be the framewise geometric median of e in this neighborhood, b_0 that of all eligible donors under the same exclusions and recipe, with size usually in the thousands and possibly even. Let m_i=p_i+kappa b_i, m0_i=p_i+kappa b_0. [C01][N01]

## Proposed third revision to evaluate

Hold W's parameters, target window, legal menu, and actual binary action mask A fixed. For each target, use four complete actions (the first one is W's action). Each minimizes expected ADE for the indicated scenarios. [C01][N01]

- Q uses m_i + kappa (e_j-b_i) for the nearest 201 donors. [C01]
- Cc uses m_i + kappa (e_j-b_0) for the entire eligible pool. [C01]
- M is the action closest to m_i under L. [C01]
- P uses p_i + kappa e_j for the entire eligible pool. [C01]

Define V(a)=mean of A G(a) on the whole replaceable support, including zero for closed windows. Compute scoring T=V(Cc)-V(M), shape H=V(Q)-V(Cc), center K=V(Cc)-V(P). Report T+H as ranking beyond the same median and H+K as the total effect of speed-matching. Also report forced actions on every eligible window. If the median projection does not pass W's gate on its own predicted score, separate those contributions and also show W versus abstention. Report the action-distance cap for H, exposure to kappa=1, and paired differences recomputed on the same scene draws. Equal average of three fitted seeds within a scene. Fitted policies and donor pools fixed during resampling. Models share many scenes, but supports differ. No model-specific numerical data are disclosed. Some models have small old gaps versus correction, one a clear positive gap, one a large negative gap. Another beats a borrowed menu while not decisively outperforming direct correction. [C01][N01]

Synthetic pilots can yield a positive T when all speeds share the same time-varying spread, positive H when the high-variance frames vary by speed, and a dominant K when skew changes with speed. No real results exist for these new contrasts in this consultation. The full pool was chosen to avoid arbitrary subsampling, with a suggestion that this makes a positive H more demanding. The intended reading of K>0 is that speed moved the center in the right direction and direct correction can also get that part. The proposed null for H says that conditional on all decision data, errors around m_i genuinely follow this centered empirical pooled law. The paper must distinguish this from a generic common but unknown law. [C01][N01]

## Three concrete test worlds

Use one frame repeated throughout. Center m=(2,2). Menu actions m+(1,0), m+(0,0.8). Two equal-size groups. Local estimated laws are X in group 1 and Y in group 2. X has offsets (-1,0),(0,0),(1,0) with probabilities .4,.2,.4. Y rotates X by 90 degrees. Both local estimates and the balanced mixture have this same center. The full estimated pool is their equal mixture. All gates are open. True laws by group are (X,Y), (X,X), and (Y,X), with the fitted library held fixed. Also consider how the answer changes if the pooled law is the actual unconditional population law. Integer version: counts 80,41,80 per neighborhood of 201, or 40,21,40 for 101. Hand examples are in mm. [C02][N01]

## What to decide

1. Independently audit the definitions, algebra and wording. Recompute these worlds. Which apparent positive results can arise without speed being genuinely useful? Specify your null conditions and distinguish realized, conditional and fitted-policy results. [N01]
2. Find a sharp example where a component or attribution is misleading, especially under interactions of menu geometry, centers, gates or finite donor counts. Investigate whether a pooled empirical median tie matters for the comparison and what smallest deterministic repair works. [N01]
3. Can we do better without another fitted arm? Think of an estimand that separates matching the local shape to the right target from the change between optimizing a common mixture and using multiple local rules. Consider holding the center fixed while reassigning intact local libraries within the same training recipe. Would this answer a useful question? What if menus or gates differ? Give practical low-cost options, or explain why a smaller design is preferable. [N01]
4. State what a reviewer can reasonably infer about forecasting uncertainty, model comparison, and the need for a new paper claim. Discuss computational feasibility when there are hundreds of swaps per window and thousands of donors. We want the smallest worthwhile change before any second use of outcomes, with binding separation from the main policy comparison. Give a concrete recommendation, statements to keep or remove, and a methods paragraph. [N01]

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r3_PAIRED_FUTURES.md | 6fe1e7b84852d3a1e970b6d8081602cb1e8a1c14de34cc11363ce298ccf5663a
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\MEDIAN_RANKING_REVIEW.md | 436eaf3ac03716a3ada2cb182ea20d04fdaf45f180a1b6e44c14ff0649781e3c
N01 | nocode | Anonymized question and toy comparisons prepared for a scientific discussion. No access to any research data is requested.
```