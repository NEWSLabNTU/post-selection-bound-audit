"""CL436 supplement 12 after note 02 r2: wait on this machine, read on 241 with one-shot calls.

Replaces long-running remote wait loops. Every poll sends remote/r14_state_oneshot.sh (read-only: no file written, no
signal, no process left) through the ssh wrapper, keeps its output as a new record, and returns on the first event:
a STOP or DONE marker not given with --seen, a master that is gone without its DONE, or three unreadable polls in a row.

  python -B w01_poll_241.py --selftest RECORD          judges the stored output and altered copies of it
  python -B w01_poll_241.py [--seen NAME]... [--every SECONDS] [--polls N]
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
MASTERS = (('tests_s11/master11.sh', 't11/DONE'), ('tests_s12/master33.sh', 't33s/DONE'))
EVENTS = ('t11/STOP', 't33s/STOP', 't11/DONE', 't33s/DONE')


def judge(text, seen=()):
    """('wait' | 'event' | 'unreadable', reason)."""
    if '== end' not in text or not re.search(r'\[ssh_log\] #\d+ host=\S+ rc=0\b', text):
        return 'unreadable', 'no complete output with rc 0'
    present = set(re.findall(r'^present (\S+)', text, re.M))
    absent = set(re.findall(r'^absent (\S+)', text, re.M))
    for m in EVENTS:
        if m not in present and m not in absent:
            return 'unreadable', 'marker line missing: ' + m
    table = text.split('== process table of this account', 1)
    if len(table) != 2:
        return 'unreadable', 'process table missing'
    for m in EVENTS:
        if m in present and m not in seen:
            return 'event', 'marker present: ' + m
    for script, done in MASTERS:
        if done not in present and script not in table[1]:
            return 'event', 'master gone without its DONE: ' + script
    return 'wait', ''


def selftest(path):
    text = pathlib.Path(path).read_text(encoding='utf-8', errors='replace')
    cases = [('stored output', text, (), 'wait')]
    for m in EVENTS:
        cases.append(('marker ' + m, text.replace('absent ' + m, 'present ' + m), (), 'event'))
    cases.append(('seen marker', text.replace('absent t11/DONE', 'present t11/DONE'), ('t11/DONE',), 'wait'))
    for script, _ in MASTERS:
        cases.append(('gone ' + script, text.replace(script, 'x'), (), 'event'))
    cases += [('cut output', text.split('== process table')[0], (), 'unreadable'),
              ('rc not 0', re.sub(r'rc=0\b', 'rc=255', text), (), 'unreadable'),
              ('marker line lost', text.replace('absent t33s/STOP', ''), (), 'unreadable')]
    wrong = 0
    for name, body, seen, want in cases:
        got = judge(body, seen)
        wrong += got[0] != want
        print('%s %s | expected %s | got %s %s' % ('ok  ' if got[0] == want else 'FAIL', name, want, got[0], got[1]))
    print('## poll judge: compared %d, failed %d' % (len(cases), wrong))
    return 1 if wrong else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest')
    ap.add_argument('--seen', action='append', default=[])
    ap.add_argument('--every', type=int, default=900)
    ap.add_argument('--polls', type=int, default=64)
    a = ap.parse_args()
    if a.selftest:
        return selftest(a.selftest)
    bad = 0
    for i in range(a.polls):
        time.sleep(a.every)
        try:
            p = subprocess.run([sys.executable, 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.241', '--script',
                                str(S / 'remote/r14_state_oneshot.sh'), '--timeout', '100'],
                               cwd=str(T5), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=200)
            text = p.stdout.decode('utf-8', 'replace')
        except Exception as e:
            text = 'local call failed: %s' % type(e).__name__
        out = S / 'records' / ('POLL_%s.txt' % datetime.datetime.now().strftime('%Y%m%d_%H%M%S'))
        with open(str(out), 'x', encoding='utf-8') as f:
            f.write(text)
        state, why = judge(text, a.seen)
        bad = bad + 1 if state == 'unreadable' else 0
        if state == 'event' or bad >= 3:
            print('poll %d ends: %s %s | record %s' % (i + 1, state, why, out.name))
            print(text[:6000])
            return 0
    print('poll window ended without an event')
    return 0


if __name__ == '__main__':
    sys.exit(main())
