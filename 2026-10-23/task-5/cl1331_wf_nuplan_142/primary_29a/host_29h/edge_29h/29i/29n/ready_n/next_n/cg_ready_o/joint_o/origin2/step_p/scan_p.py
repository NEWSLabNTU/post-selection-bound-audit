"""Codex 29P. Audit the captured turn commands, not task trees or other sessions."""
import ast
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
base = here / 'records'
commands = base / 'commands_p.json'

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
check('all recorded shell commands exited zero',all(r['exit']==0 for r in rows),True)
print('native spawn evidence from harness, no launch from this scan')
children=[s for s in (base/'cases_p.txt').read_text(encoding='utf-8-sig').splitlines()
          if s.startswith('member completed ')]
for row in children: print(row)
check('completed local synthetic processes',len(children),data['child_count'])
for files in data['edits']:
    for rel in files:
        if not rel.endswith('.py'):
            continue
        tree=ast.parse((here/rel).read_bytes())
        for obj in ast.walk(tree):
            if not isinstance(obj,ast.Call):
                continue
            call=ast.unparse(obj.func)
            if call.split('.')[-1] in ('unlink','remove','rmtree','rmdir','kill','terminate','chmod',
                                       'chown','replace','rename','system','connect','truncate'):
                alerts.append((rel,obj.lineno,call))
            if call in ('exec','eval','subprocess.run','subprocess.Popen','os.execv') or call.endswith('.open'):
                print('manual call trace',rel,obj.lineno,ast.unparse(obj)[:230])
for row in alerts: print('flag',row)
check('destructive / remote command candidates',len(alerts),0)
with (base/'premises_p.tsv').open('x',encoding='utf-8',newline='') as target:
    writer=csv.writer(target,delimiter='\t',lineterminator='\n')
    writer.writerow(['角色','陈述或使用范围','本机对象或工具','调用或来源'])
    writer.writerows(data['premises'])
print('premise rows',len(data['premises']))
print('No remote calls. ENV01 is historical gate evidence only. No missing-file assertion.')
print('Manual scope: reviewed loaded modules and file modes separately. No recursive audit of tools,')
print('library internals, subsequent scanner invocation, document generation or gate tail.')
check('scanner after',h(Path(__file__)),sys.argv[1])
print('PASS')
