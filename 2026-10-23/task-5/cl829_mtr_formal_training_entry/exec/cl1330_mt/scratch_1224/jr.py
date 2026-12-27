import json, sys
from pathlib import Path
for x in Path(sys.argv[1]).read_text('utf-8').splitlines():
    d = json.loads(x)
    if d.get('type') == 'result':
        r = d.get('result')
        print('=====', d.get('agentId'), type(r).__name__)
        print(json.dumps(r, ensure_ascii=False, indent=1)[:int(sys.argv[2])])
