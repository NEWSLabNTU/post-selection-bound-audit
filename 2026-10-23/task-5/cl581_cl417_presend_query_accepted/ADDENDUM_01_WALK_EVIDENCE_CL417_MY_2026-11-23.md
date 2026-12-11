# Addendum 01 to the CL417 M_Y pre-launch files (corrections; the two files are not edited)

Clock read before writing: 2026-11-23 14:15 (UTC+08:00). Reviewer.

Corrects, without replacing:

```text
D:\Codex\2026-10-23\task-5\cl574_cl417_my_prelaunch\WALK_CL417_MY_2026-11-23.md
2bf36c61f9327ae7e932386ff9a38ddad440d7fbcf3f714f82aec3f61d0d5d38
D:\Codex\2026-10-23\task-5\cl574_cl417_my_prelaunch\EVIDENCE_CL417_MY_2026-11-23.md
c41155a2b88cba6f318dd6ca363f520ad4cf325e9586905a7b7a333d7c8f4b20
```

Source of the corrections: section 6 of `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\REPORT_CL417_CL574_PRESEND_QUERY.md` (`6326316d989a3266f12bae37d4b76aa8e531fed30330e11639d5450789f47a94`). I read all 52 lines of `checks\20261123_cl574\records\walk_rows_01\output.txt`, which prints every cited line beside the text expected there (15 of 15). For P2 and P8 I also printed the lines myself (`job_formal_local.py` a85d4d20…: 47, 299, 316-317; `watch_241_v4.py`: 311-316, 328-329, 344-349). All fifteen are adopted. **These were my errors**: rows written from a partial reading of `job_formal_local.py` and of the watcher's tail.

## Rows as they should read

| File, row | Corrected statement | What it changes for the launch |
|---|---|---|
| WALK 13 (P2) | At the job's card gate only `free_short_wait` waits (up to 86,400 s). `query_unknown`, `card_mismatch`, `mps`, `compute_mode`, `own_process`, `owner_unknown` end the job `stopped_card` at once (`job:47, 299, 316-317`) | A stop here is before M_Y's first step, but the arm cannot be started again by this package (`install:15`). The same gate code runs minutes earlier in smoke b2 and b3 on the same card; a stop there holds before the arm start. Not exercised: a card state that changes between the smoke and the arm start |
| WALK 10, 5 (P1) | A SHA mismatch in step 6b stops at `start:154`, before `mkdir` at `:155`; no `my_r2/prestart` is left | Record only |
| WALK 5a (P3) | After a finished run, `card_mismatch` and the run's own leftovers also give `stopped_card` (`job:945, 965-966`) | Same consequence as already written: M_X then is not `completed_finished` and M_Y is held |
| WALK 5 (P4) | `watch:328` runs before the `try` at `:329`; only `Exception` is caught (`:344`) | A failure of the start log line, or a non-`Exception` exit, ends the watcher without a hold record. poll4 then shows `watch=gone` |
| WALK 6, 8 (P5) | `nvidia-smi` in the watcher has a 60 s limit (`watch:60`) and the card wait runs after the gate's `try` (`watch:349`): a time-out or an unparsable row ends the watcher with no hold | Same visible state: `watch=gone`, M_Y not started, nothing spent. Covered by rule B of the ruling (report; no restart without a ruling) |
| WALK 12 (P8) | `launched` is saved after 120 s if no terminal record exists (`watch:311-316`); the watcher does not look at whether the job lives | `launched` is not evidence that M_Y runs. The post-start check and poll4's `my_job` field are |
| WALK 7 (P6) | b2 and b3 are v3's scripts copied unchanged (`install:26`); only the arm script has step 6b and the three-line record (`install:448`) | The smoke exercises the job, the gate and the entry, not the probe or the rebuild. The probe ran for real on 241 in the query of 13:59; the rebuild's first run in this position is the arm start itself, before the spend |
| WALK 1 (P7) | `test_pinned.py` replaces `subprocess.run` in-process (`:8`); the ssh argv, the time-out branch and the folder collision of the pinned wrapper are not exercised | "Not exercised" for those three. They are byte-identical to `ssh_log.py`'s lines except `stdin=None` written out (executor's line diff, report section 5; 45 identical lines, 8 changed blocks) |
| WALK 4 (P15) | M_X v2 was sent 11-21 22:03:52 | Wording |
| EVIDENCE 12 (P9) | `launched` comes at least about 130 s after the job starts (`start:7705` sleeps 10 s) | Timing of the post-start check |
| EVIDENCE 2 (P10) | Inherited `ATEN_CPU_CAPABILITY` and `MKL_CBWR` are recorded (`start:158`), not judged; the probe and the job run under `env -u` (`start:161, 7704`) | The query of 13:59 shows neither is set in the sending route's shell or in M_X's job |
| EVIDENCE 11 (P11) | The collector's `.pyc` list (`collect_poststart_my.sh:224`) holds two `cpython-39` files that a 3.10 entry never loads; D11 is a record of those 16 files, not a test of "the bytecode the entry loads" | Status of row 11 becomes: "recorded, not evidence of loaded bytecode". See the ruling, item 6 |
| EVIDENCE 9 (P12) | `compute_apps` and `mps` in line 1 of `start_gpu.txt` count all cards (`start:22-23`) | Reading of that line |
| EVIDENCE 10 (P13) | Part of the input check is printed (`start:78, 129`) and kept in `start_<run>.out` (`watch:107`) | One more kept record |
| EVIDENCE 1 (P14) | The flow is set at `train_entry.py:931` | Line number |

## Row 6 of EVIDENCE (M_X's environment), now filled

Captured at 13:59:38 by the query (`checks\20261123_cl574\records\send_01\query.stdout.txt`, `ca1880a69ecd796541b008a6aa2020329a6edf58275faa3b7caa2ec9e4396525`). My own script over its `C_VAR` lines: job 3011940 has 28 names, the query shell 25; the job has `OLDPWD`, `SHLVL`, `_` in addition; values differ only for `LC_ALL` (job `C`, shell `en_US.UTF-8`) and four session-specific hashed names (`PWD`, `SSH_CLIENT`, `SSH_CONNECTION`, `XDG_SESSION_ID`). Neither the job nor the shell carries any name containing OMP, MKL, BLAS, NUMEXPR, CUDA, PYTHON, LD_, TORCH, KMP, ATEN, NVIDIA, TMP, TEMP, MALLOC, GOMP, CONDA or VIRTUAL. The entry 3012027 adds `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `CUDA_DEVICE_ORDER=PCI_BUS_ID`, `CUDA_VISIBLE_DEVICES=1`, `PYTHONHASHSEED=20261007`, `PYTHONPATH` (two repo paths) and `CL94_LAUNCH_RECORD`; the worker equals the entry. Status: captured.

Still a proxy (unchanged): the installer's own session is expected to have the query shell's environment because it uses the same route; it is not read.

## The remaining fifteen points of the executor's list

Line-number slips and wording (`records\walk_check_02\summary.txt`). Not read by me line by line; none is said to touch a release byte or the order of the release.
