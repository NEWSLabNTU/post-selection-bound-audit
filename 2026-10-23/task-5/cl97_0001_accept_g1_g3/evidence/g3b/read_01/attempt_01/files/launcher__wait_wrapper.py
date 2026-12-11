"""CL v0.97 G3a minimal wait wrapper (approval note G3a/G3b item 2).  It starts the unchanged driver, with the argv of the spec, once, waits for it, and
writes one exit record.  It has no monitor, no restart, no time limit of its own, and it sends nothing to any process.  G3a writes this file, 0444,
into the one-shot launcher directory; its SHA is in the payload.

argv: <python> -B -I -S wait_wrapper.py <launcher dir>.  The driver argv is read from launch_spec.json, never from this command line, so this process holds
the product path in no argument, no cwd (cwd = the control dir) and no fd: the driver's own scan of other processes finds nothing here.  Started by G3a in a
new session with stdin /dev/null and stdout / stderr on wrapper.log; nothing of the SSH session is inherited.  This wrapper dying leaves the driver
running and no exit record: G3b then reports unknown; a missing record is never read as a result.

Only the first write of each name counts: every file is created with O_EXCL and never replaced."""
import json
import os
import subprocess
import sys
import time


def stat_of(pid):
    with open('/proc/%d/stat' % pid, 'rb') as fh:
        raw = fh.read().decode('utf-8', 'replace')
    rest = raw[raw.rfind(')') + 2:].split()
    return {'pid': pid, 'state': rest[0], 'ppid': int(rest[1]), 'sid': int(rest[3]), 'start_ticks': int(rest[19])}


def write_new(path, doc):
    data = (json.dumps(doc, sort_keys=True, ensure_ascii=True) + '\n').encode('ascii')
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
    finally:
        os.close(fd)


def main():
    ldir = sys.argv[1]
    with open(ldir + '/launch_spec.json', 'rb') as fh:
        spec = json.loads(fh.read().decode('utf-8'))
    binding = {k: spec[k] for k in ('token', 'config_sha256', 'payload_sha256', 'wrapper_sha256', 'remote_script_sha256', 'boot_id')}
    wrapper = stat_of(os.getpid())
    out = os.open(ldir + '/driver.stdout.log', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err = os.open(ldir + '/driver.stderr.log', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    try:
        proc = subprocess.Popen(spec['driver_argv'], stdin=subprocess.DEVNULL, stdout=out, stderr=err, cwd=spec['cwd'], start_new_session=True, close_fds=True)
    except Exception as exc:
        write_new(ldir + '/exit_record.json', {'schema': 'cl97-g3a-exit-v1', 'outcome': 'spawn_failed', 'error': repr(exc), 'wrapper': wrapper, 'driver': None, **binding,
                                               'returncode': None, 'term_signal': None, 'ended_ns': time.time_ns()})
        return 3
    os.close(out)
    os.close(err)
    try:
        driver = stat_of(proc.pid)
    except (OSError, ValueError, IndexError) as exc:  # already gone and reaped by nobody yet is still readable; anything else is written down
        driver = {'pid': proc.pid, 'start_ticks': None, 'stat_error': repr(exc)}
    try:
        write_new(ldir + '/started.json', {'schema': 'cl97-g3a-started-v1', 'wrapper': wrapper, 'driver': driver, **binding, 'started_ns': time.time_ns(),
                                           'logs': {'stdout': ldir + '/driver.stdout.log', 'stderr': ldir + '/driver.stderr.log'}})
    except OSError as exc:  # the driver is running: keep waiting, the exit record still carries both identities
        print(json.dumps({'started_write_failed': repr(exc)}), flush=True)
    rc = proc.wait()
    write_new(ldir + '/exit_record.json', {'schema': 'cl97-g3a-exit-v1', 'outcome': 'driver_exited' if rc >= 0 else 'driver_killed_by_signal', 'wrapper': wrapper, 'driver': driver, **binding,
                                           'returncode': rc if rc >= 0 else None, 'term_signal': -rc if rc < 0 else None, 'ended_ns': time.time_ns()})
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
