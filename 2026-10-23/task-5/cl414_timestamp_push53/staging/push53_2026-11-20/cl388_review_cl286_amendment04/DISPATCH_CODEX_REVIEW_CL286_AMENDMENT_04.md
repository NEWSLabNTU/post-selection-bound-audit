# Dispatch: diff review of CL286 amendment 04 before freeze (Codex, fresh session)

Written 2026-11-20 10:34 (UTC+08:00) by the reviewer.

Open a fresh Codex session. It must not have drafted, reviewed or executed any CL286 document or code, and must not have answered a consultation round of this project. Paste only the text below the line.

---

You are asked for one review of a code change before it is frozen and deployed. You write one review file only. Do not edit any other file, run the package or its tests, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Why this review

CL286 runs 15 accesses to development truth on a remote server (called 241), driven from a Windows desktop: roles A1–A3, B1–B6 and C1–C6. Each role may open the truth file once. An access that is not logged, or a role that opens twice, cannot be undone.

Until amendment 03 the remote program ran as the foreground command of one SSH session, and receipts and acknowledgements travelled over that session. A network drop of about three minutes killed the run, and nothing could be resumed.

Amendment 04 changes the transport:
- the remote program detaches from SSH;
- receipts and acknowledgements become files;
- the desktop polls over short connections;
- `--attach` reconnects to a live run;
- `--continue` resumes a run whose process has gone.

It also changes one pre-flight check (T7 below). Nothing else may change.

The executor's tests passed with synthetic data and a stub SSH. No real run on 241 has used the new transport.

