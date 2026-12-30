from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
R=D/'records'
with (R/'raw_plan_columns.txt').open('x',encoding='utf-8') as f:
    for name in ('PLAN_LOCATIONS.tsv','PLAN_OBSERVE.tsv'):
        print(name,file=f)
        print((D/name).read_text(encoding='utf-8'),file=f)
    for line in (D/'audit_29n.py').read_text(encoding='utf-8').splitlines()[97:100]:
        print(line,file=f)
    for item in json.loads((R/'commands_29n.json').read_bytes())['files']:
        if item['key'] in ('C1782','C1789'):
            print(item,file=f)
    for name in ('make56.py','check_observe.py'):
        print(name,sha256((D/name).read_bytes()).hexdigest(),file=f)
