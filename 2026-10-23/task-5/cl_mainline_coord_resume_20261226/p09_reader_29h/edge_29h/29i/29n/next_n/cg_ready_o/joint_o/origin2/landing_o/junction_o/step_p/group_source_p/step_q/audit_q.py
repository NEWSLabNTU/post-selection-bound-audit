from pathlib import Path
import ast,hashlib,re,json
here=Path(__file__).resolve().parent
root=here.parents[13]
out=here/'records'
sha=lambda b:hashlib.sha256(b).hexdigest()
lines=(out/'ledger_q.txt').read_text('utf8').splitlines()
with (out/'audit_q.txt').open('x',encoding='utf8') as f:
    def emit(*args): print(*args,file=f,flush=True)
    def compare(name,got,want):
        emit(name,'observed',got,'expected',want)
        if got!=want:raise AssertionError(name)
    raw={}
    pins={}
    for row in lines[:58]:
        k,role,pin,name=row.split(' ',3)
        k=int(k)
        raw[k]=(root/name).read_bytes()
        pins[k]=pin
        compare((k,role,name),sha(raw[k]),pin)
    for n in (1,7,9,11,13,15):
        receipt=raw[n+1].decode('utf-8-sig').splitlines()
        compare(('receipt',n),(pins[n] in receipt[1],receipt[-1]),(True,'RESULT: PASS'))
    for k in (3,6,7,8,9,10,11,12,13,14):
        compare(('dispatch',k),pins[k].encode() in raw[1],True)
    for k in (37,38):
        compare(('before or after',k),raw[k].decode('utf-8-sig').lower().splitlines()==list(pins.values())[:36],True)
    compare('exit and stderr',(raw[41].strip(),len(raw[40])),(b'0',0))
    compare('last',raw[39].splitlines()[-1],b'LOCAL CLEANUP AND COMPARISON ONLY: COMPLETE')
    for folder in ('exit0','exit17','deadline','interrupted'):
        for p in sorted((out/folder).iterdir()):
            emit(folder,p.name,sha(p.read_bytes()),json.loads(p.read_bytes()))
    for i in (33,34,35):
        calls={ast.unparse(n.func) for n in ast.walk(ast.parse(raw[i])) if isinstance(n,ast.Call)}
        emit('calls',i,sorted(calls))
    commands=[l for l in lines if l.startswith('>')]
    pattern=r'(?i)\b(?:rm|rmdir|del|erase|remove-item|move-item|mv|unlink|ssh|scp|curl|invoke-webrequest|stop-process|kill|chmod|start-process)\b'
    emit('command scan',len(commands),[s for s in commands if re.search(pattern,s)])
    for n in (43,48,50,55):
        emit('display scripts',n,re.findall(pattern,raw[n].decode('utf8')))
    emit('LOCAL RECORDS ONLY: COMPLETE')
