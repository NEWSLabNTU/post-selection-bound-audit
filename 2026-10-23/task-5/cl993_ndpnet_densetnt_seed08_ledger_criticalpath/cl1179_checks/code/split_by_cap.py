"""CL1179 item 1: the window differences of each pair of S0 sets, counted apart for windows whose map search meets the cap of 300 and for the others. CPU, no labels.
Usage: python -B split_by_cap.py <windows.jsonl> <folder with the count files> <out.txt, new> <name=per-window file> ..."""
import json, sys
from pathlib import Path
import numpy as np

names = [json.loads(x)['window_id'] for x in Path(sys.argv[1]).read_text().splitlines()]; rows = [json.loads(x) for p in sorted(Path(sys.argv[2]).glob('part_*.jsonl')) for x in p.read_text().splitlines()]
cap = {r['window_id']: r for r in rows}; assert len(rows) == len(cap) == len(names) == 5858 and set(cap) == set(names), 'a window is missing, double or unknown'
over = {w for w, r in cap.items() if r['polygons_over']}; assert over == {w for w, r in cap.items() if r['most'] > 300}; lines = []
most = np.array([cap[w]['most'] for w in names]); share = np.array([cap[w]['polygons_over'] / cap[w]['polygons'] for w in over])
lines.append(f'CAP windows {len(names)} at_cap {len(over)} percent {100 * len(over) / len(names):.1f} most_neighbours_max {most.max()} median {np.median(most):.0f} polygons_over_the_cap_share_in_those_windows median {np.median(share):.3f} max {share.max():.3f}')
stat = lambda g: f'windows {len(g)} bitwise_equal {sum(r["bitwise"] for r in g)} first_choice_differs {sum(r["top_differs"] for r in g)} over_1e-5 {sum(r["xy_m"] > 1e-5 for r in g)} over_1e-3 {sum(r["xy_m"] > 1e-3 for r in g)} median_m {np.median([r["xy_m"] for r in g]):.2e} p99_m {np.quantile([r["xy_m"] for r in g], .99):.2e} max_m {max(r["xy_m"] for r in g):.3e}'
for a in sys.argv[4:]:
    n, f = a.split('=', 1); r = [json.loads(x) for x in Path(f).read_text().splitlines()]; assert {x['window_id'] for x in r} == set(names) and len(r) == 5858
    A, B = [x for x in r if x['window_id'] in over], [x for x in r if x['window_id'] not in over]; lines += [f'{n} all {stat(r)}', f'{n} at_cap {stat(A)}', f'{n} below_cap {stat(B)}']
Path(sys.argv[3]).open('x').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
