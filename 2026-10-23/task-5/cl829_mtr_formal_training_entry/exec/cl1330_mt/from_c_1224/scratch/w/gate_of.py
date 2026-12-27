import json,sys
from pathlib import Path
for s in (20261006,20261007,20261008):
    for p in sorted((Path(sys.argv[1])/('records_%d'%s)).glob('*/F_product*')):
        print(s, p.parent.name, p.name, json.dumps(json.loads(p.open('rb').readline())['gate'])[:700])
