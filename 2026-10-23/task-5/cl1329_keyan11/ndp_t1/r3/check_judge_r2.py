"""Check of t1_judge_r2.py on the PC walk outputs (research 11, 2026-12-23).  Plan ACCEPTANCE_PLAN_FLAG_COUNTS_20261223.md.
Invented data only: out_r6q_good01 and out_r6q_fault01 (walk_t1_r6q.py, entry r3).  Negative copies go to a new
folder judge_r2_neg01 (must not exist).  Prints counts and verdicts only.

usage: check_judge_r2.py <ndp_t1/r3 folder>
"""
import ast
import contextlib
import io
import json
import re
import shutil
import sys
from pathlib import Path

R3 = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(R3), str(R3.parent)]
import t1_judge as old
import t1_judge_r2 as new

bad = []


def check(ok, what):
    print('OK  ' if ok else 'FAIL', what)
    if not ok:
        bad.append(what)


def run(out):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = new.main(out)
    return rc, buf.getvalue().splitlines()


LINE = re.compile(r'^FLAGS \d{8} (F0-29|F0-36-weight6): rows \d+; N6_abstain missing \d+, bad \d+; '
                  r'S_eligible missing \d+, bad \d+(; all missing)?$')
OTHER = re.compile(r'^(JOINT PROJECTION: .*|FLAGS \d{8}: (no private rows file|unreadable rows \d+)|RESULT: .*)$')


def fmt_ok(lines):
    return all(LINE.match(l) or OTHER.match(l) for l in lines) and not any('fixture' in l for l in lines)


def src(mod):
    tree = ast.parse(Path(mod.__file__).read_text(encoding='utf-8'))
    f, = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'judge']
    return ast.dump(f)


# F3: judge copied unchanged.
check(src(old) == src(new), 'F3 judge() in t1_judge_r2 has the same syntax tree as t1_judge.judge')

for name, expect in (('out_r6q_good01', 0), ('out_r6q_fault01', 25)):
    out = R3 / name
    j = json.loads((out / 'joint.json').read_bytes())
    check(old.judge(j) == new.judge(j), 'F3 %s: new judge returns exactly what the old judge returns' % name)
    counts, lines = new.flag_counts(out)
    for line in lines:
        print('    ' + line)
    six = [(s, v) for s in new.SEEDS for v in new.VIEWS]
    good = all(counts[s] is not None and counts[s]['rows'] == 25 and counts[s]['unreadable'] == 0
               and all(counts[s]['views'][v][f] == dict(missing=expect, bad=0) for f in new.FIELDS)
               for s, v in six)
    check(good, 'F1 %s: all six seed-view pairs report rows 25, both fields missing %d, bad 0' % (name, expect))
    if expect == 25:
        check(sum(l.endswith('; all missing') for l in lines) == 6, 'F1 %s: all six lines say all missing' % name)
    else:
        check(not any(l.endswith('; all missing') for l in lines), 'F1 %s: no line says all missing' % name)
    rc, printed = run(out)
    check(rc == 0 and printed[-1].startswith('RESULT: PASS'), 'F6 %s: exit 0, RESULT: PASS' % name)
    check(fmt_ok(printed), 'F2 %s: every printed line has the fixed count format, no window id' % name)

# F4, F5: negative copies.
neg = R3 / 'judge_r2_neg01'
if neg.exists():
    sys.exit('judge_r2_neg01 exists; refusing')
shutil.copytree(R3 / 'out_r6q_good01', neg)
p = neg / '20261007' / 'actions.jsonl'
rows = [json.loads(l) for l in p.read_bytes().splitlines() if l.strip()]
del rows[0]['F0-29']['N6_abstain']
rows[1]['F0-36-weight6']['S_eligible'] = 'yes'
p.write_bytes(b''.join(json.dumps(r).encode() + b'\n' for r in rows))
counts, lines = new.flag_counts(neg)
for line in lines:
    print('    ' + line)
got = {(s, v, f): counts[s]['views'][v][f] for s in new.SEEDS for v in new.VIEWS for f in new.FIELDS}
want = {k: dict(missing=0, bad=0) for k in got}
want[(20261007, 'F0-29', 'N6_abstain')] = dict(missing=1, bad=0)
want[(20261007, 'F0-36-weight6', 'S_eligible')] = dict(missing=0, bad=1)
check(got == want, 'F4 one deleted N6_abstain counted as missing 1 there only; one string S_eligible counted as bad 1')
shutil.rmtree(neg / '20261008')
counts, lines = new.flag_counts(neg)
rc, printed = run(neg)
check(counts[20261008] is None and 'FLAGS 20261008: no private rows file' in printed and rc == 0
      and printed[-1].startswith('RESULT: PASS'), 'F5 missing seed folder reported, no crash, result follows judge only')
check(fmt_ok(printed), 'F2 negative copy: fixed format, no window id')

print('RESULT:', 'PASS' if not bad else 'FAIL (%d)' % len(bad))
sys.exit(0 if not bad else 1)
