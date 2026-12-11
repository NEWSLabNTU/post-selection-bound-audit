"""r3 of g01 (CL621 section 2). Changed: the r21 judgement follows CL621 section 1 (two OK lines, no FAILED, the
TESTS_PART3.sha256 digest line equal to the digest CL620 lists, read from CL620); the selftest's '0 %' is escaped; the
selftest samples have the real format, two cases added (digest off by one character, digest line missing) and one
positive case taken from the first r21 output in records/X09_deploy_launch_rehearsal.txt. The files mode is unchanged.
g01 and g01 r2 (identical to g01 but for line 1) both stopped with ValueError in the selftest; they and their outputs stay.

CL436 supplement 12, CL620 section 2, conditions 3 and 4, as a saved check. Read-only.

  python -B g01_cl620_gate_r3.py files           recompute the five SHA-256 listed in CL620 (read from that file) on
                                                  this machine's copies; all must match
  python -B g01_cl620_gate_r3.py r21 RECORD      judge the record of the one r21 send (CL621 section 1): wrapper rc 0;
                                                  'master33_part3.sh: OK' and 'launch33_part3.sh: OK'; no FAILED; the line
                                                  'TESTS_PART3.sha256 <digest>' with the digest CL620 lists for
                                                  remote/part3/TESTS_PART3.sha256; 'deployed'; no STOP line; the first df
                                                  reading >= home_free from s11/tests/expect11.py (not a number typed here)
  python -B g01_cl620_gate_r3.py --selftest      r21 judge on records that must pass or fail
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
TABLE_SHA = re.search(r'^([0-9a-f]{64})  remote/part3/TESTS_PART3\.sha256$', CL620.read_text(encoding='utf-8'), re.M).group(1)
X09 = S / 'records/X09_deploy_launch_rehearsal.txt'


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
    oks = re.findall(r'^(master33_part3\.sh|launch33_part3\.sh): OK$', t, re.M)
    items.append(('two OK lines (%s)' % ', '.join(oks), sorted(oks) == ['launch33_part3.sh', 'master33_part3.sh']))
    items.append(('no FAILED', 'FAILED' not in t))
    dig = re.findall(r'^TESTS_PART3\.sha256 ([0-9a-f]{64})$', t, re.M)
    items.append(('digest line equals CL620 %s (%s)' % (TABLE_SHA[:16], ', '.join(d[:16] for d in dig)), dig == [TABLE_SHA]))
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
    good = ('0, 1 MiB, 0 %%\n1, 1 MiB, 0 %%\n           Avail Mounted on\n%d /home\nmaster33_part3.sh: OK\n'
            'launch33_part3.sh: OK\nTESTS_PART3.sha256 ' + TABLE_SHA + '\ndeployed 2026-11-24T06:00:00\n\n'
            '[ssh_log] #2500 host=10.4.42.241 rc=0\n')
    x = X09.read_text(encoding='utf-8').replace('\r', '').split('\n')
    a = [i for i, l in enumerate(x) if l.startswith('r21 ')][0] + 1
    b = [i for i, l in enumerate(x) if l.startswith('deployed ')][0] + 1
    real = '\n'.join(x[a:b])
    real = re.sub(r'^\d+ (/\S*)$', lambda m: '%d %s' % (HOME_FREE, m.group(1)), real, count=1, flags=re.M)
    real += '\n\n[ssh_log] #2500 host=10.4.42.241 rc=0\n'
    print('-- positive case from X09 (lines %d-%d of its output, df number set to home_free, wrapper line added):' % (a, b))
    print(real)
    wrong_digest = TABLE_SHA[:-1] + ('0' if TABLE_SHA[-1] != '0' else '1')
    cases = [('enough space', good % (HOME_FREE + 1), 0), ('exactly home_free', good % HOME_FREE, 0),
             ('one byte short', good % (HOME_FREE - 1), 1),
             ('rc 255', (good % (HOME_FREE + 1)).replace('rc=0', 'rc=255'), 1),
             ('an OK missing', (good % (HOME_FREE + 1)).replace('launch33_part3.sh: OK\n', ''), 1),
             ('a FAILED line', (good % (HOME_FREE + 1)).replace('launch33_part3.sh: OK', 'launch33_part3.sh: FAILED'), 1),
             ('no deployed', (good % (HOME_FREE + 1)).replace('deployed 2026', 'x 2026'), 1),
             ('STOP: exists', (good % (HOME_FREE + 1)).replace('master33_part3.sh: OK', 'STOP: exists /x/tests_s12b'), 1),
             ('no df reading', (good % (HOME_FREE + 1)).replace('%d /home' % (HOME_FREE + 1), 'df: error'), 1),
             ('digest off by one character', (good % (HOME_FREE + 1)).replace(TABLE_SHA, wrong_digest), 1),
             ('digest line missing', (good % (HOME_FREE + 1)).replace('TESTS_PART3.sha256 ' + TABLE_SHA + '\n', ''), 1),
             ('real r21 output from X09', real, 0)]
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
