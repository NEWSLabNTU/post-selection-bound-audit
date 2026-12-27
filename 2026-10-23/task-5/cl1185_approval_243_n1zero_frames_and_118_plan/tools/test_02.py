"""CL1185: tests of the two derived scripts on the PC. The embedded trial check is cut out of arm243_n1_02.sh and run on a real CHECK_ZERO record (ssh_log 7847) and on changed copies.
Also: the config differs in one field only; the two-window trial has 589 forwards by the cost table; nothing but the listed lines differs.
Usage: python -B test_02.py <CL1180 package folder> <derived folder> <ssh_log 7847 stdout.txt>"""
import copy, hashlib, json, re, subprocess, sys, tempfile
from pathlib import Path

src, out, rec = map(Path, sys.argv[1:4]); bad = 0


def case(name, observed, expected):
    global bad
    ok = observed == expected; bad += not ok; print('CASE', name, '| observed', observed, '| expected', expected, '|', 'OK' if ok else 'FAILED')


a, b = json.loads((src / 'code/config_N1.json').read_text()), json.loads((out / 'config_N1_02.json').read_text())
case('config fields that differ', sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k)), ['other_starter'])
needle = b['other_starter']
for f in ('runner.py', 'check_zero.py', 'total_zero.py', 'n0_ledger_r5.py'): case(f'the new field value does not occur in {f}', needle in (src / 'code' / f).read_text(encoding='utf-8'), False)
case('the new field value is not part of the tmux command line', needle in (out / 'arm243_n1_02.sh').read_text(encoding='utf-8'), False)
cost = json.loads((src / 'shards/COST.json').read_text()); two = (src / 'scripts/trial243_card_01.sh').read_text(encoding='utf-8'); lst = [x for x in ('84100db1b19f7ad0', '22a048dc419f2366')]
print('COST', {w: cost[w] for w in lst}); case('forwards of the two windows', sum(cost[w][0] for w in lst), 589)
t = (out / 'arm243_n1_02.sh').read_text(encoding='utf-8'); cfg = hashlib.sha256((out / 'config_N1_02.json').read_bytes()).hexdigest()
case('pins of the config digest, arm', t.count(cfg), 1); case('pins of the config digest, again', (out / 'again243_n1_02.sh').read_text(encoding='utf-8').count(cfg), 1)
case('mentions of the old config, arm', t.count('config_N1.json'), 0)
snip = re.search(r"python3 -B - \$J/trial/card_two\.json <<'PY'\n(.*?)\nPY\n", t, re.S).group(1)
line = next(x for x in rec.read_text(encoding='utf-8', errors='replace').splitlines() if x.startswith('CHECK_ZERO ')); base = json.loads(line[len('CHECK_ZERO '):]); base.update(rows=589, expected_rows=589)


def run(d):
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / 'c.json'; p.write_text(json.dumps(d)); r = subprocess.run([sys.executable, '-B', '-', str(p)], input=snip, capture_output=True, text=True); return r.returncode


def changed(f):
    d = copy.deepcopy(base); f(d); return run(d)


case('real record, rows set to 589', run(base), 0)
case('one row over 1e-3 m', changed(lambda d: d['gate'].update(over_1e3_rows=1)), 1)
case('one other first choice', changed(lambda d: d['gate'].update(top_differs_rows=1)), 1)
case('a negative that did not fail', changed(lambda d: d['negatives'].update(amplitude='DID NOT FAIL')), 1)
case('a negative is missing', changed(lambda d: d['negatives'].pop('amplitude')), 1)
case('a row is missing', changed(lambda d: d.update(rows=588)), 1)
case('exit 4', changed(lambda d: d.update(exit=4)), 1)
print('TOTAL failed', bad); sys.exit(1 if bad else 0)
