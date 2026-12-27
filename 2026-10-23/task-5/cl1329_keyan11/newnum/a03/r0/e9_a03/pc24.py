"""Original PC custodian only. Separate authenticated stage, offer, bind and joint GO.
PC sees public metadata and transports ciphertext only via relay19. No retries."""
from pathlib import Path
import hashlib,json,os,sys,re,subprocess,shlex,time,base64,zlib,importlib.util
D=Path(__file__).resolve().parent
T=D.parents[4];K=D.parent;X=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1324_dense';A=T/'cl1324_keyan10';C=X.parent/'cl1319_dense/C'
NUM=K/'numeric_a03'
ORA=K/'oracle_a03'
WORK=D/'event'
N=X.parent/'n0_entry/tools/n0_118.py'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
W=T/'cl1313_wf_a_pc_r2_final'
TR=T/'cl820_labdrive_loader/exec'
HOSTS=('118','241')
ROOT={'118':'/mnt/renegade/thsxw/DenseTNT_CL1329_E9_a03','241':'/home/thsxw/womd_recv_v1/DenseTNT_CL1329_E9_a03'}
PY={'118':'/home/thsxw/cl820/cl823/venv/bin/python','241':'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}
PYHASH={'118':'badbe6a9bedb0a7c3ac0effa50119a7b55c20437fb921c67f871052f5d6467b9',
        '241':'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'}
CORE=('worker24.py','pair24.py','dependencies24.py','admin24.py','leg24.py','activation24.py','custody24.py')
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
BIND03={'attempt': 'DenseTNT-CL1329-E9-a03', 'remedy': '3e781c1f711d97f24732b716aba4289f1241881d68b0e1faac59fb23f288a90a', 'remedy_request': '184e0b991453f3884cc33ef55555297fd3afb559ad1100730156306d122ea4ab', 'predecessor': 'fcb85c881950e6a5995c40d1697ff88a3dd87d69ba53fffe7888761762ede270', 'numeric': '99fc5b1425ce971abdc4c9126f0d7758ed22fc9ae0b1e2001d26cb612b9594f1', 'scope': 'E9', 'owner': 'cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c', 'request': '618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036', 'B5': '0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073', 'activation': 'd8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb', 'links': '899fbd47a80fed57eaf52ac54136ef19a6e6f0b55c1ae91435564981fe85eaf1', 'coverage_code': '4f85f89c1862f7437b22f661097a64e2bc7b03126a15893dcce918656f65fc69'}
def verify():
    need(D.name=='e9_a03' and all(u[k]==v for k,v in BIND03.items()))
    check(T/'cl1329_keyan11/newnum/a03/PLACEHOLDER_remedy_r0.txt',u['remedy'])
    check(T/'cl1329_keyan11/newnum/a03/PLACEHOLDER_request_r0.txt',u['remedy_request'])
    check(T/'cl131_post_seed2_tools/phase_b/ssh_log/9871_10.4.42.241/stdout.txt',u['predecessor'])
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
    check(A/'OWNER_E9_24.txt',u['owner']);check(A/'REQUEST_DENSE_CL1324.md',u['request'])
    check(K/u['verdict'],u['review'])
    need(u['bundle']==ident({n:sha((D/n).read_bytes()) for n in (*CORE,'pc24.py')}))
    need(u['activation']=='d8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb')
    need(u['B5']=='0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073')
    need(u['owner']=='cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c')
    need(u['request']=='618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036')
    need(u['scope']=='E9' and u['links']=='899fbd47a80fed57eaf52ac54136ef19a6e6f0b55c1ae91435564981fe85eaf1')
    need(u['numeric']=='99fc5b1425ce971abdc4c9126f0d7758ed22fc9ae0b1e2001d26cb612b9594f1')
    need(u['coverage_code']=='4f85f89c1862f7437b22f661097a64e2bc7b03126a15893dcce918656f65fc69')
    links=check(K/'LINKS_a03.tsv',u['links']).decode().splitlines()
    need(len(links)==23)
    code={n:(D/n).read_bytes() for n in CORE}
    for line in links:
        role,n,h,p=line.split('\t');raw=check(T/p,h)
        if role=='E9' and n.startswith('bridge/'):code[n]=raw
    code['FILES.json']=wire({k:sha(v) for k,v in code.items()})
    return code
def stage(host,code):
    content={'code/'+n:b for n,b in code.items()}
    content['KIT24.json']=check(X/'KIT24.json','226815e53afcc73f20b171b9be0e05a497e851afe078311e4958c9bce7835e0a')
    if host=='241':
        for path,k,folder in ((NUM,'numeric','numeric'),(ORA,'coverage_code','oracle')):
            raw=check(path/'FILES.json',u[k])
            content[folder+'/FILES.json']=raw
            for n,h in json.loads(raw).items():
                need(not Path(n).is_absolute() and '..' not in Path(n).parts)
                content[folder+'/'+n]=check(path/n,h)
    data=base64.b64encode(zlib.compress(wire({n:base64.b64encode(b).decode() for n,b in content.items()}))).decode()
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
assert all(control[k]==v for k,v in {'attempt': 'DenseTNT-CL1329-E9-a03', 'remedy': '3e781c1f711d97f24732b716aba4289f1241881d68b0e1faac59fb23f288a90a', 'remedy_request': '184e0b991453f3884cc33ef55555297fd3afb559ad1100730156306d122ea4ab', 'predecessor': 'fcb85c881950e6a5995c40d1697ff88a3dd87d69ba53fffe7888761762ede270', 'numeric': '99fc5b1425ce971abdc4c9126f0d7758ed22fc9ae0b1e2001d26cb612b9594f1', 'scope': 'E9', 'owner': 'cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c', 'request': '618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036', 'B5': '0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073', 'activation': 'd8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb', 'links': '899fbd47a80fed57eaf52ac54136ef19a6e6f0b55c1ae91435564981fe85eaf1', 'coverage_code': '4f85f89c1862f7437b22f661097a64e2bc7b03126a15893dcce918656f65fc69'}.items())
assert not os.path.lexists(p) and not any(n.startswith(('DenseTNT-CL1324-E9','DenseTNT-CL1329-E9')) for n in os.listdir(j))
journal=[j.stat().st_dev,j.stat().st_ino]
data=json.loads(zlib.decompress(base64.b64decode(payload,validate=True)))
assert all('..' not in Path(n).parts and not Path(n).is_absolute() for n in data)
p.mkdir(mode=0o700)
for n,v in data.items():
    f=p/n;f.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    put(f,base64.b64decode(v,validate=True))
code=sha((p/'code/FILES.json').read_bytes())
session=dict(control,host=h,code=code,python=py,python_sha=ph,host_identity=ident([name,os.getuid(),journal]),
             environment=ident([ph,code,journal,h]),entry=sha((p/'code/worker24.py').read_bytes()),journal=journal)
put(p/'session',wire(session))
print('E9_ADMIN',wire(session).decode())
"""
def admin(host,op,doc):
    if op=='stage':raw=stage(host,code)
    else:
        tag=ident(cached('stage'+host))
        data=wire(doc)
        script=ROOT[host]+'/code/admin24.py'
        need(op in ('start','bind','arm','connected','transfer','detach','exit','cached','timing'))
        raw=("set -eu\numask 077\nulimit -c 0\n"+
             "printf '%s' '"+base64.b64encode(data).decode()+"' | base64 -d | "+
             shlex.join(['/usr/bin/python3','-IB',script,op,host,tag,sha(data)])+'\n').encode()
    text=raw.decode()
    need(not ssh_log.DENY.search(text) and not ssh_log.RM.findall(text))
    fname=op+host+'.sh';save(fname,raw)
    cmd=[sys.executable,'-B']
    if host=='118':cmd+=[str(N),'run','cl1329_e9a03_'+op,str(WORK/fname)]
    else:cmd+=[str(L),'10.4.42.241','--script',str(WORK/fname),'--timeout','4290' if op in ('cached','timing') else '160']
    ret=subprocess.run(cmd,cwd=T,capture_output=True)
    need(ret.returncode==0)
    if host=='118':
        out=(N.parent.parent/'records'/('cl1329_e9a03_'+op)).read_bytes()
        need(sha(raw).encode() in out and out.rstrip().endswith(b'EXIT 0'))
    else:
        [n]=re.findall(rb'\[ssh_log\] #([0-9]+) host=10\.4\.42\.241 rc=0',ret.stdout)
        q=L.parent/'ssh_log'/(n.decode()+'_10.4.42.241')
        meta=json.loads((q/'meta.json').read_bytes())
        need(meta['rc']==0 and meta['request_sha256']==sha(raw))
        out=check(q/'stdout.txt',meta['stdout_sha256'])
    [line]=[x[9:] for x in out.splitlines() if x.startswith(b'E9_ADMIN ')]
    v=json.loads(line);need(line==wire(v))
    note(op+host,v)
    return v
def commands():
    from C import relay19 as relay
    need(Path(relay.__file__).resolve()==C/'relay19.py' and Path(relay.relay.__file__).resolve()==C/'relay.py')
    argv={}
    for h in HOSTS:
        path=ROOT[h]+'/code/leg24.py'
        loader="import sys,runpy,hashlib,pathlib;p=sys.argv.pop(1);assert hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()=="+repr(sha(code['leg24.py']))+";runpy.run_path(p,run_name='__main__')"
        args=['/usr/bin/python3','-IB','-c',loader,path,h,ident(cached('stage'+h))]
        c=transport.ssh('118',args) if h=='118' else wf.cmd('receive',shlex.join(transport.SAFE_ENV+args))
        need(not ssh_log.DENY.search(c[-1]) and not ssh_log.RM.findall(c[-1]))
        argv[h]=c
    return relay,argv,{k:sha(relay.relay.canon(c)) for k,c in argv.items()}
def bound(g,pin):
    need(all(g[k]==v for k,v in BIND03.items()) and g['ruling']==u['owner'])
    need(g['pairs']==u['pairs'] and g['bundle']==u['bundle'] and g['review']==u['review'])
    facts={k:cached('start'+k) for k in HOSTS}
    need(g['sessions']=={k:ident(cached('stage'+k)) for k in HOSTS})
    need(g['facts']=={k:ident(v) for k,v in facts.items()})
    packet=dict(grant=g,pin=pin,facts=facts)
    prepared=admin('241','bind',packet)
    need(prepared==admin('118','bind',dict(packet,configuration=prepared['configuration'])))
    relay,argv,hashes=commands()
    go=dict(grant=pin,prepared=ident(prepared),both=list(HOSTS),argv=hashes,deadline=g['handoff_by'])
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
    closed=dict(go=ident(go),grant=go['grant'],leg241=ident(b['leg']),leg118=ident(a['leg']),
                source_rc=a['exit']['rc'],source_exit=ident(a['exit']),argv=hashes,headers=a['handoff']['headers'],
                codes=list(ret['outer']),eof=ret['eof'],until=end)
    need(admin('241','detach',closed)['accept']==ident(closed))
if __name__=='__main__':
    op,release,pin,*extra=sys.argv[1:]
    u=take(K/release,pin)
    code=verify()
    sys.path[:0]=list(map(str,(C.parent,W,TR,L.parent)))
    import pipes_pc as wf,transport,ssh_log
    for m,d in ((wf,W),(transport,TR),(ssh_log,L.parent)):need(Path(m.__file__).resolve()==d/(m.__name__+'.py'))
    if op=='stage':
        need(time.time()<u['issue_by'])
        WORK.mkdir()
        note('permit',u)
        for h in HOSTS:
            v=admin(h,op,None)
            need(all(v[k]==value for k,value in u.items()) and v['code']==sha(code['FILES.json']))
        sys.exit()
    need(cached('permit')==u)
    if op=='start':
        for h in HOSTS:admin(h,op,dict(session=ident(cached('stage'+h))))
    elif op=='bind':
        rel,gpin=extra;bound(take(K/rel,gpin),gpin)
    elif op=='issue':
        [approved]=extra
        issue(take(WORK/'proposed.json',approved))
    elif op=='exit':admin('241','exit',{})
    elif op in ('cached','timing'):
        need(cached('detach241')['at']>0)
        if op=='timing':need(cached('cached241')['status']=='cached')
        answer=admin('241',op,dict(go=ident(cached('issue'))))
        print(wire(answer).decode())
        need(answer.get('status') not in ('failure','unknown') and not answer.get('fault',False))
    else:raise ValueError('no operation')
