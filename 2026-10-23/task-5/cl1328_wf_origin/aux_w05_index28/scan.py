"""Static inventory of the W05 PC commands. Do not load the three inspected modules."""
from pathlib import Path
from hashlib import sha256
import re,ast
d=Path(__file__).resolve().parent
def eq(k,w,g):
    print(k,'expected',w,'observed',g,file=f,flush=True)
    if w!=g:raise SystemExit(2)
def read(p,h):
    b=p.read_bytes()
    eq(p.name+' PC source only',True,sha256(b).hexdigest()==h)
    return b.decode()
pattern=re.compile(r'(?i)\b(remove-item|clear-content|set-content|out-file|set-acl|del|rd|mv|rename-item|move-item|copy-item|rm|rmdir|chmod|icacls|stop-process|kill|ssh|scp|curl|start-process|exec|subprocess|unlink|rename|replace|rmtree|delete|createnew|new-item|writealllines|recurse|get-childitem)\b|>\s*\w')
with (d/'records/scan.txt').open('x',encoding='utf8',newline='\n') as f:
    lines=read(d/'records/commands.tsv','9e7ad27a3b52eb29e457c1def698efb5e0e3ab6b7e4e536db48a5e45e4d03f4a').splitlines()
    print(lines[0],file=f)
    print('prefix',pattern.findall(lines[1]),file=f)
    log=[s.split('\t',3) for s in lines[2:]]
    eq('range',list(range(159,167)),[int(s[0][1:]) for s in log])
    eq('nonzero',[],[k for k,rc,why,c in log if rc!='0'])
    for k,rc,why,c in log:print(k,why,'rc',rc,'matches',pattern.findall(c),file=f)
    for p,h in ((d/'window_index.py','e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a'),
                (d/'witnesses.py','a1312f025e86c0614073e60006bf57aef4b41f1776bfe5bb7af848a7cee1c1c1'),
                (d.parent/'aux_aw2_pc28/aw2_keys.py','d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca')):
        t=ast.parse(read(p,h))
        print(p.name,'calls in source including unused definitions',sorted(set(ast.unparse(n.func) for n in ast.walk(t) if isinstance(n,ast.Call))),file=f)
    print('END of PC scope.',file=f)
