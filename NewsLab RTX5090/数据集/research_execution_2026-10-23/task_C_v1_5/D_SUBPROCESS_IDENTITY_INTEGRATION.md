# Future D controller subprocess identity recording

The current child launch belongs to D's private controller, not Task C's thin
batch registry. Future launch code should replace `subprocess.run` with
`subprocess.Popen`, immediately read `/proc/<pid>/stat` field 22, atomically
and durably record PID, start ticks, task ID, reservation token, output root and
argv hash, then call `wait()` and atomically record the exit status.

Minimal ordering:

```python
proc = subprocess.Popen(argv, ...)
start_ticks = read_proc_stat_field_22(proc.pid)  # fail before proceeding if unavailable
atomic_fsync_json(launch_record, {
    "pid": proc.pid,
    "start_ticks": start_ticks,
    "task_id": task_id,
    "reservation_token": token,
    "output_root": str(output_root),
    "argv_sha256": argv_sha256,
})
return_code = proc.wait()
atomic_fsync_json(exit_record, {"pid": proc.pid, "start_ticks": start_ticks,
                                "return_code": return_code})
if return_code:
    raise subprocess.CalledProcessError(return_code, argv)
```

This records future identities without inventing historical values and does not
change ledger commit or gate semantics.
