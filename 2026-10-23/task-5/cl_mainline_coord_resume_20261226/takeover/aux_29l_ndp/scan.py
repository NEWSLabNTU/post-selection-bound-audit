"""C. Only this subtask's visible PowerShell command arguments plus files we wrote."""
from pathlib import Path
import json,re
d=Path(__file__).resolve().parent
p=re.compile(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|writealltext|add-content|out-file|new-item|>>?)(?![\w.-])')
rows=[json.loads(x) for x in (d/'records/commands.jsonl').read_text('utf8').splitlines()]
print('expected ids', list(range(1,15)), 'observed ids', [r['ordinal'] for r in rows])
for r in rows:
    print('cmd',r['ordinal'],p.findall(r['cmd']))
for f in ['premises.py','combine.py','verify_join.py','run.ps1','PLAN.md','records/pins.txt']:
    print(f,p.findall((d/f).read_text('utf8')))
print('Sources: first three transcribed from own current-turn command inputs. 4-14 retained arguments.')
print('No recursive expansion or process internals. Later scan and packaging are listed manually.')
