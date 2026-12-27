"""Tie the written flags to the program's own tally: seed.json controls.K1.acted (policies.second, from result.acted)
against the number of windows flagged as acting in the private rows (view F0-29).  Invented data only."""
import json, sys
from pathlib import Path
out = Path(sys.argv[1]); ok = True
for s in ('20261006', '20261007', '20261008'):
    rows = [json.loads(l) for l in (out / s / 'actions.jsonl').open('rb')]
    assert all(str(r['id']).startswith('fixture') for r in rows)
    k1 = json.loads((out / s / 'seed.json').read_bytes())['controls']['K1']['acted']
    n6 = sum(1 for r in rows if r['F0-29']['N6_abstain'] is False)
    sa = sum(1 for r in rows if r['F0-29']['S_abstain'] is False)
    good = (n6, sa) == (k1['N6|F0'], k1['S|F0'])
    ok &= good
    print('%s %s flags: N6 acting %d, S acting %d | K1 tally: N6|F0 %d, S|F0 %d' % ('OK  ' if good else 'FAIL', s, n6, sa, k1['N6|F0'], k1['S|F0']))
print('RESULT:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
