Completeness critique of the CL172 consolidated spec. I re-read the frozen amendment (乙部 general rules l.252–265, B1 l.269, B2.1 l.280, B4 l.307–316, B5 l.318–324, B7 l.333–348, B8 l.350–359, B9 l.361–365, A0 l.71 and l.82, A6 l.152–166), draft §1–5 (l.7–56) plus §8, the prompt, and the existing `D:\Codex\2026-10-23\task-5\cl172_additivity_and_cheap_estimators\cl172_sampler.py`.

Verdict: the spec is substantially complete and correct. The sampler matches B7 items 2–3 line for line. These formulas check out:
- B7-4 maximum 27/13;
- F identities: beta^F = beta, SSE_F = SSE, alpha^F = alpha − (G_del − mean G_del);
- E-rand hit 1 − C(M−t,m)/C(M,m) and cost (M+1)/(t+1);
- grid ceilings;
- the m2 cap binds only at L ≤ 2;
- the 814/818/800 strata (837 − 23 = 814).

The concrete gaps are below.

## (1) Required items missing from the spec

1.1 **The step-2 synthetic tests from the prompt are not in the spec.** Section A lists only the four sampler tests. Prompt step 2 also requires, before the real run:
- a purely additive table gives R² = 1 and interaction share = 0;
- a table with a planted interaction reproduces hand-computed values;
- E-rand expected hit agrees with the 1,000-draw frequency within sampling error.

For the last test, fix the tolerance rule in advance (for example |freq − p| ≤ 4·sqrt(p(1−p)/1000) for each (window, m)), plus the number of synthetic windows and budgets tested. Otherwise "within sampling error" gets decided after seeing the outcome. Suggest also testing the F identities and the E-add cross interpolation on synthetic tables.

1.2 **Naming rule (B8 l.358; draft l.38).** The maximum an estimator selects and verifies must be called "验证过的下界" (verified lower bound), never "exact oracle". The spec has no reporting-wording requirement. Add it for the E-add verified best, the E-rand best-of-m and the B7 item 8 companion.

1.3 **Store SHA chain.** The prompt says to verify against `SHA256SUMS_CL169.txt` or REPORT_CL169. REPORT_CL169 gives only the prefix `b229a8cd` for s2. Make the chain explicit:
- hash `store_s2.sha256` / `store_s3.sha256` and check them against `SHA256SUMS_CL169.txt`;
- then check each npz against the full digest in its side file.

As written, the full s2 digest comes from a file whose own integrity is never checked.

1.4 **Byte-identity prerequisites.** Result CSVs and tables must contain no timestamps, hostnames, absolute paths or run durations; put those in a separate log that is excluded from the comparison. Also fix CSV column order and line endings (Windows vs Linux newline). As written, the "two runs byte-identical" check can fail for reasons that have nothing to do with the computation.

## (2) Items that go beyond B7/B8/general rules/draft §1–5

2.1 **Reconciliation checks 5 and 6 (E_rand/SD_rand, a_star/s_star/tie/H_same) are treated as stop conditions.** The prompt's reconciliation and stop list covers only:
- max/min vs H_top1/W_top1, H_pw, H_min at 1e-9 mm;
- counts;
- byte identity.

Requiring E_rand (fsum) and SD_rand (ddof=1) to match exactly risks a spurious stop: CL152 may have used np.mean or np.std, and the results can differ around 1e-13. Recommendations:
- Keep checks 1–4 and 7 as hard layout gates; they are needed to justify the action-index mapping.
- Run checks 5–6 at tolerance (1e-9 mm) and report them as layout cross-checks. Do not add them to the stop conditions.
- Check 7 can be made stronger and exact. b_w = (farthest S0 slot = slot 14 → r = 13, nearest outside candidate in native order → c = 0), so b_D should equal D at swap index 15 + 13·L + 0 exactly. This tells o-major from i-major directly; a "row 13 membership" check is weaker.

2.2 Otherwise nothing is beyond scope. Every stratification, the Pearson, the F shares and the counts trace to draft §1–4 or B7/B8. The reading-2 computations (AMB-09, AMB-22, AMB-26 diffs) are justified by the prompt's "compute both readings" rule. AMB-22 reading 2 is in scope because B7 adopts draft §3 l.37.

