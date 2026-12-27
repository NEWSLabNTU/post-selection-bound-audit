"""PC, research 11. Report rows from compare.json of both shards: no number is typed by hand. usage: python -I -B rows4.py <result folder> [claim tag s18] [claim tag s17]"""
import json, sys
from pathlib import Path
D = Path(sys.argv[1]); tag = dict(s18=sys.argv[2] if len(sys.argv) > 2 else '', s17=sys.argv[3] if len(sys.argv) > 3 else '')
W = {'anomalous_window': '异常窗', 'control_window': '对照窗'}; N = {'s18': '第 18 片', 's17': '第 17 片'}
def merge(qs):  # passes that give the same reading share a row
    k = lambda q: (q['rows'], q['same_bytes'], q['max_coordinate_m'], q['max_score'], q['other_first_choice'], q['rows_with_other_path_bytes'], q['rows_with_other_score_bytes'], q['differ_in_bytes_but_not_in_value']); assert len({k(q) for q in qs}) == 1, [k(q) for q in qs]; return qs[0]
for s in ('s18', 's17'):
    p = D / s / 'compare.json'
    if not p.exists(): continue
    r = json.loads(p.read_text()); print('##', s, r['name'], 'class', r['class'])
    for w, g in r['windows'].items():
        rows = [('正式程序两遍之间', [g['same_path']['F1|F2']]), ('零幅路径两遍之间', [g['same_path']['Z1|Z2']]), ('两条路径之间（四组）', list(g['between_paths'].values())),
                ('正式程序对原正式账本', [g['against_formal_ledger'][f'{t}|formal'] for t in ('F1', 'F2')]), ('零幅路径对原正式账本', [g['against_formal_ledger'][f'{t}|formal'] for t in ('Z1', 'Z2')]),
                ('正式程序对原批', [g['against_original_batch'][f'{t}|batch'] for t in ('F1', 'F2')]), ('零幅路径对原批', [g['against_original_batch'][f'{t}|batch'] for t in ('Z1', 'Z2')])]
        for name, qs in rows:
            try: qs = [merge(qs)]
            except AssertionError as e: print('NOT THE SAME READING', s, w, name, e)
            for q in qs: print(f"| {N[s]}{W[w]} | {name} | {q['same_bytes']} / {q['rows']} | {q['max_coordinate_m'] * 1e3:.6f} | {q['max_score']:.3g} | {q['other_first_choice']} |" + (f" {tag[s]}" if tag[s] else ''))
        print('   class of this window alone', g['class_of_this_window_alone'], 'bytes only', [q['differ_in_bytes_but_not_in_value'] for x in ('same_path', 'between_paths', 'against_formal_ledger', 'against_original_batch') for q in g[x].values()])
