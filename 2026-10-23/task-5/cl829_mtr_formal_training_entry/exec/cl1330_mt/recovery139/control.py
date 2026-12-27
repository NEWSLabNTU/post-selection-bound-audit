"""Production admission under CL1311 only. No scientific release or 06 status inference."""
import os,subprocess,time,re
from pair139 import A,B,PREVIOUS,FILES,GPU,env,need,create,read,encode,four
from site139 import base,HOME,CODE,PY,name,verify_package,verify_build,admit,stop_check,gpu_idle,REQUEST,OWNER
from evidence import sha_file
from placement import Layout
from reconcile import reconcile

def hex64(s):return bool(re.fullmatch('[a-f0-9]{64}',s))
def prior07(release,package):
    top=base('07')
    need((top/'EXIT').read_bytes()==b'0\n' and not os.path.lexists(top/'HOLD'))
    need(sha_file(top/'CLOSED.json')==release['prior_closed'] and hex64(release['common_clearance']))
    closed=read(top/'CLOSED.json')
    start=read(top/'START.json')
    need(start['run']==name('07') and start['package']==package and start['request']==REQUEST)
    need(closed['start']==sha_file(top/'START.json') and closed['status']=='ADMIN_CLOSED')
    root=Layout(start['site']['plan']['paths'])
    for role in ('formal','certificate'):
        r=read(top/(role+'.json'))
        need(closed['arms'][role]==r and r['pins']==four(root/role))
        need(r['runtime_end']==sha_file(root/role/'RUNTIME_END.json'))
        need([p['rc'] for p in r['stages']]==[0,0] and r['counts']==[5858,3150786])
    need(closed['diagnostics']==reconcile(root))
    stop_check('07')

def authorize(s,package):
    rel=read(base(s)/'release.json')
    need(rel['run']==name(s) and rel['owner']==OWNER and rel['request']==REQUEST)
    need(rel['package']==package and rel['authority']=='CL1311_EARLY_PRODUCTION_ONLY')
    need(rel['review']=='PASS' and all(hex64(rel[k]) for k in ('review_sha','claims_sha','chain')))
    need(rel['common_stop'] is False and rel['science06'] in ('NOT_ACCEPTED','ACCEPTED'))
    need(rel['verdict']==dict(chain=rel['chain'],decision='PASS',runs=[name('07'),name('08')]))
    need(rel['facts']==dict(chain=rel['chain'],common='COMMON_CLEAR',prior_closed=rel['prior_closed'],
                            run=name(s),science06=rel['science06']))
    from pair139 import digest
    need(digest(encode(rel['verdict']))==rel['verdict_sha'] and digest(encode(rel['facts']))==rel['common_clearance'])
    if s=='08':prior07(rel,package)
    else:need(rel['prior_closed'] is None)
    return rel

def worker(s,root,role,phase,start):
    top=base(s)
    key=role+'_'+phase
    stop_check(s)
    need(verify_package(s)==start['package'] and verify_build(s)==start['site']['build'])
    ctx=dict(PATH='/usr/bin:/bin',HOME=str(HOME),LC_ALL='C.UTF-8',PYTHONNOUSERSITE='1',**env(s))
    for var,part in [('CUDA_CACHE_PATH','cuda'),('TORCH_HOME','torch'),('MPLCONFIGDIR','mpl'),('XDG_CACHE_HOME','cache'),('TMPDIR','tmp')]:
        ctx[var]=str(root/part)
    args=[str(PY),'-B','-s','-u',str(CODE/'worker.py'),s,role,phase]
    task=dict(parent=os.getpid(),stage=key,start=sha_file(top/'START.json'))
    need(read(top/'START.json')==start)
    create(top/(key+'.task'),encode(task))
    log=top/(key+'.log')
    if phase=='produce':gpu_idle(s)
    with log.open('xb') as stream:
        begin=time.time_ns()
        p=subprocess.Popen(args,cwd=A if s=='07' else B,env=ctx,stdin=subprocess.DEVNULL,stdout=stream,stderr=subprocess.STDOUT)
        create(top/(key+'.pid'),encode(p.pid))
        rc=p.wait()
        os.fsync(stream.fileno())
    event=dict(stage=key,pid=p.pid,rc=rc,begin=begin,end=time.time_ns(),log=sha_file(log))
    create(top/(key+'.exit'),encode(event))
    need(rc==0)
    data=read(top/(key+'.done'))
    need(data['pid']==p.pid and data['task']==task and data['environment']==start['site']['build'])
    need(data['runtime_end']==sha_file(root/role/'RUNTIME_END.json'))
    if phase=='original_readback':
        lines=[v for v in log.read_bytes().splitlines() if b'READBACK_PASS' in v]
        need(lines==[f'READBACK_PASS {role} 5858 3150786'.encode()])
    stop_check(s)
    return dict(**event,**{k:data[k] for k in ('pins','runtime_end','environment')})

def close_arm(s,root,role,start,formal):
    prod,verify=[worker(s,root,role,phase,start) for phase in ('produce','original_readback')]
    folder=root/role
    pins=four(folder)
    need(prod['pid']!=verify['pid'] and verify['pins']==pins and prod['pins']=={k:pins[k] for k in FILES[:3]})
    need(prod['runtime_end']==verify['runtime_end'])
    run,rd=read(folder/FILES[0]),read(folder/FILES[3])
    need(run['site_environment']==prod['environment'] and run['bound_formal_pins']==formal)
    need(run['gpu']==GPU and run['original']==PREVIOUS[s] and run['tf32']==[False,False])
    need(run['model']['matmul_precision']=='highest' and run['model']['seed']==int('202610'+s))
    need(run['request_sha256']==REQUEST and run['binding_sha256']==sha_file(CODE/'BINDINGS.tsv'))
    counts=[len(rd['windows']),sum(w['actions'] for w in rd['windows'])]
    need(counts==[5858,3150786] and rd['labels_read'] is False and rd['packing']==role)
    for p in (folder/'w').iterdir():
        need(p.is_file() and p.resolve()==p)
        p.chmod(0o400)
    for f in (*FILES,'RUNTIME_END.json'):(folder/f).chmod(0o400)
    (folder/'w').chmod(0o500)
    folder.chmod(0o500)
    receipt=dict(stages=[prod,verify],pins=pins,runtime_end=prod['runtime_end'],counts=counts)
    create(base(s)/(role+'.json'),encode(receipt))
    return receipt

def request(s):
    top=base(s)
    package=verify_package(s)
    release=authorize(s,package)
    root,site=admit(s)
    start=dict(run=name(s),request=REQUEST,package=package,release=release,original=PREVIOUS[s],
               site=site,parent=os.getpid(),time_ns=time.time_ns())
    create(top/'START.json',encode(start))
    for p in root.dirs.values():p.mkdir(mode=0o700)
    for part in ('cuda','torch','mpl','cache','tmp'):(root/part).mkdir(mode=0o700)
    f=close_arm(s,root,'formal',start,None)
    c=close_arm(s,root,'certificate',start,f['pins'])
    need(four(root/'formal')==f['pins'] and f['runtime_end']==c['runtime_end']==sha_file(root/'formal'/'RUNTIME_END.json'))
    diagnostics=reconcile(root)
    stop_check(s)
    need(read(top/'START.json')==start and package==verify_package(s))
    if s=='08':gpu_idle(s)
    create(top/'CLOSED.json',encode(dict(start=sha_file(top/'START.json'),status='ADMIN_CLOSED',
        arms=dict(formal=f,certificate=c),diagnostics=diagnostics,scientific_release=False,end=time.time_ns())))
