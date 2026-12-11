# CL172 consolidated implementation spec (B7 window additivity; B8 E-rand and E-add; autobot; seeds 2 and 3 run separately with identical code)

## 0. Sources read and checked

- Frozen registration `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md`. SHA-256 recomputed: `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`, which matches. Sections read in full: 乙部 general rules (l.252–265), B1 l.269, B2.1 l.280, B4 l.307–316, B5 l.318–324, B7 l.333–348, B8 l.350–359, B9 l.361–365, A0 (aggregation row l.71, empty-day row l.82), A4 l.143, A6 l.152–166.
- Draft `D:\Codex\2026-10-23\task-5\cl124_ba_repo_additivity\ADDITIVITY_SPEC_DRAFT.md`. SHA-256: `7075d23c99cb925e6d6256375e07ae070d854652c57b8ac3ae4cb4933b03141b`. The prefix `7075d23c` matches. Sections 1–5 (l.7–56) and section 8 (l.78–87) read in full.
- Where the two conflict, the frozen text wins. B7 l.335 names three overrides:
  - The draft §4 weighting is replaced by three-level aggregation (window → recording → vehicle-day).
  - The draft §4 bootstrap is dropped; only point values are reported (also l.259).
  - Secondary metrics are only prob-weighted ADE and minADE@6. Top-1 FDE is not used.
- Further fixed points:
  - B7 item 7 replaces the draft §4 tertile stratification with the B5 cut points.
  - B7 items 1–8 settle the draft §8 open items.
  - B8 fixes E-rand and E-add only.
- Store SHAs to verify, both on 241 at `/home/thsxw/cl131/cl169_posthoc_s3/store/`:
  - `store_s2.npz` = `b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65`. Source: CL169 `results/store/store_s2.sha256`; REPORT_CL169 l.43 gives only the prefix `b229a8cd`.
  - `store_s3.npz` = `75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0` (REPORT_CL169 l.35).
  - `SHA256SUMS_CL169.txt` lists only the `.sha256`/`.json` side files, not the npz files.
- Already present in `D:\Codex\2026-10-23\task-5\cl172_additivity_and_cheap_estimators\`: `cl172_sampler.py` (109 lines) and `tests\test_cl172_sampler.py`. I read the sampler. Its substream, cross, randconn (queue + fill), erand and grid code follow section A below. I did not run its tests or bind it.

---

## A. Sampler rules, exactly as written (B7 items 2–3, l.337–343; B8 E-rand, l.355)

```
REG_SEED = 20261113 ; MODEL = "autobot" ; K = 14                       # B7 item 2; prompt: autobot only
# window_id = the ledger string verbatim, e.g. "2021.05.13.17.53.42_veh-35|1620928605001142|ego"
def substream(window_id, design, m):                                   # design in {"cross","randconn","erand"}
    key = f"{REG_SEED}|{MODEL}|{window_id}|{design}|{m}"               # m: decimal int, value actually used after cap
    s   = int.from_bytes(sha256(key.encode("utf-8")).digest()[:8], "big")   # first 8 bytes, big-endian, unsigned
    return numpy.random.Generator(numpy.random.PCG64(s))
# The sampler never receives any gain, loss or label (l.337). Its output is therefore seed-independent: the same cells for seed 2 and seed 3.

# Numbering (l.339)
L = L_w ; M = K*L
row r = 0..K-1  <-> o-slot ascending (ledger slot o = r+1)
col c = 0..L-1  <-> ledger native candidate order i
row vertices 0..K-1 ; column vertices K..K+L-1 ; cell linear id = r*L + c   (= ledger swap order, o-major / i-minor)

# Cross design (l.340): one m only
m = K+L-1 ; rng = substream(wid,"cross",m)
r = rng.integers(K) ; c = rng.integers(L)                              # in this order
cells = {r*L+j : j<L} ∪ {i*L+c : i<K}                                  # |cells| = K+L-1

