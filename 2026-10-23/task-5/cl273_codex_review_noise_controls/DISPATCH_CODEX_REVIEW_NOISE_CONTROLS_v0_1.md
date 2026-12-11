# Dispatch: Codex review of the noise-controls registration draft v0.1 (fresh session)

Open a fresh Codex session. Paste only the text below the line.

---

You are reviewing a registration draft for two control experiments before it is frozen. It binds existing scripts, so you must read those scripts yourself and check every statement the draft makes about them.

Read these files, in this order, and nothing else. For each file with a SHA-256 given, check it first and stop if it differs. All paths are under `D:\Codex\2026-10-23\task-5\`.

Documents under review:

1. `cl236_followup_registration_drafts\NOISE_CONTROLS_REGISTRATION_v0_1_DRAFT.md` — `77cd8995cd44df19085a77149eff335257b19c374dadf5540a87c1354e939ca1`
2. `cl236_followup_registration_drafts\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_1.md`, sections 1 and 2 only (the same two experiments applied to a second dataset) — `6cfe8b41f7c57ba1da00bbc7e52c464819cb84610e3e87c79bc1b6f6ee6b5ead`

Bound scripts and records:

3. `cl131_post_seed2_tools\tools\cl131\semantics.py` — `ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289` (how swaps and deletions build the input tensor)
4. `cl131_post_seed2_tools\tools\cl131\ledger.py` — `45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5` (the order and count of actions)
5. `cl131_post_seed2_tools\tools\cl131\cache_build.py` — `b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3` (which input fields are stored per object and which derive from position)
6. `cl131_post_seed2_tools\tools\cl131\scoring.py` — `3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231`
7. `cl189_cross_seed_wrappers\wrap_cl168.py` — `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` (the cross-seed quantities that N2 reuses)
8. `cl234_prereg_drafts_before_cl231_results\NOTE_matched_null_on_main_models.md` (what had and had not been run when the draft was written)

Context in five sentences. A frozen trajectory predictor takes at most 14 surrounding objects; an action swaps one of them for a truncated candidate and re-runs the predictor, and the hindsight headroom H of a window is the largest error reduction over all legal swaps. A sceptic can say that taking the maximum over hundreds of arbitrary small input changes would give a positive number anyway. N1 answers this with a search-count-matched control: the same number of draws per window, each a small rigid shift of one object's history, and the maximum gain is reported as a fraction of H. N2 shifts every object by a tiny amount, recomputes all actions, and asks how much of the original best swap's gain survives, using the same code that compares two training seeds. The draft fixes definitions, random streams, predictions and readings before anything is run.

Your job is to find places where following the draft literally would:

(a) call a function, variable, file or field that does not exist in the bound scripts, or use one whose actual behaviour differs from what the draft says (in particular: which stored input fields depend on an object's position and would have to be recomputed after a shift; whether `wrap_cl168.py` can take a perturbed ledger as its second "seed" without changes to its computation; whether the count "occupied slots × L_w" equals the number of legal swaps as `ledger.py` enumerates them);
(b) make N1 not matched to H in a way that biases ρ in a known direction (number of draws, treatment of non-replaceable windows, the max(0, ·) convention, aggregation), or make N2's retention ratio not comparable with the cross-seed transfer ratio it is set beside;
(c) let ground truth influence a perturbation, a draw or a selection, or make the order "code frozen before the first truth read" impossible to follow;
(d) leave an ambiguity an implementer would have to guess at (two reasonable readings that give different numbers), including the random stream, the draw order and what "rigid shift" does to velocity, heading and derived fields;
(e) make a pre-written reading in section 5 undefined, overlapping or impossible to evaluate from the quantities the draft asks for, or make a prediction in section 4 untestable;
(f) fail when carried to the second dataset as items 9 and 10 of the addendum state (units, aggregation, object types, the denominator of ρ).

Rules:

- Do not open, list or search any other file or folder. Do not run code or commands other than reading those files, computing the SHA-256 values, and writing your answer. Do not connect to any server.
- Report only defects of types (a)–(f). For each: quote the sentence from the draft, state the concrete failure it leads to (which line of which script, or which two readings), and give the replacement wording. One defect per item.
- Mark each item MUST-FIX (the failure would actually occur, or a number would be wrong or biased) or OPTIONAL (clearer, but nothing breaks). If you cannot name the concrete failure, do not list the item.
- Do not propose new experiments, extra arms, extra tests, extra reports or process steps that prevent no failure of types (a)–(f). Do not comment on whether the experiments are worth doing, on cost, or on style. Do not restate what the draft already does correctly.
- Do not use any workflow skill, sub-agent or multi-agent orchestration.
- If you find no defect of some type, write "none" for that type.
- End with one line: "Verdict noise controls: freezable as is / freezable after MUST-FIX items / not freezable", and nothing after it.
- Answer in Chinese. At most about 1,200 Chinese characters excluding quotations.
- Write your answer to `D:\Codex\2026-10-23\task-5\cl273_codex_review_noise_controls\REVIEW_CODEX_NOISE_CONTROLS_v0_1.md` and also print it in your reply.
