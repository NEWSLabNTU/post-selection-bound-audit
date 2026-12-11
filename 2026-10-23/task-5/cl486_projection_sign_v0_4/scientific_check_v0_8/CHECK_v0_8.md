# Scientific check of the v0.8 freeze candidate

The bound, the three development intervals, and the S1 usability rule pass. The primary loss-side statistic can retain its definition and both tier thresholds. The corrections below concern the scientific claims, the unit attached to reported fractions and counts, and the distinction between the registered certificate and everything one can deduce after filtering on the outcome.

## Section 0 · What the sign analysis establishes

**Scientific claim.** The opening says the realised error direction sets the sign, explains the prior prediction result, and supports the non-realisability of hindsight gains. The direction alone does not determine the sign even with displacement fixed. Repeat the same one-dimensional frame 30 times and take δ = −1 m. Baseline errors of +0.75 m and +0.25 m have the same direction and give the same g = +1000 mm, yet D is respectively +500 and −500 mm. L and K use the realised outcome. Neither measures what a decision-time input can predict or what gain a decision-time policy can attain.

**Proposed text.** “We ask how often the signed first-order score computed from the realised future agrees with a deletion that raises error, and how often the remainder bound certifies the sign. This addresses a descriptive question motivated by prior work on sign prediction. Decision-time predictability and attainable policy gains remain open here.”

## Section 0 · First order at zero error

**Scientific definition.** For the fixed pair of trajectories, consider D along a displacement λδ as λ decreases to zero from above. At a zero-error frame its contribution before averaging is −1000λ|δ|. Its right derivative is therefore −1000|δ|, while its contribution to g is zero. With even one such frame and nonzero displacement there, g alone is not the directional derivative of the whole-window gain.

**Proposed text.** “At each frame with nonzero baseline error, the contribution to g is the first-order gain for the selected displacement. At a zero-error frame we assign zero to g. The right directional derivative of D is g − 1000·mean_t[1{e_t = 0}|δ_t|]. The bound below uses g as defined.”

## Section 0 · Unit of the development intervals

**Scientific definition.** The three disjoint intervals pass numerically. They bound three values of L_seed. Section 2 reserves L for their single arithmetic mean, so the statement that L lies in each interval is false under its registered definition.

**Proposed text.** “For seeds 20261006, 20261007 and 20261008 respectively, L_seed lies in [0.9215, 0.9231], [0.9157, 0.9186] and [0.9130, 0.9151].”

## Sections 2 and 4 · Direction, loss threshold and seed weighting

**Scientific claim.** The confirmed reading reverses the ordinary displacement projection. The projection on the baseline error direction is mean_t ê_t·δ_t = −g/1000. With e = +1 m and δ = −0.5 m at all frames, that projection is negative and the deletion improves the error by 500 mm. The implication in the registration applies to **g < 0**. Also, L measures losses exceeding 1 mm and weights seeds equally. For example, seed loss-hit counts of 400/1000, 1/1 and 1/1 give L = 0.80, although only 402/1002 of the pooled losses have g < 0. The seed qualifier is material in this example.

**Proposed text.** Define “mean loss-side sign agreement” once for all the sentences as “the mean across interpretable seeds of the within-seed fraction of deletions with D < −1 mm that have g < 0.” Use the confirmed reading “Mean loss-side sign agreement reached 0.80. A negative gain projection (g < 0) guarantees an increase in error.” Retain the seed qualifier and individual seed reporting when the seed rule applies. The implication guarantees D < 0, without imposing a 1 mm minimum on that increase.

## Section 2 · Calibration of the tier lines

**Scientific claim.** The stated conversion is correct for one seed. Every gain is a hit, so p_i = q_i + (1 − q_i)L_i, where q_i is the gain share among that seed’s actions with |D| > 1 mm. Taking means gives an average of products. Merely having a site mean gain share of 0.5 does not justify substituting site means into the same formula. For two interpretable seeds with (q_i, L_i) equal to (0.25, 1) and (0.75, 0.60), the mean gain share is 0.50 and L = 0.80, yet mean p is 0.95.

**Proposed text.** “The L lines 0.80 and 0.50 correspond to p lines 0.90 and 0.75 in the reference case of a 0.50 gain share in each seed, using the within-seed identity p_i = q_i + (1 − q_i)L_i.” Both registered lines can stand.

## Sections 0, 3 and 4 · What sentence K counts

