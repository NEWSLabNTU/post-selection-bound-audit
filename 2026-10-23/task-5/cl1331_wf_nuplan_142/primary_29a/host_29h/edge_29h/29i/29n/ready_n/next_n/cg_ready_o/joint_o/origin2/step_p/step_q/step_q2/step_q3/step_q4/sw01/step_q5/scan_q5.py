"""Codex 29Q5 program host link only. Audit the captured turn commands, not task trees or other sessions."""
import ast
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
base = here / 'records'
commands = base / 'commands_q5.json'

def check(name, got, want):
    print(name, 'observed', got, 'expected', want)
    if got != want:
        raise SystemExit(1)

def h(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

check('scanner before',h(Path(__file__)),sys.argv[1])
check('turn record',h(commands),sys.argv[2])
data = json.loads(commands.read_text(encoding='utf-8'))
print(data['source'])
rows = data['calls']
print('PowerShell commands', len(rows), 'add-only edit batches',len(data['edits']))
destroy = re.compile(r'''(?:^|[;&|{}\n])\s*(?:&\s*)?(?:rm|rd|rmdir|del|erase|move|mv|ren|unlink|shred|truncate|chmod|chown|kill|taskkill|ssh|scp|sftp|curl|wget|sudo|Remove-Item|Move-Item|Clear-Content|Stop-Process|Set-Content|Set-Acl|Start-Process|Invoke-Command|Invoke-WebRequest|Invoke-RestMethod|git\s+(?:push|clean|reset|restore))(?=\s|$)''',re.I)
alerts=[]
for i,row in enumerate(rows,1):
    cmd = data['prefixes'][row['pre']] + row['cmd']
    print('cmd',i,'exit',row['exit'],'sha256',hashlib.sha256(cmd.encode()).hexdigest())
    for match in destroy.finditer(cmd):
        alerts.append((i,match.group(0)))
    if 'Out-File' in cmd and '-NoClobber' not in cmd:
        alerts.append((i,'unchecked output'))
    if re.search(r'(?<!2)>(?!&1)',cmd):
        alerts.append((i,'redirect'))
check('nonzero command and exit',[(i,k['exit']) for i,k in enumerate(rows,1) if k['exit']!=0],[])
print('18 PC host linker test with credential doubles only. No real request sent.')
for files in data['edits']:
    for rel in files:
        if not rel.endswith('.py'):
            continue
        tree=ast.parse((here/rel).read_bytes())
        for obj in ast.walk(tree):
            if not isinstance(obj,ast.Call): continue
            call=ast.unparse(obj.func)
            if call.split('.')[-1] in ('unlink','remove','rmtree','rmdir','kill','terminate','chmod',
                                       'chown','replace','rename','system','connect','truncate'):
                alerts.append((rel,obj.lineno,call))
            if call in ('exec','eval','subprocess.run','subprocess.Popen','os.execv') or call.endswith('.open'):
                print('manual call trace',rel,obj.lineno,ast.unparse(obj)[:230])
for row in alerts:print('flag',row)
check('all direct-call hits including local function names',alerts,[('exercise_q5.py',147,'api.connect')])
print('L147 is link_q5.connect via L71 offline_boundary in the PC test. It is not a socket call.')
with (base/'premises_q5.tsv').open('x',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['角色','支持项','文件或工具','本轮号段'])
    w.writerows(data['premises'])
print('premise rows',len(data['premises']))
print('Excluded: module internals, dynamically loaded code, imports and raw tool internals,')
print('this audit and gate tail. See manual supplement. No private/server calls and no deletion.')
check('scanner after',h(Path(__file__)),sys.argv[1])
print('PASS audit of commands only; not a deployment or approval')
