"""AW2 only. Scan recorded commands and the two local scripts as text."""
from pathlib import Path
import ast,hashlib,re
d=Path(__file__).resolve().parent
def eq(k,w,g):
    print(k,'expected',w,'observed',g,file=f,flush=True)
    if g!=w:raise SystemExit(2)
def src(k,h):
    b=(d/k).read_bytes()
    eq(k,True,hashlib.sha256(b).hexdigest()==h)
    return b.decode()
p=re.compile(r'\b(?:remove-item|rm|rmdir|move-item|mv|set-content|out-file|writealllines|copy-item|start-process|stop-process|kill|delete|set-acl|icacls|ssh|scp|curl|rename|replace|createnew|new-item|Get-ChildItem|recurse|del|unlink|rmtree)\b',re.I)
with (d/'records/audit.txt').open('x',encoding='utf8',newline='\n') as f:
    rows=src('records/commands.tsv','c018ee6e167ee3c832c1620ab8c0902dd860b1a28565ec6c3e5f003cc4dfa494').splitlines()
    print(rows[0],file=f)
    print('prefix hits',p.findall(rows[1]),file=f)
    pairs=[r.split('\t',3) for r in rows[2:]]
    eq('command ids',list(range(105,119)),[int(i[1:]) for i,rc,l,c in pairs])
    eq('nonzero',[],[i for i,rc,l,c in pairs if rc!='0'])
    for i,rc,l,c in pairs:print(i,l,'rc',rc,'hits',p.findall(c),file=f)
    for name,h in [('aw2_keys.py','d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca'),('run_aw2.py','04d0b928567e20346393a6742eab3abd4fa9aea431f4cb4fed3f067f71b25f23')]:
        t=ast.parse(src(name,h))
        print(name,'imports',[ast.unparse(i) for i in ast.walk(t) if isinstance(i,(ast.Import,ast.ImportFrom))],file=f)
        print(name,'calls',sorted(set(ast.unparse(i.func) for i in ast.walk(t) if isinstance(i,ast.Call))),file=f)
