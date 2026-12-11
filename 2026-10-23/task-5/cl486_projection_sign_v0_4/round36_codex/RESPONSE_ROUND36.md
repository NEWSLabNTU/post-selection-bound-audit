# Round 36 donor criterion

## Q1. Statistic

**Choice.** Use option (b), total variation between the gain and loss distributions of the three-valued projection sign. Denote it by TV. Keep the signed positive-rate difference, J, alongside it.

**Registration wording.** “Within each seed, use the same donor-supported gains (D > 1 mm) and losses (D < −1 mm) for both directions. For each sign s in {−, 0, +}, let Δ_s be its rate among gains minus its rate among losses, counting exact zeros separately, weighting actions equally within class and averaging the 20 draws within each donor action. Report TV = ½ Σ_s |Δ_s| and J = Δ_+ for donor and own projections, counting one sign per own action.”

**Reasons.** TV measures a specific capability. Under equal gain and loss priors, the best classifier that sees only one projection sign has balanced accuracy (1 + TV)/2. It assigns each sign to the class where that sign occurs more frequently. With three signs, the differences sum to zero, so TV also equals max_s |Δ_s|. This includes a difference concentrated in the zero category, even when the two nonzero contrasts separately look small. With no zeros, TV reduces to |J|. For the own direction every gain is positive, so TV_own = J_own = L + Z_own,loss on the same actions. A ratio would make the donor score depend on own performance. A rank-based AUC would also use differences in magnitude within a sign.

**Strongest objection and reply.** TV hides whether positive donor projections favor gains or losses and can be positive in a finite sample even under identical sign distributions. Reporting the signed contrasts (including J) and uncertainty makes both issues visible. The interpretation concerns a single sign from the specified donor draw. A classifier using the distribution of all 20 signs for each action asks a different question.

## Q2. Line

**Choice.** Use the quantitative sentence with no donor cutoff. The packet supplies an interpretable scale for a margin, but no scientific reason why a particular improvement in balanced accuracy counts as negligible.

**Registration wording.** “At each site meeting the L requirement, use the sentence ‘For seed [ID], sign separation on the matched actions was TV_donor = [value, interval] against TV_own = [value, interval], with signed positive-rate differences J_donor = [value, interval] and J_own = [value, interval].’ Report the same estimates in the results table at every evaluable site and seed, regardless of L.”

**Reasons.** TV = 0.10 means an optimal sign-only rule has balanced accuracy 0.55. TV = 0.05 means 0.525. Choosing between those margins requires a reason that a gain of five or 2.5 percentage points can be disregarded for this claim. The transfer from majority agreement supplies none. An upper confidence bound can test an independently justified equivalence margin, but cannot choose it. Dropping “little” preserves the comparison and lets the reader see its precision.

For a reproducible interval, use 10,000 paired recipient-window bootstrap replicates per seed (PCG64, seed 36, windows in ascending ID order). Sample as many supported windows as observed, with replacement, carrying all their actions, both directions and the frozen donor draws together. Recompute the class rates from pooled action counts. For each direction let c be the empirical 95th percentile (nearest rank) of max_s |Δ*_s − Δ_s| over replicates. Use the bands Δ_s ± c for the signed contrasts, clipped to [−1, 1]. For TV use [max(0, TV − c), min(1, TV + c)], since TV is the maximum absolute contrast. This gives approximate 95% intervals per direction and seed while allowing the largest contrast to change sign or category. Redraw a replicate missing a class. If the observed sample lacks either class, report the comparison as unevaluable. These intervals describe recipient-window resampling conditional on the matched donor draws. They do not estimate uncertainty from retraining or drawing new donor pools.

**Strongest objection and reply.** A fixed 0.10 rule would give readers a simple replication decision. The registered L ≥ 0.80 rule already gives that decision for the primary claim. For the donor comparison, a seed with TV of 0.099 and one with 0.101 warrant the actual estimates and their intervals. Their difference has no stated scientific consequence.

## Q3. Disclosure

**Choice.** Disclose what the authors knew, how the proposed line arose, and when the final wording was frozen.

**Registration wording for the paper.** “Before registration we knew the CL474 development aggregates and approximate per-seed ranges for donor J under the no-zero assumption (about 0.023–0.043, 0.005–0.038 and 0.023–0.045, rounded to nearest). We considered transferring a 0.05 agreement tolerance to |J| ≤ 0.10 at balanced prevalence, then registered a quantitative three-sign comparison without a donor margin before inspecting confirmation outcomes.”

**Reasons.** The known ranges made it foreseeable that every development seed would clear 0.10 and even 0.05 under the no-zero assumption. Report this fact, distinguish the bounds from measured J values, and describe the Wayformer development check as same-sample. Freeze the statistic, interval procedure and reporting language for every planned read. A threshold chosen now could still be tested prospectively at untouched sites. Its success on the development set would have no independent evidential weight.

**Strongest objection and reply.** Development-informed margins can be legitimate. A separately motivated tolerance, documented together with the development exposure, would be defensible. Knowing the ranges strengthens the case against choosing a convenient line here. The absence of a substantive margin is decisive even without that knowledge.

## Q4. Unequal seeds

**Choice.** Report per training seed. A seed mean may summarize results but cannot qualify a site or substitute for a missing seed.

