from pathlib import Path
import json
D=Path(__file__).resolve().parent/'records'
for j in range(6):
    for raw in (D/f'cmd{j}.jsonl').read_text(encoding='utf8').splitlines():
        i,rc,k,cmd=json.loads(raw)
        if i in (16,48):print(i,rc,cmd)
print((D/'annexGate.txt').read_text(encoding='utf8'))
print((D/'scan.txt').read_text(encoding='utf8').splitlines()[-4:])
