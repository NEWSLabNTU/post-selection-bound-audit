# Supplement 01 to CL286 amendment 04, revision 04: the link cases without elevation (to the executor session)

Written 2026-11-20 16:58 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `REPORT_CL286_AMENDMENT_04_REVISION_04.md` (SHA-256 `95a7af6c8d408020d3b8688af1675a67c500083215abe80fb2710f4ae18bf8ba`). It supplements `PROMPT_CL286_AMENDMENT_04_REVISION_04.md` (`9fac0222960aaf19049abe3d85e0680cde82f66f4bc629a121884b1143377f81`); every rule of that dispatch stays in force. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

You stopped correctly when `Path.symlink_to` raised WinError 1314. Do not request elevation and do not change any system setting. Continue as follows.

## What changes

1. **Link cases use directory junctions.** A junction is a reparse entry and can be created without elevation. Create each one with `_winapi.CreateJunction` or `cmd /c mklink /J`, inside `amendment04_work\revision04_fixture\` only. The three cases of item 4 become:
   - **Dangling entry at a root-file target.** In a disposable task, create a directory inside its `access_log_pending\`, create a junction to it at the path of `CODE_FREEZE_CL286_AMENDMENT_04.md`, then remove the directory so that the junction dangles. The installation program must reject it before any mutation, and nothing may appear in the pending directory.
   - **Junction at a supplied root.** One case for the task root and one for the release root.
   - **Junction at an ancestor of a supplied root.**
   For each case assert that the path guard reports a reparse entry, that the six targets, the history directory, the pending directory and the disposable log are byte-identical before and after, and record the exact error.
2. **Also try a symbolic link first, once per case.** If the machine allows it, run the same assertion with the symbolic link as well and report both. If it raises WinError 1314, record that fact in `results.json` for that case and go on with the junction; this is no longer a stop condition.
3. **Say in the report what this does and does not show.** The junction cases exercise the guard's non-following `lstat` test of the reparse attribute, including on an entry whose target does not exist. They do not reproduce the file-symlink counterexample of finding 24 byte for byte, because a junction is a directory entry. State this limit in one sentence.
4. **Then run everything that was left**: the release-root case, the conflicting verifier, the wrong pinned digest, and the main entry of `revision03_runtime_root.py` (attach and continue after the documented installation). All assertions of item 4 of the revision dispatch must appear in the final `results.json` with their results.

If a junction cannot be created either, stop and report.

## Unchanged

Only the two test files, files under `amendment04_revision04_checks\` and `amendment04_work\revision04_fixture\`, and the section "运行位置与安装" of the release procedure may change. If you change the procedure again, give its new SHA-256 and the diff against `bd4cb00c68a0db11c9e1e033f17f5bd53408d5730a819ab1a0c3b6c5215b9022`. The seven protected files keep their SHA-256. The real `access_log_pending\` stays empty and the formal log's SHA-256 stays `f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`. Keep the earlier attempts' evidence.

## Report

Overwrite nothing: write `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_AMENDMENT_04_REVISION_04_FINAL.md`, with the same five sections as the revision dispatch asks for, and print it in your reply with its SHA-256. Do not paste the full table of assertions in the reply; give the counts and every assertion that did not pass.
