"""Original PC custodian only. Separate authenticated stage, offer, bind and joint GO.
PC relays ciphertext only via relay19. Approved 241 aggregate projection at verified exit only. No retries."""
from pathlib import Path
import hashlib,json,os,sys,re,subprocess,shlex,time,base64,zlib,importlib.util
import sys,os,hashlib,time
from pathlib import Path
sys.excepthook=lambda *exc:sys.stderr.write('PC HOLD\n')
SAFE=Path('D:\\Codex\\2026-10-23\\task-5\\cl1330_keyan10\\t1\\exit_custody')
def require(b):
    if not b:raise RuntimeError('PC HOLD')
def pinned_local(p,h):require(hashlib.sha256(p.read_bytes()).hexdigest()==h)
require(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and Path.cwd()==Path('D:\\Codex\\2026-10-23\\task-5'))
require(Path(__file__).parent==SAFE==SAFE.resolve(strict=True))
pinned_local(SAFE/'owner_only.py','25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064')
sys.path.insert(0,str(SAFE))
import owner_only as acl
acl.identity()
for p in (SAFE/'owner_only.py',Path(__file__)):acl.existing(p,False)
pinned_local(Path('D:\\Codex\\2026-10-23\\task-5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\join30\\outer30_r2\\pc24.py'),'17242be6c21578e5d41d493c125b14fced12e4b923b5da36cfef1f7a7a4b09db')
pinned_local(Path('D:\\Codex\\2026-10-23\\task-5\\cl131_post_seed2_tools\\phase_b\\ssh_log.py'),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
EV=Path('D:\\Codex\\2026-10-23\\task-5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\join30\\event30')
def local_order():
    require(time.time()<1798043981)
    for f,h in [('issue','8b5063be8d4e3309523640059e686b0b142cf38f5d28dd17b9426dbf8c3c7da8'),('permit','7a699f28497f54088565eb8421e9cc272eae24f285d4aa5f6e7eb02a65c916cc'),('stage241','5bfdc438eac2dbf6c868c945b7b34287e60940d311f80c1e84d71ad85806fc49')]:
        p=EV/(f+'.json')
        acl.existing(p,False)
        pinned_local(p,h)
    for n in ('exit241.json','exit241.sent'):require(not os.path.lexists(EV/n))
D=Path('D:\\Codex\\2026-10-23\\task-5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\join30\\outer30_r2')
T=D.parents[3];K=D.parent;X=K.parents[1]/'cl1324_dense';A=T/'cl1324_keyan10';C=K/'tree'
WORK=K/'event30'
N=X.parent/'n0_entry/tools/n0_118.py'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
W=T/'cl1313_wf_a_pc_r2_final'
TR=T/'cl820_labdrive_loader/exec'
HOSTS=('118','241')
ROOT={'118':'/mnt/renegade/thsxw/DenseTNT_CL1330_T1','241':'/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'}
PY={'118':'/home/thsxw/cl820/cl823/venv/bin/python','241':'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}
PYHASH={'118':'badbe6a9bedb0a7c3ac0effa50119a7b55c20437fb921c67f871052f5d6467b9',
        '241':'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'}
CORE=('worker24.py','dependencies24.py','admin24.py','leg24.py')
MANIFEST='c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5'
def wire(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def ident(x):return sha(wire(x))
def need(ok):
    if not ok:raise RuntimeError('PC HOLD')
def check(p,h):
    b=p.read_bytes();need(sha(b)==h);return b
def take(p,h):
    raw=check(p,h);x=json.loads(raw);need(raw==wire(x));return x
def save(n,b):
    with (WORK/n).open('xb') as f:
        need(f.write(b)==len(b));f.flush();os.fsync(f.fileno())
def note(n,v):
    save(n+'.json',wire(v))
    print(n,ident(v),flush=True)
def cached(n):return json.loads((WORK/(n+'.json')).read_bytes())
def verify():
    need(not set(u).intersection({'approval','output','output_parent','sources','plans','observed','seeds','callbacks','bridge_registry'}))
    need(u['ruling']==u['owner'] and u['exclusive'] is True and u['unspent']=={'118':True,'241':True})
    need(u['K6_decision']=='accepted' and type(u['K6_groups']) is int)
    need(D.name=='outer30_r2' and u['scope']==u['private_scope']=='T1' and u['model']=='DenseTNT')
    need(u['attempt'].startswith('DenseTNT-CL1330-T1-') and u['ruling']==u['owner'])
    need(u['K6_decision']=='accepted' and u['K6_groups']==107 and u['prior']=='unspent')
    need(u['paper_scope']=='DenseTNT-T1-internal-primary8-supplement33')
    need(u['tree']==MANIFEST and u['threads']==1 and u['rss_gib']==32)
    need(not set(u).intersection({'code','journal','host','entry','python','python_sha','environment','host_identity','transport','facts','sessions','configuration'}))
    # The release pin must be independently supplied by the original issuer.
    # Only the non-sensitive decision receipts can be used here, never the raw K6 run.
    for name in ('owner','request','review','accepted_K6','T1_private','unspent_proof','site_proof','provenance'):
        raw=check(K/'evidence30'/name,u[name])
        need(raw and len(raw)<=1048576)
    need(len({u[n] for n in ('accepted_K6','T1_private','owner')})==3)
    old=take(T/'cl1329_keyan11/newnum/a03/r2/stage_a03.json','ce2063cf17dbb5bd2402b8558d38c0a33f1d83ce9d41c3c3da6380e580b1b98e')
    need(not set(u['pairs'].values()).intersection(old['pairs'].values()))
    need(len(set(u['pairs'].values()))==3)
    for name,pin in (('stage_e9.json','caff18c3c0ec016e380295864d78836a254a677371400482e3d60baae8b3675b'),
                     ('stage_a02.json','3994f45fee40aabcc0b0b5c2b20f0485984372a55cdbfd7fd3609892cd68607e')):
        old=take(A/'dense'/name,pin)
        need(set(u['pairs'])==set(old['pairs']))
        need(not set(u['pairs'].values()).intersection(old['pairs'].values()))
    need(__debug__ and sys.dont_write_bytecode and sys.flags.isolated)
    check(N,'f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58')
    check(L,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    check(TR/'transport.py','4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3')
    check(W/'pipes_pc.py','8793402189b301019c35914c8ca215d50a2dbb0764a17a1e2b15551a4575cf97')
    check(L.parent/'ssh_log/9700_10.4.42.241/stdout.txt','8f20b5d8c052533ea0f4c21a2fee3488177504f2ee3ce79a2467f9f6c2e988bc')
    check(L.parent/'ssh_log/9697_10.4.42.241/stdout.txt','1164b5fdd2f141abc5b86a9c602c0b1e16122a5d25d9eb8b0b8ed6e26217f55e')
    need(u['owner']!='cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c')
    need(u['request']!='618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036')
    check(L.parent/'ssh_log/9697_10.4.42.241/stdout.txt','1164b5fdd2f141abc5b86a9c602c0b1e16122a5d25d9eb8b0b8ed6e26217f55e')
    need(u['B5']=='0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073')
    need(u['bundle']==ident({n:sha((D/n).read_bytes()) for n in (*CORE,'pc24.py','summary30.py')}))
    need(u['activation']=='d8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb')
    need(u['B5']=='0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073')
    pins=json.loads(check(K/'FILES.json',MANIFEST))
    need(len(pins)==96)
    for n,h in pins.items():check(C/n,h)
    for key,n in [('links','LINKS.tsv'),('layout','LAYOUT.tsv'),('registrar','registrar24.py'),('provider_code','provider24.py')]:
        need(u[key]==pins[n])
    need([h for n,h in pins.items() if n.endswith('/reader_r2.py')]==[u['reader_sha']])
    need([h for n,h in pins.items() if n.endswith('/train_refs.json')]==[u['refs']])
    code={}
    for host in HOSTS:
        tree={n:(D/n).read_bytes() for n in CORE}
        if host=='241':tree['summary30.py']=(D/'summary30.py').read_bytes()
        for n,h in pins.items():
            if host=='241' or n.startswith('bridge/') or n in ('activation24.py','pair24.py','custody24.py','profile13.py','registry_ab.py','binding14.py','pair_admin.py'):
                tree[n]=check(C/n,h)
        tree['FILES.json']=wire({n:sha(b) for n,b in tree.items()})
        code[host]=tree
    return code
def prestage():
    need(type(u['issue_by']) is type(u['terminal_by']) is int)
    need(all(type(u[k]) is int for k in ('peak_bytes','reserve_bytes','remaining_quota','disk_needed','inode_needed','not_before_ns','expires_ns','site_until_ns')))
    need(u['cpus']==sorted(set(u['cpus'])) and all(type(v) is int and v>=0 for v in u['cpus']))
    need(set(u['pairs'])==set(map(str,(20261006,20261007,20261008))))
    need(all(re.fullmatch('[a-f0-9]{64}',v) for v in u['pairs'].values()))
    need(not os.path.lexists(WORK))
    loc=N.parent.parent/'records'
    need(loc.is_dir() and (L.parent/'ssh_log').is_dir())
    for op in ('stage','start','bind','arm','connected','transfer'):
        need(not os.path.lexists(loc/('cl1330_t1_'+op)))
    from tree import relay19 as relay
    need(Path(relay.__file__).resolve()==C/'relay19.py' and Path(relay.relay.__file__).resolve()==C/'relay.py')
    check(C/'relay.py',relay.RELAY)
    need(transport.SYSTEM_SSH==wf.SSH==relay.EXE)
    check(relay.EXE,relay.SSH)
    need(transport.HERE==TR and transport.T5==T)
    need((N.parent.parents[2]/'cl820_labdrive_loader/exec')==TR)
    # Validate both envelopes before any local stage record or invocation.
    for host in HOSTS:
        body=stage(host,code[host]).decode()
        need(not ssh_log.DENY.search(body) and not ssh_log.RM.findall(body))

def stage(host,code):
    content={'code/'+n:b for n,b in code.items()}
    content['KIT24.json']=check(X/'KIT24.json','226815e53afcc73f20b171b9be0e05a497e851afe078311e4958c9bce7835e0a')
    if host=='241':
        content['K6.accepted']=check(K/'evidence30/accepted_K6',u['accepted_K6'])
        content['T1.private']=check(K/'evidence30/T1_private',u['T1_private'])
    data=base64.b32encode(zlib.compress(wire({n:base64.b64encode(b).decode() for n,b in content.items()}))).decode()
    hdr='set -eu\numask 077\nulimit -c 0\n/usr/bin/python3 -IB - <<\'PY\'\n'
    return (hdr+"h,base,expected,py,ph,control="+repr((host,ROOT[host],sha(data.encode()),PY[host],PYHASH[host],u))+'\n'+
            "payload='"+data+"'\n"+INSTALL+"\nPY\n").encode()
INSTALL="""
import json,os,stat,pwd,socket,hashlib,zlib,base64
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()
def ident(x):return sha(wire(x))
def put(f,b):
    with f.open('xb') as out:
        assert out.write(b)==len(b);out.flush();os.fsync(out.fileno())
    assert f.read_bytes()==b
p=Path(base);j=p.parent/'DenseTNT_CL1312_AB'
name=socket.gethostname()
assert __debug__ and os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
assert name=={'118':'newslab-118-server','241':'newslab-server-241'}[h]
assert p.parent.resolve(strict=True)==p.parent and p.parent.stat().st_uid==os.getuid()
assert j.resolve(strict=True)==j and j.stat().st_uid==os.getuid() and stat.S_IMODE(j.stat().st_mode)==0o700
assert sha(Path(py).resolve(strict=True).read_bytes())==ph and sha(payload.encode())==expected
assert control['scope']=='T1' and control['prior']=='unspent' and control['attempt'].startswith('DenseTNT-CL1330-T1-')
assert not os.path.lexists(p) and not any(n.startswith('DenseTNT-CL1330-T1') for n in os.listdir(j))
journal=[j.stat().st_dev,j.stat().st_ino]
data=json.loads(zlib.decompress(base64.b32decode(payload)))
assert all('..' not in Path(n).parts and not Path(n).is_absolute() for n in data)
p.mkdir(mode=0o700)
for n,v in data.items():
    f=p/n;f.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    put(f,base64.b64decode(v,validate=True))
code=sha((p/'code/FILES.json').read_bytes())
session=dict(control,host=h,code=code,python=py,python_sha=ph,host_identity=ident([name,os.getuid(),journal]),
             environment=ident([ph,code,journal,h]),entry=sha((p/'code/worker24.py').read_bytes()),journal=journal)
put(p/'session',wire(session))
print('T1_ADMIN',wire(session).decode())
"""
def admin(host,op,doc):
    if op=='stage':raw=stage(host,code[host])
    else:
        tag=ident(cached('stage'+host))
        data=wire(doc)
        script=ROOT[host]+'/code/admin24.py'
        need(op in ('start','bind','arm','connected','transfer','detach','exit'))
        raw=("set -eu\numask 077\nulimit -c 0\n"+
             "printf '%s' '"+base64.b32encode(data).decode()+"' | base32 -d | "+
             shlex.join(['/usr/bin/python3','-IB',script,op,host,tag,sha(data)])+'\n').encode()
    text=raw.decode()
    need(not ssh_log.DENY.search(text) and not ssh_log.RM.findall(text))
    fname=op+host+'.sh';save(fname,raw)
    cmd=[sys.executable,'-B']
    if host=='118':cmd+=[str(N),'run','cl1330_t1_'+op,str(WORK/fname)]
    else:
        require(host=='241' and op=='exit' and WORK==EV)
        acl.private(WORK/fname,False)
        child=SAFE/'exit_log.py'
        pinned_local(child,'8c0d826cf0f158762735bde8d95acea0ec566ab23d3fc69ff5552c157deef57e')
        cmd=[sys.executable,'-IB',str(child),'10.4.42.241','--script',str(WORK/fname),'--timeout','160']
        require(sha(raw)=='e5a34ccf9b948988a10abb1c97f9d3ca87e5f4d4b80960d66e592f2493060e53')
    ret=subprocess.run(cmd,cwd=T,capture_output=True)
    need(ret.returncode==0)
    if host=='118':
        out=(N.parent.parent/'records'/('cl1330_t1_'+op)).read_bytes()
        need(sha(raw).encode() in out and out.rstrip().endswith(b'EXIT 0'))
    else:
        [n]=re.findall(rb'\[ssh_log\] #([0-9]+) host=10\.4\.42\.241 rc=0',ret.stdout)
        q=L.parent/'ssh_log'/(n.decode()+'_10.4.42.241')
        meta=json.loads((q/'meta.json').read_bytes())
        need(meta['rc']==0 and meta['request_sha256']==sha(raw))
        out=check(q/'stdout.txt',meta['stdout_sha256'])
    [line]=[x[9:] for x in out.splitlines() if x.startswith(b'T1_ADMIN ')]
    v=json.loads(line);need(line==wire(v))
    note(op+host,v)
    return v
def commands():
    from tree import relay19 as relay
    need(Path(relay.__file__).resolve()==C/'relay19.py' and Path(relay.relay.__file__).resolve()==C/'relay.py')
    argv={}
    for h in HOSTS:
        path=ROOT[h]+'/code/leg24.py'
        loader="import sys,runpy,hashlib,pathlib;p=sys.argv.pop(1);assert hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()=="+repr(sha(code[h]['leg24.py']))+";runpy.run_path(p,run_name='__main__')"
        args=['/usr/bin/python3','-IB','-c',loader,path,h,ident(cached('stage'+h))]
        c=transport.ssh('118',args) if h=='118' else wf.cmd('receive',shlex.join(transport.SAFE_ENV+args))
        need(not ssh_log.DENY.search(c[-1]) and not ssh_log.RM.findall(c[-1]))
        argv[h]=c
    return relay,argv,{k:sha(relay.relay.canon(c)) for k,c in argv.items()}
def draft():
    facts={h:cached('start'+h) for h in HOSTS}
    sessions={h:ident(cached('stage'+h)) for h in HOSTS}
    for h,v in facts.items():
        need(v['session']==sessions[h] and v['host']==h and v['attempt']==u['attempt'])
    return dict(u,sessions=sessions,facts={k:ident(v) for k,v in facts.items()},configuration=facts['241']['configuration'])
def bound(g,pin):
    need(g==draft() and ident(g)==pin)
    facts={k:cached('start'+k) for k in HOSTS}
    need(g['sessions']=={k:ident(cached('stage'+k)) for k in HOSTS})
    need(g['facts']=={k:ident(v) for k,v in facts.items()})
    packet=dict(grant=g,pin=pin,facts=facts)
    prepared=admin('241','bind',packet)
    need(prepared==admin('118','bind',packet))
    need(prepared['configuration']==g['configuration'] and prepared['authorization']==pin)
    need(prepared['reader']!=pin)
    relay,argv,hashes=commands()
    go=dict(reader=prepared["reader"],grant=pin,prepared=ident(prepared),both=list(HOSTS),argv=hashes,deadline=g['handoff_by'])
    note('proposed',go)
def issue(go):
    need(go==cached('proposed') and ident(cached('bind241'))==go['prepared']==ident(cached('bind118')))
    relay,argv,hashes=commands()
    need(hashes==go['argv'] and time.time()<u['issue_by']<go['deadline']==u['handoff_by'])
    note('issue',go)
    for h in HOSTS:need(admin(h,'arm',go)==dict(host=h,go=ident(go),armed=ident(cached('stage'+h))))
    jobs=[]
    for h in HOSTS:
        jobs.append(subprocess.Popen(argv[h],stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,close_fds=True))
    end=go['deadline']
    relay_job=relay.MemoryOnly(jobs,[hashes[h] for h in HOSTS],end,end)
    for h in HOSTS:
        need(admin(h,'connected',dict(go=ident(go),host=h))['go']==ident(go))
    ret=relay_job.once()
    need(ret==dict(direct=False,outer=(0,0),eof=True))
    note('binary-exits',ret)
    a,b=[admin(h,'transfer',dict(go=ident(go),host=h)) for h in HOSTS]
    need(a['leg']['rx']==b['leg']['tx'] and a['leg']['tx']==b['leg']['rx'])
    need(a['handoff']['headers']==b['handoff']['headers'] and a['handoff']['plans']==b['handoff']['plans']==cached('bind241')['plans'])
    need(a['exit']['rc']==0 and time.time()<end)
    closed=dict(reader=go["reader"],go=ident(go),grant=go['grant'],leg241=ident(b['leg']),leg118=ident(a['leg']),
                source_rc=a['exit']['rc'],source_exit=ident(a['exit']),argv=hashes,headers=a['handoff']['headers'],
                codes=list(ret['outer']),eof=ret['eof'],until=end)
    need(admin('241','detach',closed)['accept']==ident(closed))
if __name__=='__main__':
    op,release,pin,*extra=sys.argv[1:]
    require(op=='exit' and not extra and release=='D:\\Codex\\2026-10-23\\task-5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\prep30_r4\\review_bytes.json' and pin=='7a699f28497f54088565eb8421e9cc272eae24f285d4aa5f6e7eb02a65c916cc')
    local_order()
    require(not os.path.lexists(EV/'exit241.sh'))
    u=take(K/release,pin)
    code=verify()
    sys.path[:0]=list(map(str,(C.parent,W,TR,L.parent)))
    import pipes_pc as wf,transport,ssh_log
    for m,d in ((wf,W),(transport,TR),(ssh_log,L.parent)):need(Path(m.__file__).resolve()==d/(m.__name__+'.py'))
    if op=='stage':
        need(type(u['seconds']) is type(u['handoff_by']) is int)
        need(u['not_before_ns']<=time.time_ns()<u['issue_by']*10**9<u['handoff_by']*10**9<u['expires_ns'])
        need(u['expires_ns']<=u['site_until_ns'] and u['expires_ns']<u['terminal_by']*10**9)
        need(u['peak_bytes']>=32*2**30 and u['reserve_bytes']>=0 and u['cpus'])
        need(u['remaining_quota']>=u['disk_needed']>0 and u['inode_needed']>0)
        need(0<u['seconds']<=86400 and time.time()+u['seconds']>=u['handoff_by'])
        prestage()
        WORK.mkdir()
        note('permit',u)
        for h in HOSTS:
            v=admin(h,op,None)
            need(all(v[k]==value for k,value in u.items()) and v['code']==sha(code[h]['FILES.json']))
        sys.exit()
    need(cached('permit')==u)
    if op=='start':
        for h in HOSTS:admin(h,op,dict(session=ident(cached('stage'+h))))
        note('transport-draft',draft())
    elif op=='bind':
        [gpin]=extra
        bound(take(WORK/'transport-draft.json',gpin),gpin)
    elif op=='issue':
        [approved]=extra
        issue(take(WORK/'proposed.json',approved))
    elif op=='exit':
        # A PC lost after server detach may lack the local reply. Only reconcile the original GO.
        need(cached('issue')==cached('proposed') and cached('issue')['reader']==cached('bind241')['reader'])
        if (WORK/'detach241.json').exists():need(cached('detach241')['reader']==cached('issue')['reader'])
        require(WORK==EV and u['attempt']=='DenseTNT-CL1330-T1-a01')
        order=Path('D:\\Codex\\2026-10-23\\task-5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\prep30_r4\\order30.py')
        pinned_local(order,'54e4a7e07e7f6ae0cbed8ac7bdaf6582660c8d630855260dbb1f16c6c65c8c0e')
        sys.path.insert(0,str(order.parent))
        import order30
        order30.compare('detach',pin)
        acl.protect(EV,fresh=False)
        result=admin('241','exit',dict(go=ident(cached('issue'))))
        acl.private(EV/'exit241.json',False)
        print('exit241 receipt',ident(result))
        need(result['status']=='closed')
    else:raise ValueError('no operation')