Your job:
- check that the diff does only what was ordered;
- find any path that could open a role twice, leave an access unlogged or logged twice, let the desktop log and the remote journal diverge, or block the run for no reason;
- for each such path, say how it can be checked beforehand without reading truth.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 below first; stop if one differs.
- You may read any `.md`, `.txt`, `.json`, `.py` or `.patch` file in that folder. You may hash and diff files. Do not execute the package or the test suite.
- Do not open:
  - per-window or per-action result files, ledgers, prediction shards or scored tables;
  - `results\` folders beyond `SUMMARY*` aggregates;
  - any H5 or truth file.
- Never read, list or search for WOMD evaluation labels.
- Read the code yourself. The executor's report tells you where to look; it is not evidence.

## Inputs

What was ordered:
- `cl377_cl286_amendment04\PROMPT_CL286_AMENDMENT_04_DISPATCH.md` — `25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798` (T1–T8, the scope, and the 12 tests)
- `cl377_cl286_amendment04\SUPPLEMENT_01_AMENDMENT_04_TEST_CONFLICTS.md` — `fc66c0637307050b4793a1a61c93670fdac3f0287d8c08adf684550cb312dc35` (which inherited assertions may change)
- `cl376_check_cl286_truth_transport\CHECK_CL286_TRUTH_STAGE_TRANSPORT.md` — `417f8395574206a7ecedd95df8f8791cd4656106d39c2def44999aca8424bc4a`
- `cl286_noise_controls_execution\SPEC_CL286_v0_3.md` — `4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7`
- `cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_03.md` — `a1b4f6f317690f84ae5310a38ba6941259b4c730e8e7fe93c6dc1a6219aa8843`

What was delivered, in `cl286_noise_controls_execution\`:
- `REPORT_CL286_AMENDMENT_04_PRE_REVIEW.md` — `a2ad5c553c5f05e800cb24539bf4761aa3a730bc8c712e0322137c0798f9f4a1`
- `amendment04_checks\SOURCE_DIFF.patch` — `864e73b112963763551cc83e17ed07c8ab9edad8f1184ac3c03febc031c49991`
- `amendment04_checks\FUNCTION_SCOPE04.json` — `4a2927ce3dac81760544dfeb275ba8c86fc29ce7497e8ac35666324707c20d5d`
- `amendment04_checks\ACCEPTANCE.json` — `30a600a0f4a600c5d4a6eded8d629e7e4d7b30a4373425403ca1b0646795a109`
- `amendment04_checks\INHERITED_1270.json` — `90bb047fd83e5eb30469ae181839dbaf37e41d7c741f5fa60f08c69394ef5b8d`
- `amendment04_checks\COVERAGE.md` — `2fb11fb9c33d7ffe9988da7a32f838ce0ce759f4f9576d78fd90522457851a9b`
- the other files listed in the report's "交付与身份" section, each with its SHA there.

The code. The old package is `amendment03\`, the new one `amendment04\`. Changed files in `amendment04\`:
- `cl286_controller.py` — `98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30`
- `cl286_truth.py` — `b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec`
- `cl286_preflight.py` — `2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727`
- `cl286_runtime.py` — `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f`
- `config.json` — `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03`

The reviewer found these byte-identical between the two packages: `cl286_analysis.py`, `cl286_roles.py`, `cl286_constructed.py`, `manifest.json`, `vendor\` and `authority\`. Confirm this yourself.

## What to check

1. **Scope.**
   - Hash every function of the four changed `.py` files in both packages yourself. Confirm that only the functions the report lists as "允许" differ, and that each of those is within the scope section of the dispatch.
   - Inside `run_role` and `run_truth_stage`, confirm that the numerical computation, the access and the close are unchanged, line by line.
   - `config.json`: only the `transport` block and the two appended authorities may differ.
   - `manifest.json` is unchanged from amendment 03, so it does not certify the new sources. The executor also removed `tests\prepare_release.py`, `tests\release.py` and `tests\release03.py`, and says the manifest, tar, freeze record and v3 bindings will be generated outside the package after this review. Say whether anything still imports the removed files. Say what must be fixed in writing, before freeze, about how that release material is generated and checked.
2. **T1–T8, one by one.** For each item of the dispatch, state: implemented as ordered; implemented differently (and whether the difference is safe); or missing. Give `file:line`.
3. **Walk the truth stage step by step.** Take one role from start to finish and list every durable write in order: the open marker, the actual receipt, the continuation payload, the journal receipt, the acknowledgement, the desktop log entry, and anything else. Then, for a crash of the remote process, a crash of the desktop controller and a network drop between each pair of consecutive writes, state:
   - what is on disk at each end;
   - what `--attach` does and what `--continue` does;
   - whether any role can open a second time;
   - whether the access can end up unlogged, or logged twice, on the desktop;
   - whether the run can continue, or stops for good.

   Give this as a table. Do the same, more briefly, for the pre-flight items a–j.
4. **The continuation payload, `<role>.result.json`** (`cl286_truth.py`, `persist_role_result` and `recover_role_result`). This file is new and was not in the dispatch; the executor added it so that a completed role need not be reopened.
   - Is its content exactly what the role returned to the parent in memory under amendment 03, with nothing added?
   - It holds per-window scalars derived from truth. The specification allows per-window and per-action ADE scalars on 241, forbids truth coordinates, per-frame error vectors and small-cell quantiles in any file, and keeps per-window tables off the desktop (lines 143 and 233). It also says the WORK directory holds only code, frozen configuration, bindings and minimal run logs (lines 122 and 216), and the run directory is under WORK. Say whether each field is within the allowed class, and whether placing the file in the run directory conflicts with lines 122 and 216. If it does, give the smallest change.
   - Confirm that no code path copies this file, or any per-window value from it, to the desktop: check every file the controller reads or fetches, and every field of the receipts and journal entries.
5. **T7, `training_epoch_check`** (`cl286_preflight.py:310–357`).
   - `training_process_present` tests only whether PID 588710 exists. If that PID is later reused by another process, the training is never treated as finished, and the check pauses for ever. This is the same kind of block T7 was written to remove. Say whether this is real, and give the smallest fix that stays inside T7 (for example, compare the process identity instead of the bare PID).
   - State what the check does in each of these cases, and whether that is the right behaviour: end record present and PID gone; end record absent and PID gone (training crashed); end record present and PID still present; the timing log's tail holds no row.
6. **No signal to any other process.** The remote server is shared. The code must never signal, stop or alter a process that this task did not start, in particular the training process and `nvidia-cuda-mps-server`. Check every `kill`, `killpg`, `terminate` and `signal` call in the four changed files, including `os.killpg(…, 0)` at `cl286_truth.py:116`. Say what happens if the recorded process-group number has been reused by someone else's process.
7. **Atomicity and concurrency.**
   - `atomic_bytes` and `atomic_record`: temporary file, flush, fsync, rename, and directory fsync.
   - The heartbeat thread against the main thread.
   - The run-directory lock: what it is, whether it is released on a crash, and what a stale lock does.
   - On the desktop: the idempotent log append, and a crash between committing a log entry and writing the acknowledgement.
8. **Long outages.** The controller retries without limit; the remote waits at most 24 hours for an acknowledgement and then writes a stop report. Trace the case where the desktop is offline for longer than that after a role has completed. Is the completed access logged before anything else happens on the next `--attach` or `--continue`? Can the run be resumed, and under what approval?
9. **SSH use.** Each short connection: its options, its timeout, what it reads and what it writes. Confirm the remote never reads standard input, and that a connection which fails half-way cannot leave a partly written acknowledgement.
10. **Tests.**
    - For each of the 12 tests in the dispatch, say whether the cited scenario really exercises it, and through which code path. A test that replaces the code under test with a stub does not count.
    - The full-scale rehearsal lists C1 and CL168 as "stopped" before writing. Confirm from the code that this is the same behaviour as the amendment-03 rehearsal, and not something the new transport introduced.
    - Check the inherited-assertion mapping: each of the 1,270 prior assertions maps once, and every changed expectation is in one of the two classes that supplement 01 allows. List any that is not.
11. **What can be checked before truth.** List the checks that could still be run without reading truth, on the real server, before the truth stage is dispatched.

## Output

Write `D:\Codex\2026-10-23\task-5\cl388_review_cl286_amendment04\REVIEW_CODEX_CL286_AMENDMENT_04.md`, then print it in your reply with its SHA-256.

1. Numbered findings. Each has:
   - severity:
     - MUST: could open a role twice, lose or duplicate a log entry, break a rule of the specification, exceed the ordered scope, or block the run;
     - SHOULD;
     - NOTE;
   - `file:line`;
   - the evidence;
   - the smallest fix.
2. The step table of item 3.
3. One line per T1–T8.
4. What you did not check, and why.
5. A last line: "Freeze may proceed" or "Freeze must wait: N MUST".

No praise, no summary of the project, no redesign beyond the smallest fix.
