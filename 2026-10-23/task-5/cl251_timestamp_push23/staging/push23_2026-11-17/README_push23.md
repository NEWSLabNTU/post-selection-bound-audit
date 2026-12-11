# Push 23 (2026-11-17, UTC+08:00): what these files are and when they were written relative to results

All times are local (UTC+08:00) on 2026-11-17. This push records specifications, task briefs and rulings. It contains no result tables and no data.

Timing relative to results, stated plainly:
- `cl236_*` drafts and rulings: written 00:16–00:36, before the policy-stage result (CL231) was viewed at about 09:22.
- `cl238_*`, `cl240_*`: written after the policy-stage result was viewed. The placebo-truth specification was written before the placebo-truth run.
- `cl243_*`, `cl244_*`, `cl245_*`, `cl247_*`: each specification, including its pre-written readings, was written before its own run; each was written after the results of the runs before it had been viewed. All of these runs have finished and their results had been viewed by the time of this push. This push therefore timestamps these files only as of the push time; their order relative to their own results rests on the local file records, not on this commit.
- `cl248_*`: specification v1.1 and amendment 01 were written before any ground-truth read of that task. Its ground-truth run started at 22:13 and had not finished, and none of its results had been viewed, at the time of this push.
- `cl250_*`: brief, supplement and ruling for building evaluation inputs and running forward passes of the WOMD-trained predictors without any use of future ground truth. At the time of this push no evaluation output of any WOMD-trained predictor exists and no future ground truth of the WOMD evaluation shards has been used.

`HASHES_OF_FILES_NOT_INCLUDED.txt` lists SHA-256 hashes of result reports and external-opinion packets that exist locally and are not included here.

The development-set analyses in `cl240`–`cl248` are diagnostic and post hoc with respect to the registered policy stage, whose registered result (positive control not met) stands as reported. The paper target was kept at a main-track venue against the pre-registered downgrade rule; this is recorded as a deviation in `cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0931_0933_venue_and_AB.md`.
