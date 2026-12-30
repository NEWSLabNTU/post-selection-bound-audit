from pathlib import Path
import re,json
base=Path(__file__).parent
p=re.compile(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|writealltext|add-content|out-file|new-item|>>?)(?![\w.-])')
print('28J current Codex shell inputs, ordinal 1 through 20, from step zero to last administrative extract')
for n in (1,2):
    for line in (base/f'records/commands{n}.jsonl').read_text(encoding='utf8').splitlines():
        r=json.loads(line)
        print(r['ordinal'], 'exit',r['exit'],'lexical tokens including embedded source',p.findall(r['cmd']))
for file in ('pre.ps1','run.ps1','bridge.py','checks.py'):
    print(file,p.findall((base/file).read_text(encoding='utf8')))
print('Excludes model fields, output, tool internals and packaging after 20. See register.')
