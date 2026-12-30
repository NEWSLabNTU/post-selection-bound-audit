"""Current assistant command/edit ledger. No session or directory search."""
from pathlib import Path
from hashlib import sha256
import ast
import json
import re
import sys

here = Path(__file__).resolve().parent
def checked(file, pin):
    data = (here / file).read_bytes()
    observed = sha256(data).hexdigest()
    print(file, 'observed=',observed,'expected=',pin)
    if observed != pin:
        raise ValueError(file)
    return data

checked('scan.py', sys.argv[1])
ops = json.loads(checked('ops.json', sys.argv[2]))
lines = checked('first.txt','94a549338b03d8ce2e9b036770a3471be6eaa48b29b905973b80621757a15127').decode('utf-8-sig').splitlines()
source = checked('pair.py','86967342347bd0558c7b3080ffe07bb222f7de2f7ac03ca1e8c5f45e253c0b9c')
rx = re.compile(r'(?:^|[\s;|&])(?:rm|mv|del|rmdir|erase|move|remove-item|clear-content|move-item|set-content|ssh|scp|sudo|git\s+(?:push|reset|clean)|stop-process|kill|taskkill)(?=\s|$)|(?:^|\s)>{1,2}(?=\s)',re.I)
alerts = []
for n, (cmd, rc) in enumerate(ops, 1):
    print('local', n, 'exit', rc, cmd)
    if rc or rx.search(cmd) or ('Out-File' in cmd and '-NoClobber' not in cmd):
        alerts.append(n)
for item in ast.walk(ast.parse(source)):
    if isinstance(item,ast.Call) and isinstance(item.func,ast.Attribute) and item.func.attr in (
        'remove','rmtree','rmdir','unlink','rename','replace','system','Popen','kill','terminate'):
        alerts.append(('pair.py',item.lineno))
print('operations observed=',len(ops),'expected=16')
print('flags observed=',alerts,'expected=[]')
print('1 = assignment and scope. 2 = installed software and paired fixture.')
for line in lines:
    if line.startswith(('before ', 'member ')):
        name=line.split(' observed=',1)[0].split(' ',1)[1]
        role = 'premise 2'
        if name.endswith(('SKILL.md','v4.md','pair_services_29h.py')) or 'HANDOFF_' in name:
            role = 'context'
        elif 'PRIMARY_29I' in name or 'P09_READER_CLAIM_' in name or name.endswith('PLAN.md'):
            role = 'premise 1'
        print(role, name)
    if line.startswith('CASE '):
        case = line.split()[-1]
    if line.startswith(('admin files observed=', 'objects observed=')):
        folder = 'admin_' if line.startswith('admin') else 'objects_'
        for path in (here/(folder+case)).iterdir():
            print('premise 2',path)
print('premise 2 records/first.txt')
print('tool records/scan.py, records/ops.json, records/scan.txt')
print('Tool ledger captured while working, with PowerShell prefix ErrorActionPreference Stop and UTF8.')
print('Scope excludes tail additions of ops.json, hash lookups, scan execution and fresh scan capture.')
print('No SSH, no missing premise. No assertion about uninspected provider internals or live equipment.')
if alerts or len(ops)!=16:
    raise AssertionError('check audit')
checked('scan.py',sys.argv[1])
