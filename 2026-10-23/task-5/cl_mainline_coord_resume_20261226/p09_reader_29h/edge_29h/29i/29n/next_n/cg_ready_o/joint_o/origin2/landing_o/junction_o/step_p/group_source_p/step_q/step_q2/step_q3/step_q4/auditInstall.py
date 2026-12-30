from pathlib import Path
import hashlib,ast,re
here=Path(__file__).resolve().parent
out=here/'records'
root=here.parents[16]
lines=(out/'ledgerInstall.txt').read_text('utf8').splitlines()
raw={}
pins={}
with (out/'auditInstall.txt').open('x',encoding='utf8') as f:
    def emit(*args):print(*args,file=f,flush=True)
    def check(name,got,want):
        emit(name,'observed',got,'expected',want)
        if got!=want:raise AssertionError(name)
    for item in lines[:35]:
        i,role,pin,path=item.split(' ',3)
        i=int(i)
        pins[i]=pin
        raw[i]=(root/path).read_bytes()
        check((i,role,path),hashlib.sha256(raw[i]).hexdigest(),pin)
    for i in (1,7,10,12,23):
        r=raw[i+1].decode('utf-8-sig').splitlines()
        check(('receipt',i),(pins[i] in r[1],r[-1]),(True,'RESULT: PASS'))
    for i in (3,6,7,8,9,10,11,12,13):
        check(('order',i),pins[i].encode() in raw[1],True)
    for i in (14,15,16,17,21,22):
        check(('port',i),pins[i].encode() in raw[9],True)
    for i in (31,32):
        check(('pins',i),raw[i].decode('utf-8-sig').lower().splitlines()==list(pins.values())[:30],True)
    check('first status',(raw[35].strip(),len(raw[34])),(b'0',0))
    check('observations',len(raw[33].splitlines())-1,12)
    check('last line',raw[33].splitlines()[-1],b'INSTALLER CONTRACT ONLY')
    for i in (28,29):
        emit('direct calls',i,sorted({ast.unparse(n.func) for n in ast.walk(ast.parse(raw[i])) if isinstance(n,ast.Call)}))
    pattern=r'(?i)\b(?:rm|rmdir|del|erase|remove-item|move-item|mv|unlink|ssh|scp|curl|invoke-webrequest|stop-process|kill|chmod|start-process)\b'
    commands=[l for l in lines if l.startswith('>')]
    emit('command scan',len(commands),[s for s in commands if re.search(pattern,s)])
    emit('LOCAL INSTALLATION CONTRACT ONLY')
