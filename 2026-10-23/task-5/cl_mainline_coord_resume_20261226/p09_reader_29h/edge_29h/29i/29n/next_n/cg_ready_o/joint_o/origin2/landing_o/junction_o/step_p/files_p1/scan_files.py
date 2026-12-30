from pathlib import Path
import ast,hashlib,re
here=Path(__file__).resolve().parent
out=here/'records'
lines=(out/'ledger_files.txt').read_text('utf8').splitlines()
raw={}
sha=lambda x:hashlib.sha256(x).hexdigest()
with (out/'scan_files.txt').open('x',encoding='utf8') as f:
    def emit(*args):print(*args,file=f,flush=True)
    def check(label,observed,expected):
        emit(label,'observed',observed,'expected',expected)
        if observed!=expected:raise AssertionError(label)
    for line in lines[:39]:
        n,role,path=line.split(' ',2)
        raw[int(n)]=(here.parents[12]/path).read_bytes()
        emit(n,role,sha(raw[int(n)]),path)
    for n in (1,11,13):
        receipt=raw[n+1].decode('utf-8-sig').splitlines()
        check(n,receipt[1].split()[-1],sha(raw[n]))
        check(n,receipt[-1],'RESULT: PASS')
    check('pins',raw[33].decode().splitlines()==[sha(raw[i]) for i in range(1,31)],True)
    check('unchanged',raw[33]==raw[34],True)
    check('static',raw[31].splitlines()[-1],b'STATIC FILE SCOPE ONLY: CONFIRMED')
    check('both stderr lengths',(len(raw[32]),len(raw[36])),(0,0))
    check('file-only rc',int(raw[37]),0)
    check('observations',raw[35].count(b' observed '),15)
    check('local scope',raw[35].splitlines()[-1],b'FILE CASES ONLY: COMPLETED')
    for d in ('race','writer','custodian','collision-a','collision-b','archive'):
        emit('synthetic inventory only',d,sorted(p.name for p in (out/d).iterdir()))
    check('other fixtures',sorted(p.name for p in out.iterdir() if p.is_dir()),
          ['archive','collision-a','collision-b','custodian','race','writer'])
    rx=r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('command scan',[line for line in lines if line.startswith('>') and re.search(rx,line)],[])
    for i in (8,9,10,28,29,39):
        calls=sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(raw[i]))
                     if isinstance(n,ast.Call))
        emit(i,'source calls',calls)
        if i>=28:
            check('new direct calls',[(n,x) for n,x in calls if x.split('.')[-1] in
                'remove rmdir unlink terminate kill system chmod rename replace connect _connect listen accept Pipe Client Listener transport run'.split()],[])
    emit('FILE EVIDENCE AUDIT ONLY: COMPLETE')