# Random-connected design (l.341): m in {K+L-1, 2(K+L)}, each capped: m <- min(m, M); each m has its own substream
rng = substream(wid,"randconn",m)
q = deque(rng.permutation(K+L)) ; tree = {q.popleft()} ; edges = []    # head enters the tree, no draw
while |tree| < K+L:
    v = q.popleft()
    U = sorted(tree vertices on the other side of v)                   # rows if v is a column, columns if v is a row
    if U nonempty:
        u = U[rng.integers(len(U))]                                    # drawn even when len(U)==1 (no exception in text)
        edges.append(cell(row vertex, column vertex - K)) ; tree.add(v)
    else:
        q.append(v)                                                    # to the tail, no draw
R = sorted(linear ids not in edges)
fill = [R[k] for k in rng.choice(len(R), size=m-(K+L-1), replace=False)]
cells = edges ∪ fill

# E-rand (B8 l.355): design "erand", m = the budget value (cap at M never binds, see Appendix R10)
rng = substream(wid,"erand",m)
for k in 1..1000: S_k = rng.choice(M, size=m, replace=False)           # primitive not fixed by the text -> AMB-20
# The same 1,000 draws serve the best side, the worst side and both secondary metrics (the key has no metric field).

# Budget grid (B8 l.354; B7 item 3 l.342), exact integer ceilings
G = {1, 5, 10, (5M+99)//100, (10M+99)//100, (25M+99)//100}  -> deduplicate, run ascending
#   E-rand: m = grid value (<= M always).
#   E-add:  n = number of verified cells, capped at the number of unsampled cells.

# E-add verification order (l.342)
# Rank only the unsampled cells, by Dhat descending, ties by linear id ascending.
# Worst side: Dhat ascending, ties by linear id ascending (l.260: argmin also takes the earliest action).
# Verify the first min(n, #unsampled) cells.
# verified best = max exact D over (fitted cells ∪ verified cells); total forwards = m_fit + newly verified.
```

Required synthetic tests (l.343 plus the prompt), all to pass before any store is opened:
1. The same input run twice gives identical cells.
2. Sampled cells make the bipartite row/column graph connected over all K+L vertices (union-find). The tree has exactly K+L−1 distinct edges.
3. m is capped:
   - randconn m2 = 28 at L=2.
   - At L=1, every design takes all 14 cells.
   - Cross m always equals K+L−1 ≤ M.
4. The grid is deduplicated:
   - M=14 → {1,2,4,5,10}
   - M=28 → {1,2,3,5,7,10}
   - M=140 → 5% value = 7. A float `ceil(0.05*14*10)` gives 8. The float path p*14*L disagrees with the exact ceiling for 71 values of L ≤ 292, so integer arithmetic is mandatory.

`SAMPLER_BINDING.md` must record:
- the sampler file SHA;
- the numpy version (local 2.0.2; the store header says 241 runs 2.2.6);
- a golden fixture of cells for a few synthetic window_ids, to confirm identical streams on whichever machine runs both seeds. Generator stream semantics are not guaranteed across numpy versions.

---

## B. B7 quantities (Top-1 ADE only unless AMB-04 reading 2 is taken)

Table construction, for windows with L_w ≥ 2:
- D(r,c) = J(S0) − J(swap(o=r+1, i=c)), in mm, float64 from the store.
- G_del(o) = J(S0) − J(delete o).
- F(r,c) = D(r,c) − G_del(r+1) (draft l.25 identity D = G_del + F).

L_w ≥ 2 implies n_occ = 14, verified in both window tables. Windows with L_w ≤ 1 enter no B7 quantity and are counted separately (draft l.9; B7 item 7).

| # | Quantity | Definition | Domain | Aggregation | Source |
|---|---|---|---|---|---|
| B7-0 | Counts | #L_w≥2; #L_w=1; #L_w=0; within L_w≥2: #SST_D=0, #SST_F=0, #H_w>0, #H_w=0, #W_w=0. Per stratum: windows, recordings, days. Label-free values, identical in both tables: 2,915 windows; L=0: 460; L=1: 23; L≥2: 2,432 (146 recordings, 40 days); strata 2–26 / 27–52 / ≥53 = 814 / 818 / 800. | all | counts | draft l.9, l.16; l.262; prompt |
| B7-1 | Full-table fit | μ = D̄..; α_r = D̄_r. − μ; β_c = D̄_.c − μ; D̂ = D̄_r. + D̄_.c − μ (balanced closed form, Σα = Σβ = 0) | L≥2 | archived per window | draft l.11 |
| B7-2 | Sums of squares | SST = Σ(D−μ)²; SS_o = L·Σα²; SS_i = K·Σβ²; SSE = Σ(D−D̂)². Check SST = SS_o+SS_i+SSE. df: K−1, L−1, (K−1)(L−1). | L≥2 | archived | draft l.13, l.15 |
| B7-3 | R²_w; interaction share SSE/SST = 1−R²; o share SS_o/SST; i share SS_i/SST | NA if SST = 0 (counted separately) | L≥2, SST>0 | distribution (median, IQR, min, decile-interval shares) + three-level mean; by strata | draft l.14, l.16, l.43; l.257, l.259 |
| B7-4 | df-corrected interaction share (D) | [SSE/((K−1)(L−1))] / [SST/(KL−1)]. Can exceed 1 (maximum 27/13 at L=2). | L≥2, SST>0 | as B7-3; explicitly by L_w stratum | draft l.18; B7 item 6 |
| B7-5 | R²_w > 0.9 share | Indicator 1[R²_w > 0.9] (strict); descriptive only, triggers no reading | L≥2, SST>0 | see AMB-03; by strata | draft l.45; B7 item 5 |
| B7-6 | F-table decomposition | Section 1 rerun with D→F: α^F, β^F, SST_F, SS_o^F, SS_i^F, SSE_F, R²_F, the three shares, df-corrected share (see AMB-11). Unit identities: β^F = β, SS_i^F = SS_i, SSE_F = SSE, α^F_r = α_r − (G_del(r+1) − mean G_del). | L≥2, SST_F>0 (SST_F=0 counted) | as B7-3 | draft l.25; B7 item 6 |
| B7-7 | Top-1 hit, best and worst | Best: additive argmax cell = (argmax α, argmax β), alpha/beta ties to the lowest index (l.260). Hit = 1 if that cell is any exact maximum of D (exact float equality). Worst: (argmin α, argmin β) against exact minima. | AMB-08 | 0/1, three-level mean; by strata | draft l.22; l.260 |
| B7-8 | Realisation ratio | D(additive argmax cell) / H_w, with H_w = max(0, max D) = H_top1; H_w = 0 windows counted separately. Unfloored (AMB-10). | L≥2, H_w>0 | distribution + three-level mean | draft l.23; B1 l.269; l.261 |
| B7-9 | Within-window Spearman D̂ vs D | Average ranks over K·L cells; NA if either is constant | L≥2, non-NA | three-level mean over valid windows; report valid windows and days | draft l.24; l.262 |
| B7-10 | α vs G_del | Within-window Spearman (average ranks) and Pearson over the 14 rows; NA if either is constant (Pearson: zero denominator, l.261) | L≥2, non-NA | as B7-9 | draft l.25; l.261–262 |
| B7-11 | Distribution summaries | For B7-3 … B7-10 and the F versions: median, IQR, min, share per decile interval, three-level mean. 0/1 quantities: mean only is informative. | per quantity | AMB-01, AMB-02 | draft l.43 |
| B7-12 | Stratification | (a) B5 cut points within L≥2: 2–26, 27–52, ≥53. (b) Switch s = 1[top1_mode(a*) ≠ top1_mode(S0)], a* = exact Top-1 argmax over swaps by l.260 (max ≤ 0 → abstain, s=0; ties → earliest ledger action). Window and day counts per stratum. | L≥2 | three-level within stratum | B7 item 7; B5 l.320; draft l.44; B4 l.309 |
| B7-13 | Per-window archive CSV | One row per L≥2 window per seed: ids, L_w, stratum, s, all of B7-1…B7-10 (D and F), NA flags, plus the B8 per-window values | — | none | draft l.43 |

---

## C. B8 quantities (l.354–356; E-add verification per B7 item 3 l.342)

Configurations:
- **E-rand**: budget m ∈ grid G (six nominal labels, see AMB-21).
- **E-add-cross**: m_fit = K+L−1.
- **E-add-randconn-m1**: m_fit = K+L−1.
- **E-add-randconn-m2**: m_fit = min(2(K+L), KL). At L=2, m2 = 28 = M, so there are 0 unsampled cells and every n_eff = 0.

E-add uses verification counts n ∈ G with n_eff = min(n, KL − m_fit).

Metrics:
- Top-1 ADE for items (1)–(6).
- Prob-weighted ADE (`pw_ade`) and minADE@6 (`min_ade`) for item (7), restricted to (1)–(3).

Notation:
- t = number of exact maxima of D over the K·L swaps.
- t⁻ = number of exact minima.
- H_w = max(0, max D); W_w = max(0, −min D).

**E-rand**
- (1) Not applicable (B8 l.355).
- (2) Expected hit@m = 1 − C(M−t, m)/C(M, m), equal to 1 if m > M−t; t = 1 gives m/M. Compute exactly (math.comb / Fraction, then float). Domain H_w>0; others counted separately.
- (3) Expected realisation@m = (1/1000)·Σ_k [max_{a∈S_k} D(a)] / H_w over the erand draws for that m. Domain H_w>0. Floor: AMB-17.
- (4) Expected verified-recall cost = (M+1)/(t+1). Does not depend on m. Domain H_w>0.
- (5) Worst side:
  - hit⁻@m = 1 − C(M−t⁻, m)/C(M, m)
  - ratio⁻@m = mean_k [min_{S_k} D] / min D, equivalently (−min_{S_k} D)/W_w
  - cost⁻ = (M+1)/(t⁻+1)
  - (1) N/A
  - Domain: AMB-18.
- (6) (2)–(5) split by the B7-12(b) switch stratum and by B5 L_w strata. The first stratum is 1–26 if L=1 windows are included (837 windows), otherwise 2–26 (814). See AMB-13.
- (7) Repeat (2) and (3) with D^pw and D^min: t, H recomputed per metric (H_pw, H_min); same draws; domain H^metric > 0.
- Domain for (2)–(5): AMB-13 (whether L=1 windows are included).

**E-add** (for each of the 3 configurations; S = sampled cells, |S| = m_fit)
- Fit: equal-weight OLS of D on μ + α_r + β_c over S (connected, so D̂ is identifiable for all KL cells). Solver: AMB-26. Cross closed form, which interpolates S exactly: D̂(o,i) = D(r*,i) + D(o,c*) − D(r*,c*).
- (1) Within-window Spearman (average ranks) of D̂ (the sample fit, predicted on all K·L cells, sampled cells included) vs D. NA if either is constant. Domain L≥2, regardless of H_w. See AMB-14.
- Ordering: π = unsampled cells sorted by (−D̂, linear id). V_n = S ∪ π[:n_eff].
- (2) hit@n = 1[V_n contains an exact maximum]. Domain H_w>0. See AMB-15.
- (3) realisation@n = max_{V_n} D / H_w. Domain H_w>0. Floor: AMB-17.
- (4) cost = m_fit if S contains an exact maximum, else m_fit + (1-based position in π of the first exact maximum). Always ≤ M; independent of n. See AMB-16.
- Reported alongside: total forwards = m_fit + n_eff, per label.
- (5) Worst side:
  - π⁻ = unsampled cells sorted by (D̂, linear id); V⁻_n = S ∪ π⁻[:n_eff]
  - hit⁻@n against exact minima
  - ratio⁻@n = min_{V⁻_n} D / min D
  - cost⁻ defined the same way
  - worst-side (1) equals (1) (rank correlation is invariant when both variables are negated)
  - Domain: AMB-18.
- (6) (1)–(5) by switch stratum (B7-12(b)) and by B5 L_w strata.
- (7) For each configuration: the same S, OLS refit on D^pw and on D^min, ranking by that D̂^metric, evaluation against D^metric, H^metric and the metric's exact maxima. Report (1)–(3). See AMB-19.
- Companion (B7 item 8; draft l.34): max_{S} D, the exact maximum over the sampled cells (a lower bound on H_w), reported separately from the E-add ranking outputs. See AMB-25.
- Domain for (2)–(5): H_w>0 (or W_w>0 on the worst side), plus AMB-13 for L=1.

All B8 means use three-level aggregation over in-domain, non-NA windows, per configuration × label × metric (× stratum). Report valid windows, recordings and days, and the counts of out-of-domain windows (H=0, W=0, L≤1, NA). Point values only.

---

## D. Ambiguity census (deduplicated). Compute both readings and report both; the preferred reading is marked.

| id | where | issue | reading 1 | reading 2 | closer | why |
|---|---|---|---|---|---|---|
| AMB-01 | draft l.43 "落在各十分位区间的窗口份额" | What the decile intervals are | Fixed value bins. [0,1] quantities: [0,.1)…[.8,.9), [.9,1.0]. Correlations: ten bins of width 0.2 on [−1,1]. Ratios: extra "<0" bin. df-share: extra "≥1" bin. | Empirical deciles (report the P10…P90 cut points) | 1 | Under reading 2 every share is 0.1 by construction. Bin endpoints are an implementation choice; state them. |
| AMB-02 | draft l.43 vs B7 l.335 / l.257 "汇总一律三级聚合" | Weighting of median, IQR and decile shares | Weighted by window weight 1/(n_days·n_rec(d)·n_win(rec)). Weighted quantile = smallest value whose cumulative weight ≥ q. | Window-equal (numpy linear, type 7) | 1 (weak) | "一律" overrides the draft's weight clause. Reading 2 matches the plain words "窗口份额". The quantile estimator itself is unspecified; state it. |
| AMB-03 | draft l.45; B7 item 5 | "R²>0.9 的窗口份额" | Three-level mean of the indicator | #windows with R²>0.9 / #valid windows | 1 | l.257 and l.335 make all summaries three-level; reading 2 follows the literal word. |
| AMB-04 | B7 l.335 secondary-metric sentence | Rerun B7 §1–2 (R², shares, F, hit…) under pw and minADE? | No; secondary metrics only through B8 (7) | Yes, the full B7 table for D^pw and D^min | 1 | Draft §1–2 define one J. The only secondary-metric repeat is draft l.37 / B8 (7); the override replaces the metric list there. |
| AMB-05 | prompt goal 1 vs B7 adopting draft §1–5 | Include draft §2 items (B7-7…B7-10)? | Include | Only what the prompt lists (fit, R², >0.9 share, F, df-share, L strata) | 1 | B7 adopts §1–5 except the named overrides. The prompt forbids only analyses not listed in B7/B8. |
| AMB-06 | draft l.44 vs prompt goal 1 | Also stratify B7 by the exact-argmax switch? | Yes, both stratifications | L_w strata only | 1 | Draft §4 requires both; only its weight and bootstrap clauses are overridden. |
| AMB-07 | B5 l.323 vs B7 item 7 "用 B5 的切点" | Suppress strata with <30 windows or <5 days? | No; report all strata with counts and flag the small ones | Yes; counts only | 1 | B7 imports the cut points; the suppression rule is part of B5's own per-stratum report. |
| AMB-08 | draft l.22 (no domain) vs l.23 / B8 (2) | Domain of B7 top-1 hit | All L≥2. Best side against exact maxima; worst side against exact minima. Includes H=0 and SST=0 windows (SST=0 gives hit = 1 trivially). | Best: L≥2 and H>0; worst: L≥2 and W>0 | 1 | The draft restricts only item 2 to H>0. |
| AMB-09 | draft l.22 "最坏侧同样计算" | Worst side also for the B7 realisation ratio? | Hit only | Also D(additive argmin)/min D on W>0 | 1 | The worst-side sentence sits inside item 1. |
| AMB-10 | draft l.23 vs l.260 abstain | Additive argmax when max D̂ ≤ 0 | Use the cell; the ratio may be negative | Abstain, ratio = 0 | 1 | The draft defines D(additive argmax)/H. The abstain clause concerns extracting the argmax of exact gains. |
| AMB-11 | B7 item 6; draft l.18, l.25 | df-corrected share for F as well as D? | Both: F uses SST_F, and SSE_F = SSE | D only; F gets the plain decomposition | 1 | Draft l.25 says to rerun §1 with D→F, and §1 includes the df-share. |
| AMB-12 | B8 (6) vs l.260 | Switch stratum for H_w=0 windows (B7, E-add (1)); which switch for worst side and secondary metrics | Top-1 exact-argmax switch everywhere; H=0 → abstain → s=0 | H=0 as a separate stratum; worst side uses the argmin switch; secondary metrics use their own argmax | 1 | (6) says "精确 argmax"; l.260 says abstain is not a switch. |
| AMB-13 | B8 l.356: (1) restricted to L≥2, (2)–(4) "只在 H_w>0" vs B7 item 7 / draft l.9 | Do the 23 L_w=1 windows (M=14) enter (2)–(5)? | Yes, for both estimators. E-add at L=1 samples all 14 cells under every design (hit=1, ratio=1, cost=14; the two randconn m coincide at 14). | No: L≥2 for E-add, or for both estimators | 1 for E-rand (clear); 1 for E-add (weak) | B8 gives (2)–(4) a domain without the L≥2 qualifier. For E-add, B7 item 7 and draft l.9 support reading 2. |
| AMB-14 | B8 l.355 "E-add 的 (1) 用全表的 D̂ 对 D" | Which D̂ | D̂ from each configuration's sample fit, predicted on all cells (three values per window) | D̂ of the B7 full-table fit (one value, equal to B7-9) | 1 | (1) scores the estimator; "全表" contrasts with ranking only unsampled cells. |
| AMB-15 | B8 (2) "前 m 个里" vs B7 item 3 | E-add hit/ratio set | Fitted ∪ top-n verified | Top-n verified only | 1 | B8 says E-add (2)–(4) follow B7 item 3, whose "verified best" includes fitted cells. Item 8 only adds a separate companion. |
| AMB-16 | B8 (4); B7 item 3 "总前向数" | E-add cost counts fit forwards? | m_fit + position (m_fit if a maximum is in S) | Verification forwards only (0 if a maximum is in S) | 1 | Cost is defined in forwards; total forwards = fitted + verified. E-rand's (M+1)/(t+1) also counts every forward. |
| AMB-17 | B8 (3); B7 item 3 | Floor the verified best at 0 (E-rand per draw, E-add)? | No floor; the ratio may be negative | max(0, ·), ratio in [0,1] | 1 | Defined as the maximum of exact gains; no abstain term (B1 floors only H and regret). |
| AMB-18 | B8 (5) "最坏侧同样四项" | Worst-side domain and denominator | W_w>0 (min D<0); ratio = verified min / min D | The H_w>0 windows; W=0 windows inside them are NA (counted) | 1 | Mirroring swaps max for min, and H for W (B2.1). |
| AMB-19 | B8 (7) "在…下重复 (1)–(3)" | E-add under secondary metrics | Refit OLS on D^metric at the same S; rank by D̂^metric; H^metric and t^metric; domain H^metric>0 | Keep the Top-1 D̂ ranking and evaluate against D^metric (domain H^metric>0 or Top-1 H>0) | 1 | It parallels B4 "在这两个指标下重算", which replaces J throughout. |
| AMB-20 | B8 l.355, 1,000 draws | RNG primitive per draw | 1,000 sequential `rng.choice(M, size=m, replace=False)` (default shuffle=True) | `rng.permutation(M)[:m]` or vectorised argsort | 1 | Mirrors the registered fill step `rng.choice(..., replace=False)`. Bind it in SAMPLER_BINDING. |
| AMB-21 | B7 item 3 "网格去重后升序执行" | Label axis for aggregated tables | Six nominal labels {1,5,10,5%,10%,25%}, each with its per-window effective value; duplicates share values | Effective deduplicated values only (window-varying sets) | 1 | Deduplication is an execution rule; aggregating across windows needs a common axis. |
| AMB-22 | draft l.37 "与 E-rand 在相同总前向数下比较" vs B8 grid | Evaluate E-rand also at m = m_fit + n_eff? | No; grid only, with E-add total forwards reported alongside | Yes, extra E-rand evaluations per configuration and label | 1 | Frozen B8 fixes the E-rand grid; the prompt forbids comparisons and unlisted analyses. |
| AMB-23 | B8 (6) vs (7) | Stratify the (7) secondary-metric results? | No; (6) applies to (1)–(5) | Yes | 1 (weak) | (7) says "重复 (1)–(3)", not (1)–(6). |
| AMB-24 | draft §2 item 4; l.262 | Spearman/Pearson α vs G_del when G_del has ties | Average ranks, as computed | — | — | Not an ambiguity; listed only because one reader raised it. See Appendix R4. |
| AMB-25 | B7 item 8; draft l.34 | Form and metric of the companion "max over sampled cells" | Raw mm, three-level mean over all L≥2 windows per configuration, Top-1 only | Ratio to H_w on H>0 windows (and/or also under pw/min) | 1 | The draft calls it a value that is a lower bound on H; no ratio and no secondary metric is defined for it. |
| AMB-26 | draft l.33 "最小范数解或固定 Σα=Σβ=0" | E-add solver on unbalanced designs | Sum-to-zero contrast design, `numpy.linalg.lstsq`, single-threaded BLAS | Min-norm `lstsq` on [1 \| row dummies \| col dummies] | Text allows both | Fitted values are identical in exact arithmetic but differ around 1e-13. That can flip exact D̂ ties, rank order and average ranks. Run reading 1 as primary and report per-window differences in rank, hit and Spearman under reading 2. |

AMB-24 is not a real ambiguity and can be dropped from the census.

---

## Appendix: candidate ambiguities that the text resolves (dropped)

- **R1 Ties are exact float64 equality.** l.260 and B8 l.355 define ties with no tolerance. Draft l.22 "按协议的数值配置判定" refers to the A4 `highest` configuration that produced the values. The window table's `tie` flag was computed with exact equality (CL152 `D[j]==best`), so t>1 can be cross-checked.
- **R2 Reconciliation uses floored forms.** H_top1 = max(0, max D) (B1 l.269); W_top1 = max(0, −min D) over A_w ∪ {abstain} (B2.1 l.280). Same for pw and min.
- **R3 No zero-extension for B7/B8.** The specific clauses ("单独计数", draft l.9 and l.16, B8 l.356), l.261 (NA, not 0), l.262 (NA windows dropped) and A0 l.82 (an empty day is NA) override the general "零扩展" in l.257, which concerns swap gains on N_w ≤ K windows (B9).
- **R4 Pearson with a constant variable is NA** (l.261, zero denominator). Spearman uses average ranks, NA when constant (l.262).
- **R5 Additive-argmax ties.** l.260 requires a concrete action to be the earliest in ledger order, giving (lowest argmax r, lowest argmax c). E-add ranking ties are broken by ascending linear id, descending order for the best side and ascending order for the worst side (l.342, l.260).
- **R6 Grid ceilings** are mathematical; use integer arithmetic (see the float hazard in section A).
- **R7 `rng.integers(len(U))` is called even when len(U)=1.** The text has no exception.
- **R8 Three-seed mean.** l.259 and l.263 ask for it, but this task covers seeds 2 and 3 only and forbids comparing them. Report per seed and state that the mean is deferred.
- **R9 Overridden draft items:** weight clause, bootstrap, Top-1 FDE, tertile stratification (B7 l.335, item 7). Wayformer (B7 item 4) is out of scope by the prompt.
- **R10 Caps.**
  - Cross m = K+L−1 ≤ M always.
  - E-rand grid values ≤ M for all L ≥ 1, so the cap never binds.
  - Randconn m2 is capped only at L ≤ 2; m1 is capped only at L = 1.
  - Equal m gives the same substream key, so duplicate labels reuse identical draws.
- **R11 (7) covers (1)–(3) only.** There is no worst side and no cost under the secondary metrics, and E-rand (1) stays N/A.
- **R12 Worst-side (1)** has the same value as (1).
- **R13 E-rand domain** for (2)–(4) is H_w>0, with the other windows counted (explicit).
- **R14 The SST=0 and SST_F=0 windows** are counted separately and are NA for ratio quantities (draft l.16, with D→F).

---

## E. Data availability (no truth needed) and reconciliation

**Store contents** (`cl169_store.py` cfdd44d3, format `cl169_action_metrics_v1`; read only after the sampler is bound):
- `window_ids_json`: sorted window ids, identical in order to both window tables (checked).
- `offsets` (int64).
- Per action:
  - `top1_ade`, `pw_ade` (math.fsum Σp_k·ADE_k), `min_ade`: float64, in mm, since ego_scorer.ade multiplies by 1000.
  - `top1_mode` (int64).
  - `per_mode_ade`, `fp`: unused.
- Per window: `mask30`.
- No ground-truth coordinates.
- Header: numpy 2.2.6, ledger header SHA, n_actions = 1,688,922.

**Window tables:**
- Columns used: window_id, vehicle_day, recording_id, L_w, n_occ, N_w.
- Reconciliation targets: S0_top1/pw/min, H_*, W_*, Hdel_*, Hdelall_*, E_rand, SD_rand, a_star (within-window ledger index), s_star, tie, H_same, b_D.
- Label-free checks already pass in both tables:
  - 2,915 windows; L=0: 460; L=1: 23; L≥2: 2,432.
  - Σ(1+n_occ+14L_w) = 1,688,922.
  - n_occ = 14 for every L≥1 window.
  - L_w = max(N_w−14, 0).
  - Same window_ids in the same order in both tables.

**Action identity.** The store has no (kind, o, i) fields. The order is fixed by the toolkit `cl131/semantics.py::enumerate_actions` (l.28–38, local copy SHA `ca3bd07a…`): `[S0] + [DEL o=1..nv-1] + [REP o=1..nv-1 (major), i=0..L-1 (minor)]`. So:
- index 0 = S0;
- indices 1..14 = G_del rows r = 0..13;
- swap index 15 + r·L + c.

Whether this file's SHA matches the toolkit hash in the store header (`914a27ae…`) was not checked. Verify the layout per window before computing, and stop if any check fails:
1. offsets[k+1] − offsets[k] = 1 + n_occ + 14·L_w.
2. J(index 0) equals S0_top1, S0_pw and S0_min exactly.
3. Deletion block: max(0, max D_del) equals Hdel_* (L≥1) and Hdelall_* (all windows).
4. Swap block: H_* and W_* match within 1e-9 mm.
5. Swap block: E_rand (fsum mean) and SD_rand (ddof=1) match.
6. a_star equals the first exact maximum in ledger order; s_star = 1[top1_mode[a_star] ≠ top1_mode[0]]; tie = 1[t>1]; H_same matches.
7. Orientation check: b_D occurs exactly within row r=13 under the o-major layout. The window table has no b_i, so this is a membership check. Checks 2–6 cannot tell o-major from i-major.

CL169 already reported 0 mm maximum difference between the stores and the window tables on 18 columns.

**Every B7 and B8 quantity is computable from these two inputs:**
- D, F and G_del come from the three per-action metrics.
- The switch stratum comes from top1_mode (cross-check with s_star).
- Strata and three-level aggregation keys come from L_w, vehicle_day and recording_id.
- The sampler needs only window_id and L_w.

Nothing requires reading truth.

**Required reconciliation outputs (prompt), per seed:**
- per-window max/min vs H_top1/W_top1, and vs H_pw and H_min, at tolerance 1e-9 mm;
- #L≥2, #H_w>0, #H_w=0;
- recordings and days entering each three-level mean;
- two full runs produce byte-identical result files. For this: single-threaded BLAS/OMP, fixed float formatting (repr), stable sorts with explicit tie keys, exact binomials, deterministic lstsq.

**Implementation notes:**
- Reuse the `ego_scorer.aggregate` semantics: fsum means, window → recording → vehicle-day, keyed here by (vehicle_day, recording_id).
- Days or recordings with no valid window drop out and are counted.
- E-rand workload: about 2,455 windows × ≤6 budgets × 1,000 `choice` calls (M ≤ 4,088, m ≤ 1,022). It is CPU-feasible. Reuse each draw matrix across the best side, the worst side, pw and min.

**Risks to flag in the report:**
- The local numpy (2.0.2) differs from 241 (2.2.6). Run the sampler tests and both seeds in one environment and bind that version.
- If the store lacked any needed field, the run would have to stop rather than reread truth. None is missing.