**Scientific claim.** Both registered conditions certify agreement. K counts those conditions before using the additional information that the action passed |D| > 1 mm. Wording that equates K with the entire fraction for which the bound certifies agreement on that restricted sample can give a different answer. For 30 frames take e = (1, 0) m throughout, with δ = (−1, 0) m in 15 frames and (0, 1) m in the other 15. Then g = B = 500 mm and D = 500(2 − √2) mm. The action contributes zero to the K numerator. Yet D ≥ g − B = 0 and |D| > 1 mm together certify D > 0. The registered band is where the two strict conditions give no certificate.

The sentence also calls the site value a fraction of deletions. With certified counts of 1/1, 1/1 and 0/98, the registered K is 2/3 and the fraction across all actions is 2/100. A parenthetical seed range does not specify which value is being reported. At S1 with one passer there is a seed value but no site K under section 5.

**Proposed text.** In section 0 use “The two strict conditions certify the sign outside 0 ≤ g ≤ B.” In section 4 use the following sentence whenever a site mean exists. “Among deletions with |D| > 1 mm, the mean across interpretable seeds of the fraction satisfying g < 0 or g > B was K = {value} (seed range {min}–{max}). Either condition guarantees that D and g have the same sign.” Apply section 5’s two-passer label and its single-passer reporting rule.

## Section 3 · Unit of the zero-error frame count

**Scientific quantity.** The baseline trajectory is shared by all deletions in a window. For a window with one zero-error scoring frame and four qualifying deletions, counting distinct window–frame pairs gives 1, while counting the zero frames entering the four action bounds gives 4. The text specifies neither unit. This affects the reported count, although L and K agree under both conventions.

**Proposed text, assuming the intended count describes baseline frames.** “Per seed, among windows contributing at least one primary action with |D| > 1 mm, count each (window, scoring frame) once when the baseline best-mode error is exactly zero.” If the intended count describes uses of the zero-error branch, specify “count once per qualifying (window, deletion, scoring frame)” instead.

## Derivation and remaining readings

Write r = |e|, d = |δ| and R = |e + δ| − r − ê·δ for one frame. For r > 0, projecting e + δ onto the unit vector ê gives |e + δ| ≥ r + ê·δ, hence R ≥ 0. Applying the tangent upper bound for the square root at r² to r² + 2e·δ + d² gives R ≤ d²/(2r). The triangle inequality separately gives R ≤ d − ê·δ ≤ 2d. Both upper bounds therefore hold together. For r = 0 the convention gives R = d, so 0 ≤ R ≤ 2d, including d = 0. Since D = g − 1000·mean_t R, averaging gives **g − B ≤ D ≤ g**.

Consequences 1–3 follow directly. A gain requires g > 0, g < 0 forces a loss, and g > B forces a gain. For consequence 4, D < 0 and g ≥ 0 imply 0 ≤ g < B, which lies inside the stated closed band. The strict tests leave the endpoints out of K. In particular, g = 0 gives D ≤ 0 and g = B gives D ≥ 0. If g = B = 0 then D = 0.

Section 2 assigns equality at 0.50 to the middle tier and equality at 0.80 to the upper tier. The middle and lower labels are consistent as readings of the registered criterion. Section 4’s A can report the development mean once the anchor succeeds. B correctly reports a site’s tier, including the unavailable alternative. Its joint negative sentence follows precisely when both confirmatory sites have readings below 0.80. C and D use the same numerical clauses with the same seed and availability qualifications. Their sample descriptions agree with the registered designations of S3 and S4. Neither counts as another independent sample. The small-cell rule takes precedence over any value-bearing sentence.

**S1 matches its host.** Row 007 passes a seed only for a finite upper 95% limit strictly below zero. Both NA and an upper limit of exactly zero fail. Line 59 requires status for all three seeds. Three passers allow the ordinary combined reading, two require the two-of-three label wherever combined results appear, one permits only that seed’s numbers, and zero gives gate outcomes and unavailable combined quantities. Section 5 preserves all four cases.

## Machine evidence

The first run exited successfully. All nine hash occurrences in the addendum matched. The numbered source lines below support the mode, projection, window count, companion output, hook context, donor-index draws and empty-pool citations. The hook citation shows where the proposed computation can run. It does not establish that the proposed hook has already been implemented. The prior paper and formal site outcomes were outside this local check.

