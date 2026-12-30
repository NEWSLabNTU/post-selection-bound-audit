"""Scope: real PC tool commands for the SW06 installation only."""
from pathlib import Path
import ast
import csv
import hashlib
import json
import re
import sys

base=Path(__file__).parent
records=base/'records'
def check(label,value,want):
    print(label,'observed',value,'expected',want)
    if value!=want:
        raise AssertionError(label)
def pin(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    cmd=records/'cmd.json'
    check('scanner before',pin(Path(__file__)),sys.argv[1])
    check('command log',pin(cmd),sys.argv[2])
    log=json.loads(cmd.read_text('utf8'))
    print(log['source'])
    dangerous=re.compile(r'(?:^|[;|&{}\n])\s*(?:&\s*)?(?:del|erase|rmdir|rm|rd|mv|ren|move|shred|unlink|truncate|sudo|ssh|scp|sftp|chmod|chown|kill|taskkill|curl|wget|Clear-Content|Set-Content|Remove-Item|Rename-Item|Move-Item|Set-Acl|Invoke-WebRequest|Invoke-Command|Invoke-RestMethod|Start-Process|Stop-Process|git\s+(?:push|clean|reset|restore))(?=\s|$)',re.I)
    alerts=[]
    for i,item in enumerate(log['calls'],1):
        full=log['prefixes'][item['pre']]+item['cmd']
        print('call',i,hashlib.sha256(full.encode()).hexdigest(),'exit',item['exit'])
        if 'python -B cl131_post_seed2_tools/phase_b/ssh_log.py ' in full:
            alerts.append((i,'approved ssh_log.py #12885'))
        for hit in dangerous.finditer(full):
            alerts.append((i,hit.group()))
        if ('Out-File' in full and '-NoClobber' not in full) or re.search(r'(?<!2)>(?!&1)',full):
            alerts.append((i,'unchecked output'))
    check('failed commands',[i for i,v in enumerate(log['calls'],1) if v['exit']!=0],[11,15])
    print('added batches',log['edits'])
    for group in log['edits']:
        for path in group:
            if not path.endswith('.py'):
                continue
            for node in ast.walk(ast.parse((base/path).read_bytes())):
                if not isinstance(node,ast.Call):
                    continue
                fn=ast.unparse(node.func)
                if fn.split('.')[-1] in {'unlink','rmdir','rmtree','remove','chmod','chown','kill',
                    'terminate','rename','replace','system','execv','run','Popen','write_bytes',
                    'write_text','truncate','connect','send','request'}:
                    alerts.append((path,node.lineno,fn))
                if fn in ('exec','eval','compile') or fn.endswith('.iterdir') or fn.endswith(('.open','.read_bytes','.read_text','.setdefault')):
                    print('manual trace',path,node.lineno,ast.unparse(node))
    for item in alerts:
        print('flag',item)
    check('destructive and remote candidate calls',alerts,[(7,'approved ssh_log.py #12885')])
    with (records/'base.tsv').open('x',encoding='utf8',newline='') as handle:
        w=csv.writer(handle,delimiter='\t',lineterminator='\n')
        w.writerow(['角色','交接节','文件','号段'])
        w.writerows(log['premises'])
    print('commands',len(log['calls']),'batches',len(log['edits']),'premises',len(log['premises']))
    print('No recursive analysis of imports, JS formatter or system internals. Tail supplied in handoff.')
    check('scanner after',pin(Path(__file__)),sys.argv[1])
    print('PASS scoped command scan only')
if __name__=='__main__':
    main()
