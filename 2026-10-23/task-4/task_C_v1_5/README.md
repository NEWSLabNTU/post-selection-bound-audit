# Task C synchronous no-PID exit evidence v1.5

v1.5 preserves both v1.4 PID/start-ticks close behavior and v1.3 shared H5
reservation sizing. It adds a separate evidence mode:

`SYNCHRONOUS_CALLER_EXIT_NO_PID`

This mode is not enabled by a boolean. The scheduler reads and hashes the
manifest and all five referenced files itself. It accepts only the reviewed
controller and gate source hashes, parses the terminal failure record, verifies
both uncaught tracebacks and their exact token/output/source paths, and then
performs two complete same-user process scans and two absent-root observations.

The reviewed controller synchronously waits with `subprocess.run(check=True)`.
The only started child is the gate writer itself. Within that fixed gate source,
the failure occurs in `before_chunk()` before output-root creation, before
UniTraj processing, and before its later `git` subprocess. The synchronous
traceback therefore shows that the waited gate process returned; it is not
represented as a PID identity proof.

If either same-user scan is incomplete, permission-limited, or finds a command
line, cwd or open-file reference to the registered output root, closing is
rejected. All zero-write, event-history, task/path, artifact and two-observation
conditions from v1.4 remain unchanged.

No production or server operation was performed by Task C.
