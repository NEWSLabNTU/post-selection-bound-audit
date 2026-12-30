"""Codex 29Q. Audit the captured turn commands, not task trees or other sessions."""
import ast
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
base = here / 'records'
commands = base / 'commands_q.json'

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
print('single synthetic veto child, no launch from this scan')
out=(base/'cases_q.txt').read_text(encoding='utf-8-sig').splitlines()
children=[s for s in out if s.startswith('veto child exit observed ')]
check('veto outcome',children,['veto child exit observed 0 expected 0'])
def direct_definition(tree,call):
    """Resolve a direct unshadowed local name only. Still visit every body."""
    if not isinstance(call.func,ast.Name):
        return None
    name=call.func.id
    found=[]
    for node in ast.walk(tree):
        if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and node.name==name:
            found.append(node)
        if isinstance(node,ast.Name) and node.id==name and not isinstance(node.ctx,ast.Load):
            return None
        if isinstance(node,ast.alias) and (node.name=='*' or (node.asname or node.name.split('.')[0])==name):
            return None
        if isinstance(node,ast.arg) and node.arg==name:
            return None
        if isinstance(node,(ast.Global,ast.Nonlocal)) and name in node.names:
            return None
        if isinstance(node,ast.ExceptHandler) and node.name==name:
            return None
    if len(found)!=1 or found[0] not in tree.body or not isinstance(found[0],ast.FunctionDef):
        return None
    f=found[0]
    if f.decorator_list or f.lineno>=call.lineno:
        return None
    return f.lineno


# Pure syntax examples, no import or code execution of the strings.
for source,want in (("obj.connect()",None),("from helper import connect\nconnect()",None),
                    ("def connect(): pass\nconnect = other\nconnect()",None),
                    ("def connect(): pass\nconnect()",1)):
    probe=ast.parse(source)
    check("resolution "+source.splitlines()[0],direct_definition(probe,probe.body[-1].value),want)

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
                loc=direct_definition(tree,obj) if call=='connect' else None
                print('lexical hit',rel,obj.lineno,call,'local definition',loc)
                if loc is None:
                    alerts.append((rel,obj.lineno,call))
            if call in ('exec','eval','subprocess.run','subprocess.Popen','os.execv') or call.endswith('.open'):
                print('manual call trace',rel,obj.lineno,ast.unparse(obj)[:230])
for row in alerts: print('flag',row)
check('destructive / remote command candidates',len(alerts),0)
with (base/'premises_q_r2.tsv').open('x',encoding='utf-8',newline='') as target:
    writer=csv.writer(target,delimiter='\t',lineterminator='\n')
    writer.writerow(['角色','陈述或使用范围','本机对象或工具','调用或来源'])
    writer.writerows(data['premises'])
    supplement=[["工具","3 自有扫描原始两次同名误分及 exit 1","records/scan_q.txt, records/scan_q_rc.txt","首次原输出保留"],["工具","3 只打印原始值","diagnose_q.py","本机自有脚本的只读诊断"],["工具","3 诊断及实退","records/diagnose_q.txt, records/diagnose_q_rc.txt","原定义、调用、扫描行"],["工具","3 修订前限修说明","REASON_SCAN_Q_r2.md","先于另版生成"],["工具","3 保留全部比较项","scan_q_r2.py, scan_q_r2.diff","仅解析同名直接调用的真实来源"],["工具","3 此清单取代未生成的原计划底单","records/premises_q_r2.tsv","原命令表中的 premises_q.tsv 是首轮计划名，首轮于生成前退出"],["工具","3 扫描另版返回与原输出","records/scan_q_r2.txt, records/scan_q_r2_rc.txt","与首轮同一命令、源码和验收原输出"]]
    writer.writerows(supplement)
print('premise rows',len(data['premises'])+len(supplement))
print('No remote calls. No missing-file assertion. Only preapproved local software and synthetic cases.')
print('Manual scope: reviewed loaded modules and file modes separately. No recursive audit of tools,')
print('library internals, subsequent scanner invocation, document generation or gate tail.')
check('scanner after',h(Path(__file__)),sys.argv[1])
print('PASS')
