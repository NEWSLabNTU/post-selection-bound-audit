"""Local only. Each original-shaped frame is invented in the source process."""
import sys,os,secrets,json
from pathlib import Path
from multiprocessing import get_context
here=Path(__file__).resolve().parent
base=here.parents[11]
cg=here.parents[4]
wf=base/'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o'
sys.path[:0]=list(map(str,(here,cg,wf/'joint_o/access2',wf/'joint_o/origin2',wf/'joint_o',wf)))
import local29p as m
import origin_ready as o
import transfer_o as tr
import numpy as np
s=m.s
A=s.SEEDS[0]
entry=s.digest(b'invented event')
prefix=str(A)+'.'
ctx=get_context('spawn')
out=here/'records'


def check(k,got,want):
    print(k,'observed',got,'expected',want,flush=True)
    if got!=want:raise AssertionError(k)


def scratch(name):
    p=out/name
    p.mkdir()
    st=p.stat()
    return s.Root(str(p),st.st_dev,st.st_ino)


def tag(x):
    return s.digest(s.wire(x))


def plan():
    tickets=tuple(s.Ticket(i,'example-'+str(i),tag(i)) for i in s.SEEDS)
    return s.Plan('fiction','BOUND_DEV',tag('runtime'),tickets,
                  s.Root(tr.ADMIN,7,2),s.Root(tr.PRIVATE,7,3))


def example():
    # One fabricated packet set solely for transport, not a binding or fit.
    names=('manifest','folds','cache_index','ledger_header','ledger_index')+o.FILES
    docs={n:('made-up-'+n).encode() for n in names}
    pins={n:s.digest(v) for n,v in docs.items()}
    src=dict(shared=dict(common=dict(features=pins['manifest'],folds=pins['folds'],
             cache_index=pins['cache_index']),members={n:pins[n] for n in o.FILES}),
             system=dict(ledger_header=pins['ledger_header'],ledger_index=pins['ledger_index']))
    return docs,src


def send(root,pid,go,ready,token,key,short,summary_pipe):
    docs,src=example()
    k=tag('window')
    snap=tr.Snapshot(A,o.basis(A,src),tag('generation'),docs,(k,),
          {k:(tag('shard'),np.zeros((6,30,2),dtype='<f4'),np.array([1,0,0,0,0,0],dtype='<f4'),0)},
          {p:tag(p) for p in ('roster','columns','projection')})
    summary,frames=tr.encode(snap,src)
    if not go.wait(25):raise RuntimeError('missing pid')
    addr=tr.target(plan(),A,pid.value,s.wire(A))
    sender=m.Transfer(address=addr,entry=entry,summary=summary,token=token,
                      source_pid=os.getpid(),key=key,root=root)
    # This separate synthetic control path tests delivery only, not independent authority.
    summary_pipe.send_bytes(summary)
    summary_pipe.close()
    sender.listen()
    ready.set()
    try:
        sender.accept()
        for body in (frames[:-1] if short else frames):
            sender.send_bytes(body)
    finally:
        sender.close()


def receive(root,source,ready,token,key,short,summary_pipe):
    if not ready.wait(25):raise RuntimeError('missing source')
    summary=summary_pipe.recv_bytes()
    summary_pipe.close()
    addr=tr.target(plan(),A,os.getpid(),s.wire(A))
    endpoint=m.Transfer(address=addr,entry=entry,summary=summary,token=token,
                        key=key,source_pid=source,root=root)
    receiver=endpoint._connect(addr,entry)
    try:
        approved=endpoint._take(addr,receiver)
        _,src=example()
        got=tr.decode(receiver,approved,src,A)
        if got.keys!=(tag('window'),):raise AssertionError('keys')
    except o.Stop as e:
        if short and str(e)=='short transfer':
            raise SystemExit(23) from None
        raise
    finally:
        receiver.close()
    endpoint._complete(addr,approved)


