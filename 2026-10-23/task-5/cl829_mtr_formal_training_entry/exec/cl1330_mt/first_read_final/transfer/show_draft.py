import json, sys
from pathlib import Path
d = json.loads(Path(sys.argv[1]).read_bytes())
print(list(d))
for k in ('inputs', 'counts', 'science', 'interpreter', 'host', 'uid', 'root', 'spare_root', 'kind', 'labels', 'purpose', 'tables'):
    print(k, json.dumps(d.get(k))[:900])
print(json.dumps(d['ledgers']['20261006'])[:2500])
