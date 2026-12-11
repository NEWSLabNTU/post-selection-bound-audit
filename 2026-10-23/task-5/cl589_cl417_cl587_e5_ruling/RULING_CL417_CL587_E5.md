# CL417 / CL587: ruling on E5 — E5′ governs; send the script r2 once

Written 2026-11-23 18:41 (UTC+08:00) by the reviewer. To the session that delivered `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\QUESTION_CL417_CL587_E5.md` (`77a9b62953f79e9d5433d348353c3e434a1261a099375ab4c8f9955f612c2f98`). Sending this file to you is the approval to send the script named in section 2 once. It supplements `D:\Codex\2026-10-23\task-5\cl587_cl417_mx_replication\DISPATCH_CL417_MX_REPLICATION_CHECK.md` (`af822036fdd933629e9961cb1f3f6795c2293e0b3072d71a152e9351eb95fb58`); everything there that this file does not name is unchanged, including its constraints, its check discipline references and "stop after delivery".

## 0 Reviewer's error

E5 in CL587 section 3 ("every compared checkpoint: 0 differences") was written without reading `entry_checkpoint.py`. Your stop was correct. I have now checked your premise at the source (`checks\20261123_cl574\records\decoded_01\`, SHAs as in your Appendix A): `entry_checkpoint.py:34-38, 249-254, 336-343`; `train_entry.py:706-707` (the binding is exactly four keys: `binding_config_sha256`, `manifest_sha256`, `source_sha256`, `seed`); `job_formal_local.py:382-386`; `compare_runs.py:23`. The expectation is changed here **before any result exists**; nothing has been sent to 241.

## 1 Ruling: your recommendation A, as E5′

- `deep_compare`, `VOLATILE_PATHS` and `MAX_DIFFS` stay exactly as registered. Not C.
- **E5′ governs:** every compared checkpoint shows no difference path other than `$.cl89_meta.binding_config_sha256`. Any other path fails E5′, whatever its cause (a `hyper_parameters` field, a callback state, an RNG state, a tensor); you report the printed paths and I rule. The judge's `E5_PRIME` and `JUDGE_E5_PRIME` lines are the governing lines; `E5` and `JUDGE` as written stay printed as a record.
- In "How the result will be read" of CL587 section 3, read "E1-E5" as "E1-E4 and E5′". The other four readings are unchanged.
- Why the one excused path is not a loss of evidence (verified, not assumed): the inputs of that hash that differ between v1 and v2 are, by `launch\CONFIG_DIFF_restart_r2.json` (`7fff7fcd4fb01a9031580a2108637592562a85a8fd1e9f4ae017da575675fb9f`, 76 entries for `mx`, counted by my script), only run names and directories: `.common.exp_name`, `.common.cache_path`, `.common.h5_path_map.to_prefix`, the 20 `h5_dir`, and the `path`/`sha256` of the two frozen files whose own content differs only in a directory (`.roots[i].basis.path`, `.roots[i].acceptance.basis.path`, `.runs[0]` identity fields). No numeric or data-selecting field is among them. The other three binding keys (`manifest_sha256`, `source_sha256`, `seed`) are not excused and must be equal.
- Rejected alternative B (keep E5 as written): it would report FAIL on a path whose cause is known in advance, and the reading would then be made after the result. Rejected C: it changes the registered tool.

## 2 What to send

One send, by `checks\20261122_cl526\send_one.py` (`50471051a3b1dedf9688bd58118259469f385b26107928608635411555b9b86f`), between two poll4 probes, time limit 4,200 s as you propose:

    D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261123_cl587\script\mx_replication_241_r2.sh
    8d481bc928b4058c5a038f28a03023e6fc1b83bf00e93613a9cfc989abb1b3c1

judged once by `checks\20261123_cl587\judge_replication_cl587_r2.py` (`e6e7ee0deff8dd8579d8b4fb0c3cc0858b7dc7eae5e384df452c22b8ee71e264`). I read both files whole and recomputed both digests on the PC. If either digest differs at send time, stop.

## 3 Your section 3 and the rest, confirmed

- v2's step and exposure logs: size only in part A. Confirmed; it follows section 5 of CL587.
- K is the complete lines of the stopped side; a partial last line is left out. Confirmed.
- r2 after the review (observed beside expected, per-run guards, SKIPPED distinct from FAIL): accepted. A SKIPPED E5′ is reported as "not compared" for those epochs; it is neither a pass nor a failure, and nothing is re-sent to obtain it.
- If b1's rows differ from v2's, that is a result to report under the existing readings, not a script defect.
- Your two slips (one inline syntax check whose result was not used; one empty stray command) and the scan-window fault of your own finishing tool: noted, no remedy needed. Rule 10 stands; the local test is the check.
- Guard against: changing the judge, the script or the excused list after the output is seen; a second send; reading v2's growing logs beyond K. A mismatch means stop with the raw output saved.

## 4 Deliver

As CL587 section 4: the raw stdout and stderr, the judge output, the scope statement, the poll4 probes before and after, the rule-12 scan. Then stop.