def transport(case,short):
    src,child,watch=[scratch(case+'-'+x) for x in ('source','child','watch')]
    pid=ctx.Value('Q',0)
    ready,go=ctx.Event(),ctx.Event()
    token,key=secrets.token_hex(32),secrets.token_bytes(32)
    pin_read,pin_write=ctx.Pipe(duplex=False)
    sender=ctx.Process(target=send,args=(src,pid,go,ready,token,key,short,pin_write))
    sender.start()
    pin_write.close()
    rx=m.Observed(target=receive,args=(child,sender.pid,ready,token,key,short,pin_read))
    rx.start_observed(watch,A,entry)
    pin_read.close()
    pid.value=rx.pid
    go.set()
    rx.join(50)
    sender.join(20)
    check(case+' source exit',sender.exitcode,0)
    check(case+' receiver actual exit',rx.exitcode,23 if short else 0)
    observed=json.loads(s._read(watch,prefix+'observed'))
    check(case+' independent observer',observed==dict(pid=rx.pid,entry=entry,exit=rx.exitcode),True)
    check(case+' distinct live processes',len({sender.pid,rx.pid,os.getpid()}),3)
    server=s._read(src,prefix+'send')
    check(case+' matched connection',server==s._read(child,prefix+'consume')==
          s._read(child,prefix+'receive'),True)
    check(case+' full EOF receipt',(child.checked()/(prefix+'received')).exists(),not short)
    if not short:
        check('committed endpoint',s._read(child,prefix+'received')==server,True)
    sender.close()
    rx.close()


def race(root,go):
    if not go.wait(15):raise RuntimeError('race start')
    try:
        m.exclusive(root,prefix+'receive',s.wire(os.getpid()))
    except FileExistsError:
        raise SystemExit(24) from None


def refuse(label,fun,err,reason=None):
    try:
        fun()
    except err as e:
        check(label,str(e) if reason else type(e).__name__,reason or err.__name__)
        return
    raise AssertionError(label)


def run():
    transport('whole',False)
    transport('short',True)
    root=scratch('race')
    go=ctx.Event()
    rivals=[ctx.Process(target=race,args=(root,go)) for _ in range(2)]
    for p in rivals:p.start()
    go.set()
    for p in rivals:p.join(30)
    check('one winner one refusal',sorted(p.exitcode for p in rivals),[0,24])
    winner=next(p.pid for p in rivals if p.exitcode==0)
    check('first claim intact',s._read(root,prefix+'receive')==s.wire(winner),True)
    for p in rivals:p.close()
    r=scratch('wrong')
    addr=tr.target(plan(),A,os.getpid(),s.wire(A))
    ep=m.Transfer(address=addr,entry=entry,summary=s.wire(dict(seed=A,manifest=tag('fiction'))),
                  source_pid=os.getpid()+1,token=secrets.token_hex(32),key=secrets.token_bytes(32),root=r)
    refuse('wrong entry before connect',lambda:ep._connect(addr,tag('other')),s.Hold,'wrong release')
    check('no endpoint occupied',len(list(r.checked().iterdir())),0)
    private,vault,archive=[scratch(k) for k in ('writer','custodian','archive')]
    name=prefix+'cg-dev'
    body=b'fictional transfer payload'
    m.exclusive(private,name,body)
    original=private.checked()/name
    identity=m._identity(original)
    refuse('changed identity',lambda:m.withdraw_first(private,vault,A,identity[:-1]+[0],entry),
           s.Hold,'generation')
    check('no pending on wrong object',(vault.checked()/(name+'.pending')).exists(),False)
    moved=m.withdraw_first(private,vault,A,identity,entry)
    check('original absent',os.path.lexists(original),False)
    check('same file',m._identity(vault.checked()/name)[:4]==identity[:4],True)
    check('move record readback',s.digest(s._read(vault,name+'.moved'))==moved,True)
    refuse('first move retained',lambda:m.exclusive(vault,name+'.pending',b'again'),FileExistsError)
    # Separate collision fixture. No permissions changed and no output removed.
    c,d=scratch('collision-a'),scratch('collision-b')
    m.exclusive(c,name,b'second')
    m.exclusive(d,name,b'first')
    saved=m._identity(d.checked()/name)
    refuse('destination occupied',lambda:m.withdraw_first(c,d,A,m._identity(c.checked()/name),entry),
           FileExistsError)
    check('collision preserved both',saved==m._identity(d.checked()/name) and
          (c.checked()/name).exists() and not (d.checked()/(name+'.moved')).exists(),True)
    receipt=dict(scope=dict(ticket=dict(seed=A)),pid=123,exit=0,fiction=True)
    refuse('archive mismatch',lambda:m.archive_once(archive,A,receipt,tag('foreign')),
           s.Hold,'account match')
    refuse('failed exit',lambda:m.archive_once(archive,A,dict(receipt,exit=1),tag(receipt)),
           s.Hold,'archive scope')
    check('archive verified',m.archive_once(archive,A,receipt,tag(receipt))==tag(receipt),True)
    refuse('archive exclusive',lambda:m.archive_once(archive,A,receipt,tag(receipt)),FileExistsError)
    check('archive independent read',s._read(archive,prefix+'account')==s.wire(receipt),True)
    print('RESULT: PASS')


if __name__=='__main__':
    run()
