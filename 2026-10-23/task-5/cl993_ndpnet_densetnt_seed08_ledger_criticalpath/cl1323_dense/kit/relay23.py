"""118 only, once. No producer import with an active CLI, no private data streams."""
import sys,os,stat,socket,json,time,pwd,re,hashlib,subprocess
from pathlib import Path
H=Path('/home/thsxw')
V=Path('/mnt/renegade/thsxw')
ROOT=V/'CL1323_dense_07_08'
E=ROOT/'evidence'
S7,S8=20261007,20261008
P=V/'DT-B1-CL1322-07-a01'
Q=V/'DT-B1-CL1322-08-a01'
M7='67ba0ed5a0d61e471e62ff42f76d44d82b018918fbf86a39e4bd3b02b0de9c50'
T7='20c09a75b2ffbe20cd578b3c694d7d248e4ddda0af7fbfd0e2eed78a6cc20a96'
R7='cbccc9ecc6784e1eb2a7857981438097ddb878e6a883be8c49e359180835d455'
B7='6e5bc7011779a5ca82c9f7ca33b92df41021de7db7fec080cc1732fdf8151a64'
START7='edf20edf4677541afbcf1609b6d09fd24039971bb08e606e837e04c4127d945e'
KIT,REVIEW=sys.argv[1:]
def need(x):
    if not x:raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h=None):
    a=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(a.st_mode) and a.st_uid==os.getuid() and a.st_nlink==1)
    z=p.read_bytes()
    need(os.path.samestat(a,p.lstat()) and (h is None or sha(z)==h))
    return z
