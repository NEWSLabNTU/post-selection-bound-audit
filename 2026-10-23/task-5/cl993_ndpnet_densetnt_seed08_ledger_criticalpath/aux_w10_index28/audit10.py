"""W10 only. Local operation verbs and direct call-site scan."""
from pathlib import Path
import ast
import re

root = Path(__file__).parent
ledger = (root/'records/tool_turn.tsv').read_text(encoding='utf-8').splitlines()
print('Scope: W10 active turn, normalized commands through packaging preparation.')
print('Not covered: archive text, transitive calls, scanner execution and subsequent document checks.')
danger = re.compile(r'(?i)(?:^|[\s;])(?:move-item|remove-item|mv|rm|rd|ren|del|unlink|rmdir|kill|taskkill|stop-process|ssh|scp|sftp|curl|start-process|invoke-webrequest|invoke-expression|set-acl|set-content|out-file|clear-content|restart-computer|format-volume)(?:\s|$)|>{1,2}')
hits=0
for line in ledger:
    _,role,cmd,_ = line.split('\t')
    actual = bool(danger.search(cmd))
    print(line, 'remote/destructive observed=',actual,'expected=',False,sep='\t')
    hits+=actual
targets={'unlink','remove','rmdir','rename','replace','rmtree','kill','system',
         'popen','Popen','connect','getaddrinfo','chown','chmod','write_text','write_bytes'}
for file in ('identity10.py','hand_delta10.py','index10.py'):
    tree=ast.parse((root/file).read_text(encoding='utf-8'))
    calls=[]
    for n in ast.walk(tree):
        if isinstance(n,ast.Call):
            name=getattr(n.func,'id',getattr(n.func,'attr',''))
            if name in targets:
                calls.append((n.lineno,name))
    print(file,'direct call hits observed=',calls,'expected=',[])
    hits+=len(calls)
print('groups observed=',len(ledger),'expected=13','hits observed=',hits,'expected=0')
if len(ledger)!=13 or hits:raise SystemExit(1)
