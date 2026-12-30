from pathlib import Path
import ast,hashlib,re
here=Path(__file__).resolve().parent
out=here/'records'
lines=(out/'ledger_junction.txt').read_text('utf8').splitlines()
raw={}
sha=lambda data:hashlib.sha256(data).hexdigest()
with (out/'scan_junction.txt').open('x',encoding='utf8') as f:
    def write(*vals):
        print(*vals,file=f,flush=True)
    def check(k,obs,expect):
        write(k,'observed',obs,'expected',expect)
        if obs!=expect:raise AssertionError(k)
    for line in lines[:43]:
        n,role,path=line.split(' ',2)
        data=(here.parents[10]/path).read_bytes()
        raw[int(n)]=data
        write(n,role,sha(data),path)
    for a,b in [(1,2),(4,5),(6,7)]:
        r=raw[b].decode('utf-8-sig').splitlines()
        check(b,r[1].split()[-1],sha(raw[a]))
        check(b,r[-1],'RESULT: PASS')
    check('before',raw[38].decode().splitlines()==[sha(raw[i]) for i in range(1,38)],True)
    check('unchanged',raw[38]==raw[39],True)
    check('first',raw[40].splitlines()[-1],b'RESULT: PASS')
    check('stderr',len(raw[41]),0)
    write('checks',raw[40].count(b' observed '))
    check('private digest',re.findall(rb'[a-fA-F0-9]{64}',raw[40]),[])
    rx=r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('direct commands',[x for x in lines if x.startswith('>') and re.search(rx,x)],[])
    for i in (16,17,19,20,21,25,28,34,35,43):
        tree=ast.parse(raw[i])
        write('index',i,sorted((n.lineno,n.name,n.end_lineno) for n in ast.walk(tree)
                              if isinstance(n,(ast.FunctionDef,ast.ClassDef))))
        if i in (34,35,43):
            calls=sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(tree) if isinstance(n,ast.Call))
            write('calls',i,calls)
            check('direct calls',[(k,x) for k,x in calls if x.split('.')[-1] in
                 'unlink rename rmdir remove rmtree system eval connect Popen kill terminate chmod capture deliver prepare fit_one child_exit worker_exit'.split()],[])
    with (out/'addition_junction.diff').open('xb') as dst:
        src=raw[34].splitlines(keepends=True)
        dst.write(b'--- /dev/null\n+++ b/junction_o.py\n@@ -0,0 +1,%d @@\n'%len(src))
        dst.writelines(b'+'+line for line in src)
    write('RESULT: PASS')
