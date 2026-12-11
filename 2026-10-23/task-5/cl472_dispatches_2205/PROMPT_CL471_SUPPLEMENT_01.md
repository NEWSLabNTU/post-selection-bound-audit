# CL471 supplement 01 — cap automatic restarts

Written 2026-11-21 22:05 (UTC+08:00). For the session that wrote `cl471_wayformer_training\PROGRESS_CL471.md` (`bcf5e5bf…`). No workflow skill, no sub-agents. Everything else in CL471 stays as it is.

`formal_daemon.py` restarts a seed from step 0 whenever its run ends without `finished`, with no limit. A cause that repeats (out of memory, a data error, a full disk) would then loop all night and burn the time silently.

Change: if the same seed is interrupted **twice within 6 hours**, do not restart it again. Write `ALERT_<seed>.txt` next to the runs with the two end times and results, leave the other seed running, and let the local watcher wake this session so it can report. Everything about the first restart stays as now (new run identity, old root marked unused).

Apply it to the running daemon in whatever way keeps the data pipeline and the launch conditions untouched (for example restart only the launch daemon, after checking no training has started). Record the new daemon SHA in `PROGRESS_CL471.md`.
