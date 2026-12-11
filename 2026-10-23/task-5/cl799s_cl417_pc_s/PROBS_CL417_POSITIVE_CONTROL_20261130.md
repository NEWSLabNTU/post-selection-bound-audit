# Sealed probabilities: CL417 positive control on training windows (written 2026-11-30 12:05, before any training-window ledger or label exists)

Primary reading: e(J) on the arms' common valid training windows of blocks X (19 vehicle-days) and Y (20), D5 band as registered.

- P(band lower end > 0, release precondition met) = 0.93
- P(band contains 0, endpoint 0 included) = 0.05
- P(band upper end < 0, seen arm worse; points to a block-mapping or pairing error) = 0.02
- P(point e(J) >= 10 mm | precondition met) = 0.6
- P(training-window half-width w_train <= 3.1852250056378315 mm) = 0.55
- P(integrity stop before any number, e.g. coverage or identity mismatch on the first attempt) = 0.15

Basis: AutoBot at 100 epochs on ~0.53 M samples; in-sample Top-1 ADE is usually clearly below held-out error, and the block-balanced pairing removes day difficulty and the uniform model difference. The coverage figure reflects that a third of candidate training windows lack the ego as a prediction target (CL770 C), so the eligibility path is new.
