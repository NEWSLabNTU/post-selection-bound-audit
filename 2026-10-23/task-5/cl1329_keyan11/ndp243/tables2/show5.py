# -*- coding: utf-8 -*-
"""PC, research 11. Prints the stored table readings in a readable form; nothing is computed beyond rounding and ranking. usage: python -I -B show5.py <result folder>"""
import json, sys
from pathlib import Path
R = Path(sys.argv[1]) / 'out'; g = lambda v, n=4: [round(x, n) for x in v]
if (R / 'rows.json').exists():
    d = json.loads((R / 'rows.json').read_text()); t = d['table_four']
    for i, r in enumerate(t['rows']):
        o = sorted(zip(r['first30_mm'], r['pairs'], r['sixty_mm']), reverse=True); print(f"ROW {i + 1} kind {r['kind']} distinct {r['distinct_results']} same first choice {r['first_choices_all_the_same']} farthest {r['farthest_pair']} mode {r['mode_of_the_largest']}")
        print('  first30 by size', [(p, round(a, 4), round(b, 3)) for a, p, b in o]); print('  by mode first30', g(r['largest_by_mode_first30_mm']), 'sixty', g(r['largest_by_mode_sixty_mm']))
        print('  by frame, that mode', g(r['by_frame_that_mode_sixty_mm'], 4)); print('  all modes the same as that mode over 30 frames', r['by_frame_all_modes_mm'] == r['by_frame_that_mode_mm'])
        v = sorted(r['first30_mm']); s = dict(zip(r['pairs'], r['first30_mm'])); print('  36 pairs: least', round(v[0], 4), 'median', round((v[17] + v[18]) / 2, 4), 'largest', round(v[-1], 4))
        for n in t['results']: w = [a for p, a in s.items() if n in p.split(' | ')]; print('   ', n, 'mean to the other eight', round(sum(w) / 8, 4), 'least', round(min(w), 4), 'largest', round(max(w), 4))
    print('SAME OBJECT', json.dumps(t['same_incoming_object'])); print('STRICT SAME', t['strict_formal_run_same_bytes_as_strict_zero_run'])
for s in (20261006, 20261007, 20261008):
    p = R / f'ledger_{s}.json'
    if not p.exists(): continue
    d = json.loads(p.read_text()); print('LEDGER', {k: v for k, v in d.items() if not k.startswith('table')})
    for k, v in d['table_one'].items(): print('  STEP', k, 'rows', v['rows'], 'windows', v['windows'], {a: (b['rows'], b['windows']) for a, b in v['by_kind'].items()}, 'span', v['span_mm'])
    for k in ('table_two_N1', 'table_two_N2'):
        if k in d: print('  ', k, json.dumps(d[k]))
