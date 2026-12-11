# Dispatch: Codex review of the noise-controls registration draft v0.3 (fresh session; second review, before freezing)

Open a fresh Codex session. Paste only the text below the line.

---

You are reviewing a registration draft for control experiments before it is frozen. An earlier version (v0.1) was reviewed; v0.2 applied that review; v0.3 added one experiment (N1b), a table of predictions and rewritten reading rules. It binds existing scripts, so you must read those scripts yourself and check every statement the draft makes about them.

Read these files, in this order, and nothing else. For each file with a SHA-256 given, check it first and stop if it differs. All paths are under `D:\Codex\2026-10-23\task-5\`.

Documents under review:

1. `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md` — `b9277b81bbbf0356fee99281c45f88738ea4be0684e336af8bb40afa2fddf6ae`
2. `cl275_noise_controls_v0_2\AMENDMENT_01_NOISE_CONTROLS.md` — `a8999205090aaf48644c41d5c59691783e10708db6a883a6c3a8494bf59069d3` (how the first review was applied)
3. `cl273_codex_review_noise_controls\REVIEW_CODEX_NOISE_CONTROLS_v0_1.md` — `7112b6dca8878ddd34ff1caf63db7515781102610956798298bd0f9fe959596c` (the first review)

Bound scripts:

4. `cl131_post_seed2_tools\tools\cl131\semantics.py` — `ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289`
5. `cl131_post_seed2_tools\tools\cl131\ledger.py` — `45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5`
6. `cl131_post_seed2_tools\tools\cl131\cache_build.py` — `b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3`
7. `cl131_post_seed2_tools\tools\cl131\common.py` — `26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa`
8. `cl131_post_seed2_tools\tools\cl131\scoring.py` — `3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231`
9. `cl189_cross_seed_wrappers\wrap_cl168.py` — `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301`
10. `cl168_cross_seed_s2_s3\cl168_cross.py` — `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` (the computation the wrapper calls; N2 and the quantity T come from its outputs)

Context in five sentences. A frozen trajectory predictor takes at most 14 surrounding objects; an action swaps one of them for a truncated candidate and re-runs the predictor, and the hindsight headroom H of a window is the largest error reduction over all legal swaps. N1 draws as many single-object rigid shifts per window as it has legal swaps and reports the maximum gain as a fraction of H; N1b, new in v0.3, shifts all 14 objects in every draw. N2 shifts every object by a tiny amount, recomputes all actions, and reports how much of the original best swap's gain survives (R), with the same code that compares two training seeds. The reading rule for N2 uses S = (R − T) / (1 − T), where T is the mean of the two directed cross-seed transfer ratios into the same seed, and needs an interval for S from resampling days with R and T recomputed in each resample. The draft fixes definitions, random streams, predictions and readings before anything is run.

Your job is to find places where following the draft literally would:

(a) call a function, variable, file or field that does not exist in the bound scripts, or use one whose actual behaviour differs from what the draft says; in particular, whether each item of the first review was applied as the amendment says, and whether the per-window quantities needed to recompute R and T inside each day resample are actually written by `cl168_cross.py`;
(b) make N1 or N1b not matched to H in a way that biases ρ in a known direction that the draft does not already state, or make R not comparable with T (denominators, abstention, sign conventions, direction of transfer);
(c) let ground truth influence a perturbation, a draw or a selection, or make the order "code frozen before the first truth read" impossible to follow;
(d) leave an ambiguity an implementer would have to guess at, including N1b's random stream and draw order and their independence from N1's and N2's streams;
(e) make a reading in section 5 undefined, overlapping or impossible to evaluate: check that for N1 (with and without N1b) and for N2 every possible outcome falls under exactly one rule, including the stated preconditions and the case of an interval for S entirely below 0;
(f) make a prediction in section 4 untestable as written;
(g) fail when carried to the second dataset as section 7 states.

Rules:

- Do not open, list or search any other file or folder. Do not run code or commands other than reading those files, computing the SHA-256 values, and writing your answer. Do not connect to any server.
- Report only defects of types (a)–(g). For each: quote the sentence from the draft, state the concrete failure it leads to (which line of which script, or which two readings, or which outcome has no reading or two), and give the replacement wording. One defect per item.
- Mark each item MUST-FIX or OPTIONAL. If you cannot name the concrete failure, do not list the item.
- Do not propose new experiments, extra arms, extra tests, extra reports or process steps that prevent no failure of types (a)–(g). Do not comment on whether the experiments are worth doing, on the choice of thresholds, on cost, or on style. Do not restate what the draft already does correctly.
- Do not use any workflow skill, sub-agent or multi-agent orchestration.
- If you find no defect of some type, write "none" for that type.
- End with one line: "Verdict noise controls v0.3: freezable as is / freezable after MUST-FIX items / not freezable", and nothing after it.
- Answer in Chinese. At most about 1,200 Chinese characters excluding quotations.
- Write your answer to `D:\Codex\2026-10-23\task-5\cl277_codex_review_noise_controls_v0_3\REVIEW_CODEX_NOISE_CONTROLS_v0_3.md` and also print it in your reply.
