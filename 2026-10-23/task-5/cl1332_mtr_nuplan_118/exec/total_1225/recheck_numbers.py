"""Second reading of the numbers that go into the four documents: read straight from the fetched logs, with other expressions than make_fill.py uses, and compare with FILL.json."""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
F = json.loads((H / 'FILL.json').read_text(encoding='utf-8'))
L = lambda n: (H / 'records' / n).read_text(encoding='utf-8').splitlines()
bad = []
def same(what, a, b):
    print('SAME' if a == b else 'DIFFERENT', what, a, b)
    if a != b: bad.append(what)
for s in ('06', '07'):
    t, secs, peak, low = L('full_s%s.log' % s), 0.0, [], []
    if not any('FULL_END' in x for x in t): print('not finished', s); bad.append('open ' + s); continue
    for x in t:
        if x.startswith('COST '):
            d = json.loads(x[x.index('{'):]); secs += d['seconds']; peak.append(d['largest_process_GiB']); low.append(d['least_available_GiB'])
    n = sum(x.startswith('PASS ') for x in t); said = [x for x in t if x.startswith('REHEARSAL PASS')][0].split()[2]
    same('checks ' + s, '%d/%d' % (n, n), said); same('no FAIL ' + s, sum(x.startswith('FAIL') for x in t), 0)
    same('checks in text ' + s, F['FULL' + s].split()[0], str(n))
    same('hours in text ' + s, re.search(r'用时 ([0-9.]+) 小时', F['FULL' + s]).group(1), '%.1f' % (secs / 3600))
    same('memory in text ' + s, re.search(r'最多用 ([0-9.]+) GiB', F['FULL' + s]).group(1), '%.1f' % max(peak))
    r9 = [json.loads(x[x.index('{'):]) for x in t if x.startswith('PASS R09 ')]
    same('recomputed ledgers ' + s, [d['actions'] for d in r9], [2563170, 2563170]); print('   largest difference mm', max(d['max_error_mm'] for d in r9), max(d['max_endpoint_error_mm'] for d in r9))
t = L('n6.log')
sec = [float(v) for v in [x for x in t if 'FACT item seconds' in x][0].split('workers:')[1].split(';')[0].split()]
act = int([x for x in t if 'FACT 324 windows' in x][0].split('windows, ')[1].split()[0])
import math
up = lambda v: '%.1f' % (math.floor(v * 10) / 10 + 0.1)
same('N6 minutes one packing', F['N6_MIN'], up(sum(sec) * 4975485 / act / 120)); same('N6 minutes both', F['N6_MIN6'], up(sum(sec) * 4975485 / act / 60))
same('N6 no FAIL', sum(' FAIL ' in x for x in t), 0)
c = L('chain.log')
u = L('sup.log'); k = L('kept.log'); u2 = L('sup2.log')
if 'RESULT: PASS' in u2 and 'SUP_END' in u and 'CHAIN_END' in c:
    same('chain one FAIL', [x.split('FAIL ')[1] for x in c if ' FAIL ' in x and 'RESULT' not in x], ['SELFTEST top1 = kept position 0 is seen {}']); same('supplement one FAIL', [x.split('FAIL ')[1].strip() for x in u if ' FAIL ' in x and 'RESULT' not in x], ['J5 the endpoint numbers are marked descriptive and stay out of the statistics']); same('supplement 02 no FAIL', sum('FAIL' in x for x in u2), 0); same('supplement 02 lines', sum(x.startswith('PASS ') for x in u2), 11); n = sum(re.match(r' *\d+ PASS ', x) is not None for x in c)
    same('chain checks', list(re.search(r'([0-9]+) 项核对过了 ([0-9]+) 项', F['CHAIN_LINE']).groups()), [str(n + 1), str(n)])
    same('kept lists', [x.split('|')[1].split()[-1] for x in k if x.startswith('COUNT p')], ['0', '0']); same('actions counted', sum(int(x.split('actions ')[1].split()[0]) for x in k if x.startswith('COUNT p')), 5126340)
    same('four comparisons', sorted(x.split(' PASS ')[1][:2] for x in u if ' PASS J' in x), ['J1', 'J2', 'J3', 'J4'])
    for tag, key in (('S2', 'SEEN2'), ('S3', 'SEEN3')):
        x, = [x for x in u if ' PASS %s ' % tag in x]; same('windows ' + tag, F[key].split()[0].replace(',', ''), x.split('really changed ')[1].split(';')[0])
    a = [x for x in c if 'COST apply good rc 0' in x][0].split()[-1]; j = [x for x in c if 'COST join join_r2_good rc 0' in x or 'COST join r2_good rc 0' in x][0].split()[-1]
    print('   scaled minutes', float(a) * 4975485 / 2563170 / 60, F['APPLY_TIME'], float(j) * 4975485 / 2563170 / 60, F['JOIN_TIME'])
    print('   apply seconds', a, 'join seconds', j, '|', [x for x in F['CHAIN_TABLE'].split('\n') if '用时' in x])
else:
    print('chain not finished'); bad.append('open chain')
print('RECHECK', 'PASS' if not bad else 'OPEN %s' % bad)
