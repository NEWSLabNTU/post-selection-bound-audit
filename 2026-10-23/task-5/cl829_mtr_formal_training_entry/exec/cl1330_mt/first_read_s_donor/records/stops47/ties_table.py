"""From a look at the walk on 241 (many48's lines as printed there): the counts of identical forecasts per seed, and the margins of the two fits.
Usage: ties_table.py <look.txt> <out.txt>. Reads no ledger."""
import json
import re
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text('utf-8', 'replace').splitlines()
led, tru, bad = {}, {}, []
for x in t:
    m = re.match(r'\s*(\d+) s (ledger|truth) (\d{8})(?: (\w+))?\s+(\{.*\})\s*$', x)
    if not m:
        if re.search(r'\bs (ledger|truth) \d{8}', x):
            bad.append(x[:120])
        continue
    d = json.loads(m[5])
    if m[2] == 'ledger':
        led[m[3]] = d
    else:
        tru[(m[3], m[4])] = d
out = ['lines that could not be read %s' % bad]
for s, d in sorted(led.items()):
    out.append('ledger %s ' % s + ' | '.join('%s %s' % (k, d.get(k)) for k in ('windows', 'with_candidates', 'inputs', 'windows_with_equal_replacements', 'equal_groups', 'largest_group', 'replacements_in_groups',
               'windows_replacement_equals_S0', 'windows_S0_six_hold_equal_paths', 'inputs_whose_six_hold_equal_paths', 'inputs_with_tied_top_probability', 'S0_top1_outside_its_six', 'quantile_beside_a_whole_place', 'fold_sizes')))
    p = d['projection_inequalities']
    out.append('projection %s held for %d made-up truths | broken %s | largest excess mm %s' % (s, len(p['held']), p['broken'], max(p['worst_mm'].values()) if p['worst_mm'] else None))
apart, low = {}, {}
for (s, k), d in sorted(tru.items()):
    out.append('truth %s %s through %s | unequal %s | executed %s | untouched function agrees %s | best replacement not alone in %s windows | %s s' % (
        s, k, d.get('through'), d.get('unequal'), d.get('executed'), d.get('untouched_function_agrees'), d.get('windows_best_replacement_not_alone'), d.get('seconds')))
    for a, v in d.get('apart_mm', {}).items():
        apart[a] = max(apart.get(a, 0), v)
    for a, v in d.get('near', {}).items():
        low[a] = min(low.get(a, v), v) if a.endswith('gap') else low.get(a, 0) + v
out.append('truths %d | through %d | by seed %s' % (len(tru), sum(bool(d.get('through')) for d in tru.values()), {s: sum(k[0] == s for k in tru) for s in sorted({k[0] for k in tru})}))
out.append('two fits apart at most, mm %s' % json.dumps(apart, sort_keys=True))
out.append('nearest to deciding otherwise %s' % json.dumps(low, sort_keys=True))
Path(sys.argv[2]).write_text('\n'.join(out) + '\n', 'utf-8', newline='\n')
print('\n'.join(x[:420] for x in out))