**Registration wording.** “Show every planned seed separately, with gain and loss counts, donor coverage, and paired own/donor estimates. Use the site-level comparison sentence only when every planned seed is evaluable and has primary L ≥ 0.80. If any seed falls short or lacks an estimate, give the seed-level results in the table.”

**Reasons.** The site wording describes reproducibility across the particular runs examined. An average can conceal a seed where the own sign performs poorly or where donor signs separate gains and losses well. There is no donor pass/fail decision under Q2. The packet's 0.01–0.02 SE is conjectural and concerns within-seed sampling. Even a measured within-seed SE would not establish stability across retraining.

**Strongest objection and reply.** One noisy run can suppress a site sentence despite an informative mean. It suppresses only the site-level wording. The estimates, intervals, and identity of that run remain visible. With three runs, this is a claim about those runs, without extrapolation to all future training seeds.

## Q5. Checks on sections 2–4

**Choice.** The identities in §2 hold under common support. The §4.5 figures are approximate, with one lower endpoint rounded inward. The main interpretive qualification is the scope of the matched control.

**Registration wording.** “Report unsupported windows and excluded gains and losses for each seed. Compute J_own and TV_own on the donor-supported actions, labeling any full-sample primary L separately, and restrict the donor interpretation to signs from the specified matching and draw procedure.”

**Reasons.** The subgradient inequality holds even at b_t = 0 with the specified zero direction. Thus own TPR is one on gains, and on supported losses the negative and zero fractions sum to 1 − FPR_own. The formula for A counts a zero as a miss for either class. With q = ½ it gives A − ½ = (J_donor − Z_d,loss)/2. The proposed transfer is algebraically valid in the stated no-zero case. The all-zero-gains, all-negative-losses example gives J_donor = 0 and TV_donor = 1. A small measured donor TV would constrain sign information under this particular swap. Displacement magnitude, other matching schemes, and features of the full trajectory could still distinguish gains and losses.

**Development check.** The CL474 code accumulates strict sign matches, gain counts, and mean donor matches per action. Its “majority” field discards which class was larger. Let M be the majority share, m = 1 − M, A the action-weighted donor agreement, and x the mass of agreements contributed by the majority class. With no zero donor signs, J = x/M + (A − x)/m − 1, since the two class-specific correct-sign rates sum to 1 + J. The possible x values lie between max(0, A − m) and min(M, A). The expression decreases with x when M > m, giving the sharp endpoints from these aggregates. The own hit rate is shown to identify the series. The donor bounds use only M and A.

The script below reads only the authorized aggregate and uses the min6 deletion group, all actions above the strict 1 mm cutoff, with action weighting. Its output gives the attainable bounds to six decimals under the no-zero assumption. The packet encloses the bounds for seeds 1 and 3. Seed 2's lower endpoint is about 0.004628, so a literal enclosure to three decimals must start at 0.004 or lower. This rounding detail leaves the recommendation unchanged.

```python
from hashlib import sha256
import json
from pathlib import Path


def agreement_bounds(agreement, majority):
    """Bounds for J given agreement, majority share and no zero donor signs."""
    minority = 1 - majority
    if not (0 < minority <= majority < 1 and 0 <= agreement <= 1):
        raise ValueError("Expected two represented classes and a valid agreement")

    # x is the mass of agreements contributed by the majority class.
    x_min = max(0.0, agreement - minority)
    x_max = min(majority, agreement)

    def j(x):
        return x / majority + (agreement - x) / minority - 1

    return j(x_max), j(x_min)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    source = root / "cl474_projection_sign_deletion_minade6" / "RESULTS_CL474.json"
    raw = source.read_bytes()
    if sha256(raw).hexdigest() != "4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1":
        raise SystemExit("Development aggregate hash mismatch")
    seeds = json.loads(raw)["seeds"]
    print("seed      actions  windows  own_hit   majority  agreement  J_min     J_max")
    for seed, result in sorted(seeds.items()):
        group = result["metrics"]["min6"]["delete"]["sign"]["1"]["all"]
        rates = group["action"]
        low, high = agreement_bounds(rates["donor"], rates["majority"])
        print(f"{seed}  {group['actions']:7}  {group['windows']:7}  "
              f"{rates['hit']:.6f}  {rates['majority']:.6f}  "
              f"{rates['donor']:.6f}   {low:.6f}  {high:.6f}")
```

Recorded output

```text
seed      actions  windows  own_hit   majority  agreement  J_min     J_max
20261006    22654     2353  0.961155  0.504944  0.516569   0.023482  0.042604
20261007    23102     2400  0.958575  0.508484  0.510759   0.004628  0.037844
20261008    23159     2411  0.957036  0.505635  0.516980   0.022950  0.044727
```

**Strongest objection and reply.** Continuous predictions make exact zeros seem unlikely, and near-balanced classes make the ranges narrow. Neither observation determines the exact class-conditional sign rates. Recording all three signs costs no donor draws and addresses both ambiguities directly.

**Recommended criterion.** Report each seed’s matched-action three-sign TV and signed J with intervals for donor and own directions and use a quantitative site sentence only if every planned seed is evaluable with primary L ≥ 0.80, with no donor cutoff or “little information” label.
