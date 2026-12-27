"""Offline only: test Linux control handoff with inert children. No production roots, cards, credentials, or worker."""
import sys,os,tempfile,math,contextlib,fcntl,socket
from pathlib import Path as P
sys.path.insert(0,str(P(__file__).resolve().parent))
from continuation import *
from frames import unpack
import station as st
need(sys.platform=='linux' and sys.flags.isolated and sys.flags.no_site)
@contextlib.contextmanager
def exclusive(p,write):
    need(p==tmp/'mock.md')
    with p.open('r+b' if write else 'rb',buffering=0) as f:
        fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        yield f
def setup(tmp):
    j.ROOT=tmp/'desk'
    j.ROOT.mkdir()
    j.exclusive=exclusive
    j.signal=lambda:None
    j.LOG=tmp/'mock.md'
    original=b'## 17 mock\n'
    put(j.LOG,original)
    j.incumbent=lambda:dict(afterLen=len(original),afterSha256=H(original),afterLast=17)
    old=j.ROOT/name(SEEDS[0])
    old.mkdir()
    pre=put(old/'pre',b'not an actual reservation')
    ft=put(old/'ticket',enc(dict(approval_sha=H(b'old mock'),attempt=old.name,seed=SEEDS[0],prelog_sha=pre)))
    for k in ('pre','outcome'):j.append(SEEDS[0],k,pre,H(b'mock'),'fixture')
    old_intent=enc(dict(attempt=old.name,parent=3,ticket_sha=ft,state='BEFORE_SPAWN'))
    old_term=enc(dict(attempt=old.name,parent=3,ticket_sha=ft,state='NOT_INVOKED',intent_sha=H(old_intent),
                      pid=None,wait_status=None,exit_code=None,signal=None))
    old_adm=enc(dict(attempt=old.name,status='HOLD'))
    old_room=enc(dict(attempt=old.name,net=13897350640,required=16*2**30))
    old_done=enc(dict(attempt=old.name,status='HOLD',terminal_sha=H(old_term),admin_sha=H(old_adm),intent_sha=H(old_intent),
                      child_sha=None,consume_sha=None,first_sha=None,public_sha=None))
    put(old/'hold_terminal',old_term)
    put(old/'HOLD',enc(dict(status='HOLD',attempt=old.name,fit='NOT_INVOKED',original_ticket=ft,
           terminal=H(old_term),reuse=False,fit_starts=0,accesses=0,unknown_accesses=0)))
    link(j.ROOT,ft,H(old_term),H(b'CONTROL TEST ONLY'))
    j.ROOT.mkdir()
    src=get(R/'adm02/entry_adm02.py','effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4')
    for a,b in [('dbe893a15e4c84aab26718c9f62875119fa93a1e5cac365060c480ca2e5cc4ca',H(old_done)),
                ('19144e285f14d4ed6fbc2e863d8a4a2f05cf933a955cd6becc5c7dad89425fd1',H(old_room))]:
        need(src.count(a.encode())==1)
        src=src.replace(a.encode(),b.encode())
    e=mod('synthetic_admin',src)
    e.BASE=tmp/'fixture'
    e.R=e.BASE/'review'
    e.OUT=tmp/'exit'
    for p in (e.BASE,e.R,e.OUT,e.BASE/'runs'):p.mkdir()
    e.OLD_APPROVAL=H(b'old mock')
    e.OLD_TICKET=ft
    e.OLD_TERMINAL=H(old_term)
    e.directory=lambda p:os.open(local(p),os.O_DIRECTORY|os.O_PATH)
    def local(p):
        need(p.is_relative_to(tmp) and '..' not in p.parts)
        return p
    e.absent=lambda p:not local(p).exists()
    put(e.R/(old.name+'.ticket.json'),(old/'ticket').read_bytes())
    put(e.R/'approval.txt',b'old mock')
    put(e.R/'approval_adm02.txt',b'new mock')
    put(e.R/'decision.txt',get(D/'OWNER_WF241.md',ORDER))
    for n,b in zip(('.intent.json','.json','.room.json','.admin.json','.done.json'),(old_intent,old_term,old_room,old_adm,old_done)):
        put(e.OUT/(old.name+n),b)
    with zipfile.ZipFile(io.BytesIO(get(R/'WF241_B_REVIEW.zip','c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a'))) as z:
        for n in e.PINS:put(e.R/(n+'.py'),z.read('draft/'+n+'.py.review'))
    e.check_original()
    return e
stub=r"""
import os,sys,time,socket,math
from pathlib import Path as P
root,a,binding,seed,raw,slot,first,ack=sys.argv[1:]
root=P(root)
root.mkdir()
priv=root/'private'
priv.mkdir(mode=0o300)
with (priv/('ACCESS_'+a)).open('xb') as f:f.write((binding+' DEV_READ_RESERVED '+seed+' '+str(time.time_ns())+'\n').encode())
pp=root/'public'/a
pp.mkdir(parents=True)
tmp=root/'dummy'
tmp.write_bytes(raw.encode())
tmp.chmod(0o444)
time.sleep(max(0,int(slot)-time.time()))
tmp.rename(pp/'RECEIPT.json')
for i in range(400):
    if P(first).exists():break
    time.sleep(.02)
else:sys.exit(9)
if ack=='yes':
    with socket.socket(fileno=61) as s:s.sendall(b'ARCHIVE_COMPLETE')
"""
def packet(raw,first):
    b=b''.join(('WF241 %s %d %s\n'%(k,len(r),H(r))).encode()+r for k,r in raw.items())
    return unpack(b+b'WF241 END\n',first)
