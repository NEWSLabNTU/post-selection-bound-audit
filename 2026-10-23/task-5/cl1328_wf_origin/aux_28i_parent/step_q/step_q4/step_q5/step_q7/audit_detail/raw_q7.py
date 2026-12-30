"""Only print original log excerpts. Never evaluate or execute logged expressions."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
R=D.parent/'records'
with (D/'records'/'raw_q7.txt').open('x', encoding='utf8', newline='\n') as out:
    for line in (R/'audit_q7.txt').read_text(encoding='utf8').splitlines()[-10:]:
        print(line,file=out)
    obj=json.loads((R/'calls2.json').read_bytes())
    for item in obj['calls']:
        if item['n'] in (11,12):
            print(item['n'],obj['common'][:item['prefix']]+item['cmd'],file=out)
