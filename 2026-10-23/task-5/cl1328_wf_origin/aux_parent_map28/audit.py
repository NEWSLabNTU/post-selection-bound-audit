"""A23 PC-only statement and source audit. No original code imports."""
from pathlib import Path
from hashlib import sha256
import ast,re
d=Path(__file__).resolve().parent
def eq(k,w,g):
    print(k,'expected',w,'observed',g,file=f,flush=True)
    if w!=g: raise SystemExit(2)
def text(name,h):
    b=(d/name).read_bytes()
    eq(name+' binding',True,sha256(b).hexdigest()==h)
    return b.decode('utf8')
risk=re.compile(r'(?i)\b(remove-item|clear-content|set-content|out-file|set-acl|del|rd|mv|rename-item|move-item|copy-item|rm|rmdir|chmod|icacls|stop-process|kill|ssh|scp|curl|start-process|exec|subprocess|unlink|rename|replace|rmtree|delete|createnew|new-item|writealllines|recurse|get-childitem)\b|>\s*\w')
def hits(s):return sorted(set(m.group(0) for m in risk.finditer(s)))
with (d/'records/audit.txt').open('x',encoding='utf8',newline='\n') as f:
    r=text('records/commands.tsv','4acc80409ce3b767c91c1e9e8d6062dd849a1e4c4c5239adda04f40823b8b896').splitlines()
    print(r[0],file=f)
    print('prefix',hits(r[1]),file=f)
    a=[s.split('\t',3) for s in r[2:]]
    eq('range',list(range(128,152)),[int(s[0][1:]) for s in a])
    eq('first return retained',[('x139','1')],[(k,rc) for k,rc,t,c in a if rc!='0'])
    for k,rc,t,c in a:print(k,t,'rc',rc,'matches',hits(c),file=f)
    first=text('read139.ps1','d9e245e794fcef41e926f82326ef840f3effd336aff0e203d340fd7dd8dd64f7')
    second=text('read139_r2.ps1','89c62264db85742049deae2db7b17bdde42980053dfe0dcc14d460ffeb2b174d')
    eq('only missing helper restored before unchanged text',True,second.split('\n',1)[1]==first and second.startswith('function Show-PublicSection('))
    print('read139_r2 script matches',hits(second),file=f)
    for p,h in [('raw139.py','eb9d14bd8734db466e4faac67078fd6f387b018e7aac4ae406aeb8f16ad5b1e0'),('map.py','bf5a3c3066aa36c6140d7243db2e5dfc727e921c78f7f77b10cc52c394eea84d')]:
        tree=ast.parse(text(p,h))
        print(p,'calls',sorted(set(ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call))),file=f)
    print('END PC administrative scan.',file=f)
