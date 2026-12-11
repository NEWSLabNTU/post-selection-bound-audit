"""r2 of g01: the fake nvidia-smi lines in the selftest now escape %% (g01 stopped with ValueError before judging anything). CL436 supplement 12, CL620 section 2, conditions 3 and 4, as a saved check. Read-only.

  python -B g01_cl620_gate.py files              recompute the five SHA-256 listed in CL620 (read from that file) on
                                                  this machine's copies; all must match
  python -B g01_cl620_gate.py r21 RECORD         judge the record of the one r21 send: wrapper rc 0; three 'OK' lines
                                                  (TESTS_PART3.sha256 check); 'deployed'; no STOP line; the first df
                                                  reading of /home >= home_free from s11/tests/expect11.py (CL620 2.4:
                                                  that constant, not a number typed here)
  python -B g01_cl620_gate.py --selftest         r21 judge on built records that must pass or fail
A failed item means: do not send r22; keep the raw output; stop and report.
"""
import hashlib
import importlib.util
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
CL620 = R.parent / 'cl620_cl436_part3_release/RELEASE_CL436_PART3_r21_r22.md'
spec = importlib.util.spec_from_file_location('expect11', str(R / 's11/tests/expect11.py'))
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
HOME_FREE = E.CAPACITY['home_free']


def files():
    rows = re.findall(r'^([0-9a-f]{64})  (remote/\S+)$', CL620.read_text(encoding='utf-8'), re.M)
    bad = 0
    for want, rel in rows:
        got = hashlib.sha256((S / rel).read_bytes()).hexdigest()
        bad += got != want
        print('%s %s | %s' % ('ok  ' if got == want else 'FAIL', rel, got))
    ok = len(rows) == 5
    print('%s five files listed in CL620 | %d' % ('ok  ' if ok else 'FAIL', len(rows)))
    print('## CL620 files: compared %d, failed %d' % (len(rows) + 1, bad + (not ok)))
    return 1 if bad or not ok else 0


def judge(t):
    t = t.replace('\r', '')
    items = []
    items.append(('wrapper rc 0', bool(re.search(r'^\[ssh_log\] #\d+ host=10\.4\.42\.241 rc=0$', t, re.M))))
    oks = re.findall(r'^(master33_part3\.sh|launch33_part3\.sh|TESTS_PART3\.sha256): OK$', t, re.M)
    items.append(('three OK lines (%s)' % ', '.join(oks), sorted(oks) == sorted(['master33_part3.sh', 'launch33_part3.sh',
                                                                               'TESTS_PART3.sha256'])))
    items.append(('deployed line', bool(re.search(r'^deployed \S+', t, re.M))))
    items.append(('no STOP line', not re.search(r'^STOP', t, re.M)))
    m = re.search(r'^\s*(\d+)\s+(/\S*)\s*$', t, re.M)
    avail = int(m.group(1)) if m else -1
    items.append(('/home avail %d >= home_free %d (mount %s)' % (avail, HOME_FREE, m.group(2) if m else '?'),
                  avail >= HOME_FREE))
    return items


def r21(path):
    items = judge(pathlib.Path(path).read_text(encoding='utf-8', errors='replace'))
    for name, ok in items:
        print('%s %s' % ('ok  ' if ok else 'FAIL', name))
    bad = sum(1 for _, ok in items if not ok)
    print('## CL620 r21 gate: compared %d, failed %d' % (len(items), bad))
    return 1 if bad else 0


def selftest():
    good = ('0, 1 MiB, 0 %\n1, 1 MiB, 0 %\n           Avail Mounted on\n%d /home\nmaster33_part3.sh: OK\n'
            'launch33_part3.sh: OK\nTESTS_PART3.sha256: OK\nTESTS_PART3.sha256 abc\ndeployed 2026-11-24T06:00:00\n\n'
            '[ssh_log] #2500 host=10.4.42.241 rc=0\n')
    cases = [('enough space', good % (HOME_FREE + 1), 0), ('exactly home_free', good % HOME_FREE, 0),
             ('one byte short', good % (HOME_FREE - 1), 1),
             ('rc 255', (good % (HOME_FREE + 1)).replace('rc=0', 'rc=255'), 1),
             ('an OK missing', (good % (HOME_FREE + 1)).replace('launch33_part3.sh: OK\n', ''), 1),
             ('a FAILED line', (good % (HOME_FREE + 1)).replace('launch33_part3.sh: OK', 'launch33_part3.sh: FAILED'), 1),
             ('no deployed', (good % (HOME_FREE + 1)).replace('deployed 2026', 'x 2026'), 1),
             ('STOP: exists', (good % (HOME_FREE + 1)).replace('master33_part3.sh: OK', 'STOP: exists /x/tests_s12b'), 1),
             ('no df reading', (good % (HOME_FREE + 1)).replace('%d /home' % (HOME_FREE + 1), 'df: error'), 1)]
    wrong = 0
    for name, text, want_fail in cases:
        failed = sum(1 for _, ok in judge(text) if not ok)
        good_case = (failed == 0) if not want_fail else failed > 0
        wrong += not good_case
        print('%s %s | failed items %d' % ('ok  ' if good_case else 'FAIL', name, failed))
    print('home_free from expect11.py:', HOME_FREE)
    print('## g01 selftest: compared %d, failed %d' % (len(cases), wrong))
    return 1 if wrong else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    sys.exit(selftest() if a == ['--selftest'] else files() if a == ['files'] else r21(a[1]))
