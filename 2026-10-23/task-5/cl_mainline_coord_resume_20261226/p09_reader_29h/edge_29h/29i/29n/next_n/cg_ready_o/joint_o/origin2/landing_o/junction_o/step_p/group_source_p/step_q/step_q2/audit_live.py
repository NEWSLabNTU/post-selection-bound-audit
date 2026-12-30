"""Inventory and interface checks. Source text only."""
from pathlib import Path
import ast,hashlib,re
here=Path(__file__).resolve().parent
root=here.parents[14]
out=here/'records'
sha=lambda b:hashlib.sha256(b).hexdigest()
lines=(out/'ledger_live.txt').read_text('utf8').splitlines()
with (out/'audit_live.txt').open('x',encoding='utf8') as f:
    def emit(*args):print(*args,file=f,flush=True)
    def check(k,a,b):
        emit(k,'observed',a,'expected',b)
        if a!=b:raise AssertionError(k)
    pins,raw,names={},{},{}
    for row in lines[:52]:
        i,role,h,path=row.split(' ',3)
        i=int(i)
        names[i]=Path(path).name
        raw[i]=(root/path).read_bytes()
        pins[i]=h
        check((i,role,path),sha(raw[i]),h)
    for i in (1,7,12,33,35,37):
        receipt=raw[i+1].decode('utf-8-sig').splitlines()
        check(('receipt',i),(pins[i] in receipt[1],receipt[-1]),(True,'RESULT: PASS'))
    for i in (3,6,7,8,9,10,33,34,35,36,37,38):
        check(('dispatch',i),pins[i].encode() in raw[1],True)
    for i in range(19,33):
        check(('junction',i),pins[i].encode() in raw[18],True)
    for i,j in [(7,11),(12,15),(12,16),(12,17)]:
        check(('pin',i,j),pins[j].encode() in raw[i],True)
    check('interpreter path',b'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python' in raw[52],True)
    modules=(*range(19,33),11,10,15,16,17,41)
    check('full list equal',raw[42].decode().splitlines()==[pins[i]+'  '+names[i] for i in modules],True)
    for i in modules:
        compile(raw[i],names[i],'exec')
    emit('compiled sources only',len(modules))
    for i in (46,47):
        check(('stable',i),raw[i].decode('utf-8-sig').lower().splitlines()==list(pins.values())[:45],True)
    check('status',(raw[50].strip(),len(raw[49])),(b'0',0))
    check('first',raw[48].splitlines()[-1],b'OFFLINE MESSAGE AND SOFTWARE CHECK ONLY')
    for i in (41,43,44):
        tree=ast.parse(raw[i])
        calls={ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)}
        emit('direct names only',i,sorted(calls))
    for i in (17,19,20,24,41):
        for node in ast.parse(raw[i]).body:
            if isinstance(node,ast.FunctionDef) and not node.name.startswith('_'):
                emit('signature',names[i],node.name,ast.unparse(node.args))
    commands=[l for l in lines if l.startswith('>')]
    pattern=r'(?i)\b(?:rm|rmdir|del|erase|remove-item|move-item|mv|unlink|ssh|scp|curl|invoke-webrequest|stop-process|kill|chmod|start-process)\b'
    emit('command scan',len(commands),[s for s in commands if re.search(pattern,s)])
    emit('LOCAL SOURCES AND RECEIPTS ONLY')
