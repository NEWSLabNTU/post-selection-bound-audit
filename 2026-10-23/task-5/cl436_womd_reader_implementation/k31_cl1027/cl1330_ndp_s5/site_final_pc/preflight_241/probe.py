"""Single administrative check. No grant, admission, ledger handles or study calculation."""
import ctypes,json,multiprocessing as mp,os,sys,time
from pathlib import Path
from types import SimpleNamespace as NS
ROOT=Path('/home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01')
CODE=ROOT/'code'
TMP=Path(__file__).resolve().parent
SHA='675fae1a05745577963c82565d634a4daf966d55d3a83017ede4cb7d257c1c55'
PINS=('883d81647a31617902ec5223dfb04b499f16968ce76dbde25602484b795b7ec9',
      '3a01e7adbecc5a8c753ace14512959ac2c7e3961b17031257979bc794f69befe',
      '72f6f224b60db23b4ae3908709de943481d2dd1af468cf8b4a0e4e335bce0dda')
sys.path.insert(0,str(CODE))
import site_custody as cust,site_entry as host,site_resources as cap
from site_custody import need,sha,SEEDS
G=2**30
def log(label,**kw):print(label,json.dumps(kw,sort_keys=True),flush=True)
def clean():
    need({p.name for p in ROOT.iterdir()}=={'admin','code','restricted'})
    need(all(not any((ROOT/k).iterdir()) for k in ('admin','restricted')))
    need(TMP.parent==ROOT.parent and TMP!=ROOT and TMP.name.startswith('cl1330_noinput_'))
def fake(sink,plan):
    by={s:set(('physical','fold','views','sign','arms','native','draw')) for s in SEEDS}
    joint={'pool','failed','report'}
    events=[((0,'P2',4,0),s,x,'control_accepted','mutation_rejected','fixture',1)
            for s,ks in [*by.items(),('joint',joint)] for x in sorted(ks)]
    ep={'joint':dict(passing=SEEDS[:2],rows=24,W2_fault='rejected'),
        'seed only':dict(passing=SEEDS[:1],rows=8,W2_fault='not_separated')}
    p=NS(events=events,by_seed=by,detected=joint,endpoints=ep,cv_both=lambda:True,faults=lambda:True,finished=True)
    rows={g:dict(table_check=dict(primary=dict(group=g,scope='E9',passing=(),training='pending_control',
                      primary_rows=0),supplement=dict(status='no_passing')),passing=(),views=6,choices={},
                      moves={},retained={},eligible={},matched_joint=False,cells={}) for g in plan}
    s=dict(table_checks={g:r['table_check'] for g,r in rows.items()},training='pending_control',
           scope='E9',eligibility={g:() for g in rows},faults_by_seed=by,joint_faults=joint,
           directed_endpoints=ep,fault_events=tuple(events),release=False,zero_proven=False,
           diagnostics={},proof={},moves={},amplitudes={},joint_support=False)
    return sink.receive(rows,s,p,plan)
def child(cpu,out,stop):
    stage='guard'
    try:
        host.platform_guard(ROOT)
        clean()
        need(not stop.is_set())
        with open(os.devnull,'r+b',buffering=0) as f:
            need(f.fileno()>2)
            for n in (0,1,2):os.dup2(f.fileno(),n)
        os.sched_setaffinity(0,{cpu})
        stage='bundle'
        m=cust.inventory(CODE,SHA,PINS)
        bundle=host.Bundle(NS(root=ROOT),NS(context='fixture-only',worker_bytes=20*G),0,cpu,m)
        import torch,numpy
        need(bundle.single_thread_cpu_only() and bundle.main.r.cl298_core.RSS_LIMIT_GB==20)
        host.check_handles()
        st=dict(pid=os.getpid(),cpu=cpu,nice=os.nice(0),ionice=ctypes.CDLL(None).syscall(252,1,0)>>13,
                torch=torch.__version__,numpy=numpy.__version__,threads=len(os.listdir('/proc/self/task')),
                gpu_init=torch.cuda.is_initialized(),core_gib=bundle.main.r.cl298_core.RSS_LIMIT_GB)
        stage='isolate'
        sink=cust.Sink(TMP/'mock.json','fixture','fake-only',SHA)
        host.isolate([CODE/p for p in (*m,'FILES.json')]+[TMP/'allowed'])
        stage='checks'
        need((TMP/'allowed').read_bytes()==b'fixture')
        for path,mode in [(TMP/'denied','rb'),(TMP/'allowed','ab'),(TMP/'never-created','xb')]:
            try:
                with path.open(mode):pass
            except PermissionError:continue
            raise ValueError('restriction')
        need(bundle.main.code()==bundle.reader_code and len(bundle.reader_code)==63)
        need(sha((CODE/cust.ENTRY/'train_refs.json').read_bytes())==m[cust.ENTRY+'/train_refs.json'])
        need(bundle.main.r.cl298_core.rss_gb() is not None)
        stage='fake'
        h=fake(sink,bundle.engine.groups())
        out.send(dict(ok=True,stage=stage,checks=3,code_members=63,peak=bundle.peak_bytes(),fake_sha=h,**st))
    except BaseException as e:
        import traceback
        out.send(dict(ok=False,stage=stage,error=type(e).__name__,errno=getattr(e,'errno',None),
                      frame=[(os.path.basename(x.filename),x.lineno) for x in traceback.extract_tb(e.__traceback__)[-6:]]))
        raise SystemExit(1)
    finally:out.close()
