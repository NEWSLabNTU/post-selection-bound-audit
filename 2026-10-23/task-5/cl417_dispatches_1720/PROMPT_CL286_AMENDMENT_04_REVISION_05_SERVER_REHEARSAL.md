# CL286 amendment 04, revision 05: close the installer work and rehearse the candidate on 241 (to the executor session)

Written 2026-11-20 17:20 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `REPORT_CL286_AMENDMENT_04_REVISION_04.md` (SHA-256 `95a7af6c8d408020d3b8688af1675a67c500083215abe80fb2710f4ae18bf8ba`). Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The lead has pointed out that this line has been tested on the desktop only, with a stand-in for SSH and a fake `/proc`, while half of the code runs on 241. That stops now. The desktop installer is closed with what is already done; the candidate is then rehearsed on 241 through real SSH before anything is frozen. Nothing in this task is the official preflight, nothing is frozen, built as a release or installed at the production path, and no truth is read.

**Where the code runs and where it is tested.** The controller, the access log and the pending records run on this Windows desktop: tested here. The worker, the detached transport, the receipts and the process-ownership checks run on 241: tested on 241, started from this desktop over real SSH.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs.

- `cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04.md` — `bd4cb00c68a0db11c9e1e033f17f5bd53408d5730a819ab1a0c3b6c5215b9022`
- `cl286_noise_controls_execution\amendment04\cl286_controller.py` — `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c`
- `…\cl286_truth.py` — `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b`
- `…\cl286_preflight.py` — `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae`
- `…\cl286_runtime.py` — `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f`
- `…\config.json` — `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03`
- The confirmation `cl412_gate_heldout_v0_7_cl286_revision03\CONFIRMATION_CL286_AMENDMENT_04_REVISION_03.md` — `bd253e82febce8141b5c11f2958d892df3a55c1698a7759bd3d8bea4f23e6eca`

The supplement that asked for junction tests was never sent and is void.

## Part 1 — close the installer (desktop, short)

1. Remove the three link cases from `revision04_install.py` and record in the results that they were not run and why (creating a symbolic link needs elevation on this machine). Do not replace them with junctions. The path guard of finding 24 stays in the installation program as written; the reviewing session will confirm it by reading.
2. Run what was left after the stop and needs no privilege: the conflicting verifier, the wrong pinned digest, and the main entry of `revision03_runtime_root.py` (attach and continue after the documented installation). Run nothing else on the desktop.
3. Add two operator rules to the section "运行位置与安装" and change nothing else in the procedure: (a) the installation is done once, before the official preflight, when no remote run of this task exists; a re-installation while a detached remote run is waiting is not allowed without a new dispatch; (b) before installing, the operator lists the six targets and confirms that none is a link or junction (`dir /AL` on the task root shows none), and records the listing.

## Part 2 — rehearsal of the candidate on 241

**Server rules, unchanged:** `nvidia-smi` first; never kill or modify another user's process, never touch `nvidia-cuda-mps-server`; no `sudo`; no driver or system CUDA changes; no large dataset copied to `/home`; delete nothing on the server that this task did not create; key-based SSH with `-o BatchMode=yes`; no input to an existing terminal; after three failed VPN connections at most one attempt per hour; if a data path, a dependency version or the logic is uncertain, stop and report. CL308 is running on 241 and has priority on the GPUs: run at `nice 19` with idle I/O class; if a step of the rehearsal needs a GPU, use a card CL308 is not using with at least 8 GiB free, otherwise wait and report.

**Layout.** Everything is disposable and separate from production:
- a local task root `amendment04_work\rehearsal241_01\site\cl286_noise_controls_execution\` holding a copy of the candidate package with a synthetic freeze and manifest identity, as your fixtures already build them. The controller run from there derives its pending directory and its access log inside `rehearsal241_01\site\`, so the formal log and the real `access_log_pending\` are never addressed. Confirm this from the derived paths before the first run and record them;
- a remote directory created by this task, `/home/thsxw/cl131/cl286_rehearsal241_01/`, set as the work directory in the rehearsal copy of the configuration only. The production `config.json` is not changed. If the controller cannot be pointed at this directory without changing production code, stop and report.

**What to run**, each through the command forms of the release procedure with the rehearsal identities:
1. The preflight a–j once, uninterrupted, as the baseline. Record each step's status, duration and evidence digest.
2. A second preflight in which the desktop side is cut during step a, after at least five minutes: terminate your own local controller process and its SSH child (only processes you started, by recorded PID). Confirm on 241 that the detached run continues. Reconnect with the documented `--attach` command for that run ID. Require: no restart of the remote work, every receipt journaled and acknowledged once, the run completing a–j.
3. The same cut during step h (the synthetic rehearsal), then `--attach`; and, on a run whose state permits it under the code's own rules, the documented `--continue` command. Record what each does.
4. During runs 2 and 3, record what the process-ownership functions report on the real `/proc` (session, start time, owner token, any process whose metadata cannot be read) and whether any other user's process on 241 changes the outcome. Do not change the code to make this pass.
5. Before and after the whole rehearsal: the SHA-256 of the formal access log (must stay `f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`), the emptiness of the real `access_log_pending\`, and that the truth sentinel was never invoked.

**If something fails.** A defect in a test fixture you may fix and rerun. A defect in production code (the four `.py` files or `config.json`) you do not fix: stop the affected run, keep the evidence, and report the exact failure with the smallest change you would propose. Continue with the remaining runs if they are independent.

Leave the remote rehearsal directory in place; delete nothing there.

## Report

Write `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_AMENDMENT_04_REVISION_05.md` and print in your reply its SHA-256, the conclusion first, then:

1. Part 1: the results of the remaining desktop cases; the two added rules with the procedure's new SHA-256 and the diff against `bd4cb00c…`.
2. Part 2: the derived local and remote paths; for each of the runs 1–3 the per-step table, what was cut and when, what `--attach` and `--continue` did, and every difference from what the desktop tests had shown; the process-ownership readings; durations and GPU use.
3. Every production-code defect found, with evidence and proposed smallest change.
4. The item-5 checks.
5. Anything you could not establish.

Give counts and failures in the reply; do not paste full assertion tables.