def once(e,s,samples,route):
    a=name(s)
    ticket=prepare(j.ROOT,s,H(b'new mock'),b'fixture',j.append,time.time_ns())
    desk=Desk(j.ROOT,s)
    put(e.R/(e.stem(a)+'.ticket.json'),ticket)
    x,m=snapshot(s,ticket)
    v=m.caller241.bind(x,m)
    b=obj(x.binding)
    called=[]
    class Shadow:
        def __getattr__(self,k):return getattr(os,k)
        def open(self,p,*args,**kw):
            if args:need(str(p)==BASE+'_exit' or kw.get('dir_fd') is not None)
            if str(p)==BASE+'_exit':p=e.OUT
            return os.open(p,*args,**kw)
        def posix_spawn(self,path,argv,env,**kw):
            need(path=='/bin/bash' and argv[2:]==v['args'] and not called)
            called.append(a)
            slot=math.ceil(time.time())+1
            receipt=m.receipt.build(a,s,'SUCCESS',MAN,v['binding'],tuple(b['inputs'][k+'_sha256'] for k in m.caller241.INPUTS),
                    b['labels']['h5_sha256'],tuple(map(tuple,b['expected_fold_counts'])),0,0,1,H(b'SYNTHETIC ONLY'),slot)
            cmd=['/usr/bin/python3','-IBS','-c',stub,str(e.BASE/'runs'/str(s)),a,v['binding'],str(s),receipt.decode(),
                 str(slot),str(e.view(a,'first')),'no' if route=='no_ack' else 'yes']
            return os.posix_spawn(cmd[0],cmd,env,**kw)
    m.outer=mod('outer',x.outer)
    m.outer.os=Shadow()
    m.outer.socket=NS(**{k:getattr(socket,k) for k in ('socketpair','AF_UNIX','SOCK_SEQPACKET','SHUT_RD','SHUT_WR')},
                      gethostname=lambda:v['host'])
    m.outer.SH=NS(read_bytes=lambda:x.code['launch/blindfit_launch.sh'])
    e.adapt_persist(m,a)
    class Timer:
        tick=0
        def time(self):return time.time()
        def time_ns(self):return time.time_ns()
        def monotonic(self):return time.monotonic()+self.tick
        def sleep(self,n):self.tick+=n
    timer=e.time=Timer()
    idx=[]
    def sample():return samples[min(len(idx),len(samples)-1)]
    def mem():
        n,g=sample()
        idx.append((n,g))
        return dict(available=n+94*2**30,credit=0,net=n,required=16*2**30)
    e.resource30=mem
    e.subprocess=NS(run=lambda *u,**kw:NS(stdout=('0,NVIDIA GeForce RTX 5090,%d\n'%sample()[1]).encode()))
    site=e.Site(s,H(ticket))
    site.authenticated_snapshot_and_fixed_modules=lambda _: (x,m)
    site.verify_actual_tree_runtime_roots_and_order=lambda *args:site.root.is_relative_to(tmp) and not site.root.exists()
    site.match_exclusive_exit_directory=lambda path,info,ident:os.path.samestat(info,e.OUT.stat())
    state=site.run()
    print('synthetic',site.seen,site.bad,read(e.view(a,'admin'))['status'],read(e.view(a,'terminal'))['state'] if e.view(a,'terminal').exists() else 'no terminal',flush=True)
    done=e.OUT/(e.stem(a)+'.done.json')
    need(read(done)['status']==state and not site.no_unresolved_or_prior_attempt(v))
    e.check_original()
    if route.startswith('expire'):
        need(state=='HOLD' and not called and not e.view(a,'consume').exists() and not e.view(a,'child').exists())
        need(e.view(a,'intent').exists()==(route=='expire_second'))
        if route=='expire_second':need(read(e.view(a,'terminal'))['state']=='NOT_INVOKED')
    else:
        need(called==[a])
        first=packet({k:e.read(e.view(a,k)) for k in ('first','public')},True)
        desk.observe(**first)
        need(desk.first_for(a)[0]=='SUCCESS_LOCKED')
        more=packet({k:e.read(done if k=='done' else e.view(a,k)) for k in ('intent','child','terminal','consume','admin','done','room')},False)
        if route=='no_ack':
            need(state=='HOLD' and obj(more['terminal'])['archive_declaration']=='UNCONFIRMED')
            try:desk.finish(more,j.append)
            except ValueError:pass
            else:raise ValueError('bad archive accepted')
            need(desk.first_for(a)[0]=='SUCCESS_LOCKED' and not (desk.p/'closed').exists())
        else:
            need(state=='PENDING')
            desk.finish(more,j.append)
            need((desk.p/'closed').exists())
    print(s,route,'samples',len(idx),'inert children',len(called),'state',state,'verified',flush=True)
if __name__=='__main__':
    os.umask(0o077)
    ok,low=(16*2**30,7449),(13897350640,28680)
    for group in [[('drop_then_recover',[(27300232688,32132),low,ok]),('early_wait',[low,ok]),('vram_wait',[ok,(ok[0],7448),ok])],
                  [('expire_first',[low])],[('expire_second',[ok,low])],[('no_ack',[ok])]]:
        with tempfile.TemporaryDirectory(prefix='adm-test-',dir='/tmp') as d:
            tmp=P(d)
            e=setup(tmp)
            for s,(route,samples) in zip(SEEDS,group):once(e,s,samples,route)
    print('PASS. Only local mock clocks, devices, evidence, host identity, log and child. No study or server access.')
