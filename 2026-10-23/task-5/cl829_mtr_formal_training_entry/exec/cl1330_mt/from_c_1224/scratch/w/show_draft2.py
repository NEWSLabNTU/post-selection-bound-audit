import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_bytes())
d.pop('code');d.pop('conditions');d.pop('order_control')
print(json.dumps(d,ensure_ascii=False,indent=1))
