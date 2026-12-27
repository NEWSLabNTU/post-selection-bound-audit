"""Numbers for the CL1147 result report from two saved records (results, timing). Prints readings only. Usage: python -B numbers_abd.py <fetch record> <timing record> <out (new)>"""
import ast, json, re, sys
from datetime import datetime
from pathlib import Path
a, t = (Path(x).read_text(encoding='utf-8') for x in sys.argv[1:3]); L = []
def say(*x): L.append(' '.join(map(str, x))); print(L[-1])
job = a[a.index('== job.log'):]; at = lambda rx: datetime.fromisoformat(re.search(rf'^(\S+) {rx}', job, re.M).group(1))
J = lambda n: json.loads(re.search(rf'^== \S+/checks/{n} .*\n(\{{[\s\S]*?\n\}})$', a, re.M).group(1))
rc = re.findall(r'RUN_END (\S+) rc=(\d+)', job); say('RUNS', len(rc), 'with exit 0', sum(r == '0' for _, r in rc), '| comparisons with exit 0', len(re.findall(r'COMPARE_EXIT \d+ 0$', job, re.M)))
for s in (20261006, 20261007, 20261008):
    v = J(f'a_{s}.json'); r = v['reading']; say('A', s, 'rows', r['rows'], 'bitwise_equal', r['bitwise_equal'], 'first_choice_differs', r['top_differs_windows'], 'windows_over_1e-5', r['over_1e5_windows'], 'windows_over_1e-3', r['over_1e3_windows'], 'max_xy_m', f"{r['max_abs_xy_m']:.3g}", 'max_score', f"{r['max_abs_score']:.3g}",
        'median_m', f"{r['xy_quantiles_m']['0.5']:.3g}", 'p99_m', f"{r['xy_quantiles_m']['0.99']:.3g}", 'script_case', v['case'], 'negatives', sum(x == 'fails as required' for x in v['negatives'].values()), 'of', len(v['negatives']))
b = J('b.json')
for k in 'VR':
    r = b[k]; say('B', k, 'rows', r['rows'], 'bitwise_equal', r['bitwise_equal'], 'first_choice_differs', r['top_differs'], 'rows_over_1e-5', r['over_1e5'], 'rows_over_1e-3', r['over_1e3'], 'max_xy_m', f"{r['max_abs_xy_m']:.3g}")
d = J('d.json')
for k in '123':
    r = d[k]; say('D', k, 'processes per_s', r['together_per_s'], 'each', r['each_per_s'][0], 'ratio', r.get('ratio_to_one', 1), 'util', r['util_mean'], 'mem_MiB', r['mem_max_MiB'], 'minutes', round(r['together_seconds'] / 60, 1), 'rows equal to 12-11', sorted(set(r['rows_bitwise_equal_12_11'])))
for k in '123':
    S = re.findall(r'^\d{10} \d+ %, \d+ MiB, ([\d.]+) W apps (\d) load ([\d.]+)$', re.search(rf'^== \S+/checks/d_k{k}\.samples .*\n([\s\S]*?)\n\n', a, re.M).group(1), re.M); S = [x for x in S if x[1] == k]
    say('D_SAMPLES', k, 'n', len(S), 'watts_mean', round(sum(float(x[0]) for x in S) / len(S), 1), 'load_max', max(float(x[2]) for x in S), 'most processes on the card', max(int(x[1]) for x in S))
W = {m[0]: m for m in re.findall(r"^TIMING (a_2026100\d_p\d) windows (\d+) .* setup_s ([\d.]+) arm_wall_s \{'S0_0': ([\d.]+)\}", t, re.M)}; assert len(W) == 6
f, su = sum(float(m[3]) for m in W.values()) / 35148, sum(float(m[2]) for m in W.values()) / 35148; say('A_TIME per window: input preparation ms', round(su * 1e3, 1), 'forward ms', round(f * 1e3, 1))
say('CTRAIN_NDPNET estimate minutes', round((110562 * f + 36854 * 4.3e-3) / 60), 'from A forward time and 4.3 ms input per record (CL1148 trial); earlier estimate 56')
m = lambda x, y: round((at(y) - at(x)).total_seconds() / 60, 1)
say('WALL minutes A', m('gpu1 RUN_START a_20261006_p1', 'gpu1 ITEM A DONE'), 'B', m('gpu1 RUN_START b_0', 'gpu1 ITEM B DONE'), 'D', m('gpu0 RUN_START d_k1_p1', 'gpu0 ITEM D DONE'), '| gpu0 lane end', at('LANE_END gpu0').time(), 'gpu1 lane end', at('LANE_END gpu1').time())
Path(sys.argv[3]).open('x', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
