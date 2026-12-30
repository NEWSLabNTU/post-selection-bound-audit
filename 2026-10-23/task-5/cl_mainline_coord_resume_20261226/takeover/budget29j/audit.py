"""Own Codex thread through the ID lookup. No cross-thread trace."""
from pathlib import Path
import json,re,ast
from hashlib import sha256
base=Path(__file__).resolve().parent
rows=(base/'records/commands.jsonl').read_text(encoding='utf8').splitlines()
labels=['tools','premises 1/2/3','premises 1/2','premises 1/2','tools','premise 2','premise 3',
        'premise 3','product 2','tools and product 2','product 1','tools and product 1',
        'product 1','product 1','products 1/2/3','products 1/2/3','tools','tools']
print('01a2bfa9-f8f2-7451-a08f-412d45404937 commands and file edits through ID lookup. Outputs excluded.')
print('1: acceptance plan, timing and raw check. 2: gate and original byte sources. 3: historic diagnostic sample.')
print('Background: 29J scope and owner decision conveyed by parent. No SSH command, only local copy of #12774 stdout, full administrative packet.')
print('Manual scope: records/commands.jsonl extraction, this audit.py, own hash checks and records/audit.txt via NoClobber after cutoff.')
print('No other threads. Shell commands captured as recorded, named paths via $b $g $z $p $q defined inline.')
print('Rows observed',len(rows),'expected',len(labels))
for n,line in enumerate(rows):
    row=json.loads(line)
    print('event',n+1,labels[n],row['id'])
    if row['type']=='commandExecution':
        cmd=row['command']
        hits=re.findall(r'\b(?:rm|rmdir|del|mv|move|remove-item|move-item|stop-process|kill|taskkill|set-content|clear-content|out-file|ssh|scp|sudo)\b|>(?!&)',cmd,re.I)
        print('hits',hits,'NoClobber',cmd.lower().count('-noclobber'),'rc',row['exitCode'])
    else:
        print('edits',row['changes'])
for name in ('check29j.py','desk29j.py'):
    body=(base/name).read_bytes()
    print(name,sha256(body).hexdigest())
    for node in ast.walk(ast.parse(body)):
        if isinstance(node,ast.Call):
            head=ast.unparse(node.func)
            if head.split('.')[-1] in {'open','remove','rename','unlink','write_bytes','write_text','system','Popen','run','rmdir','rmtree','replace','kill'}:
                print('internal call',node.lineno,ast.unparse(node))
print('check29j.run is the local pure function. The diff writer uses exclusive creation. All Out-File writes must be paired with NoClobber.')
print('Roles: NOTE, CLAIMS_2, HANDOFF and accept_late29i premise 1 and 3. Old desk.py, prepare.py and disks06.py premise 2. Skills, discipline, environment and Codex metadata are tools.')
print('Original prepare import uses stdlib only. No external tests or machine probes. No missing files claimed.')
