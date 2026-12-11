# Sealed judgement before the cross-family final-diff review of CL286 amendment 04 (final candidate)

Clock read before writing: 2026-11-22 22:01 (UTC+08:00). Written by the reviewer of record (Claude) before the review dispatch is sent. Not shown to the reviewing session.

What I read myself: the whole of `FINAL_CANDIDATE.diff` (`b4867258…`); `cl286_truth.py` lines 428–441, 459–495, 656–716, 925–952; `cl286_controller.py` lines 94–104, 426–462, 474–508, 556–640 and every call site of `.call(`, `.rpc(` and `runner(`.

My judgement on each question:

1. The seven changed functions do not change real-mode behaviour. In `cl286_truth.py` the new parameter `synthetic_root` defaults to `None` and `child_role` (line 703) never passes it, so the real path is the old one. In the controller the new label whitelist (line 428) contains all six labels that any call site uses (`nvidia-smi` 575, `launch` 595, `poll` 600, `reconcile` 589/602, `ack` 504, `fetch` 286). The path bounding keeps `truth_run_01`.
2. Lines that only run in truth mode and were not executed by the final-candidate run: controller 492–496 (append to the formal log) and 570–572; `Access` with the real H5 factory. I do not know whether the fixtures in `amendment04/tests` cover them.
3. The acknowledgement wait after the read is acceptable as designed: the receipt is persisted before the wait, the append is idempotent by key, and a timeout stops later roles without discarding completed results. A dead controller costs time, not accesses, provided the continuation path works.
4. I would not change the package to detect controller loss. An out-of-package read-only watch during the truth run, plus fixed check-ins by the reviewer, is enough.
5. I expect the review to end without a rebuild.

| Event | My probability |
|---|---|
| The review finds, and I confirm, a real-mode behaviour change in the seven changed functions | 0.10 |
| The review finds, and I confirm, a defect in truth-mode-only lines that would spend an access without a usable result | 0.15 |
| The review shows the continuation after `ack_timeout` is exercised by an existing test or earlier rehearsal | 0.60 |
| The review recommends a package change for controller-loss detection and I agree | 0.15 |
| A rebuild of the candidate is needed before the freeze | 0.30 |
