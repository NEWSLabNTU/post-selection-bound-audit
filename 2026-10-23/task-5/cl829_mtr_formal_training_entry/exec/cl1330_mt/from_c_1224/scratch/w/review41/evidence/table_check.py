"""Are the correction tables, the draws and the shared inputs of the made-up releases different between the seeds? Reads only."""
import json, sys
from pathlib import Path
V = Path(sys.argv[1])
for g in ('ppp', 'prp', 'rrr'):
    x = json.loads((V / ('varied_' + g) / 'parts.json').read_bytes())
    if g == 'ppp': print(json.dumps({k: (list(v) if isinstance(v, dict) else v) for k, v in x.items()})[:1500])
    for name in ('tables', 'table', 'corrections'):
        for at in (x, x.get('inputs', {})):
            t = at.get(name)
            if isinstance(t, dict): print(g, name, {k: json.dumps(v)[:200] for k, v in t.items()})
