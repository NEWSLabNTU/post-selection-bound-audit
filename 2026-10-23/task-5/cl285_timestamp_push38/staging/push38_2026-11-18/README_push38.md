# Push 38 (2026-11-18, UTC+08:00): noise-controls registration v1.0, frozen

All times are local (UTC+08:00) on 2026-11-18.

- `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` (sha256 b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79) is the frozen registration of three control experiments on the three nuPlan main models: a search-count-matched single-object jitter control (N1), the same with all surrounding objects shifted in every draw (N1b), and a test-retest control (N2). It fixes definitions, random streams, the predictions of three parties and the reading rules.
- It differs from draft v0.4 (push 36) in three passages of wording only: the title and freeze paragraph, a source note replacing a "to be checked" marker, and a cost estimate that now counts N1b. The freeze paragraph lists them.
- The user's ruling of 13:52 and the review history are in `RULINGS_2026-11-18_1352_noise_controls_freeze.md`.
- At the time of this push none of the three experiments has been run on the main models and no code for them exists.
- Correction of times: in the drafts v0.3 and v0.4, in the CL279 specification v1.1 and in the README files of pushes 34 and 36 the reviewer wrote clock times (13:3x, 14:1x, 14:2x) that were estimates made without checking the clock and are about half an hour too late. The commit times of the pushes are authoritative. The pushed files are left as they are.
