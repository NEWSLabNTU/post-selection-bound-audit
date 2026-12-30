# P12 F0-29 PC integration plan, 29M
Taipei 2026-12-29 12:40. Only new synthetic inputs. Script verify29.py and driver f029.py will be pinned with this plan before invocation. No site, no real fit, no record import. Original sources stay unchanged. This plan precedes coding.

|Check|Expected and source|Single change to reject|
|---|---|---|
|Projection|ndp_m.project from artificial R9 blocks, distinct global trajectories and nonzero heading, original 29 columns, first replacement at physical row 32, empty menu on axis. Consume a DenseTNT synthetic projected cell separately under its own name only. No assertion about the DenseTNT reader.|Wrong view, axis pin, changed menu at one seed, wrong cell.|
|Worlds|Four worlds in worlds_i.ORDER, same anchor and target per key for three seeds via intake_h.shared. Simulate using first seed, original names and rounding. No target export.|Changed target or key in a packet.|
|Fold intake|Three seeds times five folds in order for each world. Check supplied full axis and held/train subsets, actual feature values and replacement positions, apply hard gate to synthetic scores. Inputs are synthetic calibrated packets with a zero teacher. They do not certify the T1 producer.|Alter one fold, physical position, feature, gate, or stream length.|
|Existing consumer|On a single NDPNet fold, run packet_j.fold_records with the unmodified student and weight routines, width 29+60+1. Held targets preserve object identity. A zero teacher gives zero student predictions.|A 36-column packet must fail before numerical work.|
|Administrative status|Use meter_h.Meter and supervise_p12_open projection/finish on a waited isolated child. A deliberate partial run with real exit zero must be incomplete. Missing T1 teacher is an explicit stop. No profile or formal completion claimed.|Missing T1 fitter or bad cell cannot start a complete run.|

Tests use pre-frozen files, preserve first output and return code. Each case prints observed and expected. No inferred real-input authority, sealed records or user research numbers.
