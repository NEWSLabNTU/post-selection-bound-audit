"""Local inventory and source index only."""
from pathlib import Path
import ast,hashlib,re
here=Path(__file__).resolve().parent
out=here/'records'
lines=(out/'ledger_landing.txt').read_text('utf8').splitlines()
raw={}
sha=lambda data:hashlib.sha256(data).hexdigest()
with (out/'scan_landing.txt').open('x',encoding='utf8') as f:
    def write(*vals):
        print(*vals,file=f,flush=True)
    def check(k,obs,expect):
        write(k,'observed',obs,'expected',expect)
        if obs!=expect: raise AssertionError(k)
    for line in lines[:44]:
        n,role,path=line.split(' ',2)
        data=(here.parents[9]/path).read_bytes()
        raw[int(n)]=data
        write(n,role,sha(data),path)
    for a,b in [(1,2),(10,42),(12,13),(14,15),(16,17)]:
        r=raw[b].decode('utf-8-sig').splitlines()
        check(b,r[1].split()[-1],sha(raw[a]))
        check(b,r[-1],'RESULT: PASS')
    rx=r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('commands',[x for x in lines if x.startswith('>') and re.search(rx,x)],[])
    for i in (21,23,25,26,27,28,30,31,32,37,39,40,44):
        t=ast.parse(raw[i])
        write('index',i,sorted((n.lineno,n.name,n.end_lineno) for n in ast.walk(t)
                                  if isinstance(n,(ast.FunctionDef,ast.ClassDef))))
        calls=sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(t) if isinstance(n,ast.Call))
        write('external or handoff candidates',i,[(k,x) for k,x in calls if x.split('.')[-1] in
              'send recvmsg exchange launch receive_one seal archive confirm_seal reconcile journal attest peer holder join _once _exact sources capture attach'.split()])
        if i==44:
            check('scan calls',[(k,x) for k,x in calls if x.split('.')[-1] in
                 'unlink rename rmdir remove rmtree system eval connect Popen kill terminate chmod'.split()],[])
    write('RESULT: PASS')
