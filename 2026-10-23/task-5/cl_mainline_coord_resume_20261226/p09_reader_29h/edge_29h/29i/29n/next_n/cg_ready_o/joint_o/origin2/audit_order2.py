import ast,hashlib,re
from pathlib import Path
d=Path(__file__).resolve().parent
out=d/'records'
lines=(out/'inventory_order2.txt').read_text('utf8').splitlines()
raw={}
sha=lambda x:hashlib.sha256(x).hexdigest()
with (out/'scan_order2.txt').open('x',encoding='utf8') as f:
    def emit(*v):
        print(*v,file=f,flush=True)
    def check(k,a,b):
        emit(k,'observed',a,'expected',b)
        if a!=b:raise AssertionError(k)
    for line in lines[:34]:
        n,role,path=line.split(' ',2)
        data=(d.parents[8]/path).read_bytes()
        raw[int(n)]=data
        emit(n,role,sha(data),path)
    for i in (1,7,13):
        rows=raw[i+1].decode('utf-8-sig').splitlines()
        check(i,rows[1].split()[-1],sha(raw[i]))
        check(i,rows[-1],'RESULT: PASS')
    check('pins',raw[29].decode().splitlines()==[sha(raw[i]) for i in range(1,29)],True)
    check('same',raw[29]==raw[30],True)
    check('errors',len(raw[32]),0)
    check('checks',raw[31].count(b' observed '),26)
    check('last',raw[31].splitlines()[-1],b'RESULT: PASS')
    rx=r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('commands',[x for x in lines if x.startswith('>') and re.search(rx,x)],[])
    for i in (25,26,34):
        calls=sorted((node.lineno,ast.unparse(node.func)) for node in ast.walk(ast.parse(raw[i])) if isinstance(node,ast.Call))
        emit(i,calls)
        deny=set('unlink rename rmdir remove rmtree system eval connect Popen kill terminate chmod run_member fit_one capture _capture'.split())
        check('direct',[(k,x) for k,x in calls if x.split('.')[-1] in deny],[])
        if i==25:
            check('parent',sum(x=='base.supervise' for _,x in calls),1)
            check('child',sum(x=='base.worker' for _,x in calls),1)
            check('transfer',sum(x=='receive_one' for _,x in calls),1)
    with (out/'addition_order2.diff').open('xb') as diff:
        src=raw[25].splitlines(keepends=True)
        diff.write(b'--- /dev/null\n+++ b/order2.py\n@@ -0,0 +1,%d @@\n'%len(src))
        diff.writelines(b'+'+s for s in src)
    emit('RESULT: PASS')
