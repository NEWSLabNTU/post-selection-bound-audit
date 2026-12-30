from pathlib import Path
import ast,re,json,hashlib
here=Path(__file__).resolve().parent
out=here/'records'
lines=(out/'ledger_p.txt').read_text('utf8').splitlines()
raw={}
sha=lambda data:hashlib.sha256(data).hexdigest()
with (out/'audit_p.txt').open('x',encoding='utf8') as f:
    def emit(*args):
        print(*args,file=f,flush=True)
    def show(k,x,y):
        emit(k,'observed',x,'expected',y,'match',x==y)
    for line in lines[:47]:
        n,role,path=line.split(' ',2)
        raw[int(n)]=(here.parents[11]/path).read_bytes()
        emit(n,role,sha(raw[int(n)]),path)
    for i in (1,9,11,13,15):
        r=raw[i+1].decode('utf-8-sig').splitlines()
        show(i,r[1].split()[-1],sha(raw[i]))
        show(i,r[-1],'RESULT: PASS')
    show('frozen hashes after stop',raw[38].decode('ascii').splitlines()==
         [sha(raw[i]) for i in range(1,38)],True)
    for folder in [out,out/'whole-child',out/'whole-source',out/'whole-watch']:
        emit('inventory',folder.name,sorted(p.name for p in folder.iterdir()))
    show('stdout bytes',len(raw[39]),'nonempty on success')
    show('stderr bytes',len(raw[40]),0)
    show('both endpoint pins',raw[41]==raw[42],True)
    a,b=json.loads(raw[43]),json.loads(raw[44])
    show('same reservation',a['entry']==b['entry']==json.loads(raw[41])[1],True)
    show('distinct source and receiver PIDs',json.loads(raw[41])[3]!=b['pid'],True)
    show('receiver exit',b['exit'],0)
    for name in ('consume','received'):
        show(name,(out/'whole-child'/('20261006.'+name)).exists(),True)
    show('wrapper exit recorded',(out/'rc_p.txt').exists(),True)
    show('wrapper after recorded',(out/'after_p.txt').exists(),True)
    rx=r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir|ctrl\+c)\b'
    emit('command hits',[line for line in lines if line.startswith('>') and re.search(rx,line)])
    for i in (35,36,47):
        tree=ast.parse(raw[i])
        emit('definitions',i,sorted((n.lineno,n.name,n.end_lineno) for n in ast.walk(tree)
             if isinstance(n,(ast.FunctionDef,ast.ClassDef))))
        emit('direct calls',i,sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(tree) if isinstance(n,ast.Call)))
    with (out/'addition_p.diff').open('xb') as dst:
        src=raw[35].splitlines(keepends=True)
        dst.write(b'--- /dev/null\n+++ b/local29p.py\n@@ -0,0 +1,%d @@\n'%len(src))
        dst.writelines(b'+'+line for line in src)
    emit('TEST STATUS: STOP. First full transfer not validated.')
