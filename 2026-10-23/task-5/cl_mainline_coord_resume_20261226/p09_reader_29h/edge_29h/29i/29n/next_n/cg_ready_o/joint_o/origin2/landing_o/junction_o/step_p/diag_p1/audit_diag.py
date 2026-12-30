from pathlib import Path
import json,ast,hashlib,re
here=Path(__file__).resolve().parent
out=here/'records'
raw={}
sha=lambda x:hashlib.sha256(x).hexdigest()
lines=(out/'ledger_diag.txt').read_text('utf8').splitlines()
with (out/'scan_diag.txt').open('x',encoding='utf8') as f:
    def show(k,obs,expected):
        print(k,'observed',obs,'expected',expected,'match',obs==expected,file=f)
    for ln in lines[:30]:
        n,role,path=ln.split(' ',2)
        raw[int(n)]=(here.parents[12]/path).read_bytes()
        print(n,role,sha(raw[int(n)]),path,file=f)
    for n in (1,7):
        receipt=raw[n+1].decode('utf-8-sig').splitlines()
        show(n,receipt[1].split()[-1],sha(raw[n]))
        show(n,receipt[-1],'RESULT: PASS')
    for n in (9,10,11,19):
        show('plan pin '+str(n),sha(raw[n]) in raw[20].decode('utf8'),True)
    show('old ID check',raw[18].count(b'observed NoProcessFoundForGivenId'),2)
    show('claim bytes',raw[27]==raw[28],True)
    print('inventory',sorted(q.name for q in out.iterdir()),file=f)
    print('child markers',sorted(q.name for q in (out/'child').iterdir()),file=f)
    def rows(n):return list(map(json.loads,raw[n].splitlines()))
    src,rx,obs=map(rows,(21,22,23))
    print('source last',src[-1],file=f)
    print('receiver last',rx[-1],file=f)
    print('observer',obs,file=f)
    show('sender completed',src[-1]['stage'],'finished')
    show('receiver completed',rx[-1]['stage'],'finished')
    show('peer check',sum(x.get('fn')=='_peer' for x in src+rx),'>0 on success')
    show('consumer',sum(x.get('fn')=='_take' for x in rx),'>0 on success')
    show('rc',int(raw[24]),0)
    started={x['role']:x['pid'] for x in obs if x['stage']=='started'}
    ended={x['role']:x['pid'] for x in obs if x['stage']=='reaped' and not x['alive']}
    show('all children reaped',ended,started)
    show('observer start matches child logs',started,{'sender':src[0]['pid'],'receiver':rx[0]['pid']})
    for n in (19,30):
        calls=sorted((node.lineno,ast.unparse(node.func)) for node in ast.walk(ast.parse(raw[n])) if isinstance(node,ast.Call))
        print(n,calls,file=f)
        print('review calls',[(k,x) for k,x in calls if x.split('.')[-1] in
              'terminate kill remove unlink rename chmod rmdir connect system Popen'.split()],file=f)
    rxcmd=r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir|Get-Process)\b'
    print('commands',[ln for ln in lines+[raw[17].decode()] if re.search(rxcmd,ln)],file=f)
    print('STOP: no program correction authorized on this evidence.',file=f)
