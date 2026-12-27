import json, sys
from pathlib import Path
for x in Path(sys.argv[1]).read_text('utf-8').splitlines():
    x = json.loads(x)
    if x['type'] == 'result':
        print('=====', x['agentId'])
        r = x['result']
        print(r if isinstance(r, str) else json.dumps(r, ensure_ascii=False, indent=1))
