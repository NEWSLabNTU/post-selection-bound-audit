# Sealed judgement before the cross-family final-diff review of CL436 dev32

Clock read before writing: 2026-11-22 21:48 (UTC+08:00). Written by the reviewer (Claude) before the review dispatch is sent. Not shown to the reviewing session.

My rulings on the executor's points A–M are in `cl515_cl436_s11\PROMPT_CL436_SUPPLEMENT_11.md`, SHA-256 `f0c51a3a88e6b14401c0e54fd11a50a240b5c01c9d06eabefd4842da18e4d646`, section 4. In short: no rebuild now; A adopted as two release conditions; B accepted without isolation; D, E, G, H, I, K confirmed as implemented; F must be measured before freeze; J accepted with code evidence required at release.

Where I think dev32 is weakest, in my own order:

1. Lines that only run in real mode and were never executed on dev32: `standin/rehearse_real.py` (changed, not run), the release checks at `womdr/release.py:219-222, 259, 324-325` with a real release, and the pre-access chain.
2. Memory and time of S1 at 5,858 scenes, unmeasured; a kill inside any hook also loses the seed's host products that are written after the hooks (`seed_main.py:289-324`).
3. The independent reference (test 1) shares the frozen core and copies the suppressed-cell labels, so it cannot detect an error in the core call order or in suppression naming.
4. Joint reading: NA propagation and the two-of-three label on every combined block.
5. Recoverability of a suppressed split cell by subtraction.

Probabilities, for comparison afterwards:

| Event | My probability |
|---|---|
| The review reports at least one finding that, after my own check, would waste a truth access | 0.20 |
| The review reports at least one finding where a written number, field or reading disagrees with the registration or the amendment, and I confirm it | 0.30 |
| A rebuild (dev33) is needed as a result of this review | 0.35 |
| The review reports that S1 is looser than the v0.3 host suppression rule somewhere other than the stated zero-support case, and I confirm it | 0.20 |
