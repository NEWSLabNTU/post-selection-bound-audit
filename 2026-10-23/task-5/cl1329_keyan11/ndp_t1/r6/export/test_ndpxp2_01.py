"""Own test of ndpxp2.py's table logic on synthetic data (research 11, 2026-12-25; PC only).
Made from test_ndpxp1_01.py: the fixture's 'compare' entries now have the writer's real shape (t1_iso.compare():
'rows' is a list of row-label strings), built by calling t1_iso.compare() itself (imported by path from ..\host241).
  P5 compare built by t1_iso.compare on two summaries that differ in one row: the export carries leaves, differ 1,
     same_structure true and that one label; a compare whose 'rows' is a number stops (Hold).
Source of a realistic CL176 block: the local synthetic rejoin output rejoin_work04_run03/G0/joint.json (test_rejoin_04,
synthetic truth).  Builds a posthoc_cl176.json-shaped pair from it and checks:
  P1 three identical summaries: every field of every row comes out as one value with independent_of_choice true,
     equal to the source row's field (through ndpx4.table).
  P2 one number of rule ledger_last raised by 0.5: that field comes out as range [v, v + 0.5], reading null, every
     other field unchanged; a change of 5e-10 stays one value (tolerance 1e-9).
  P3 nothing of the 'ties' detail leaves: the window id string and the positions are absent from the canonical output;
     the counts are windows 2, incidences 3, kinds row 1 / column 1 / mixed 1, inside_duplicate_group 2.
  P4 a summary missing for one rule stops (Hold).
usage: python -I -B test_ndpxp2_01.py <G0 joint.json>"""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ndpx3 as X
import ndpx4 as X4
import ndpxp2 as P
import importlib.util
_spec = importlib.util.spec_from_file_location('t1_iso_for_test', os.path.join(HERE, '..', 'host241', 't1_iso.py'))
ISO = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ISO)

src = json.load(open(sys.argv[1], encoding='utf-8'))
key = sorted(src['extension']['pairs'])[0]
c176 = src['extension']['pairs'][key]['cl176']
results = []


def check(name, ok, info=''):
    results.append((name, bool(ok), info))


def pair(summaries, ties=None, cmp=None):
    if cmp is None:
        cmp = {'%s vs %s' % (x, y): ISO.compare(summaries[x], summaries[y])
               for x, y in (('cl168_order', 'ledger_first'), ('ledger_first', 'ledger_last'),
                            ('cl168_order', 'ledger_last')) if x in summaries and y in summaries}
    return dict(summaries=summaries, compare=cmp,
                ties=ties if ties is not None else [],
                by_rule={r: dict(recon_ok=True, positive_ties=1) for r in P.RULES})


ref = X4.table(c176, 'ref')['rows']
t1 = P.pair_table(pair({r: copy.deepcopy(c176) for r in P.RULES}), key)
ok = t1['same_row_labels'] and set(t1['rows']) == set(ref)
bad = []


def same(merged, orig, where):
    if type(orig) is dict and 'independent_of_choice' not in merged:
        if sorted(merged) != sorted(orig):
            bad.append(where)
        for a in orig:
            same(merged[a], orig[a], where + (a,))
    elif not (merged.get('independent_of_choice') is True and merged.get('value') == orig):
        bad.append(where)


for lab, row in t1['rows'].items():
    if sorted(row) != sorted(ref[lab]):
        bad.append((lab, 'fields'))
    for f, v in row.items():
        same(v, ref[lab][f], (lab, f))
check('P1 identical rules give one value per field', ok and not bad, str(bad[:3]))

# P2: find a row with a numeric field
target = None
for i, r in enumerate(c176['tables']):
    for f, v in r.items():
        if f not in ('table', 'item', 'direction', 'stat') and type(v) in (int, float) and type(v) is not bool:
            target = (i, f, v)
            break
    if target:
        break
i, f, v = target
S = {r: copy.deepcopy(c176) for r in P.RULES}
S['ledger_last']['tables'][i][f] = v + 0.5
S['ledger_first']['tables'][i][f] = v + 5e-10 if type(v) is float else v
lab = 'T%s | %s | %s | %s' % tuple(c176['tables'][i][k] for k in ('table', 'item', 'direction', 'stat'))
t2 = P.pair_table(pair(S), key)
cell = t2['rows'][lab][f]
others = all(w.get('independent_of_choice') is True for l2, row in t2['rows'].items() for f2, w in row.items()
             if (l2, f2) != (lab, f) and 'independent_of_choice' in w)
check('P2 a 0.5 change gives the range and no reading; others one value', cell.get('range') == [v, v + 0.5]
      and cell.get('reading', 'x') is None and cell.get('independent_of_choice') is False and others, json.dumps(cell))

ties = [dict(seed=20261006, window='WINDOW_ID_SECRET', positions=[3, 4], L=5, duplicate_group=True),
        dict(seed=20261006, window='WINDOW_ID_SECRET', positions=[2, 7], L=5, duplicate_group=True),
        dict(seed=20261007, window='OTHER_WINDOW', positions=[1, 7], L=5, duplicate_group=False)]
t3 = P.pair_table(pair({r: copy.deepcopy(c176) for r in P.RULES}, ties), key)
blob = X.canon(dict(posthoc={key: t3}))
check('P3 no tie detail leaves; counts right', b'WINDOW_ID_SECRET' not in blob and b'OTHER_WINDOW' not in blob
      and b'positions' not in blob and t3['ties'] == dict(windows=2, incidences=3, kinds=dict(row=1, column=1, mixed=1),
                                                           inside_duplicate_group=2), json.dumps(t3['ties']))
S4 = {r: copy.deepcopy(c176) for r in P.RULES[:2]}
try:
    P.pair_table(pair(S4), key)
    stopped = False
except X.Hold:
    stopped = True
check('P4 a missing rule stops', stopped)
# P5: the writer's own compare on two summaries differing in one row; and a numeric 'rows' must stop
S5 = {r: copy.deepcopy(c176) for r in P.RULES}
S5['ledger_last']['tables'][i][f] = v + 0.5
t5 = P.pair_table(pair(S5), key)
c5 = t5['compare']['ledger_first vs ledger_last']
want_lab = 'T%s %s | %s | %s' % tuple(c176['tables'][i][k] for k in ('table', 'item', 'direction', 'stat'))
ok5 = (c5['differ'] == 1 and c5['same_structure'] is True and c5['rows'] == [want_lab]
       and t5['compare']['cl168_order vs ledger_first']['differ'] == 0 and t5['independent_of_choice_all'] is False)
try:
    P.pair_table(pair(S5, cmp={'a vs b': dict(leaves=10, differ=0, same_structure=True, rows=61)}), key)
    held = False
except X.Hold:
    held = True
check('P5 writer-shaped compare passes with its row label; numeric rows stops', ok5 and held, json.dumps(c5))
for name, ok, info in results:
    print('TEST', 'PASS' if ok else 'FAIL', name, '' if ok else info)
print('TEST_RESULT', 'PASS' if all(ok for _, ok, _ in results) else 'FAIL', len(results))
