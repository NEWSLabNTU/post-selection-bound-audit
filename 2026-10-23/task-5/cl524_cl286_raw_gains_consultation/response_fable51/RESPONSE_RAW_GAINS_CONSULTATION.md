# Response to the consultation packet: per-draw gains in the CL286 truth stage

Written 2026-11-22 23:27 (UTC+08:00). Answering session: Claude Fable 5.1 (the packet addresses "Fable 5.2"; this session's model is Fable 5.1). Packet: `PACKET_RAW_GAINS_CONSULTATION.md`, SHA-256 `a7bd0ef53a1b5e70b65903e6f0f6b69502b5e326e497604229e9bf5858deab79`, verified.

What I did: verified all eleven SHA-256 values in `SOURCES_SHA256.txt` against the files (all OK) and read the eleven files. I ran nothing else and read no truth. I did not open `SEALED_JUDGEMENT_RAW_GAINS.md` or `UPDATE_01_WALK_EVIDENCE_CL286_20261122.md`, which sit in the same directory but are not cited by the packet; the first would compromise independence. Line numbers below are the files' own line numbers.

Every judgement is labelled **verified** (read at `file:line`), **derived** (follows from definitions, derivation given) or **inferred** (my estimate, with its assumptions).

## 0. Which sentence of the paper this is about

The N1/N1b sentence gated at δ = 0.1 m (Addendum 03 §一, `NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md:13–29`): most likely, given the three forecasts (ρ medians 0.03–0.04, reviewer ≤ 0.15), the low-branch sentence "With the same number of tries, 0.1 m translations … yield at most one fifth of mean H". Nothing in this packet can change that sentence or its gate. The question is only whether the raw per-draw gains behind P̄ should survive the run.

## 1. Which option, and why

**Choice: C′, with two modifications.** Keep the revision-08 package untouched. Write the addendum now, before the read, listing the per-draw analyses of §2 with status "descriptive, no decision rule" and a pre-declared trigger for running them. Run the A-only package (three further authorised accesses) only if a trigger fires, not unconditionally.

The two modifications to C′ as written in the packet:

1. **Trigger, not "after the 15 accesses" unconditionally.** Triggers declared before the read: (a) the 0.1 m reading is `N1-3` (numbers only) for either method; (b) the paper's final figure set includes a candidate-count growth curve (§2 item A); (c) a reviewer or referee asks for any §2 item. If none fires, the package is never run and no access is spent.
2. **The A-only package must reproduce the main run's reduced scalars.** It uses the same `score_draws` → `reduce_draws` path (`cl286_analysis.py:21–70`) on the same sealed shards and must give, per window and (method, amplitude), the same P, mean, worst, P32 as the sealed A-role continuation files (`cl286_truth.py:79–110`), compared by script before any new analysis is reported. This turns the extra accesses into an independent replication of the one-shot A roles, which neither A nor B provides.

**Why not B now.** The facts weigh as follows.

- *What is lost under A/C′:* nothing registered. Every registered N1/N1b quantity is a function of {P, mean, worst, P32, n, H} per window (verified: `search_summary`, `cl286_truth.py:616–631`; `paired_ratios`, `cl286_analysis.py:123–130`). What is lost is the ability to answer §2 without new accesses.
- *What B costs with certainty:* a change inside the one-shot path hours before launch. The write has to go into the A-role child between `access.finish()` (`cl286_truth.py:668`) and `receipt['status'] = 'completed'` (line 672), the continuation whitelist at `cl286_truth.py:83–86` rejects any extra field (so the result payload and `recover_role_result` must stay untouched or be changed in step), the collision check in `prepare()` covers only N2 shares (`cl286_roles.py:103–108`) and would need an A-side counterpart, and the formal preflight a–j including the full-scale synthetic rehearsal (item h) has to be re-run under a new freeze (`PROMPT_CL286_AMENDMENT_04_DISPATCH.md:119–124`). Each of amendments 02, 03 and 04 cost about a day and each had review findings; the recorded 11-22 case is a rehearsal that stopped one line before a defect that would have spent five accesses. I put the probability that an amendment 05 delays the truth launch by at least one day at about 0.7 (inferred from the three previous amendments' durations as described in the packet and the dispatch).
- *What B buys:* the §2 analyses at zero access cost, 316 MB. I put the probability that any §2 item is wanted before submission at about 0.35 (inferred: the registered display already has ρ(δ) at four amplitudes, two methods, three seeds, the aligned point, mean, worst and the window-level Spearman; the strongest extra, item A, is an extension of the aligned version that a careful referee may ask for, the rest are second-tier).
- *Expected cost:* C′ ≈ 0.35 × (an A-only package, three accesses, hours of CPU scoring) versus B ≈ 1 × (an amendment on the critical path) + a small residual risk to the main run. C′ is cheaper in expectation and carries zero risk to the fifteen accesses. The per-draw data are deterministic functions of sealed predictions and truth, so computing them later loses no information, only accesses.

**What would make me switch to B.** If the outstanding pre-launch checks are known to need at least a day anyway, and the executor can deliver amendment 05 and pass preflight a–j inside that window without becoming the critical path, B dominates: its cost falls to near zero and it removes the C′ contingency. That fact is not in the packet (§7). If B is taken, §5 below is the condition.

**Rejected alternatives and why worse.**

- *A alone (no addendum now):* same run as C′ but the §2 analyses would then be designed after the registered results are seen. Writing the addendum now costs an hour and keeps them pre-declared. A is strictly dominated by C′ with a trigger.
- *B-lite, persisting only extra per-window scalars (argmax slot, σ_w, share of positive draws, per-slot maxima):* same code-change risk as B, fewer bytes, and it loses the two items that need the vector itself (A: prefix maxima at every n; D: cross-seed per-draw correlation). No.
- *Shipping g through the existing continuation payload:* the whitelist at `cl286_truth.py:83–86` and the pipe at 696 make this a change to the resume logic as well. Worse than a separate file.

## 2. Analyses that need per-draw gains

Available without g, so not listed: ρ(δ) at four amplitudes, mean and worst versus δ, window-level Spearman of P_w and H_w, P32 versus P, the P_w–H_w scatter, correlation of P_w across seeds at window level, and per-draw Top-1 mode switches (the sealed shards hold `top1` and `probs` label-free, `cl286_analysis.py:37–38`, so mode-switch rates need no access at all).

Items that need g and that a referee could ask for or that bear on how ρ is read, in order of value:

**A. Candidate-count growth curve P^(n).** For N1, per-slot prefix maxima r < n for n in a fixed grid (1, 2, 4, 8, 16, 32, 64, …, up to L_w), using the same mask rule as `aligned_mask` (`cl286_analysis.py:45–55`); for N1b, q < 14n. Per window max(0, ·), day-equal mean, three seeds. Set against H^(n) from the CL155 candidate-count table where it exists (n = 32 is bound; other n unverified, §7). *What it shows:* whether the maximum over content-free tries and the maximum over replacements grow alike with the number of tries. *Why it bears on ρ:* equal-tries matching is a choice; if P^(n)/H^(n) is flat in n, the choice is innocuous; if it rises, the equal-tries ρ understates what more tries would give (the registration already records this critique for N1 versus N1b, `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:43`). *Status:* declare before the read; descriptive; no decision rule; the registered aligned point P32 stays the only bound quantity.

**B. Within-window noise scale and extreme-value check.** σ_w(δ) = standard deviation of g over the window's draws (per slot for N1 as well, since the 14 slots mix 14 sensitivities); the empirical (1 − 1/n_w) quantile of g; the ratio P_w / (σ_w √(2 ln n_w)). *What it shows:* whether P is the tail of a structureless distribution (ratio near 1) or whether some directions systematically help (ratio well above 1). It also gives H_w/σ_w(0.1 m), the oracle gain in units of the model's own 0.1 m response, and the factorisation ρ(δ) = [σ̄(δ)/H̄] × [P̄/σ̄], a scale term and a tail term. *Status:* declare before the read; descriptive. Caution for the writer: the Gaussian √(2 ln n) reference is an approximation; report the distribution-free quantile alongside.

**C. Cross-seed per-draw agreement.** The translation vectors are identical across the three seeds by design (`NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:29`, "同一窗口、同一次抽取的平移向量对三颗种子相同（配对）"). Per window, Spearman of g across each seed pair; day-equal mean. *What it shows:* whether the response to content-free perturbations is a property of the scene (shared across checkpoints) or of the checkpoint, the exact parallel of the registered within-window D–D′ Spearman and of the cross-seed 0.18–0.28 for replacements (`NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:59`). The design paid for this pairing; the persisted products can use it only at window level. *Status:* declare before the read; descriptive. Needs g from all three A roles.

**D. Per-slot structure (N1 only).** Per-slot maximum and mean over L_w draws; concentration (largest slot's share of the window's positive gains); share of windows whose argmax slot equals the slot of the formal H winner (from the bound `window_cross.csv` winners, `a_s`/`a_t`). *What it shows:* whether P is driven by one hypersensitive object and whether that object coincides with the replacement winner. *Status:* exploratory; declare only if intended; report as a coincidence rate with no causal wording (registration line 104 forbids causal reading).

**E. Linear-response check.** σ_w(δ)/δ and mean(δ)/δ² across the four amplitudes: σ ∝ δ and mean ∝ δ² would place 0.1 m in the linear regime (random-direction steps have negative expected gain under a convex loss, so mean < 0 is expected, not a finding). mean(δ) is already registered; σ needs g. *Status:* descriptive; second tier.

**F. Sign structure.** Share of draws with g > 0, median g. Low value given that mean and worst are registered; list only if B is taken, at no extra cost.

None of A–F should carry a decision rule. A is the only one I would call likely to be asked by a referee; B and C are the ones that would most change how a reader understands ρ.

## 3. Does persisting per-draw Top-1 ADE gains raise truth reconstruction beyond the formal per-action tables?

**No.** Argument in three steps.

*Unknowns.* The truth per window is the ego future over the 30 scored frames, 60 numbers; the scorer requires all 30 frames valid (`cl286_analysis.py:25–27`), and the roster admits only scorable windows (`cl286_roles.py:58`). Each stored ADE scalar is one smooth equation in those 60 unknowns, given the stored prediction: J = (1/30) Σ_t ‖ŷ_t − y_t‖.

*Counting (derived).* The formal per-action table holds, per window and seed, 1 + (legal deletions ≤ 14) + 14·L_w actions, each with three scalars (J_top1_mm, minADE_mm, J_at_m0_mm, packet §3), and the truth is the same for the three seeds. Even at L_w = 1 that is at most 29 actions × 3 scalars × 3 seeds = 261 equations for 60 unknowns; at L_w = 4 a single seed's Top-1 column alone gives 71 > 60. The N2 ledgers add 1,688,922 actions × 2 amplitudes per seed of the same kind. So the system is already over-determined for every window with L_w ≥ 1 from files the boundary already permits. Per-draw gains add 8 × 14·L_w equations per seed of the same type. They cannot create a possibility that does not exist; they can only improve conditioning of an already solvable system.

*Information content of a draw (derived).* A draw moves one object by δ ≤ 3 m, so its Top-1 trajectory ŷ_j is close to S0's ŷ_0, and to first order g_j = J0 − J_j ≈ (1/30) Σ_t ê_t · (ŷ_{0,t} − ŷ_{j,t}) with ê_t the unit error direction at frame t. A per-draw gain therefore carries first-order information about the 30 error directions only; the error magnitudes enter at second order, bounded per frame by min(|Δ|²/(2|e|), 2|Δ|) with Δ the prediction displacement. Replacement actions displace ŷ far more and expose both direction and magnitude. The per-draw channel is a weaker version of a channel the formal tables already open.

*Conclusion.* Per-draw gains are a per-action Top-1 ADE scalar difference, the class Addendum 01 item 6 permits ("逐窗、逐动作的 ADE 标量", `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:50`); they are not truth coordinates, per-frame error vectors or small-cell quantiles. The remaining question is procedural, not one of leakage: the file is not in the enumerated list (`SPEC_CL286_AMENDMENT_01_v1_0.md:53` says no additional per-action or per-window file is necessary for the addendum-03 analyses), so it needs the addendum and the user's ruling under either B or C′.

## 4. Other quantities computed and discarded

Within the disk boundary of §4 of the packet:

- **A roles, per-draw metrics other than `top1_ade`.** `score_draws` takes `['top1_ade']` from the dictionary `ES.multimodal_metrics` returns (`cl286_analysis.py:35, 41`). Whether that dictionary also carries minADE or per-mode ADE in the same call is not verifiable from the packet's sources (`ego_scorer.py` is not among them). If it does, per-draw minADE and J at mode 0 are the only other truth-dependent scalars in the role. They do nothing for the registered claim, which is defined on Top-1 ADE (registration §1.5, line 32); keep them only if B is taken and the writer costs nothing extra, status descriptive. Not worth a change on their own.
- **A roles, the maximising draw's index per window and (method, amplitude).** 24 integers per window; it is what item D of §2 needs. Lost under A; recoverable under C′.
- **A roles, J0.** Not discarded: compared to `J_S0_mm` at `cl286_roles.py:225` and already in the formal `windows.csv`.
- **B roles.** `score_ledger` writes the standard per-action and per-window tables; nothing scalar is discarded beyond what the boundary forbids (per-frame errors).
- **C roles.** Standard description tables; small-cell quantiles are withheld by design. Nothing else known from the sources.
- **Not truth-dependent, so never at risk:** per-draw Top-1 mode index and probabilities (sealed shards), hence per-draw mode-switch rates and their relation to P are computable at any time without an access.

## 5. If B: what the rehearsal must exercise

The design condition first, because the rehearsal can only confirm a design that cannot spend an access:

- The write happens after `access.finish()` (`cl286_truth.py:668`) and inside its own `try/except Exception` that never re-raises; a failure is recorded under a separate receipt key and `status` stays as the registered work left it. Without that inner guard, an exception lands in `except BaseException` at line 673, `status` remains the initial `'stopped'` (line 637), `run()` raises at 946–947, and the access is lost.
- No `numpy.memmap` and no sparse preallocation: on a disk other users fill (/home, Supplement 01 items 1–2), a sparse mapping that hits ENOSPC at writeback dies by SIGBUS, which Python cannot catch. Hold g in memory (about 105 MB per seed) and write with ordinary file I/O, fsync, then checksum.
- g does not travel through the pipe (`cl286_truth.py:696`) and the continuation whitelist (lines 83–86) stays unchanged, so `--continue` and `recover_role_result` are untouched.
- Space check for the new file before `Access(...)` is constructed (line 660), using the real DATA path on /home and the 1 TB line; a collision check for the new path in `prepare()`, next to `cl286_roles.py:103–108`.

The rehearsal, in the real order and process layout (spawn child, parent between roles, `sys.path` baseline restored, `cl286_truth.py:700–717, 932`), at real sizes, through the production entry:

1. Fault injection in the writer after a successful synthetic A role: the role ends `completed`, the next role starts, `REPORT_CL286.md` is unchanged, the receipt names the failure.
2. Space or collision failure before the open: no `.opened.json` is written, the stop report names the reason, no access is counted.
3. `--continue` after A1 with the g file present, absent and truncated: continues without re-opening in all three cases.
4. The reader recomputes P, mean (with `math.fsum`), worst and P32 from the written file and equals the role's result rows exactly, for every window, both methods, all four amplitudes.
5. Layout fixed and self-describing: per role, one array per (method, amplitude) in roster order with an index of (window_id, L_w, k, offset); draw order q = slot-major for N1 as `aligned_mask` assumes (`cl286_analysis.py:50–55`).
6. Distinct paths for every bound directory in the fixture (a fixture that points two bound directories at one path hides collisions, the 11-22 lesson).
7. Added wall time per role measured and reported; the destructive-command scan run on the new code; no symlink following.
8. The formal preflight a–j repeated under the new freeze, including the full-scale item h with the write enabled.

## 6. Effect on the registered claim in a referee's eyes

Declared descriptive analyses strengthen the section when three things hold: they were declared before the read with a date and SHA, they carry no decision rule, and they sit in a supplement that the main text cites once. They weaken it when they appear after results, when their number dilutes the one registered sentence, or when one of them is used to qualify the registered reading ("although the extreme-value ratio suggests …").

Wording that keeps the registered readings primary: in the main text, the frozen sentence verbatim, followed by one reference: "The pre-registered reading rests on ρ at 0.1 m (Addendum 03). Supplementary §X reports descriptive quantities declared before the truth read; none enters a claim." In the supplement header: "Declared 2026-11-DD before the first truth read; status descriptive; no decision rule." If a descriptive quantity appears to pull against the registered sentence, report both and do not reconcile them in the main text.

## 7. Facts I needed and did not find in the packet

1. Wall time of one A role at real scale (the preflight report owed by amendment 04 was to estimate the fifteen-access duration, `PROMPT_CL286_AMENDMENT_04_DISPATCH.md:146`): sets the CPU cost of C′'s re-scoring of 39.5 million draws.
2. The expected duration of the outstanding pre-launch checks: decides whether an amendment 05 would be on the critical path (the fact that would switch my answer to B).
3. The value of `cfg['free_bytes']` and the current free space on /home.
4. Whether `ES.multimodal_metrics` returns minADE or per-mode ADE in the same call (`ego_scorer.py` not among the sources).
5. The number of legal deletions per window and the precision at which `actions.csv` stores its three scalars (my count in §3 uses "at most 14" and full precision, as the amendment-01 spec states for D_mm).
6. Whether the CL155 candidate-count table holds H^(n) at values of n other than 32 (needed to align §2 item A).
7. The user's verbatim ruling of 2026-11-18 15:38 on Addendum 01 item 6, to read whether "standard scoring tables as in formal scoring" was meant as a closed list of files or as a class of quantities.
8. Codex's answer to this packet (not needed for independence, but the reviewer's four-column comparison will).

## 8. Summary

- Choose C′ with a pre-declared trigger and a mandatory replication check; probability any per-draw analysis is wanted before submission ≈ 0.35; probability an amendment 05 delays launch ≥ 1 day ≈ 0.7 (both inferred).
- Per-draw gains are the same information class as the permitted per-action ADE scalars and are weaker per row; no new reconstruction possibility (derived).
- The only quantities worth declaring are the growth curve P^(n), the within-window noise scale with the extreme-value check, and the cross-seed per-draw agreement; all descriptive, none with a rule.
- If B is taken anyway, the write must be post-`finish`, guarded, non-sparse, outside the pipe, and the rehearsal must prove that its failure leaves the role `completed`.
