from pathlib import Path
import ast,hashlib,re,json
here=Path(__file__).resolve().parent
root=here.parents[15]
out=here/'records'
sha=lambda b:hashlib.sha256(b).hexdigest()
lines=(out/'ledger_service.txt').read_text('utf8').splitlines()
with (out/'audit_service.txt').open('x',encoding='utf8') as f:
    def emit(*args):print(*args,file=f,flush=True)
    def check(k,a,b):
        emit(k,'observed',a,'expected',b)
        if a!=b:raise AssertionError(k)
    pins,raw,paths={},{},{}
    for row in lines[:76]:
        i,role,h,path=row.split(' ',3)
        i=int(i)
        paths[i]=root/path
        raw[i]=paths[i].read_bytes()
        pins[i]=h
        check((i,role,path),sha(raw[i]),h)
    for i in (1,7,10,12,14,74):
        receipt=raw[i+1].decode('utf-8-sig').splitlines()
        check(('receipt',i),(pins[i] in receipt[1],receipt[-1]),(True,'RESULT: PASS'))
    for i in (3,6,7,8,9,10,11,12,13):
        check(('dispatch',i),pins[i].encode() in raw[1],True)
    for i in (40,41,43,44,56,57):
        check(('host handoff or port',i),pins[i].encode() in raw[74] or pins[i].encode() in raw[57],True)
    for filename,length,pin in json.loads(raw[44])['modules']:
        assert Path(filename).name==filename and filename.endswith('.py')
        path=paths[58].parent/filename
        emit('premise 2',str(path.relative_to(root)),pin,'source of in-memory concordance, named by host manifest')
    for n,k,line in [(29,30,b'LOCAL SERVICE SHAPES ONLY'),(49,50,b'CROSS-REVIEW ONLY'),(67,68,b'PRELOAD ORDER ONLY')]:
        for i in (k,k+1):
            check(('stable',i),raw[i].decode('utf-8-sig').lower().splitlines()==list(pins.values())[:n],True)
        check(('status',n),(raw[k+4].strip(),len(raw[k+3])),(b'0',0))
        check(('last',n),raw[k+2].splitlines()[-1],line)
        emit('observation rows',n,len([l for l in raw[k+2].splitlines() if b' observed ' in l and b' expected ' in l]))
    for i in (27,28,46,47,48,65,66):
        calls={ast.unparse(n.func) for n in ast.walk(ast.parse(raw[i])) if isinstance(n,ast.Call)}
        emit('direct names',i,sorted(calls))
    for item in ('synthetic/fixture.done','synthetic/fixture.failed','cold/20261006.launching','cold/20261006.observed'):
        emit('synthetic output',item,sha((out/item).read_bytes()))
    commands=[l for l in lines if l.startswith('>')]
    pattern=r'(?i)\b(?:rm|rmdir|del|erase|remove-item|move-item|mv|unlink|ssh|scp|curl|invoke-webrequest|stop-process|kill|chmod|start-process)\b'
    emit('command scan',len(commands),[s for s in commands if re.search(pattern,s)])
    emit('OFFLINE RECORDS ONLY')
