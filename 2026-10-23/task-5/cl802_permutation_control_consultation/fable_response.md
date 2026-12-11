**Short answer.** Q1: yes for the numerical-invariance gate, on conditions, but it does not by itself license interpretation. Q2: an arbitrary reorder-only control has descriptive value but is not a valid null for H. The referee's question is better answered from the deletions already in the ledger.

## Question 1: is the synchronised control sufficient?

**It is sufficient for the gate's purpose.**
- Wayformer adds a trained embedding by slot index (F1), and slot index is distance rank (F2). The model is therefore order-dependent by design, and the registered gate tests a property it cannot have (general knowledge applied to F1).
- F10a's 16 failures are the expected result. F10b shows the position parameter accounts for all of it: 3.8e-6 m, Top-1 identical in 16 of 16. This rules out mask, gather and batching misalignment.
- F4 prescribes "investigate first, then interpret" for a permutation exceedance, not a stop. F1 plus F10b is that investigation.

**Conditions.**
1. **Disclosure.** F6 says "rule fixed", and the change is proposed after seeing the failure. Report F10a in full as failed by design, and keep the 1e-3 m and Top-1 tolerance for the synchronised version (F6).
2. **Coverage.** F10b covers four windows, one seed, all with 31 occupied slots (F8). F5 requires every final checkpoint, and under-filled inputs matter because every deletion leaves the last slot empty (F7). Extend the control to under-filled S0 and to deletion inputs.
3. **Blind spot.** A joint permutation of inputs and embedding passes even if the F3 mapping (slot k to index k+1) is itself wrong, because the error permutes with it. The control therefore cannot confirm that the adapter's index layout matches training. That needs a same-input comparison against the native dataloader (general knowledge; I did not find this in the packet).
4. **Model identity.** F10b ran on an in-memory copy outside any ledger. As a registered control, the copy procedure and checkpoint digest need binding.

**It is not sufficient for interpretation.** Every action shifts later agents up one index (F7), so order dependence is now part of what D measures, not a nuisance. Option 2's full-ledger rank check is therefore necessary. F8 and F10c cover only four full rehearsal windows.

## Question 2: does the reorder-only null still carry value?

**Not as a null for H.** I agree with Option 2's conclusion, but only partly with its reasons.

- **It cannot be made in-distribution.** Any non-identity reorder with unchanged content breaks the distance sort (F2), ties aside. It therefore measures the response to index–rank mismatch, which F10a shows moves the trajectory by 0.03–2.45 m.
- **It models nothing the actions do.** Actions never reorder arbitrarily. They apply a one-step shift that preserves rank order (F7, F8). An arbitrary-permutation null therefore bounds no component of a replacement.
- **It would invite a false inference.** A maximum over 31L such draws would probably be large (speculation, since no labels are read). Placed beside N1/N1b, it suggests "headroom ≤ reorder gain, so headroom is artefact", which does not follow.
- **Option 2's sample-count reason is weak.** Option 1 has not fixed its count and could match 31L, as N1b does (F9).
- **Its "not numerical noise" contrast is also weak.** N1 at 1–3 m is not numerical noise either (F9).

**The referee's question is still legitimate, and the ledger can answer it.** Replacement (s, c) and deletion s give the 30 survivors identical indices. They differ only in slot 31 holding c or being empty (F7). Comparing replacement gain with same-slot deletion gain therefore isolates the candidate's contribution at a fixed index layout, with no new forward passes. This is my suggestion, not a registered analysis. It would need to enter the amendment before any label is read, including how it relates to the max in H.

**What I would keep of Option 1.** Report F10a as a label-free descriptive sensitivity figure. Do not report it as a gain or beside the noise controls.

**A side issue for the noise controls.** N1/N1b translate xy while "remaining fields keep their original values" (F9). At δ = 1–3 m this can change an object's true distance rank without changing its slot. If so, the noise controls already contain index–rank mismatch for Wayformer, and a rank check applied to them would fail. This is inference from F1, F2 and F9, and I could not confirm it from the packet.

## Facts needed and not found

- Whether noise-control inputs are re-sorted after translation.
- What "max xy diff" covers: all modes or Top-1, all timesteps, and which batch element. C22's `delta = original[0]` is not explained.
- Whether the F10a/F10b permutations were applied to S0 only or to all actions. The "actions" column is ambiguous.
- Any under-filled-window result, and how many development windows are under-filled.
- Whether a same-input check of adapter output against the native dataloader exists.
- How the rank check treats ties, given that all agents invalid at the last frame share distance 1e10 (F2).
- Whether a deletion-versus-replacement comparison is already registered.
- The stated purpose of the fixed-permutation control in the plan.
- The number of final checkpoints.

## Sentences I consider wrong or leading

- **Title and both options.** Each begins "Replace the fixed-permutation control by the embedding-synchronised…", which presupposes a yes to Question 1. There is no option to retain the registered control as a reported failure with the synchronised control as its investigation, although F4 allows exactly that.
- **Section 1.** "Wayformer scoring waits for a signed amendment" is stricter than F4, which gates interpretation, not scoring. This may be deliberate, but the packet does not say so.
- **Option 2.** "not numerical noise" implies the registered controls are numerical noise. F9 shows they are not.
- **F6 translation.** It elides four sentences with "…".
- **F5 translation.** It drops "only" (只用) for seed 2 and renders 无标签期限 ("label-free deadline") as "before any label".