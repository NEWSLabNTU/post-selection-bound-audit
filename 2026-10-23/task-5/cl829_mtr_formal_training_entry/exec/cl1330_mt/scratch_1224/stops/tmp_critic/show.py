import json,sys
from pathlib import Path
b=Path(__file__).resolve().parent.parent/'rows'
for a in sys.argv[1:]:
    for r in json.loads((b/f'{a}.json').read_text('utf8')):
        print(f"## {r['id']} [{r['reached']}/{r['kind']}/{'T' if r['ties'] else '-'}] {', '.join(r['members'])}")
        for k in ('condition','meaning','source','stops','main_state','main_depends','way_on','label_free','checked','note'):
            print(f"  {k}: {r[k]}")
