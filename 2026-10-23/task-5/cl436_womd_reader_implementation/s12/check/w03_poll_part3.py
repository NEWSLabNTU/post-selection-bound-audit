"""CL436 supplement 12, CL604: wait on this machine for dev33 part 3 (master33_part3.sh), reading 241 with one-shot calls
of remote/r20_state_part3_oneshot.sh (read-only). Derived from w02_poll_dev32.py; changed: the markers and the master.
Events: t33s/STOP_PART3 or t33s/DONE_PART3 present; master33_part3.sh gone without DONE_PART3 on two reads 60 s apart;
three unreadable reads in a row; the end of the window (printed as an event line).

  python -B w03_poll_part3.py --selftest RECORD [RECORD...]
  python -B w03_poll_part3.py [--every SECONDS] [--polls N]

Time values and their basis (CL604 section 4):
  --every 900   as w01 and w02.
  --polls 160   40 h. dev32's first seed took 34313 s (S51); three seeds are 28.6 h, then the joint and four checks with
                no measured duration. The window is not a criterion: its end is reported and w03 may be restarted.
  60 s re-read  the master writes DONE_PART3 as its last action and exits; r20 reads the markers before the process table.
  timeouts      100 s for the wrapper and 200 s for the local call, as in w01 and w02; local only.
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
MARKERS = ('t33s/STOP_PART3', 't33s/DONE_PART3')
MASTER = 'tests_s12b/master33_part3.sh'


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
        return 'gone', 'master33_part3.sh not in the process table and DONE_PART3 absent'
    return 'wait', ''


def selftest(spec):
    """spec: RECORD:EXPECTED pairs for stored records; altered copies of the first one that judges 'wait'."""
    cases = []
    for s in spec:
        path, want = s.rsplit(':', 1)
        cases.append(('stored %s' % pathlib.Path(path).name, pathlib.Path(path).read_text(encoding='utf-8', errors='replace'),
                      want))
    base = [t for n, t, w in cases if w == 'wait'][0]
    cases += [('STOP_PART3 present', base.replace('absent t33s/STOP_PART3', 'present t33s/STOP_PART3 x: rc 1'), 'event'),
              ('DONE_PART3 present', base.replace('absent t33s/DONE_PART3', 'present t33s/DONE_PART3'), 'event'),
              ('master gone', base.replace(MASTER, 'x'), 'gone'),
              ('cut output', base.split('== process table')[0], 'unreadable'),
              ('rc not 0', re.sub(r'rc=0\b', 'rc=255', base), 'unreadable'),
              ('marker line lost', base.replace('absent t33s/STOP_PART3', ''), 'unreadable')]
    wrong = 0
    for name, body, want in cases:
        got = judge(body)
        wrong += got[0] != want
        print('%s %s | expected %s | got %s %s' % ('ok  ' if got[0] == want else 'FAIL', name, want, got[0], got[1]))
    print('## w03 poll judge: compared %d, failed %d' % (len(cases), wrong))
    return 1 if wrong else 0


def read_once():
    try:
        p = subprocess.run([sys.executable, 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.241', '--script',
                            str(S / 'remote/r20_state_part3_oneshot.sh'), '--timeout', '100'],
                           cwd=str(T5), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=200)
        text = p.stdout.decode('utf-8', 'replace')
    except Exception as e:
        text = 'local call failed: %s' % type(e).__name__
    out = S / 'records' / ('POLLW03_%s.txt' % datetime.datetime.now().strftime('%Y%m%d_%H%M%S'))
    with open(str(out), 'x', encoding='utf-8') as f:
        f.write(text)
    return text, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', nargs='+')
    ap.add_argument('--every', type=int, default=900)
    ap.add_argument('--polls', type=int, default=160)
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
                state, why = 'event', 'master33_part3.sh gone without DONE_PART3 on two reads 60 s apart'
        bad = bad + 1 if state == 'unreadable' else 0
        if state == 'event' or bad >= 3:
            print('poll %d ends: %s %s | record %s' % (i + 1, state, why, out.name))
            print(text[:6000])
            return 0
    print('poll window ended without an event (event: window end) after %d polls' % a.polls)
    return 0


if __name__ == '__main__':
    sys.exit(main())
