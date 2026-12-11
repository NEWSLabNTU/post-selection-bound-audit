# Push 32 (2026-11-18, UTC+08:00): specification v1.0 of CL268 and the ruling of 12:02

All times are local (UTC+08:00) on 2026-11-18.

- `cl265_womd_addendum04/RULINGS_2026-11-18_1202_baseline_and_sealing.md`: the user agreed that the baseline of the selection endpoint on WOMD is the correction fitted on the other evaluation folds, and that training-side error and displacement numbers stay sealed until addendum 04 is frozen.
- `cl268_womd_training_ego_bias/`: specification and task brief, written at about 12:15, for computing per-record errors of the three WOMD models on ego-centred training records. The task defines no bias table and reports no error or displacement number; those are stored on the server and opened only after the addendum is frozen. It reads no evaluation data.
- At the time of this push the specification has not been reviewed or sent to an executor, no code for it exists, and no forward pass on WOMD training records has been made. WOMD evaluation truth has been read 0 times. The reviewer has not received or seen any result of CL259.
