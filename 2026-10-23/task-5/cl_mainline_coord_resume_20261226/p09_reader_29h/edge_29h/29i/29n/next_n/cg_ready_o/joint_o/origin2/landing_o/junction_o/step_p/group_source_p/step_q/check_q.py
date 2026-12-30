"""One offline run. No endpoint setup or original launcher."""
import ast
import hashlib
import json
import sys
import time
from pathlib import Path

here=Path(__file__).resolve().parent
out=here/'records'
sys.path[:0]=[str(here),str(here.parents[1]),str(here.parents[6])]
import bounded_q as b
import linux_q as q
s=b.old.s


def check(name,got,want):
    print(name,'observed',got,'expected',want,flush=True)
    if got!=want: raise AssertionError(name)


def child(mode):
    if mode=='failure':
        raise SystemExit(17)
    if mode=='wait':
        time.sleep(30)


def observe(case,mode,limit,expected,interrupt=False):
    path=out/case
    path.mkdir()
    st=path.stat()
    root=s.Root(str(path),st.st_dev,st.st_ino)
    seed=s.SEEDS[0]
    entry=s.digest(case.encode())
    m=b.Member(target=child,args=(mode,))
    t=time.monotonic()
    result='exit'
    try:
        m.begin(root=root,seed=seed,entry=entry,lifetime=limit,grace=3)
        pid=m.pid
        if interrupt:
            raise LookupError('intentional parent failure')
        m.join()
    except TimeoutError:
        result='timeout'
    except LookupError:
        if not interrupt: raise
        result='parent failure'
    finally:
        m.finish()
    elapsed=time.monotonic()-t
    print(case,'wall seconds',round(elapsed,4),flush=True)
    check(case+' result',result,expected)
    natural=expected=='exit'
    kind='observed' if natural else 'aborted'
    check(case+' markers',sorted(p.name for p in path.iterdir()),
          sorted(str(seed)+'.'+k for k in ('launching',kind)))
    record=json.loads(s._read(root,str(seed)+'.'+kind))
    check(case+' identity',(record['pid']==pid,record['entry']==entry),(True,True))
    print(case,'actual exit',record['exit'],flush=True)
    if natural:
        check(case+' status',record['exit'],17 if mode=='failure' else 0)
    else:
        check(case+' reaped',(record['reaped'],record['exit'] not in (0,None),
                               elapsed<limit+10),(True,True,True))


def expect_refusal(label,fn,reason):
    try: fn()
    except s.Hold as exc: got=str(exc)
    else: got='accepted'
    check(label,got,reason)


def accounting():
    # Comparison only. Fictional data never passed to a grant, vault or archive writer.
    h=lambda n:s.digest(str(n).encode())
    scope={'example':'fixture'}
    first=dict(entry=h(1),object=h(2),lock=h(3))
    receipt=dict(scope=scope,pid=123,days=40,common={},system={},audit={},output_sha256=h(4))
    first['receipt']=s.digest(s.wire(receipt))
    receipt['exit']=0
    raw=s.wire(receipt)
    c=dict(event=h(5),receipt=receipt,complete=True)
    o=dict(event=h(6),receipt=receipt,complete=True)
    observed=dict(entry=h(1),pid=123,exit=0)
    match=dict(events=dict(control=h(5),observer=h(6)),confirmation=h(7),receipt=s.digest(raw))
    req=dict(receipt=receipt,match=match)
    def get(obs=observed,account=o,lock=first,confirm=h(7)):
        return q.match_bytes(scope,req,c,account,obs,lock,confirm)
    check('canonical match',get()==raw,True)
    expect_refusal('real exit field',lambda:get(obs=dict(observed,exit=1)),'first and exit')
    expect_refusal('peer account',lambda:get(account=dict(o,event=h(5))),'match')
    expect_refusal('pre-exit receipt',lambda:get(lock=dict(first,receipt=h(8))),'first and exit')
    expect_refusal('withdrawal confirmation',lambda:get(confirm=h(9)),'match')


def static():
    data=(here/'linux_q.py').read_text('utf8')
    tree=ast.parse(data)
    calls=[ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)]
    for name in ('sender.listen','sender.accept','batch.deliver','rx.endpoint',
                 'junction_o.worker','junction_o.supervise','old.withdraw_first','old.archive_once'):
        check('one site '+name,calls.count(name),1)
    check('bound alarm sites',calls.count('signal.setitimer'),2)
    check('no new socket factory',sorted(set(calls)&{'socket.socket','socket.create_connection',
          'socket.socketpair','ipc.Client','ipc.Listener','open','eval','exec'}),[])
    check('peer validators',calls.count('_peer'),2)
    check('deadline scopes',calls.count('_deadline'),2)
    for n in ('bounded_q.py','linux_q.py','check_q.py'):
        print(n,hashlib.sha256((here/n).read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    static()
    check('limit',b.seconds(1),1.0)
    expect_refusal('unbounded',lambda:b.seconds(float('inf')),'finite deadline')
    observe('exit0','success',12,'exit')
    observe('exit17','failure',12,'exit')
    observe('deadline','wait',1,'timeout')
    observe('interrupted','wait',1,'parent failure',True)
    accounting()
    print('LOCAL CLEANUP AND COMPARISON ONLY: COMPLETE',flush=True)
