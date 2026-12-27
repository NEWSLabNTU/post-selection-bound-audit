"""Shapes needed for the closed lists: suppressed marks, support, executed, one chosen row per arm, statistics member."""
import json
from pathlib import Path
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff6')
J = lambda p: json.loads(p.read_bytes().partition(b'\n')[0])
d = J(W / 's07/F_projection')['document']
print('suppressed', type(d['suppressed']).__name__, str(d['suppressed'])[:600])
print('support', str(d['support'])[:900])
print('top', sorted(d))
p = J(W / 's07/F_product')
print('executed', p['executed']); print('gate', p['gate'])
t = J(W / 's07/F_statistics')
for k, v in t['choices'].items(): print(k, json.dumps(v[0])[:500])
for q in ('jointA', 'jointB'):
    m = json.loads((W / q / 'aggregate/MTR_F_STATISTICS_PRIVATE.json').read_bytes())
    print(sorted(m), {k: type(v).__name__ for k, v in m['beside_the_tables'].items()})
    b = m['beside_the_tables']
    print({k: str(b[k])[:300] for k in b if k not in ('item_12a', 'native_top1')})
e = json.loads((W / 'jointA/aggregate/MTR_F_EXIT.json').read_bytes()); print(sorted(e)); print(json.loads((W / 'jointA/aggregate/MTR_F_PROJECTION_PRIVATE.json').read_bytes()).keys())
