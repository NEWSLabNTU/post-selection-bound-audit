"""CL800 local poll loop r4 (supersedes poll_loop_r3.sh 3d74e59e and poll_loop_r2.sh 802c0480).
Why: in the bash loops the time between the end of the wait and the next poll's start was ~7.7 s (Git Bash fork
overhead of the `$(...)` subshells; measured 12:24:08.979 wait end -> 12:24:16.719 ssh_log start), so starts were
66-68 s apart (#3326-#3352) against the ruling's 60 s.  r4 is one Python process: absolute schedule, next poll launched
at START + period - 1 s (period 60 s from the launch until both identity groups have exited, 1800 s after, per
next_sleep.sleep_for, ruling b1577e1e section 2), waited for in <= 1 s sleeps with a clock check after each; a poll
longer than its period is followed at once and written to records/poll_overruns.txt.
Everything else as r3: one read-only remote/s800_poll.sh call per round through the SSH wrapper; judged by
tools/judge_poll.py (unchanged, subprocess, same state file); new ended tries go to the access log through
make_after_lines.py + append_access_log_cl800.py; one status line per round and ALERT lines on stdout (flushed);
exit 3 on a stop verdict, 4 when driver_rc.txt is 0, 5 on a judge error.  Never signals anything; no time limit of its
own; an SSH failure is printed as ALERT and the next poll keeps the same schedule.
usage: python -I -B poll_loop_r4.py"""
import datetime
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from next_sleep import sleep_for  # noqa: E402

T5W = 'D:/Codex/2026-10-23/task-5'
X = os.path.join(T5W, 'cl800_cl739_real_run_dispatch', 'exec')
W = os.path.join(T5W, 'cl131_post_seed2_tools', 'phase_b')
POLL = T5W + '/cl800_cl739_real_run_dispatch/exec/remote/s800_poll.sh'
STATE = os.path.join(X, 'records', 'judge_state.json')
OVR = os.path.join(X, 'records', 'poll_overruns.txt')
LEAD = 1.0          # launch 1 s before START + period: absorbs the wrapper's own start-up jitter (iterdir of ssh_log/)
PY = sys.executable


def ts():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def say(s):
    print(s, flush=True)


def target(start, judge_next):
    _, _, period = sleep_for(start, start, judge_next)
    return start + period - LEAD, period


def wait_for(deadline, clock=time.time, sleeper=time.sleep):
    while True:
        rem = deadline - clock()
        if rem <= 0:
            return
        sleeper(min(1.0, rem))


def one_round(nx):
    t0 = time.time()
    p = subprocess.run([PY, 'ssh_log.py', '10.4.42.241', '--script', POLL, '--timeout', '300'], cwd=W,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = p.stdout.decode('utf-8', 'replace')
    m = re.findall(r'\[ssh_log\] #(\d+)', out)
    n = m[-1] if m else None
    so = os.path.join(W, 'ssh_log', '%s_10.4.42.241' % n, 'stdout.txt') if n else None
    if not n or not os.path.isfile(so):
        say('%s ALERT POLL_FAILED %s' % (ts(), ' '.join(out.strip().splitlines()[-2:])[:200]))
        return t0, nx, None, n
    jo = os.path.join(X, 'records', 'judge', 'judge_%s.out' % n)
    with open(jo, 'wb') as f:
        jr = subprocess.run([PY, '-I', '-B', os.path.join(X, 'tools', 'judge_poll.py'), STATE, so],
                            stdout=f, stderr=subprocess.STDOUT).returncode
    lines = open(jo, encoding='utf-8', errors='replace').read().splitlines()
    v = lines[-1] if lines else ''
    brief = []
    for ln in lines:
        f = ln.split()
        if ln.startswith('JUDGE F1_d00') and len(f) > 20:
            brief.append('%s alive %s wd %s now-S %s' % (f[1], f[6], f[8], f[20]))
    say('%s #%s %s %s' % (ts(), n, v, ' '.join(brief)))
    if any(ln.startswith('NEWEND ') for ln in lines):
        at = os.path.join(X, 'records', 'after', 'after_%s.txt' % n)
        with open(at, 'wb') as f:
            subprocess.run([PY, '-I', '-B', os.path.join(X, 'tools', 'make_after_lines.py'), jo, n], stdout=f)
        with open(os.path.join(X, 'records', 'after', 'append_%s.out' % n), 'wb') as f:
            arc = subprocess.run([PY, '-I', '-B', os.path.join(X, 'tools', 'append_access_log_cl800.py'), T5W, 'text', at],
                                 stdout=f, stderr=subprocess.STDOUT).returncode
        say('%s NEWEND %d tries logged, append rc=%d' % (ts(), sum(1 for ln in lines if ln.startswith('NEWEND ')), arc))
    for ln in lines:
        if re.match(r'^JUDGE (STOP|REPORT_B)', ln) or 'section3_over_limit' in ln or 'incomplete' in ln:
            say('ALERT ' + ln)
    if jr == 3:
        say('ALERT STOP_VERDICT #%s %s' % (n, v))
        sys.exit(3)
    if jr == 4:
        say('DONE #%s %s' % (n, v))
        sys.exit(4)
    if jr != 0:
        say('ALERT judge_error rc=%d #%s' % (jr, n))
        sys.exit(5)
    f = v.split()
    return t0, (f[3] if len(f) >= 4 else nx), v, n


def main():
    os.makedirs(os.path.join(X, 'records', 'judge'), exist_ok=True)
    os.makedirs(os.path.join(X, 'records', 'after'), exist_ok=True)
    nx = '60'
    while True:
        t0, nx, v, n = one_round(nx)
        dl, period = target(t0, nx)
        now = time.time()
        if now - t0 > period:
            with open(OVR, 'a', encoding='utf-8') as f:
                f.write('%s poll #%s started %.3f ended %.3f took %.3f s > period %d s\n' % (ts(), n, t0, now, now - t0, period))
            say('%s NOTE poll #%s took %.1f s, longer than its period %d s; next starts at once' % (ts(), n, now - t0, period))
        wait_for(dl)


if __name__ == '__main__':
    main()
