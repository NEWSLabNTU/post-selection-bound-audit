import json, sys
from pathlib import Path
x = json.loads(Path(sys.argv[1]).read_text('utf-8'))
x = x.get('result', x) if isinstance(x, dict) else x
for r in x:
    if r['lens'] in sys.argv[2:]:
        print('#####', r['lens'])
        for i, f in enumerate(r['findings'], 1):
            print('\n%d [%s] %s\n  SOURCE %s\n  CHANGE %s' % (i, f['severity'], f['sentence'], f['source'], f['change']))
