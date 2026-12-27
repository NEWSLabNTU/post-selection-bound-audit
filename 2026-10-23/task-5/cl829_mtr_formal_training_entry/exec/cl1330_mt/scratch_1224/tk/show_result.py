import json, sys
from pathlib import Path
t = Path(sys.argv[1]).read_text('utf-8')
i = t.find('[{"findings"')
r, _ = json.JSONDecoder().raw_decode(t[i:]) if i >= 0 else (json.loads(t)['result'], 0)
for k, a in enumerate(r):
    print('=====', k)
    for f in a['findings']:
        for n in ('severity', 'title', 'where', 'scenario', 'evidence', 'repair'):
            print(n.upper(), f[n])
        print()
    print('COVERED', a['covered'])