## (3) Formula, domain and numerical issues

3.1 **Compute the additive argmax/argmin on row means and column means, not on alpha = rowmean − mu.** Floating subtraction of a common constant is monotone but can create new ties between distinct row means. Those new ties change the l.260 earliest-index choice and so B7-7 and B7-8.

Likewise, D̂ = rowmean + colmean − mu computed in float can create or break exact ties that affect B7-9 average ranks and the E-add ordering. State the evaluation order and bind it.

3.2 **Compute F as D − G_del** (the draft l.25 identity), not as J(del) − J(swap). Treat the "unit identities" (SSE_F = SSE, beta^F = beta, SS_i^F = SS_i) as tolerance checks, not exact equalities. Report SSE_F as computed.

3.3 **E-add cross design.** Bind either the closed form D(r*,i) + D(o,c*) − D(r*,c*) or the same lstsq used for randconn. They differ around 1e-13, which interacts with exact ties (AMB-26). The spec mentions both without choosing.

3.4 **AMB-02 weights.** State that window weights 1/(n_days·n_rec(d)·n_win(rec)) are recomputed within each quantity's own valid domain and stratum (non-NA, SST>0, H>0, per metric and label). The implementation note only says empty days drop out.

3.5 No wrong formulas found otherwise.

## (4) Ambiguities the census misses or should re-mark

4.1 **NEW: B8 (6) "按'精确 argmax 是否使 Top-1 模态切换'与 L_w（B5 切点）分层".** It is unclear whether this means two one-way stratifications or a crossed 2×3 table.
- Reading 1: two one-way margins. This is closer: draft l.44 says "两种分层都报告窗口数", listing them as two stratifications.
- Reading 2: crossed cells.

The spec implicitly takes reading 1 but does not list the choice. Under reading 2, B5's small-cell rule (AMB-07: fewer than 30 windows or fewer than 5 days) becomes live; for the one-way L_w strata (800+ windows each) it is moot. The same question applies to B7-12.

4.2 **NEW (extends AMB-08 and AMB-10): does l.260 abstain apply to B7-7 hit in H_w = 0 windows?** Under AMB-08 reading 1, H = 0 windows enter the hit. l.260 says that when max gain ≤ 0, the extracted argmax is abstain.
- Reading A (spec, closer to draft l.22 "argmax_oi D_oi" over cells): compare the additive-argmax cell with the exact cell maxima.
- Reading B: exact argmax = abstain, additive argmax = abstain iff max D̂ ≤ 0, and hit compares the two (abstain = abstain counts as a hit).

The same question arises on the worst side when min D ≥ 0.

4.3 **AMB-14: the "closer" mark is contestable.** "E-add 的 (1) 用全表的 D̂ 对 D". In this document family, "全表" consistently means fitted on the full table:
- prompt goal 1: "两因素可加拟合（全表）";
- draft §2 header: "都用全表，逐窗".

That supports reading 2 (the B7 full-table D̂, identical across configurations and equal to B7-9) as the literal reading. Reading 1 (each sample fit predicted on all cells) is the estimator-scoring reading. Keep computing both, but either flip the mark or record that the literal-usage argument favours reading 2.

4.4 **Minor, worth one census line: worst-side tie order in E-add π⁻.** The spec uses D̂ ascending with linear id ascending (from l.260 "argmin 同理取最靠前者"). The alternative, a full reversal of the best-side order (linear id descending), is a possible reading of "最坏侧同样". Reading 1 is closer. In practice it matters only on exact D̂ ties, which can happen in the cross design when exact D values repeat.

4.5 **Minor: "四分位距" (draft l.43).** Report Q1 and Q3 as well as Q3 − Q1, so the weighted-quantile convention can be audited. This is not a substantive ambiguity.

4.6 **AMB-24** can be dropped, as the spec itself says.

Nothing else is missing. The data inventory holds: every B7/B8 quantity is computable from the store (top1_ade, pw_ade, min_ade, top1_mode) plus the window tables, with no truth read.