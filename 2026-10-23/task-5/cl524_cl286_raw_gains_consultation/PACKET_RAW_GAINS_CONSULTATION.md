# Consultation packet: whether to persist per-draw gains in the CL286 truth stage

Written 2026-11-22 23:10 (UTC+08:00) by the reviewer. For two independent answers (Codex; Fable 5.2). The packet states no leaning. Answer every question; say where a fact you need is missing. Do not run anything; do not read any truth.

## 1. What the study is

A fixed-budget agent-selection oracle audit for trajectory prediction (AutoBot on nuPlan; three formal seeds 20261006/07/08; 2,915 development evaluation windows, 2,455 with at least one legal replacement). H is the per-window best gain over all legal replacements (ego Top-1 ADE, mm), aggregated window → recording → vehicle-day with equal weights.

The noise controls (frozen registration v1.0 with Addenda 01–03) ask whether H can be reproduced by content-free small perturbations with a matched number of tries:

- **N1**: each draw translates one non-ego occupied slot by δ in a uniformly random direction; each of the k=14 slots gets L_w draws, so k·L_w draws per window, equal to the number of legal replacements. δ ∈ {0.1, 0.3, 1.0, 3.0} m.
- **N1b**: each draw translates all 14 objects, each by δ in its own direction; same number of draws.
- **N2**: one fixed perturbation of every object (ε ∈ {0.01, 0.1} m), full ledger recomputed and rescored.

Registered N1/N1b reports per seed and δ: P̄ (mean of per-window max(0, max gain)), ρ = P̄/H̄ with a paired day-bootstrap band, the per-window signed mean gain and worst loss, the window-level Spearman of P_w and H_w, and a candidate-count-aligned version on windows with L_w ≥ 32 (first 32 draws per slot for N1; first 448 draws for N1b). Paper sentences are gated only at δ = 0.1 m: "high" if for either method all three seeds have band lower limit > 0.50; "low" if for both methods all three have upper limit ≤ 0.20; otherwise numbers only. Larger δ and the aligned version have no sentence gate.

Forecasts recorded before any result: ρ(0.1 m) medians 0.03–0.04 (two external forecasts), reviewer ≤ 0.15; ρ(3.0 m) medians 0.30–0.42.

## 2. State of the run

- All positive-amplitude predictions are sealed on the server (76,470 files, 132.8 GB). Zero truth reads so far.
- The truth stage is 15 authorised accesses: A1–A3 (one per seed; scores N1 and N1b at four amplitudes), B1–B6 (N2 scoring), C1–C6 (N2 description). The specification says an interrupted access is not re-read automatically; any further access needs a new authorisation.
- The truth-stage package is a candidate (revision 08). It is not frozen. A separate set of pre-launch checks is outstanding, so the freeze is at least hours away regardless of this question.

## 3. The fact in question

In an A role, for each window and each (method, amplitude), the child process computes the float64 vector g of per-draw gains (g_j = J(S0) − J(draw j), length k·L_w), reduces it to four numbers and discards it:

```
cl286_analysis.py:58-71   reduce_draws → {P = max(0, max g), mean, worst = max(0, −min g), P32, n}
cl286_roles.py:222-230    gains = score[1]; reduced = AN.reduce_draws(gains, method, k, Lw); results[...].append(reduced + window identity + H)
```

What is persisted per window is P, mean, worst, P32, n, the window identity and H. Every registered N1/N1b quantity is computed from these. The per-draw vector exists only in memory.

Sizes: 1,647,996 draws per seed per method per amplitude; 8 method–amplitude groups per seed; 39,551,904 values over three seeds (about 316 MB as float64).

For N2 nothing comparable is discarded: B roles write the standard per-action table (`actions.csv`, including J_top1_mm, minADE_mm, J_at_m0_mm) for the whole perturbed ledger.

## 4. Rules that bear on it

- **Disk boundary (user ruling, Addendum 01 item 6; unchanged by Addendum 03).** On the server the standard scoring tables and the cross-seed per-window tables are written "as in formal scoring", including per-window and per-action ADE scalars. Not written anywhere: truth coordinates, per-frame error vectors, quantiles of cells with few windows. Per-window tables stay on the server; only aggregates come back.
- The formal ledgers already carry per-action J for 1,688,922 actions per seed, with the corresponding predictions stored.
- A per-draw N1/N1b table is not among the files the specification enumerates; adding one needs a new addendum and the user's ruling.
- **Code scope.** The dispatch for the current package (Amendment 04) lists `cl286_roles.py` and `cl286_analysis.py` as not to be changed. Persisting g needs a change in `cl286_roles.py` (and the result writer), a new freeze record, and a rehearsal in the real role order.
- **Precedent.** Addendum 03 was written after the code freeze and before the first truth read; it added T′ and S′, required a code amendment and a new freeze.
- **After the first truth read**, any code change is reported as a deviation with both result sets side by side.
- A failed run cannot be continued under a new freeze; results of accesses already spent are not recognised by a new freeze. The A roles are the first three accesses.

## 5. Options on the table (not exhaustive)

- **A.** Keep the package as it is. Per-draw gains are not kept.
- **B.** Persist g per window (float64, in draw order) on the server during the A roles; write an addendum before the read that lists any analyses to be run on it and their status.
- **C′.** Keep the package; write the addendum now; after the 15 accesses, run a separate A-only package with three further authorised accesses to produce the per-draw analyses.

## 6. Questions

1. Which option would you choose, and why? If none of the three, state yours.
2. List the analyses outside the registered ones that (i) depend on per-draw gains and cannot be obtained from {P, mean, worst, P32} at four amplitudes, and (ii) a referee at ICML/NeurIPS could reasonably ask for, or that would change how the registered ρ is read. For each: what it would show, and whether it should be declared before the read, and with what status (descriptive only, or with a decision rule).
3. Does persisting per-draw Top-1 ADE gains, next to the sealed predictions, raise the possibility of reconstructing per-frame truth beyond what the formal per-action tables already allow? Give the argument, not an impression.
4. Is there any other quantity that the truth stage computes and discards (in A, B or C roles) that should be kept, within the disk boundary of section 4? The scorer call in the A role returns a metrics dictionary of which only `top1_ade` is used; whether it also returns minADE is not verified here.
5. If B: what must the rehearsal exercise so that the new write cannot spend an access (the write happens after the truth file is opened)?
6. Does adding declared descriptive analyses weaken or strengthen the registered claim in a referee's eyes? What wording keeps the registered readings primary?
7. List any fact you needed and did not find in this packet.

## 7. Sources

Full SHA-256 of every file cited is in `SOURCES_SHA256.txt` in the same directory (computed on the user's machine at packet time). Paths are under `D:\Codex\2026-10-23\task-5\`.
