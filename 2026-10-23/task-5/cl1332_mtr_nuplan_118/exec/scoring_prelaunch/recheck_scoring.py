"""Independent re-check of the assembled application: numbers in the text against the raw records, read here with other code than the builder used; and nothing forbidden in the text.
usage: recheck_scoring.py APPLY.md WALK.md EVIDENCE.md"""
import ast
import json
import re
import sys
from pathlib import Path

A, W, V = (Path(p).read_text(encoding='utf-8') for p in sys.argv[1:4])
body = A.split('```claims')[0]
R = Path(__file__).resolve().parents[3] / 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
raw = lambda n: (R / n).read_text(encoding='utf-8', errors='replace').splitlines()


def tagged(name, tag):
    hit = [x for x in raw(name) if x.startswith(tag + ' ') and '{' in x]
    assert len(hit) == 1, (name, tag, len(hit))
    return json.loads(hit[0][hit[0].index('{'):])


ALL, F10, EX = 'score_gates_lookc_readall_02.txt', 'score_gates_facts_10.txt', 'score_gates_lookc_near_extra.txt'
done = []


def ok(name, c):
    done.append(bool(c))
    print('PASS' if c else 'FAIL', name)


row = lambda head: [x for x in body.split('\n') if x.startswith('|' + head)][0].split('|')
ints = lambda s: [int(x.replace(',', '')) for x in re.findall(r'(?<![\w.])\d[\d,]*(?![\w.]*\.\d)', re.sub(r'\[[CN]\d+\]', '', s))]
for col, s in ((2, '06'), (3, '07')):
    b, c, n, t, p = tagged(F10, 'B10 ' + s), tagged(ALL, 'CAUSE ' + s), tagged(ALL, 'NEAR ' + s), tagged(ALL, 'T3 ' + s), tagged(ALL, 'PACKING ' + s)
    ok(s + ' order row', ints(row('打乱周围车的槽位次序')[col]) == [b['orders'], b['over_1mm'], 1, round(b['max_xy_mm']), b['top1_changes']])
    ok(s + ' three independent runs give the same count over 1 mm', b['over_1mm'] == c['facts']['over_1mm_32'] == n['facts']['over_1mm_32'] and b['top1_changes'] == c['facts']['top1_changes32'] == n['facts']['top1_changes'])
    ok(s + ' double precision row', ints(row('打乱次序超线的查因一')[col]) == [round(c['facts']['max_gap64_mm'])] and [c['rules'][k] for k in ('D1', 'D2', 'D3', 'D4')] == [True, False, False, True])
    ok(s + ' neighbour row', '四条全过' in row('打乱次序超线的查因二')[col] and n['status'] == 'pass' and all(n['rules'].values()) and len(n['rules']) == 4)
    ok(s + ' padding row', t['status'] == 'invariant' and all(v['changed'] == 0 and v['max_xy_mm'] == 0 for v in t['table'].values()) and ints(row('空槽位')[col]) == [t['table']['A P1']['inputs'], t['table']['B P1']['inputs']] and '逐位相同' in row('空槽位')[col])
    ok(s + ' repeat row', t['repeat_bitwise'] and ints(row('同一输入再跑一遍')[col]) == [t['table']['A R0prime']['compared'] + t['table']['B R0prime']['compared']])
    ok(s + ' packing row', ints(row('装批比较回执')[col]) == [round(p['max_xy_mm']), p['top1_flips']] and p['status'] == 'hold' and p['actions'] == 2563170)
    x = tagged(EX, 'TOP1 ' + s)['worst_order_mean_shift_mm']
    cells = [z for z in body.split('\n') if z.startswith('|%s|' % s) and '百分位' not in z and 'mm|' in z][0].split('|')
    ok(s + ' first-choice shift row', cells[2:5] == ['%.4f mm' % x['median'], '%.1f mm' % x['p99'], '%.0f mm' % x['max']] and ints(cells[5]) == [3200, x['over_1']])
g, n6, n7 = tagged(ALL, 'GEO 06+07')['facts'], tagged(ALL, 'NEAR 06')['facts'], tagged(ALL, 'NEAR 07')['facts']
para = body.split('### 打乱次序为什么超线')[1].split('**对打分的')[0]
for name, v in (('orders', g['orders']), ('changed orders', g['orders_changed']), ('changed rows', g['rows_changed']), ('exact ties', g['rows_exact_tie']), ('unchanged orders', g['orders'] - g['orders_changed'])):
    ok('paragraph holds ' + name, format(v, ',') in para)
ok('every exchanged neighbour is a tied map polyline', g['rows_changed'] == g['rows_tied'] == g['rows_map_only'] and g['max_spread'] < 1e-7)
ok('no excess without an exchange in double precision', n6['over_1mm_64_without_change'] == n7['over_1mm_64_without_change'] == 0 and max(n6['max_gap64_quiet_mm'], n7['max_gap64_quiet_mm']) < 2e-10)
ok('original neighbours cure it in double precision', max(n6['max_64_forced_mm'], n7['max_64_forced_mm']) < 1.5e-10)
ok('single precision remainder', (n6['over_1mm_32_forced'], n7['over_1mm_32_forced']) == (0, 1) and '%.1f mm' % n7['max_32_forced_mm'] in para)
T = [json.loads(x[5:]) for x in raw('score_gates_lookc_01.txt') if x.startswith('T124 {')][0]
ok('input checks row', ints(row('输入对不对')[2]) == [T['windows'], T['actions']] and T['status'] == 'pass' and T['T2_not_restored'] == T['T4_actions_wrong'] == 0)
for name, s in (('apply', A), ('walk', W), ('evidence', V)):
    t = s.split('```claims')[0]
    ok(name + ': no placeholder left, no action declared, not a release', not re.search(r'(?<!\{)\{[A-Z]', t) and '\nAction: none\n' in t and ('不请求现在开标签' in t or '不放行' in t))
    ok(name + ': no unfinished words', not re.search(r'TODO|待填|XXX', t))
ok('timeline sums', abs(1.8 + 2.2 + 10.4 + 5.0 - 19.4) < 1e-9 and '19.5 到 36.0' in body and abs(1.8 + 3.5 + 23.2 + 7.4 - 35.9) < 1e-9)
print('RECHECK', 'PASS' if all(done) else 'FAIL', '%d/%d' % (sum(done), len(done)))
sys.exit(0 if all(done) else 1)
