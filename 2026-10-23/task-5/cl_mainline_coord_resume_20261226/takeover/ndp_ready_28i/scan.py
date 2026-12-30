"""Read only the current job's in-memory command journal as serialized by the caller.
PowerShell commands are recorded verbatim, including generated source strings.
No access to Codex files. Supplemental manual register is separate.
"""
import json, re
from pathlib import Path
base=Path(__file__).parent
pattern=re.compile(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|writealltext|add-content|out-file|new-item|>>?)(?![\w.-])')
print('Source records/commands.jsonl, PLAN creation through evidence hashes, current task only')
print('Literal tokens, includes shell text inside generated source; not runtime expansion.')
for line in (base/'records/commands.jsonl').read_text(encoding='utf-8').splitlines():
    entry=json.loads(line)
    print('command',entry['ordinal'],'exit',entry['exit'])
    for k,body in enumerate(entry['cmd'].splitlines(),1):
        hits=pattern.findall(body)
        if hits:
            print(k,hits,body[:180])
print('Also scan local scripts as saved, including the prior premise script')
for file in ('premises.ps1','ready.py','examples.py','run.ps1'):
    print(file)
    for k,body in enumerate((base/file).read_text(encoding='utf-8').splitlines(),1):
        hits=pattern.findall(body)
        if hits:
            print(k,hits,body[:180])
print('Uncovered: initial tool setup, step zero and subsequent packaging. Manual supplement in records/register.txt.')
