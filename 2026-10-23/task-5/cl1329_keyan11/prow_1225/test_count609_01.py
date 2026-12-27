"""PC tests of count609_01.py and count609_check_01.py on a synthetic actions.jsonl (research 11, 2026-12-25).
Rows: 5 folds x 20 windows, 8 per fold with None, fold 2's 12 values all 'inf', one fold with 'nan' in 2 rows (so it
is mixed), finite tau one value per fold otherwise.  Cases: U1 counter + check PASS with the right totals and the
fold-2 'whole' fact; U2 a float in a line -> refused; U3 OPENED 2 -> refused; U4 the expected non-finite total off by
one -> refused; U5 STAT_SAME no -> refused.
usage: python -I -B test_count609_01.py <python.exe> <scratch dir>"""
import json
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count609_check_01 as K

PY, SCR = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(SCR, 'root609')
if os.path.exists(root):
    shutil.rmtree(root)
os.makedirs(os.path.join(root, 'restricted', '20261008'))
path = os.path.join(root, 'restricted', '20261008', 'actions.jsonl')
rows = []
for f in range(5):
    for i in range(20):
        if i < 8:
            v = None
        elif f == 2:
            v = 'inf'
        elif f == 4 and i < 10:
            v = 'nan'
        else:
            v = 0.1 * (f + 1)
        rows.append({'id': '%d-%d' % (f, i), 'fold': f, 'action_ade': [1.0, 2.0], 'F0-29': {'N6_threshold': v}})
with open(path, 'w', encoding='utf-8', newline='\n') as fh:
    for r in rows:
        fh.write(json.dumps(r) + '\n')
r = subprocess.run([PY, '-I', '-B', os.path.join(HERE, 'count609_01.py'), path, root], capture_output=True, text=True)
out = r.stdout
open(os.path.join(SCR, 'count609_synth_out.txt'), 'w', encoding='utf-8').write(out + r.stderr)
results = []


def case(name, ok, detail):
    results.append(ok)
    print('%s %s %s' % (name, 'PASS' if ok else 'FAIL', detail.replace('\n', ' / ')[:300]))


def run(text, nonfinite=14):
    try:
        return 'PASS', K.check(text, path, 100, 40, nonfinite)
    except K.Refused as e:
        return 'REFUSED ' + e.args[0], None


st, facts = run(out)
ok = (r.returncode == 0 and st == 'PASS' and
      any(x.startswith('FACT fold 2 replaceable=12 nonfinite=12 inf=12') and x.endswith('nonfinite_part=whole')
          for x in facts) and
      any(x.startswith('FACT fold 4 ') and x.endswith('nonfinite_part=mixed') for x in facts) and
      'FACT folds 5 folds_with_nonfinite 2' in facts)
case('U1 good', ok, st + ' ' + ' | '.join(facts or []) + ' rc=%d %s' % (r.returncode, r.stderr[-200:]))
st, _ = run(out.replace('FOLDS 5', 'FOLDS 5 0.5'))
case('U2 float in a line', st.startswith('REFUSED line shape'), st)
st, _ = run(out.replace('OPENED 1 ', 'OPENED 2 /x '))
case('U3 two opened', st.startswith('REFUSED'), st)
st, _ = run(out, nonfinite=13)
case('U4 total off by one', st.startswith('REFUSED non-finite total'), st)
st, _ = run(out.replace('STAT_SAME yes', 'STAT_SAME no'))
case('U5 stat changed', st == 'REFUSED stat', st)
print('TESTS %d/%d PASS' % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
