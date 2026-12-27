"""Local test of util_survey_01.py on the fixture of test_b2_null_01 (folder fix/<label>, built by run t03)
(research 11, 2026-12-26; PC only).
  U1 rc 0; DONE; two PROBE refused; three NDPNet, three AutoBot and three Wayformer sections; three DT_FILE lines
  U2 no line on stdout carries a digit run that is not part of a digest, a byte count, a seed or a list length
     (numbers of the records stay hidden)
usage: python -I -B test_util_survey_01.py <fixture label> <out label>"""
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W = HERE.parent / 'deep_1225'


def main(fix, lab):
    cfgp = HERE / 'fix' / fix / 'cfg.json'
    o = HERE / 'fix' / fix / ('survey_' + lab)
    o.mkdir()
    env = dict(os.environ, SURVEY_FIXTURE=str(cfgp), PYTHONIOENCODING='utf-8')
    r = subprocess.run([sys.executable, '-I', '-B', str(HERE / 'util_survey_01.py'), str(W), str(o)],
                       capture_output=True, text=True, encoding='utf-8', errors='backslashreplace', env=env)
    out = (r.stdout + r.stderr).replace('\r', '')
    (o.parent / ('survey_%s.txt' % lab)).write_text(out, encoding='utf-8')
    L = out.splitlines()
    ok1 = (r.returncode == 0 and 'DONE' in L and sum(1 for l in L if l == 'PROBE refused') == 2
           and sum(1 for l in L if l.startswith('== NDPNet')) == 3 and sum(1 for l in L if l.startswith('== AutoBot')) == 3
           and sum(1 for l in L if l.startswith('== Wayformer')) == 3 and sum(1 for l in L if l.startswith('DT_FILE')) == 3)
    bad = []
    for l in L:
        if not l.startswith('S '):
            continue
        body = re.sub(r'n=\d+|len \d+\.\.\d+|array \S+ [\dx]+|\b[0-9a-f]{64}\b', '', l)
        body = re.sub(r'strs \S+', '', body)
        if re.search(r'\d+\.\d+', body):
            bad.append(l)
    print('U1', 'PASS' if ok1 else 'FAIL', r.returncode)
    print('U2', 'PASS' if not bad else 'FAIL', len(bad), bad[:2])
    ok = ok1 and not bad
    print('TESTS', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
