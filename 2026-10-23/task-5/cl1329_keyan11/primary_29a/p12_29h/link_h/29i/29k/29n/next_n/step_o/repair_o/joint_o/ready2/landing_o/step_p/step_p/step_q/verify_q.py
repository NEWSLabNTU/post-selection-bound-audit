from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[15]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "810": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "4708": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
  "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
 ],
 "4781": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "4784": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "6714": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast, os, sys, time, threading
for k in ref:raw(k)
sys.path.insert(0,str(D.parent.parent))
import events_p as E, client_q as W, parent_q as Q
for obj,k,h in ((W,4781,Q.CLIENT),(E,4708,Q.EVENTS),(Q,4784,ref['4784'][1])):
    ck('origin',Path(obj.__file__).resolve(),T/ref[str(k)][0])
    ck('pin',h,ref[str(k)][1])
ck('runtime binding',Q.RUNTIME,ref['810'][1])
ck('join binding',Q.JOIN,ref['6714'][1])
ck('inventory',W.ROLES,E.ROLES)
def reject(name,f,*a):
    try:
        f(*a)
    except ValueError as e:
        ck(name,str(e),'Q-hold')
    else:ck(name,'accepted','Q-hold')
def sha(b):return hashlib.sha256(b).hexdigest()
# Local mechanical test. No valid request or account, no execution of any owner entry.
assets={}
inventory={}
for i,role in enumerate(W.ROLES):
    b=(b'q'+bytes([i])+b'\r\n\x00\xff') + (b'z'*W.LIMIT if i==0 else b'')
    path=R/('local_q%d.dat'%i)
    with path.open('xb') as f:f.write(b)
    info=path.stat()
    assets[role]=b
    inventory[role]=dict(path=str(path),sha256=sha(b),
        id=[info.st_dev,info.st_ino,info.st_size,info.st_mtime_ns])
journal=[]
def append(*row):
    journal.append(row)
    return True
def make():
    return Q.Handles(E,W,inventory,(os.getpid(),time.monotonic_ns()),append)
pool=make()
pid=os.getpid()
def session():
    return Q.Session(pool,pid,'local','no-grant')
server=session()
print('Q1 actual local bind and transport, no account snapshots')
rx,tx1=os.pipe()
rx1,tx=os.pipe()
errors=[]
seen={}
# Use separate threads only for the two blocking ends of the actual pipes.
def client():
    try:
        c=W.Client(tx1,rx1,'local','no-grant')
        try:
            for role in W.ROLES:
                with c.open_readonly(role,inventory[role]['sha256']) as fd:
                    mode=(fd.readable(),fd.seekable(),fd.writable(),hasattr(fd,'fileno'),fd.tell())
                    n=fd.seek(0,2)
                    pos=fd.seek(0)
                    digest=sha(fd.read())
                    eof=fd.read(1)
                    rewind=fd.seek(-2,2)
                    tail=fd.read(2)
                seen[role]=(mode,n,pos,digest,eof,rewind,tail,fd.closed)
            seen['maps']=(c.started,c.closed)
        finally:c.stop()
    except BaseException as e:errors.append(repr(e))
thread=threading.Thread(target=client)
thread.start()
sizes=[]
try:
    server.reply(rx,tx,None)
    ck('bound serial',server.serial,1)
    # Exercise only the data-plane primitives, no manufactured account, snapshot or grant.
    while len(pool.log.closed)<len(W.ROLES):
        serial,*message=W.receive(rx)
        result=pool.command(message)
        if type(result) is bytes:
            sizes.append(len(result))
            W.frame(tx,[serial,len(result)])
            W.send(tx,result)
        else:W.frame(tx,[serial,result])
finally:
    os.close(rx)
    os.close(tx)
    thread.join()
ck('client errors',errors,[])
reject('PID changed',session().dispatch,[1,'bind','local','no-grant',pid+1],None)
reject('first operation before snapshot',server.dispatch,[2,'open','native',inventory['native']['sha256']],None)
print('Q2 actual bytes and one-field negatives')
ck('read segments',sizes,[W.LIMIT,6,2]+[6,2]*8)
for role,b in assets.items():
    ck(role,seen[role],((True,True,False,False,0),len(b),0,sha(b),b'',len(b)-2,b[-2:],True))
ck('physical coverage',[(e.kind,e.role) for label,*rest in journal if label=='physical' for e in rest],
   [('birth','')]+[(op,r) for r in W.ROLES for op in ('open','close')])
ck('closed',pool.active,{})
bad=make()
reject('only pin changed',bad.command,['open','native','bad-pin'])
ck('rejected before physical open',bad.log.members,{})
ck('pin rejection persisted',journal[-1],('rejected','native'))
print('Q3 independent reconciliation')
opened,closed=seen['maps']
pool.compare(opened,closed,True)
ck('members and closes', (opened,closed),(pool.log.members,pool.log.closed))
reject('only one close missing',pool.compare,opened,{k:v for k,v in closed.items() if k!='native'},True)
print('Q4 bounds and failure recording')
limits=make()
role='features'
ck('bounded open',limits.command(['open',role,inventory[role]['sha256']]),6)
ck('last byte',limits.command(['read',role,5,1]),assets[role][-1:])
reject('only offset changed',limits.command,['read',role,6,1])
ck('overrun persisted',journal[-1],('rejected',role))
limits.discard()
ck('abort closes active',limits.active,{})
ck('abort journal',journal[-1][:2],('aborted-close',role))
print('Q5 static single-wait boundary and missing-evidence guard')
tree=ast.parse('\n'.join(raw(4784)))
calls=[n.func.attr for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)]
def unique_wait(names):
    Q.need(tuple(names.count(k) for k in ('Popen','wait','_finish','run','supervise'))==(1,1,1,0,0))
unique_wait(calls)
ck('single call sites',tuple(calls.count(k) for k in ('Popen','wait','_finish','run','supervise')),(1,1,1,0,0))
reject('only wait repeated on call list',unique_wait,calls+['wait'])
reject('no account is never zero',Q.checked_counts,{},None)
for k in ref:raw(k)
print('RESULT: PASS')
