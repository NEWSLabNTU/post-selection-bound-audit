from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[13]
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
 "1227": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/issuer_candidate.py",
  "4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23"
 ],
 "1321": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/install_ready/observer.py",
  "68a366336a44d47c74c0bed6ad95b591e508f6bee6ff93488256895945655d7b"
 ],
 "4700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md",
  "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
 ],
 "4701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt",
  "1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"
 ],
 "4708": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
  "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
 ],
 "4709": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/request_p.py",
  "f0a77f613305a73fc4785916765c4ac903cdbd5b8e760e53b782a70778698b14"
 ],
 "6363": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/keeper_n.py",
  "a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626"
 ],
 "6429": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/WIRE.txt",
  "c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380"
 ],
 "7001": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/HANDOFF_ND_KIT_r2.md",
  "239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast, errno, importlib.util, inspect, os, subprocess, sys, time
from dataclasses import replace

def load(i):
    spec=importlib.util.spec_from_file_location('pc_'+str(i),T/ref[str(i)][0])
    x=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(x)
    return x

def reject(label, expected, func, *args):
    try: func(*args)
    except ValueError as ex: ck(label,str(ex),expected)
    else: ck(label,'unexpected acceptance',expected)

src={i:raw(i) for i in ref}
e=load(4708)
projection=load(1321)
root=(os.getpid(),time.monotonic_ns())
test=R/'toy'
test.mkdir()
roles=('native','cache','features')+tuple(x+'/'+n for n in
       ('20261006','20261007','20261008') for x in ('manifest','stream'))
files={}
for i,role in enumerate(roles):
    p=test/('toy-%d.dat'%i)
    with p.open('xb') as f:f.write(bytes([i]))
    s=p.stat()
    files[role]={'id':(s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)}

def observe(missing):
    # Real process lifecycle at the local broker. No PID/path facts from requester.
    stream=[]
    def keep(x):
        stream.append(x)
        print('event',repr(x),flush=True)
        return True
    w=e.Recorder(keep)
    w.birth(root)
    cmd=[sys.executable,'-I','-B',str(D/'request_p.py')]
    print('local subprocess',cmd,'missing case',missing,flush=True)
    flags=os.O_RDONLY|getattr(os,'O_BINARY',0)|getattr(os,'O_NOFOLLOW',0)
    with subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE,text=True,encoding='ascii',cwd=D) as child:
        k=(child.pid,time.monotonic_ns())
        w.birth(k,root)
        for i,role in enumerate(roles):
            # Requests cannot supply an event, a name, a role, a PID or a count.
            request=child.stdout.readline()
            ck('client index',request,str(i)+'\n')
            path=test/('deliberately-absent.dat' if missing else 'toy-%d.dat'%i)
            try:fd=os.open(path,flags)
            except OSError as exc:
                w.failure(root,'open',role,-1,exc.errno)
                if not missing or exc.errno!=errno.ENOENT:raise
                child.stdin.write('failed\n')
                child.stdin.flush()
                break
            try:
                w.local_opened(root,role,fd,flags)
            finally:
                try:os.close(fd)
                except OSError as exc:
                    w.failure(root,'close',role,fd,exc.errno)
                    raise
                else:w.closed(root,role,fd)
            child.stdin.write('closed\n')
            child.stdin.flush()
        child.stdin.close()
        rc=child.wait()
        w.exit(k,rc)
        ck('child stderr',child.stderr.read(),'')
        ck('no more requests',child.stdout.read(),'')
        ck('real child status',rc,7 if missing else 0)
    ck('event count',w.through,4 if missing else 21)
    return tuple(stream)

def fold(events):
    ledger=e.Ledger(root,files)
    for op in events:ledger.apply(op)
    return ledger

print('P1')
good=observe(False)
ck('active client observed',good[1].process[0]>0 and good[1].process!=root,True)
ck('broker operation order',tuple(op.kind for op in good),
   ('birth','birth')+('open','close')*9+('exit',))
log=fold(good)
log.complete()
log.barrier(21,0,(root,))
ck('all broker handles opened once',log.members,dict.fromkeys(roles,1))
ck('all broker handles closed once',log.closed,dict.fromkeys(roles,1))
ck('direct child drained',(log.live,log.handles),({root},{}))
reject('one foreign parent','foreign-child',fold,(good[0],replace(good[1],parent=())))
reject('one unregistered role','unlisted',fold,good[:2]+(replace(good[2],role='other'),))
reject('one non-read mode','identity',fold,good[:2]+(replace(good[2],readonly=False),))
reject('one stray close','unmatched',fold,good[:3]+(replace(good[3],handle=good[3].handle+1),))
print('P1 PASS')

print('P2')
bad=observe(True)
ck('actual failure', (bad[2].kind,bad[2].error,bad[2].handle),('open',errno.ENOENT,-1))
ck('real client returned to parent',bad[-1].process,bad[1].process)
reject('missing file event stops prefix','failed-open',fold,bad)
reject('failed child status alone','failed-exit',fold,good[:-1]+(replace(good[-1],error=bad[-1].error),))
reject('failed close status alone','failed-close',fold,good[:3]+(replace(good[3],error=errno.EIO),))
reject('child role escalation','not-worker',fold,good[:2]+(replace(good[2],process=good[1].process),))
print('P2 PASS')
print('P3')
ck('barrier at intact prefix',log.barrier(21,0,(root,)),None)
reject('drop close only','gap',fold,good[:3]+good[4:])
reject('drop final child exit','loss',fold(good[:-1]).barrier,21,0,(root,))
reject('process not accounted','tree',fold(good[:-1]).barrier,20,0,(root,))
reject('one loss','loss',log.barrier,21,1,(root,))
reject('incomplete close set','incomplete',fold(good[:19]).complete)
ck('child still in prefix',fold(good[:-1]).live,{root,good[1].process})
print('P3 PASS')
print('P4')
# Interface checks only. No grant, authority substitute, auth response,
# positive counter claims, observation file or control projection is supplied.
ck('receiver counters',e.COUNTERS,projection.KEYS)
ck('constructor',tuple(inspect.signature(projection.Projection).parameters),
   ('grant','pid','authenticate','publish_atomic'))
ck('receiver call',tuple(inspect.signature(projection.Projection.push).parameters),
   ('self','record','now','final'))
ck('active producer',tuple(inspect.signature(e.Source.publish).parameters),
   ('self','raw','final'))
ck('role sequence',e.ROLES,roles)
for key in projection.KEYS:
    reject(key+' omitted',key,e.checked_counter,key,{})
    reject(key+' nonzero',key,e.checked_counter,key,{key:1})
reject('no independent provider','provider',e.Source,projection,None,root,None,None)
print('P4 PASS')
for i in ref:raw(i)
print('RESULT: PASS')
