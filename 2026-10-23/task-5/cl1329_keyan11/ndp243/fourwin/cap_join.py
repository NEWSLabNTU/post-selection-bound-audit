"""PC, research 11: section 5 item 3 of SUPP_KEYAN11_243_NDPNET_FOURWIN_20261219. Joins the windows of tables.json with the stored per-window neighbour counts of CL1179 (read only).
usage: python -I -B cap_join.py <T5> <tables.json> <out.json, new>"""
import json, sys
from pathlib import Path
T, tab, out = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3])
P = T / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1179_checks/data/cap'
cap = {r['window_id']: r for p in sorted(P.glob('part_*.jsonl')) for r in map(json.loads, p.read_text().splitlines())}
assert len(cap) == 5858 and all((r['polygons_over'] > 0) == (r['most'] > 300) for r in cap.values())
four = {'s17 anomalous': 'f9ddd18263a72c3b', 's17 control': '6e4a69d991da93d6', 's18 anomalous': '76f1bc45d2c38b32', 's18 control': 'c48b35425cee5aa6'}
hit = lambda w: cap[w]['polygons_over'] > 0
def count(ws): return dict(windows=len(ws), at_the_cap=sum(map(hit, ws)))
res = dict(all_windows=count(list(cap)), four={k: dict(window=w, at_the_cap=hit(w), polygons=cap[w]['polygons'], most_neighbours=cap[w]['most'], polygons_over=cap[w]['polygons_over']) for k, w in four.items()})
for led in ('N2_20261006', 'N1_20261006', 'N1_20261007', 'N1_20261008'):
    r = tab[led]; res[led] = {k: count([w for w in r[k]]) for k in ('other_first_choice_windows', 'windows_over_gate_line_or_other_choice', 'windows_first30_over_1e4')}
w = [x for x in tab['N2_20261006']['windows_over_gate_line_or_other_choice'] if x not in four.values()]; res['N2_06 other windows over the gate line or with another first choice'] = dict(count(w), each=[dict(window=x, at_the_cap=hit(x), most_neighbours=cap[x]['most']) for x in w])
out.open('x').write(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))
