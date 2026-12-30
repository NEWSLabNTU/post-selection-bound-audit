from pathlib import Path
import re,json
base=Path(__file__).parent
p=re.compile(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|writealltext|add-content|out-file|new-item|>>?)(?![\w.-])')
print('28K reuse: current in-memory shell inputs 1-13 including embedded source.')
for n in (1,2):
    for line in (base/f'records/commands{n}.jsonl').read_text(encoding='utf8').splitlines():
        r=json.loads(line)
        print(r['ordinal'],'exit',r['exit'],'tokens',p.findall(r['cmd']))
for file in ('pre.ps1','run.ps1','ndp_keys.py','verify_keys.py'):
    print(file,p.findall((base/file).read_text(encoding='utf8')))
print('No runtime expansion, tool internals, outputs or packaging after 13. See register.')
