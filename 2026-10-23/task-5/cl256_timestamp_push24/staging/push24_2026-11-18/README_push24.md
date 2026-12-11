# Push 24 (2026-11-18, UTC+08:00): what these files are and when they were written relative to results

All times are local (UTC+08:00). This push records specifications, task briefs and one review dispatch. It contains no result tables and no data.

Timing relative to results, stated plainly:
- `cl253_*` (three pre-specified uses of the agent-swap forward passes, a gated one-forward-pass correction tested without fitting, placebo truth for the native-mode hindsight bound) and `cl254_*` (displacement distribution, model bias and an error table fitted on the training split): specifications v1.0 with their pre-written readings, and the task briefs, were written on 2026-11-18 between about 01:00 and 01:15. They were written after the results of the forward-information test (CL248), its post hoc supplement 02 and two external opinions on those results had been viewed. At the time of this push no code for either task exists, neither task has been sent to an executor, and no quantity defined in either specification has been computed.
- Both specifications are post hoc with respect to all earlier development-set results. Their readings are fixed here before their own results exist; any positive result is to be confirmed once on held-out data.
- `cl255_*`: the dispatch asking for a cross-family review of the two specifications against the scripts they bind. The review had not been run at the time of this push. If the review leads to changes, the revised specifications will be pushed before any ground-truth read of either task, and the changes will be listed.
- `cl248_forward_information/PROMPT_CL248_SUPPLEMENT_02_posthoc_pairs.md`: a post hoc supplement to CL248, written at about 00:15 on 2026-11-18 after the CL248 results had been viewed; its results have been viewed.
- `cl250_womd_eval_ledger_forward/PROMPT_CL250_SUPPLEMENT_02.md`: second supplement to the brief for label-free forward passes of the WOMD-trained predictors, written at about 23:35 on 2026-11-17. No future ground truth of the WOMD evaluation shards has been used.

`HASHES_OF_FILES_NOT_INCLUDED.txt` lists SHA-256 hashes of result reports, the external-opinion packet and the external responses that exist locally and are not included here.

One specification choice is recorded here because it departs from what was first proposed to the user: CL254 runs on the server that holds the training data, checkpoints and code actually used for training, not on a second server holding an unverified copy.