need(os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
need(socket.gethostname()=='newslab-118-server' and Path.cwd()==ROOT and ROOT.resolve()==ROOT)
need(sys.executable=='/home/thsxw/cl820/cl823/venv/bin/python' and sys.flags.isolated and sys.dont_write_bytecode and __debug__)
pins=json.loads(read(ROOT/'KIT.json',KIT))
for name,h in pins.items():read(ROOT/name,h)
sys.path.insert(0,str(ROOT/'local'))
sys.path.insert(0,str(ROOT))
import boot as b, admit22 as a
from choose23 import choose23,PROFILES
from types import SimpleNamespace
from importlib.util import spec_from_file_location,module_from_spec
for p in (ROOT,E,P):b.private(p)
auth=a.doc(ROOT/'authority.json',pins['authority.json'])
choices=a.doc(ROOT/'choices.json',pins['choices.json'])
need((a.OWNER,a.REQUEST,a.CLAIMS)==tuple(auth[n] for n in ('OWNER_EXECUTE.txt','REQUEST_CL1322_r3.md','CLAIMS_REQUEST_CL1322_r3.txt')))
need(choices['local']==M7 and a.pin(REVIEW) not in auth.values() and REVIEW!=KIT)
need(a.ident(S8)==Q.name and b.PY==sys.executable and a.CARDS==a.m.DEVICES)
def log(tag,**kw):
    b.put(E/tag,dict(at=b.now(),kit=KIT,review=REVIEW,**kw))
    print(b.now(),tag,flush=True)
def clean(p):
    need(not any(os.path.lexists(p/'all'/x) for x in ('STOP','YIELD')))
def fresh():
    clean(P)
    need(not any(os.path.lexists(x) for x in (Q,H/Q.name,E/'choice')))
def package(c,mh,n):
    b.private(c)
    pins0=a.doc(c/'MANIFEST.B1',mh)
    need(len(pins0)==n and {x.relative_to(c).as_posix() for x in c.rglob('*') if not x.is_dir()}==set(pins0)|{'MANIFEST.B1'})
    for k,h in pins0.items():read(c/k,h)
    return pins0
def live(meta):
    p=Path('/proc')/str(meta['pid'])
    try:return p.stat().st_uid==os.getuid() and sha((p/'cmdline').read_bytes())==meta['cmd']
    except (FileNotFoundError,ProcessLookupError):return False
def wait07():
    fresh()
    start=a.doc(P/'all/start',START7)
    need(start['ticket']==T7 and start['manifest']==M7)
    args=read(P/'issue/arguments').decode().splitlines()
    need(args[1:]==['B1',P.name,M7,T7])
    shell=dict(pid=int(args[0]),cmd=start['outer'])
    log('waiting07',start=START7,pid=start['pid'],outer=shell)
    # issue.sh creates rc with a redirection, then writes and exits. Never
    # inspect a half-written exit/result. A dead parent without its rc is a hold.
    while True:
        fresh()
        if not live(shell):
            need(not live(start) and read(P/'issue/rc')==b'0\n')
            break
        time.sleep(12)
    package(P/'package',M7,17)
    r=subprocess.run(['/bin/bash',str(ROOT/'terminal07.sh')],capture_output=True,stdin=subprocess.DEVNULL)
    b.save(E/'terminal07.out',r.stdout)
    log('terminal07.exit',rc=r.returncode,out=sha(r.stdout),err=sha(r.stderr))
    need(r.returncode==0 and not r.stderr)
    lines=[x for x in r.stdout.splitlines() if x.startswith(b'07 LINKED CLOSE ')]
    need(len(lines)==1)
    prior=json.loads(lines[0].split(b' ',3)[3])
    need(prior==a.prior07(M7) and prior['ticket']==T7)
    t=a.doc(P/(T7+'.json'),T7)
    need(t['registry']==R7 and t['review']==auth['independent22.txt'] and prior['binding']==B7)
    need(t['assignment']=='ef686a3b3beed44f33bb2060a1cb274943aa39c47053273d7b7e5a56f4bb7cb4')
    need(t['route']=='2fe69411ebbe34382318079ac9fb85cfd372442447c5e53f5133eadc7ee6f8e0')
    need(t['previous'] is None and t['seed']==S7 and t['used']==[0,8896417792])
    receipt=terminal(P,t,T7,M7)
    need(receipt['complete']==prior['complete'] and receipt['close']==prior['close'])
    log('accepted07',prior=prior,evidence=receipt,b2next=a.b2(S8))
    return prior
def core(p,t,th,mh):
    s=t['seed']
    need(t['id']==p.name==a.ident(s) and t['manifest']==mh and t['attempts']==1 and t['wave']==[s])
    need(t['status']=='reserved' and t['training_done'] is True and t['released'] is True)
    need(t['site']==socket.gethostname() and t['uid']==os.getuid() and t['b2']==a.b2(s))
    need((t['owner'],t['request'],t['claims'])==(a.OWNER,a.REQUEST,a.CLAIMS))
    need(t['roots']==list(map(b.private,a.issued_roots(s,t['split']))))
    need(t['floor']==[32000000000,17000000000] and t['block']==[4096,4096] and t['inode_floor']==[10000]*2)
    old,start=a.predecessor()
    need(t['predecessor']==start['ticket'])
    for k in ('python','numpy','torch','cuda','cudnn','torch_C','determinism','totals','joblog'):need(t[k]==old[k])
    res=a.doc(p/'reservation',t['registry'])
    need(all(t[k]==v for k,v in res.items()) and res['review']==t['review'] and res['b2']==t['b2'])
    info=a.doc(p/'site',t['admission'])
    for k in ('roots','manifest','split','previous','review'):need(info[k]==t[k])
    need(sha(b.encode(info['volumes']))==t['quota_evidence'])
    need([d['available'] for d in info['volumes']]==t['available']==t['quota'])
    need(all(d['site_criterion'] and d['block']==4096 and d['free_inodes']>15858 for d in info['volumes']))
    for i,v in enumerate(t['budgets']):
        need(v==dict(free=t['available'][i],granule=4096,leave=[30000000000,15000000000][i],training=0,scratch=2384000000,manifests=128000000))
    need(a.doc(p/'binding')==a.outer(p,t,th))
    need(read(p/'admit/start',t['no_prior']) and read(p/'admit/rc')==b'0\n' and read(p/'admit/end').strip())
    need(read(p/'admit/cmd').split()[0].decode()==a.cmd(['/bin/bash',str(p/'package/issue.sh'),'PLAN',p.name,mh,t['review']]))
    need(read(p/'admit/arguments').decode().splitlines()[1:]==['PLAN',p.name,mh,t['review']])
def terminal(p,t,th,mh):
    clean(p);core(p,t,th,mh)
    s=t['seed'];d=p/'all'
    start=a.doc(d/'start');end=a.doc(d/'complete')
    need(read(p/'issue/rc')==b'0\n' and read(p/'issue/end').strip() and not live(start))
    need(read(p/'issue/arguments').decode().splitlines()[1:]==['B1',p.name,mh,th])
    need(read(p/'issue/cmd').split()[0].decode()==start['outer']==a.outer(p,t,th)['cmdsha'])
    need(start['interpreter']==b.PY and start['registry']==t['registry'] and end['assignment']==t['assignment'])
    need(start['cmd']==a.cmd([b.PY,'-I','-B','-X','pycache_prefix='+str(p/'issue/unused'),str(p/'package/boot.py'),'B1',mh,th]))
    for o in (start,end):
        need(o['ticket']==th and o['roots']==t['roots'] and o['manifest']==mh and o['route']==t['route'] and o['seeds']==[s])
    need(len(end['receipts'])==3)
    phases=[];exits=[];counts=[748811,772240] if s==S7 else [1649627]*2
    for j in range(3):
        k='%d.%d'%(s,j);w=d/k
        ex=a.doc(w/'exit',a.pin(end['receipts'][k]))
        sp=a.doc(w/'spawn')
        need(ex['rc']==0 and ex['pid']==sp['pid'] and not live(sp))
        obj=a.doc(w/'result',a.pin(ex['result']))
        need(obj['meta']==a.doc(w/'entered')['meta']==sp and sp['parent']==start['pid'])
        need(sp['ticket']==th and sp['manifest']==mh and obj['seed']==s and sp['card']==(a.CARDS[j] if j<2 else ''))
        need(sp['cmd']==a.cmd([b.PY,'-I','-B','-X','pycache_prefix='+str(w/'unused'),str(p/'package/boot.py'),'B1',mh,th,str(s),str(j)]))
        exits.append(dict(pid=ex['pid'],rc=ex['rc'],exit=end['receipts'][k],result=ex['result'],spawn=sha(b.encode(sp))))
        if j<2:
            need(obj['events']==['before_load','after_load','actual','end'] and obj['output']['assignment']==t['assignment'])
            need(sha(b.encode(obj['build']))==t['b2']['build']==a.B2BUILD[s])
            for kind,calls in [('actual',0),('end',counts[j])]:
                phases.append(sha(b.encode(a.phase(w,sp,s,t,kind,calls))))
        else:
            out=obj['output']
            need(out['phases']==phases and out['route']==t['route'] and out['predecessor']==t['history'])
            need(out['seed']==s and out['rows']==3299254 and out['bytes']==3299254*5845)
            for h in ('physical','full','receipts','provenance'):a.pin(out[h])
            # Administrative placement metadata only. No reopening of any product.
            prov=a.doc(w/'provenance',out['provenance'])
            need(len(prov)==5858 and a.st.digest(prov)==out['receipts'])
            need(max(x['placement'][2] for x in prov)<=65536)
    catalogue=None
    if t.get('storage')=='full60':
        need(out['storage']=='full60' and a.doc(d/'close.exit')['rc']==0)
        catalogue=a.pin(out['catalogue']);cat=a.doc(d/'catalogue',catalogue)
        need(cat['ticket']==th and cat['ranges']==t['ranges_sha'] and len(cat['parts'])==len(t['ranges']))
        for j,item in enumerate(cat['parts']):
            prefix='part%05d'%j
            rel=a.doc(d/(prefix+'.released'),item[3])
            need(item[:3]==[j,rel['verified'],rel['archive']] and rel==a.doc(d/(prefix+'.release-intent')))
            need(rel['ticket']==th and rel['part']==j and rel['rc']==a.doc(d/(prefix+'.exit'),rel['helper'])['rc']==0)
            need(a.doc(d/(prefix+'.verified'),rel['verified'])['body']['remote']==rel['remote'])
    clean(p)
    return dict(ticket=th,manifest=mh,registry=t['registry'],binding=sha(read(p/'binding')),route=t['route'],
                start=sha(read(d/'start')),complete=sha(read(d/'complete')),outer=sha(read(p/'issue/rc')),
                close=ex['result'],provenance=out['provenance'],b2=t['b2'],exits=exits,phases=phases,catalogue=catalogue)

def cards():
    g=b.smi('gpu=uuid,name,memory.free')
    need(len(g)==2)
    z=[]
    for u,line in zip(a.CARDS,g,strict=True):
        val=line.split(', ')
        need(val[:2]==[u,'NVIDIA GeForce RTX 4090'] and len(val)==3)
        z.append(int(val[2]))
    return g if min(z)>=4000 and not b.smi('compute-apps=gpu_uuid,pid') else []
def nas23(name):
    spec=spec_from_file_location('f60',ROOT/name/'full60.py')
    f=module_from_spec(spec)
    sys.path.insert(0,str(ROOT/name))
    try:spec.loader.exec_module(f)
    finally:
        sys.path.pop(0)
        sys.modules.pop('batch08',None)
    return f
def nas_ready(name,free):
    f=nas23(name)
    local,sealed,count=PROFILES[name]
    need((f.LOCAL,f.SEALED)==(local,sealed) and f.eligible(free))
    z=min(f.site(),f.site())
    need(not os.path.lexists(f.R))
    v=os.statvfs(f.D)
    need(0<v.f_frsize<=1048576)
    if z<1052420000000+1000000000+count*sealed or (v.f_favail and v.f_favail<=count+32):return None
    return dict(effective=z,block=v.f_frsize,inodes=v.f_favail,count=count)
def snapshot():
    fresh()
    volumes=a.available()
    g=cards()
    free=[q['available'] for q in volumes]
    load=list(os.getloadavg())
    if not g or min(q['free_inodes'] for q in volumes)<=15858 or min(free)<=0:
        return None
    name=choose23(free)
    if name is None:return None
    nas=None
    if name in PROFILES:
        nas=nas_ready(name,free)
        if not nas:return None
    return dict(at=b.now(),volumes=volumes,gpu=g,load=load,name=name,free=free,nas=nas)
def settle():
    # Only pre-commit waits. A failed command, changed identity or consumed
    # attempt is terminal. Do not treat an ambiguous return as transient.
    previous=None
    while True:
        x=snapshot()
        if x and previous and previous['name']==x['name']:
            d=[l-r for l,r in zip(previous['free'],x['free'])]
            # Require stable headroom through staging; reserve 2 GB on top of
            # actual usage. Do not use a falling or crossing boundary.
            if max(d)<=8_000_000 and choose23([x['free'][0],x['free'][1]-2_000_000])==x['name']:
                if x['nas'] and previous['nas']['effective']-x['nas']['effective']>1_000_000_000:
                    previous=None
                else:return previous,x
        previous=x
        time.sleep(30)
def install(key,mh):
    source=ROOT/key
    files=package(source,mh,17 if key=='local' else 21)
    Q.mkdir(0o700)
    target=Q/'package'
    target.mkdir(0o700)
    for n,h in dict(files,**{'MANIFEST.B1':mh}).items():
        path=target/n
        need(target in path.resolve().parents and path.resolve()==path)
        path.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
        b.save(path,read(source/n,h))
    need(package(target,mh,len(files))==files)
    return files['issue.sh']
def consent(prior):
    need(a.prior07(M7)==prior and a.b2(S7)==a.doc(P/(T7+'.json'),T7)['b2'])
    need(a.b2(S8)['build']==a.B2BUILD[S8])
    t,_=a.predecessor()
    b.M=a.m;b.T=t
    return b.released()
def plan(prior):
    before,x=settle()
    name=x['name']
    key=name if name in PROFILES else 'local'
    mh=choices[key]
    if key!='local':
        subprocess.run(['/usr/bin/python3','-I','-B','-c','from cryptography.hazmat.primitives.ciphers.aead import AESGCM'],check=True,stdin=subprocess.DEVNULL)
    consent(prior)
    fresh()
    # Exclusive durable cross-branch barrier. No alternative entry from here.
    log('choice',branch=name,manifest=mh,prior=prior,before=before,site=x,authority=pins['authority.json'])
    ih=install(key,mh)
    f=[v['available'] for v in a.available()]
    need(choose23(f)==name and not os.path.lexists(H/Q.name))
    if name in PROFILES:need(nas_ready(name,f))
    gpu=consent(prior)
    args=['/bin/bash',str(Q/'package/issue.sh'),'PLAN',Q.name,mh,REVIEW]
    read(Q/'package/issue.sh',ih)
    log('plan.intent',gpu=gpu,cmd=a.cmd(args),mh=mh,issue=ih,branch=name,free=f)
    run=subprocess.run(args,cwd=Q,stdin=subprocess.DEVNULL,capture_output=True)
    b.save(E/'plan.out',run.stdout)
    log('plan.exit',rc=run.returncode,out=sha(run.stdout),err=sha(run.stderr))
    need(run.returncode==0 and not run.stderr)
    header,site,command=run.stdout.decode().splitlines()
    label,tag,manifest,th,reg,binding,deadline=header.split()
    need((label,tag,manifest)==('PLANNED',Q.name,mh))
    t=a.doc(Q/(a.pin(th)+'.json'),th)
    core(Q,t,th,mh)
    need(t['seed']==S8 and t['previous']==t['history']==prior and t['review']==REVIEW)
    need(t['deadline']==int(deadline)==t['at']+3600 and t['at']<=time.time()<t['deadline'])
    need(t['registry']==reg and read(Q/'binding',binding))
    need(choose23(t['available'])==name and t['split']==(name=='split'))
    need(sum(t['used'])==19296333824 and min(t['used'])>=0 and (t['split'] or t['used'][0]==0))
    need(site=='SITE %s FREE %s SPLIT %s USED %s ASSIGNMENT %s ROUTE %s'%(t['admission'],t['available'],t['split'],t['used'],a.pin(t['assignment']),a.pin(t['route'])))
    outer=a.outer(Q,t,th)
    need(command=='CMD '+outer['cmdsha']+' B2_BUILD '+a.B2BUILD[S8])
    if name in PROFILES:
        f=nas23(name)
        f.validate_plan(t)
        need(len(t['ranges'])<=PROFILES[name][2] and not os.path.lexists(f.R))
        f.capacity(t,0,False)
    else:
        need('storage' not in t)
        a.checkfree(t,True)
    need(package(Q/'package',mh,17 if key=='local' else 21)['issue.sh']==ih)
    need(not any(os.path.lexists(Q/y) for y in ('issue','all')))
    need(t['split'] or not os.path.lexists(H/Q.name))
    gpu=consent(prior)
    log('issue.intent',gpu=gpu,branch=name,manifest=mh,ticket=th,registry=reg,binding=binding,cmd=outer['cmdsha'],issue=ih,
        b2=t['b2'],site=t['admission'],assignment=t['assignment'],route=t['route'],dead=t['deadline'],used=t['used'])
    return t,th,mh,outer
def issue(t,th,mh,outer):
    need(time.time()<t['deadline'] and a.doc(Q/'binding')==outer)
    clean(P)
    # Already inside the detached tmux. Wait on the real bash child, not
    # tmux's creation rc. Never signal a worker even on an evidence failure.
    proc=subprocess.Popen(outer['argv'],cwd=Q,stdin=subprocess.DEVNULL)
    try:
        log('issued',pid=proc.pid,cmd=outer['cmdsha'],ticket=th)
        d=Q/'all'
        while proc.poll() is None:
            clean(Q)
            # Exclusively wait for both first-call snapshots to be complete.
            paths=[d/('20261008.%d/actual'%j) for j in (0,1)]
            if all(p.is_file() and p.stat().st_size>0 for p in paths):
                if all(read(p).endswith(b'}') for p in paths):
                    start=a.doc(d/'start')
                    need(start['ticket']==th and start['outer']==outer['cmdsha'] and start['manifest']==mh)
                    need(read(Q/'issue/arguments').decode().splitlines()[0]==str(proc.pid))
                    observed=[]
                    for j,p in enumerate(paths):
                        w=p.parent
                        sp=a.doc(w/'spawn')
                        need(sp==a.doc(w/'entered')['meta'] and sp['parent']==start['pid'] and sp['ticket']==th and sp['card']==a.CARDS[j])
                        v=a.phase(w,sp,S8,t,'actual',0)
                        observed.append(dict(pid=sp['pid'],live=live(sp),actual=sha(b.encode(v)),build=sha(b.encode(v['build']))))
                    log('actual08',parent=live(start),lanes=observed,outer=proc.pid)
                    break
            time.sleep(8)
    finally:
        code=proc.wait()
        log('outer08.exit',rc=code,pid=proc.pid)
    need(code==0 and read(Q/'issue/arguments').decode().splitlines()[0]==str(proc.pid))
    need(a.doc(Q/(th+'.json'),th)==t and a.prior07(M7)==t['previous'])
    result=terminal(Q,t,th,mh)
    log('accepted08',evidence=result,outer_rc=code,prior=t['previous'],volumes=a.available())
def main():
    log('armed',pid=os.getpid(),owner=auth['OWNER_CL1323.txt'],basis=pins['authority.json'])
    prior=wait07()
    issue(*plan(prior))
try:main()
except BaseException as exc:
    log('HOLD',kind=type(exc).__name__)
    raise
