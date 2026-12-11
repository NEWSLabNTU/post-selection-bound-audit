# Push 43 (2026-11-18, UTC+08:00): supplement 01 to the CL286 execution specification v0.3

All times are local (UTC+08:00) on 2026-11-18.

- `cl286_noise_controls_execution/SUPPLEMENT_01_SPEC_CL286_v0_3.md` (19:57) moves the outputs of the noise-control runs to another disk of the same server and stops keeping the zero-amplitude outputs of two pre-truth gates after they have been compared. The reason is disk space. It changes no definition, amplitude, random stream, threshold, reading, check or number of label reads. The user's ruling of 19:56 is quoted in it.
- `PROMPT_CL286_DISPATCH_STAGE_B.md` authorises the GPU stage up to the sealing of the predictions and the code freeze; it does not authorise any label read.
- The first stage (code, synthetic tests, five gates that need no forward pass) was run between push 42 and this push; all five gates passed. Its records are listed by hash. No label has been read; no positive-amplitude forward pass has been run.
