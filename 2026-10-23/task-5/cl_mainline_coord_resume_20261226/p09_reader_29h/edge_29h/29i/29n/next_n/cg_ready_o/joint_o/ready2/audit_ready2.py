from pathlib import Path
import ast,hashlib,re
d=Path(__file__).resolve().parent
out=d/'records'
lines=(out/'ledger_ready2.txt').read_text('utf8').splitlines()
raw={}
sha=lambda x:hashlib.sha256(x).hexdigest()
with (out/'scan_ready2.txt').open('x',encoding='utf8') as stream:
    def emit(*v):
        print(*v,file=stream,flush=True)
    def check(k,a,b):
        emit(k,'observed',a,'expected',b)
        if a!=b: raise AssertionError(k)
    for line in lines[:67]:
        n,role,path=line.split(' ',2)
        data=(d.parents[8]/path).read_bytes()
        raw[int(n)]=data
        emit(n,role,sha(data),path)
    for i in (1,3,12,14,17,19):
        rows=raw[i+1].decode('utf-8-sig').splitlines()
        check(i,rows[1].split()[-1],sha(raw[i]))
        check(i,rows[-1],'RESULT: PASS')
    for n,a,b,c,e in ((45,53,54,55,56),(60,61,62,63,64)):
        check(a,raw[a].decode('ascii').splitlines()==[sha(raw[i]) for i in range(1,n+1)],True)
        check(b,raw[b]==raw[a],True)
        check(c,raw[c].splitlines()[-1],b'RESULT: PASS')
        check(e,len(raw[e]),0)
        emit('observations',c,raw[c].count(b' observed '))
        check('sensitive',re.findall(rb'(?i)output_sha256|binding_sha256|[a-f0-9]{64}',raw[c]),[])
    rx=r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('commands',[x for x in lines if x.startswith('>') and re.search(rx,x)],[])
    for i in (47,48,51):
        check(i,re.findall(rx,raw[i].decode()),[])
    for i in (42,43,59,67):
        calls=sorted((node.lineno,ast.unparse(node.func)) for node in ast.walk(ast.parse(raw[i])) if isinstance(node,ast.Call))
        emit(i,calls)
        deny=set('unlink rename rmdir remove rmtree system eval connect Popen kill terminate chmod run_member fit_one capture'.split())
        check('calls',[(k,f) for k,f in calls if f.split('.')[-1] in deny],[])
    for folder in (out,d/'access2/records'):
        for path in sorted(folder.glob('*/*/*')):
            if path.is_file():emit('fixture',path.relative_to(d),sha(path.read_bytes()))
    with (out/'addition_ready2.diff').open('xb') as dst:
        src=raw[42].splitlines(keepends=True)
        dst.write(b'--- /dev/null\n+++ b/custody2.py\n@@ -0,0 +1,%d @@\n'%len(src))
        dst.writelines(b'+'+line for line in src)
    emit('RESULT: PASS')
