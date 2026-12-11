"""CL436 supplement 12, CL604 section 2.2: wait on this machine for dev32 (t11) only, reading 241 with one-shot calls.
Derived from w01_poll_241.py. Changed: dev33's markers and master33.sh are no longer events (t33s/STOP stays on 241 from
the 15-hour stop); "master11.sh gone without t11/DONE" is reported only if a second read 60 s later still shows it;
the end of the window is printed as an event line. Every poll sends remote/r14_state_oneshot.sh unchanged (read-only:
no file written on 241, no signal, no process left) through the ssh wrapper and keeps its output as a new record.

  python -B w02_poll_dev32.py --selftest RECORD [RECORD...]   judges stored outputs and altered copies of the first
  python -B w02_poll_dev32.py [--every SECONDS] [--polls N]

Time values and their basis (CL604 section 4):
  --every 900   the interval w01 used for a day of polling on the same host; dev32 phases last hours.
  --polls 96    24 h. dev32's third seed was estimated (S57 section D) to end about 05:08-05:59 on 11-24, then the joint
                and three checks with no measured duration. The window is not a criterion: its end is reported and w02
                may be restarted (CL604 section 3).
  60 s re-read  r14 reads the markers before the process table, and master11.sh writes t11/DONE as its last action and
                then exits; a DONE written between the two reads looks like "gone without DONE". A second read a minute
                later sees the DONE.
  timeouts      100 s for the wrapper and 200 s for the local call, as in w01; local only, nothing waits on 241.
"""
import argparse
import datetime
import pathlib
import re
import subprocess
import sys
import time

S = pathlib.Path(__file__).resolve().parent.parent
T5 = S.parents[1]
MARKERS = ('t11/DONE', 't11/STOP')
MASTER = 'tests_s11/master11.sh'


def judge(text):
    """('wait' | 'event' | 'gone' | 'unreadable', reason)."""
    if '== end' not in text or not re.search(r'\[ssh_log\] #\d+ host=\S+ rc=0\b', text):
        return 'unreadable', 'no complete output with rc 0'
    present = set(re.findall(r'^present (\S+)', text, re.M))
    absent = set(re.findall(r'^absent (\S+)', text, re.M))
    for m in MARKERS:
        if m not in present and m not in absent:
            return 'unreadable', 'marker line missing: ' + m
    table = text.split('== process table of this account', 1)
    if len(table) != 2:
        return 'unreadable', 'process table missing'
    for m in MARKERS:
        if m in present:
            return 'event', 'marker present: ' + m
    if MASTER not in table[1]:
        return 'gone', 'master11.sh not in the process table and t11/DONE absent'
    return 'wait', ''


def selftest(paths):
    texts = [pathlib.Path(p).read_text(encoding='utf-8', errors='replace') for p in paths]
    text = texts[0]
    cases = [('stored output %s' % pathlib.Path(p).name, t, 'wait') for p, t in zip(paths, texts)]
    cases += [('marker t11/DONE', text.replace('absent t11/DONE', 'present t11/DONE'), 'event'),
              ('marker t11/STOP', text.replace('absent t11/STOP', 'present t11/STOP'), 'event'),
              ('master11 gone', text.replace(MASTER, 'x'), 'gone'),
              ('master11 gone, DONE present', text.replace(MASTER, 'x').replace('absent t11/DONE', 'present t11/DONE'),
               'event'),
              ('dev33 markers present, master33 gone', text.replace('absent t33s/DONE', 'present t33s/DONE')
               .replace('tests_s12/master33.sh', 'x'), 'wait'),
              ('cut output', text.split('== process table')[0], 'unreadable'),
              ('rc not 0', re.sub(r'rc=0\b', 'rc=255', text), 'unreadable'),
              ('marker line lost', text.replace('absent t11/STOP', ''), 'unreadable')]
    wrong = 0
    for name, body, want in cases:
        got = judge(body)
        wrong += got[0] != want
        print('%s %s | expected %s | got %s %s' % ('ok  ' if got[0] == want else 'FAIL', name, want, got[0], got[1]))
    print('## w02 poll judge: compared %d, failed %d' % (len(cases), wrong))
    return 1 if wrong else 0


def read_once():
    try:
        p = subprocess.run([sys.executable, 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.241', '--script',
                            str(S / 'remote/r14_state_oneshot.sh'), '--timeout', '100'],
                           cwd=str(T5), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=200)
        text = p.stdout.decode('utf-8', 'replace')
    except Exception as e:
        text = 'local call failed: %s' % type(e).__name__
    out = S / 'records' / ('POLLW02_%s.txt' % datetime.datetime.now().strftime('%Y%m%d_%H%M%S'))
    with open(str(out), 'x', encoding='utf-8') as f:
        f.write(text)
    return text, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', nargs='+')
    ap.add_argument('--every', type=int, default=900)
    ap.add_argument('--polls', type=int, default=96)
    a = ap.parse_args()
    if a.selftest:
        return selftest(a.selftest)
    bad = 0
    for i in range(a.polls):
        time.sleep(a.every)
        text, out = read_once()
        state, why = judge(text)
        if state == 'gone':
            time.sleep(60)
            text, out = read_once()
            state, why = judge(text)
            if state == 'gone':
                state, why = 'event', 'master11.sh gone without t11/DONE on two reads 60 s apart'
        bad = bad + 1 if state == 'unreadable' else 0
        if state == 'event' or bad >= 3:
            print('poll %d ends: %s %s | record %s' % (i + 1, state, why, out.name))
            print(text[:6000])
            return 0
    print('poll window ended without an event (event: window end) after %d polls' % a.polls)
    return 0


if __name__ == '__main__':
    sys.exit(main())
