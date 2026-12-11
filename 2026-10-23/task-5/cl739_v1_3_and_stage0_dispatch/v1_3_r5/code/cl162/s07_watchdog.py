"""CL739 v1.3 r5 (supplement 09): time limit of the section-3 (addendum 07) phase, enforced from a separate process.

Started by run_planted.section3_phase as `python -I -B s07_watchdog.py PARENT_PID FINAL TIMEOUT_S` with a pipe on its
stdin.  Protocol on that pipe: the first line is the JSON template of the failure record (already stripped of private
keys, plus a private start time '_t0'); the parent later writes 'done' when the phase has ended by itself (complete or
recorded failure).  Because this is another process and SIGKILL cannot be caught or blocked, the limit holds whatever
the group process is doing: Python loops, blocking system calls, C code that holds the GIL, or a hang with every
catchable signal blocked; and whatever signal dispositions it inherited (under
`nohup ... &` SIGINT is ignored, which is why r4's in-process interrupt never fired, STOP_SUPP08_241_CL739.md).

  - 'done' before the deadline: exit 0, nothing written.
  - EOF before the deadline without 'done' (the group process died, e.g. SIGKILL or OOM): exit 0, nothing written;
    the missing final file means the phase did not finish (as in r4).
  - deadline: if the final file does not exist, create it with the failure record (failed_stage 'timeout',
    watchdog_parent_gone false; complete temporary file, then a no-clobber link); then kill the group process
    (SIGKILL; TerminateProcess on Windows) and wait up to KILL_WAIT_S for the pipe to close (the kernel closes it when
    the process is gone); then, if the final file is still the watchdog's record, set watchdog_parent_gone true
    (atomic rename).  If the group finished its own record first, that file is left as it is.
Only the standard library is used; nothing is read from the derived table here."""
import json
import os
import signal
import sys
import threading
import time

KILL_WAIT_S = 30.0        # fixed margin after the limit: the group process is gone within limit + KILL_WAIT_S


def main(argv):
    pid, final, timeout_s = int(argv[1]), argv[2], float(argv[3])
    stdin = sys.stdin.buffer
    template = json.loads(stdin.readline().decode('utf-8'))
    t0 = float(template.pop('_t0'))
    first = threading.Event()                         # 'done' line or EOF arrived
    ended = threading.Event()                         # EOF: the parent's end of the pipe is closed

    def reader():
        line = stdin.readline()
        first.set()
        while line:                                   # drain until EOF so 'ended' means the parent is gone
            line = stdin.readline()
        ended.set()

    threading.Thread(target=reader, daemon=True).start()
    remaining = timeout_s - (time.time() - t0)
    if first.wait(max(remaining, 0.0)):
        return 0                                      # 'done' or EOF before the deadline
    # r5 fix (P33 on 241, records/diag_p33_record_timing on #3226): the record is written BEFORE the kill, so it exists
    # when the group process is seen to exit (written after the kill it appeared 0.061 s after the exit).  Created
    # without clobbering (link of a complete temporary file): if the group finished its own record first, that record
    # stays; if the group replaces ours before it dies, its record wins (both are truthful).
    elapsed = round(time.time() - t0, 3)
    rec = dict(template, failed_stage='timeout', error_type='Timeout',
               error='section 3 exceeded %s s; group process ended by the section-3 watchdog' % timeout_s,
               traceback='', elapsed_s=elapsed, timeout_s=timeout_s, watchdog_parent_gone=False,
               written_by='s07_watchdog')
    ours = write_new(final, rec)
    try:
        os.kill(pid, signal.SIGKILL if os.name == 'posix' else signal.SIGTERM)
        how = 'killed'
    except OSError as exc:                            # already gone
        how = 'kill failed: %s' % exc
    gone = ended.wait(KILL_WAIT_S)
    sys.stderr.write('[cl739] section 3 timeout: group process %s after %.3f s (pipe closed: %s)\n'
                     % (how, round(time.time() - t0, 3), gone))
    sys.stderr.flush()
    if ours and gone:                                 # the group is gone: no writer left but us
        try:
            cur = json.load(open(final, encoding='utf-8'))
        except (OSError, ValueError):
            cur = None
        if cur is not None and cur.get('written_by') == 's07_watchdog':
            rec['watchdog_parent_gone'] = True
            replace_atomic(final, rec)
    return 0


def _encode(rec):
    return (json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8')


def _write_tmp(path, rec):
    with open(path, 'wb') as f:
        f.write(_encode(rec))
        f.flush()
        os.fsync(f.fileno())


def write_new(final, rec):
    """Create `final` with `rec` only if it does not exist (atomic: link of a complete temporary file)."""
    tmp = final + '.wdrec'
    _write_tmp(tmp, rec)
    try:
        os.link(tmp, final)
        made = True
    except FileExistsError:
        made = False
    os.remove(tmp)                                    # our own temporary file
    return made


def replace_atomic(final, rec):
    tmp = final + '.wdrec'
    _write_tmp(tmp, rec)
    os.replace(tmp, final)


if __name__ == '__main__':
    # Leave through os._exit: the daemon reader thread may still be inside stdin.readline(), and a normal interpreter
    # shutdown then aborts with "could not acquire lock for <stdin>" on stderr (27 of 200 runs on Windows,
    # records/diag_watchdog_stderr_run1.out).  os._exit skips that shutdown; stderr is flushed first.
    try:
        code = main(sys.argv)
    except BaseException:                             # noqa: BLE001 - report, then exit without shutdown
        import traceback
        traceback.print_exc()
        code = 1
    try:
        sys.stderr.flush()
    finally:
        os._exit(code)
