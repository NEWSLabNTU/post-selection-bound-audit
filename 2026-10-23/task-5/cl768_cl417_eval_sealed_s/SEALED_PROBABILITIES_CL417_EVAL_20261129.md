# Sealed probabilities: CL417 exposure pair (v3, M_Y) dev evaluation

Written 2026-11-29 10:09 (UTC+08:00, clock read) by the CL417 reviewer session, before any evaluation dispatch, any ledger of the new checkpoints, or any label access for them. The design page names only this file's SHA-256. Do not give the path to a session that writes a consultation packet before the answers are back.

All numbers below are inferences. No placebo value, per-day seed difference or new score was looked at; the three formal seeds' per-day J tables were deliberately not opened, because the frozen design keeps placebo numbers sealed until the T3 terminal (design line 165).

## 1 Label-free stages

- P(both arms pass the label-free identity and numeric checks of P4 without a stop) = 0.85. The tools are checkpoint-generic and have run three times; the main risk is an engineering stop (disk, batch, environment), which is recoverable.
- P(M_Y exposure log, compared with its frozen manifest and the sequential order, shows any sample outside the manifest or a different order) = 0.03.

## 2 F3 (each arm on development matched)

- P(both arms pass F3) = 0.93. Basis: the three formal seeds passed; the arms train on about 75% of the samples (529,498 and 526,206 of 705,832); both references (CV, K=6) are weak baselines for a trained AutoBot.

## 3 T3 trigger (first pair, e(J), 26-day main domain)

- Reasoning: SE(e) = sqrt(s_X^2/16 + s_Y^2/10)/2. With equal day-level SD s of the paired J difference, SE = 0.2016 s. The studentized bootstrap quantile with 10 days is above 1.96 (assumed about 2.2). So w > Delta = 3.185 mm roughly when s > 7.2 mm. Two independently trained AutoBots differ per window by tens of mm in Top-1 ADE; with about 73 windows per day the day mean difference keeps a part of that plus day-specific model differences. My guess for s: 6 to 15 mm.
- P(w > Delta, the 20261008 pair is triggered) = 0.65.
- P(band unavailable for support or degeneracy) = 0.03.

## 4 Direction (only if the first pair stops at w <= Delta)

- P(band excludes 0 | w <= Delta) = 0.30. Basis: no strong prior that removing seven vehicle IDs and their dates moves native ADE on those days by more than a few mm, but the two blocks differ in composition, so a nonzero e of either sign is plausible.

## 5 Proposed positive control (if the user adopts it)

- P(the training-window memorisation contrast shows the arm that saw the block's training windows with lower J by more than Delta on those windows) = 0.80.