def sample():
    import admission,first_bucket
    boot=cap.boot()
    need(boot=='a11acd87-d3ec-4314-b818-3d5377592b66')
    log('host',boot=boot,now_ns=time.time_ns(),version=sys.version,py=host.PY_SHA,
        abi=ctypes.CDLL(None).syscall(444,0,0,1),mem=cap.mem(),cores=sorted(os.sched_getaffinity(0)))
    commitments=[]
    for role,pid,gib in [('K6',3654495,94),('a02',457032,20)]:
        row=dict(role=role,status='outstanding',cap=gib*G,envelope=role)
        try:
            tick,ppid,anon,active=cap.status(pid)
            eligible=(tick==31464776 if role=='K6' else ppid==457030 and os.sched_getaffinity(pid)=={23})
            if eligible and active:
                row.update(status='running',pid=pid,tick=tick,banks=role=='K6')
                log(role,pid=pid,tick=tick,ppid=ppid,anon=anon,affinity=sorted(os.sched_getaffinity(pid)))
            else:log(role,credit=False)
        except (FileNotFoundError,ProcessLookupError,PermissionError,ValueError):log(role,credit=False)
        commitments.append(row)
    for role,capg,state,env in [('T1',70,'outstanding','K6'),('WF',0,'released','WF'),('admin',2,'outstanding','admin')]:
        commitments.append(dict(role=role,cap=capg*G,status=state,envelope=env))
    allowed=sorted(os.sched_getaffinity(0)-{23})
    def clocks():
        return {int(v[0][3:]):list(map(int,v[1:9])) for line in Path('/proc/stat').read_text().splitlines()
                if (v:=line.split()) and v[0].startswith('cpu') and v[0][3:].isdigit()}
    p=dict(boot=boot,protected_cpus=[23],protected_cores=2,idle_margin=2,disk_bytes=2*G,inodes=100000,
           reservations=commitments,priority_until_ns=time.time_ns()+120*10**9)
    reader=cap.Resources(TMP,NS(context='measurement-only',cpu_set=allowed),p)
    a=clocks()
    x=reader.current({})
    z=clocks()
    need(reader.verified(x,{}))
    raw=json.loads((TMP/'capacity_000001.json').read_bytes())
    log('measurement',**raw)
    free,pending=first_bucket.headroom(min(x.available,x.cgroup_headroom),admission.growth(x.reservations))
    rank=sorted(((round((z[i][3]-a[i][3])/max(1,sum(z[i])-sum(a[i])),3),i) for i in allowed),reverse=True)
    log('capacity',after_admin=free,after_one=free-20*G,pending=pending,top_idle=rank[:6],
        overcommit=Path('/proc/sys/vm/overcommit_memory').read_text().strip(),no_swap=x.no_swap,disk=x.disk_clear)
    need(x.io_clear and x.no_swap and x.disk_clear and x.cpus and free>=0)
    return next(i for _,i in rank if i in x.cpus)
if __name__=='__main__':
    host.platform_guard(ROOT)
    clean()
    m=cust.inventory(CODE,SHA,PINS)
    log('inventory',checked=len(m),pins=PINS,code=m['code.json'],package=SHA,unused=True)
    cpu=sample()
    for k in ('allowed','denied'):
        with (TMP/k).open('xb') as f:f.write(b'fixture')
    ctx=mp.get_context('spawn')
    q,r=ctx.Pipe()
    stop=ctx.Event()
    proc=ctx.Process(target=child,args=(cpu,r,stop))
    proc.start()
    r.close()
    proc.join()
    info=q.recv() if q.poll(1) else {}
    log('spawn',rc=proc.exitcode,**info)
    q.close()
    clean()
    need(proc.exitcode==0 and info['ok'] and info['pid']==proc.pid)
    need(sha((TMP/'mock.json').read_bytes())==info['fake_sha'] and not (TMP/'never-created').exists())
    log('finished',readback=98,unused=True,admin_empty=True,restricted_empty=True,fake_verified=True,now_ns=time.time_ns())