| Seed | H | B₀ | L_seed with P = B₀ | L_seed with P = N − B₀ | Outward to four decimals |
|---|---:|---:|---:|---:|---|
| 20261006 | 21774 | 11439 | 0.9215336603 | 0.9230701984 | [0.9215, 0.9231] |
| 20261007 | 22145 | 11747 | 0.9157199472 | 0.9185323912 | [0.9157, 0.9186] |
| 20261008 | 22164 | 11710 | 0.9130928465 | 0.9150298890 | [0.9130, 0.9151] |

H counts all sign hits. Since all P gains are hits, H − P counts loss hits and N − P counts losses. The stored majority fixes the larger class size B₀ while leaving the identity of that class open. Each row above encloses both admissible candidates. The comparison used exact fractions before display rounding.

<details>
<summary>First-run output, including every cited line</summary>

```text
Script SHA-256: f0d8b9c431f51406b52fb1699f88b5de0b46c3fa74fee2274718a0f3a0f2672e
cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_8_CANDIDATE.md: 42b0d6ec392d6dda2a9c32ffe04f31584ba29747893423dffa17a70d1b9d8840
cl474_projection_sign_deletion_minade6\code\cl474_core.py: 5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945
cl474_projection_sign_deletion_minade6\code\cl474_run.py: ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99
cl474_projection_sign_deletion_minade6\RESULTS_CL474.json: 4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1
cl240_placebo_truth_and_round2\code\cl240_core.py: 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md: 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
PASS cl474_projection_sign_deletion_minade6/code/cl474_core.py 5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945
PASS cl474_projection_sign_deletion_minade6/code/cl474_run.py ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99
PASS cl474_projection_sign_deletion_minade6/code/report.py 34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844
PASS cl240_placebo_truth_and_round2/code/cl240_core.py 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
PASS cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
PASS cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
PASS cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
PASS cl474_projection_sign_deletion_minade6/RESULTS_CL474.json 4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1
PASS cl486_projection_sign_v0_4/DISPATCH_CHECK_DISCIPLINE_v1.md cdb9750d97e0069113934a393bc3d03de4e661d32fe76d29e43bdb4b17822924
cl474_core.py:11-16, 19-38
 11 | def best_mode(ade, top):
 12 |     # An exact tie that includes the probability winner retains that winner.
 13 |     # All other ties use the lowest index among the ADE minimizers.
 14 |     first = np.argmin(ade, axis=1)
 15 |     row = np.arange(len(ade))
 16 |     return np.where(ade[row, top] == ade[row, first], top, first)
 19 | def window_fields(traj, probs, y, s0):
 20 |     xy = np.asarray(traj[:, :, :30, :2], dtype=np.float64)
 21 |     top_xy, top = C.top1_xy(traj, probs)
 22 |     ade = C.ade_mm(xy, y)
 23 |     best = best_mode(ade, top)
 24 |     rows = np.arange(len(xy))
 25 |     winner = xy[rows, best]
 26 |     fixed = xy[:, best[s0]]
 27 |     gain6 = ade[s0, best[s0]] - ade[rows, best]
 28 |     motion = 1000. * np.linalg.norm(xy - xy[s0], axis=-1).mean(axis=-1).mean(axis=-1)
 29 |     fields = {
 30 |         "top1": (C.gains(top_xy, s0, y), top_xy - top_xy[s0], top != top[s0], unit(top_xy[s0] - y)),
 31 |         "min6": (gain6, winner - winner[s0], best != best[s0], unit(winner[s0] - y)),
 32 |         "fixed6": (gain6, fixed - fixed[s0], best != best[s0], unit(winner[s0] - y)),
 33 |     }
 34 |     return motion, fields
 35 | 
 36 | 
 37 | def project(delta, direction):
 38 |     return -1000. * np.einsum("mtk,tk->m", delta, direction) / C.SCORE_FRAMES
cl474_run.py:138
138 |         if int(wq[w]["L_w"]) >= 1:
cl474_core.py:113-124
113 |     def finish(self):
114 |         d, g, m = (map(np.concatenate, zip(*self.parts)) if self.parts else (np.array([]),) * 3)
115 |         out = dict(actions=len(d), windows=self.windows, top_windows=self.best_n,
116 |                    top_agreement=self.best_hits / self.best_n if self.best_n else None,
117 |                    switch_rate=self.switched / len(d) if len(d) else None,
118 |                    pooled=pooled_spearman(d, g), magnitude_motion=pooled_spearman(np.abs(d), m),
119 |                    sign_motion=pooled_spearman(np.sign(d), m))
120 |         for key, values in self.corr.items():
121 |             out[key] = dict(summary(values), n=len(values), excluded=self.windows-len(values),
122 |                             too_few=self.too_few, constant=self.windows-self.too_few-len(values))
123 |         out["sign"] = {c: {p: self.sign[c, p].finish() for p in ("all", "stay", "switch")} for c in ("0", "1")}
124 |         return out
womdr/seed_main.py:285-291
285 |         seed_ctx = {'seed': seed, 'final': final, 'compact': compact, 'scenes': scenes, 'truth': truth, 'M': M, 'D': D,
286 |                     'mapping': mapping, 'metas': metas, 'cache': cache, 'ES': ES, 'SC': SC, 'SCORING': SCORING,
287 |                     'cfg': cfg, 'W': W, 'gate': gate, 'aggregates': aggregates, 'extra': extra, 'stage0': stage0_by,
288 |                     'rows18': rows18}
289 |         for h in hooks:
290 |             stage = h.name
291 |             h.run(seed_ctx)
womdr/item12.py:54-58
 54 |         ledger = IN.Ledger(dict(cfg['ledgers'][str(seed)], cache_index_sha256=cfg['cache']['index_sha256']),
 55 |                            ctx['cache'], seed)
 56 |         Y0s, E, M6s, K0s, probs0, Ys, kinds = [], [], [], [], [], [], []
 57 |         for w in final:
 58 |             arrays, _ = ledger.load(w)
womdr/item12.py:71-73, 89-91
 71 |         J0 = np.array([float(C.ade_mm(Y0[i], Y0[i] - E[i])) for i in range(n)])
 72 |         tiers = [C.speed_tier(x) for x in v0]
 73 |         pools = C.donor_pools(tiers, list(range(n)), J0, list(final))
 89 |             if len(pools[i]):
 90 |                 rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118, 12, sidx, int(lex[w])])))
 91 |                 dons = pools[i][rng.integers(0, len(pools[i]), size=C.R_DONOR)]
cl474_run.py:129-130
129 |         if len(pool) == 0:
130 |             raise RuntimeError("empty CL240 donor pool")
SPEC_WOMD_READER_v0_3.md, line 59
 59 | 1. Await three seed status records. Validate all fine-grained identities and common population/draw bindings. Census the three usability gates, name each missing pair. Archive failed seeds. With exactly two passers use both for eligible pooled analyses and put “三颗登记种子中两颗通过” wherever those results are shown. With one, report its numbers only, no pool/Δ/state or §7 readings. With zero, gate outcomes plus NA pooled quantities; items 9/10 readings inapplicable, other readings NA. Apply eligibility for each forecast before checking its dependencies. A:388–397; W:107.
SPEC_WOMD_READER_v0_3.md, row 007
169 | | 007 · 2 · Usability | B:66,78; W:89 | Paired mean of J(S0)−J(CV), mm. Pass iff finite upper 95% limit <0. Report n, point, both limits and Boolean | Paired CV-supported final scenes per seed | Original native J, CV J | F95 | F; NA or upper=0 fails gate | CL197 → formal | Scalar / draws |
20261006: N=22654 h=0.9611547629557694 M=0.5049439392601748 H=21774 B0=11439
  P=11439: (21774-11439)/(22654-11439) = 2067/2243 = 0.9215336603
  P=11215: (21774-11215)/(22654-11215) = 10559/11439 = 0.9230701984
  [0.9215, 0.9231] contains both: True; exact outward rounding: True
20261007: N=23102 h=0.9585750151502035 M=0.50848411392953 H=22145 B0=11747
  P=11747: (22145-11747)/(23102-11747) = 3466/3785 = 0.9157199472
  P=11355: (22145-11355)/(23102-11355) = 10790/11747 = 0.9185323912
  [0.9157, 0.9186] contains both: True; exact outward rounding: True
20261008: N=23159 h=0.957036141456885 M=0.5056349583315342 H=22164 B0=11710
  P=11710: (22164-11710)/(23159-11710) = 10454/11449 = 0.9130928465
  P=11449: (22164-11449)/(23159-11449) = 2143/2342 = 0.9150298890
  [0.9130, 0.9151] contains both: True; exact outward rounding: True
seed_mean.min6.delete.magnitude_motion = 0.6454694722668293
```

</details>

Freezable after the listed corrections.
