"""Acceptance M1 to M4 of the seed-07 (or 08) evaluation on 118, from saved records.  Every row also runs its must-fail case.
usage: python -B check_m.py M1 K7_RECORD CHECKS_RECORD ACCEPTANCE_R3_DIR
       python -B check_m.py M2 SET_DIR(with jobs) CHECK_JOB PROD_JOB CERT_CHECK_JOB CERT_PROD_JOB
       python -B check_m.py M3 PROD_RECORD
       python -B check_m.py M4 FILE [FILE ...]        (job files, start scripts and records)
Prints observed and expected values.  Exit 0 only if every row holds and every must-fail case fails."""
import json
import re
import sys
from pathlib import Path

read = lambda p: Path(p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
rows = []


def row(name, observed, expected, ok=None):
    good = observed == expected if ok is None else ok
    rows.append(good)
    print('%s %s | observed %s | expected %s' % ('PASS' if good else 'FAIL', name, observed, expected))
    return good


def five(text):
    """Five PASS lines F1 to F5, no FAIL line, the verdict of an established cause."""
    p = re.findall(r'(?m)^(PASS|FAIL) (F[1-5])\b', text)
    v = re.findall(r'(?m)^VERDICT (.+?)\s*$', text)
    return p == [('PASS', 'F%d' % i) for i in range(1, 6)] and v == ['cause established: single-precision rounding, amplified by map selection']


def m1(k7, checks, bad_dir):
    t = read(k7)
    row('K7 all five criteria', five(t), True)
    row('K7 run finished', re.findall(r'(?m)^\S+ ALL_END (\d+)', t), ['0'])
    row('K7 a control line stands beside the verdict', len(re.findall(r'(?m)^CONTROL .+', t)), 1)
    c = read(checks)
    for k in ('K6b', 'K5', 'K6a'):
        n = re.findall(r'(?m)^\S+ %s above_0\.1mm (\d+)' % k, c)
        part = re.findall(r'(?ms)^-- JUDGE %s\n(.*?)(?=^-- JUDGE|^== )' % k, c)
        if n == ['0']:
            row(k + ' nothing above 0.1 mm', '%s NOTHING_OVER' % k in c, True)
        else:
            row(k + ' all five criteria (%s actions above 0.1 mm)' % n, len(part) == 1 and five(part[0]), True)
            row(k + ' the five made-up faults are refused', part and 'SELFTEST 5/5' in part[0], True)
    for x in ('weights', 'leak', 'residual'):
        row('must fail: ' + x, five(read(Path(bad_dir) / (x + '_report.txt'))), False)
    row('must pass: plain', five(read(Path(bad_dir) / 'plain_report.txt')), True)


MAY = {'M2 formal': {'name', 'purpose', 'selection', 'ctl', 'out', 'spool', 'release', 'workers', 'status_s'}, 'M2 certificate': {'name', 'purpose', 'selection', 'ctl', 'out', 'spool', 'release', 'workers', 'status_s'}}


def differing(a, b):
    return {k for k in set(a) | set(b) if a.get(k) != b.get(k)}


def m2(a, b, c, d):
    for name, x, y in (('M2 formal', a, b), ('M2 certificate', c, d)):
        x, y = json.loads(read(x)), json.loads(read(y))
        got = differing(x, y)
        row(name + ' fields that differ', sorted(got), 'within ' + str(sorted(MAY[name])), got <= MAY[name])
        row(name + ' production of all windows in natural order', [y['purpose'], y['selection'], y['order'], y['windows_total']], ['production', 'all', 'natural', 2915])
        row(name + ' must fail: batch 64', differing(x, dict(y, batch=64)) <= MAY[name], False)


def ledgers(t):
    out = {}
    for line in re.findall(r'(?m)^RESULT (\{.+)$', t):
        got = {k: re.search(r'"%s": ("?)([^",}]+)\1' % k, line) for k in ('job', 'windows', 'actions', 'missing', 'complete')}
        out[got['job'].group(2)] = tuple(got[k].group(2) for k in ('windows', 'actions', 'missing', 'complete'))
    back = {}
    for word, line in re.findall(r'(?m)^READBACK (PASS|FAIL) (\{.+\})\s*$', t):
        d = json.loads(line)
        back[d['packing']] = (word, d['windows'], d['actions'], d['n_problems'])
    return out, back


def m3(record):
    t = read(record)
    got, back = ledgers(t)
    good = lambda g, b: sorted(k.split('_s0')[0] for k in g) == ['prod_certificate', 'prod_formal'] and set(g.values()) == {('2915', '2563170', '0', 'true')} \
        and b == {'formal': ('PASS', 2915, 2563170, 0), 'certificate': ('PASS', 2915, 2563170, 0)}
    row('M3 both ledgers complete and read back', [got, back], '2915 windows, 2563170 actions, none missing, no problem, twice', good(got, back))
    row('M3 must fail: one window less', good({k: ('2914',) + v[1:] for k, v in got.items()}, back), False)


LABEL = re.compile(r'(?i)[^\s"\'|]*(?:label|truth|gt_|ground_?true|future_traj|scor(?:e|ing))[^\s"\'|]*')
FREE = re.compile(r'(?i)labels_read|label_free|"future|gpu1_future')          # the names of the label-free entry and of the flag that must be false


def m4(files):
    def hits(t):
        return sorted({x for x in LABEL.findall(t) if '/' in x and not FREE.search(x)})
    for f in files:
        t = read(f)
        row('M4 no label path in ' + Path(f).name, hits(t), [])
        row('M4 labels_read flags in ' + Path(f).name, sorted(set(re.findall(r'"?labels_read"?: (\w+)', t)) - {'false'}), [])
    row('M4 must fail: a label path', hits('open /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_labels/LABELS.npz') == [], False)


if __name__ == '__main__':
    what, a = sys.argv[1], sys.argv[2:]
    {'M1': lambda: m1(*a), 'M2': lambda: m2(*a[-4:]), 'M3': lambda: m3(*a), 'M4': lambda: m4(a)}[what]()
    print('%s %d of %d' % ('ALL_HOLD' if all(rows) else 'NOT_ALL', sum(rows), len(rows)))
    sys.exit(0 if all(rows) else 1)
