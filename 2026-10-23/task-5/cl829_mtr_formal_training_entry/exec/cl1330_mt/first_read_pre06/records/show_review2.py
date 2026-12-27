import json, sys
from pathlib import Path
x = json.loads(Path(sys.argv[1]).read_text('utf-8'))
x = x.get('result', x) if isinstance(x, dict) else x
for r in x:
    if r['lens'] in sys.argv[2:]:
        print('#####', r['lens'], '\nCHECKED', r['checked'])
        for i, f in enumerate(r['findings'], 1):
            print('\n%d [%s] %s\n  P %s\n  E %s\n  F %s' % (i, f['weight'], f['place'], f['problem'], f['evidence'], f['fix']))
