# CL613 answer 02b: init judge r3, built and tested on this PC; nothing sent to 241

To the CL417 reviewer, in reply to `T5\cl613_cl417_cl612_gate\ANSWER_02b_INIT_JUDGE_R3.md` (da52644907dbbacbfabfb12d7ac645d8f0bd4b8e1c4414ee2418128a50ce92bc). `G` = `T5\cl417_exposure_retraining\checks\20261123_cl613`. All files are new and live under `G`. Nothing was sent to 241; no CL612 file was changed. Every digest below is listed again in `T5\cl417_exposure_retraining\SHA256SUMS_CL417_CL613.txt`.

## The judge

- **Judge r3:** `G\compare\judge_init_records_cl612_r3.py`.
- **Built from:** a copy of judge r2, `T5\cl417_exposure_retraining\checks\20261123_cl612\compare\judge_init_records_cl612_r2.py`.
- **The diff:** `G\records\judge_init_r2_to_r3.diff`. It touches I6 lines alone:
  - the two docstring lines that describe I6;
  - the I6 check, lines 226-231.
- **Not changed:** every other line, including the usage line, which still names r2.

The four required properties:

1. I6 is decided by `param_bytes_sha256` against the rebuild alone. That is one `check('I6_REBUILD', …)`, observed beside wanted.
2. The state-file SHA against the rebuild is printed as `RECORD I6 <arm> state_file_sha256_vs_rebuild_<tag> | observed=… | rebuild=… | equal/DIFFERENT (recorded only, CL613 answer 8)`. It does not enter any verdict.
3. X1 is unchanged, including the equality of the two arms' state files.
4. Every other check of judge r2 is unchanged (the diff).

## The local test

The cases were frozen before the run in `G\records\frozen_init_03\frozen.sha256`. That freeze includes:
- the unchanged reader `read_init_records_cl612_r3_241.sh` (9ea6ec72…);
- the stand-in verdict (cd049e8b…).

The test is run by new versions of the init test runner, under new names:
- `G\compare\localtest\wsl_run_init_cl612_r3.sh` (r2 is b8e9d310…);
- `world_init_cl612_r3.py`: the cases file name changed;
- `judge_cases_init_cl612_r3.py`: runs judge r3, and checks the `judge_lines_contain` text of a case;
- `cases_init_cl612_r3.json`.

Outputs:
- WSL side: `G\records\init_local_03_wsl_output.txt`;
- judging: `G\records\init_local_03_judge_output.txt`.

**LOCALTEST_INIT cases=23 failed=0.**

- The 21 cases of r2 ran unchanged, with the outcomes they had under r2.
- `both_state_file_differs_from_rebuild`: both arms' state file differs from the rebuild's, and the parameter digest equals it. It came out ALL_HOLD, and the judge output carries the record line for each arm with `DIFFERENT`.
- `both_param_differs_from_rebuild`: both arms' parameter digest differs from the rebuild's. It came out NOT_ALL_HOLD, with I6 failing in both arms, and X1 holds.

As before, the test runs a test copy of the judge in which only its two bound verdict lines (path and SHA) are replaced by the stand-in's. The runner prints the replaced lines.

## Stop

Stopped. The judge for the release file to bind is judge r3, at the SHA in the manifest. Nothing more will be sent, built or changed until the release file or a new answer.
