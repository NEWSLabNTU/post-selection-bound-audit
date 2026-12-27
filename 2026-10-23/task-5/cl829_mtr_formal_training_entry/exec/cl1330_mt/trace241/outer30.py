"""Single target-set admission. Administrative receipts only outside the original domain."""
import os,sys,socket,json,time,stat,re,shutil,subprocess,resource,pwd
from pathlib import Path
from bound import HOME,REQUEST,OWNER,ORIG,read,need,enc,sha
from budget30 import available30,credit30
import sharing30
D=Path(__file__).resolve().parent
HAND='aab43cfd8174cdce744d1af29c082d550d7867550f8cc99bfc9126174694bf38'
RUN={'06':HOME/'mtr_formal_241/throughput06_20261206','07':Path('/var/tmp/thsxw_mtr_womd07_139_20261210')}
PY={'06':HOME/'cl870_mtr_5090_short/venv/bin/python','07':RUN['07']/'runtime/bin/python'}
GPU={'06':('GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f','610.57.04',24000),
     '07':('GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6','580.105.08',12288)}
def publish(name,obj):
    data=enc(obj)
    p=D/('.pending_'+name)
    with p.open('xb') as f:
        f.write(data);f.flush();os.fchmod(f.fileno(),0o400);os.fsync(f.fileno())
    os.link(p,D/name)
    fd=os.open(D,os.O_RDONLY|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)
    return sha(data)
def locks(seed,slot,initial=False):
    host,kind,base,_,folder,a,h=ORIG[seed]
    job=HOME/('MT_CL1330_'+kind)
    src=HOME/base
    diag=HOME/('MT_CL1330_DIAG_'+seed)
    for r in (D,job,src,diag,HOME/folder,(HOME/folder).parent):
        need(not os.path.lexists(r/'COMMON_STOP'))
    need(not any(os.path.lexists(r/'HOLD') for r in (D,src,job)))
    need(read(job/'EXIT')==b'0\n' and read(job/'receipt').splitlines()[-1]==('SEALED '+kind+' '+h).encode())
    read(src/'START',a)
    if seed=='07':
        import terminal07 as old
        old.guard()
        need(not os.path.lexists(old.OLD/'cold/certificate/RUNTIME_END.json'))
        newer=HOME/old.NEXT
        need(not os.path.lexists(newer/'COMMON_STOP'))
        if any(os.path.lexists(old.RES/n) for n in ('approval.pins','issue08.once')) or os.path.lexists(newer):
            need(read(newer/'EXIT')==b'0\n' and (newer/'CLOSED.json').is_file() and not os.path.lexists(newer/'HOLD'))
    else:
        train=HOME/'mtr_formal_241/mt_cl1308_a02'
        for r in (train,HOME/'cl1284_mtr06_gpu0',HOME/'cl1286_mtr06_gpu0'):
            need(not os.path.lexists(r/'COMMON_STOP'))
        sharing30.stage(slot,initial)
def identity(seed):
    need(os.getuid()==os.geteuid()==1000090==pwd.getpwnam('thsxw').pw_uid)
    need(socket.gethostname()==ORIG[seed][0] and D==HOME/('MT_CL1330_TRACE_'+seed))
    need(D.resolve()==D and D.stat().st_uid==1000090 and stat.S_IMODE(D.stat().st_mode)==0o700)
    need(Path.cwd()==RUN[seed] and Path(sys.executable)==PY[seed] and sys.dont_write_bytecode)
    for k,v in dict(CUDA_VISIBLE_DEVICES=GPU[seed][0],CUDA_DEVICE_ORDER='PCI_BUS_ID',PYTHONHASHSEED='202610'+seed,
                    CUBLAS_WORKSPACE_CONFIG=':4096:8',PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True').items():
        need(os.environ[k]==v)
    code=RUN[seed]/('code' if seed=='06' else 'shared/code')
    work=code/'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
    for p,h in [(code/'derived/womd_throughput_gpu0.py','f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2'),
                (work/'entry.py','3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe'),
                (work/'editor.py','048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259'),
                (work/'mtr_adapter.py','34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5')]:
        read(p,h)
    if seed=='07':read(RUN[seed]/'production_s07.py','102ff3e833be49e947eeb1ad59d338b9908711fb19ed6dcb8d4ff0dd8ff8f9d0')
def resources(seed,initial,slot):
    def smi(q):
        return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+q,'--format=csv,noheader,nounits'],text=True,timeout=15).strip()
    uid,driver,free,busy=map(str.strip,smi('gpu=uuid,driver_version,memory.free,utilization.gpu').split(','))
    need((uid,driver)==GPU[seed][:2])
    active=sharing30.card(slot,initial,smi,int(free),int(busy))
    if not initial:return
    credit=0
    if seed=='06':
        credit=credit30(dict(boot='a11acd87-d3ec-4314-b818-3d5377592b66',k6_tick=31464776,credit_anon=True))
    ram=available30()
    space=shutil.disk_usage(D).free
    need(seed=='06' and int(free)>=GPU[seed][2])
    need(ram+credit>=118*2**30 and space>2*2**30 and os.statvfs(D).f_favail>128)
    need(os.getloadavg()[0]<len(os.sched_getaffinity(0)) and resource.getrlimit(resource.RLIMIT_NOFILE)[0]>=128)
    return dict(active=active,gpu=uid,driver=driver,free=int(free),ram=ram,credit=credit,space=space)
def admit(seed,pin):
    raw=read(D/'order',pin);o=json.loads(raw)
    need(raw==enc(o) and o['seed']==seed and o['kind']=='CL1330_TRACE_ONLY' and o['slot_clear'] is True)
    for k,h in [('request',REQUEST),('owner',OWNER),('handoff',HAND),('review',o['review']),('FILES',o['package'])]:
        need(o['package' if k=='FILES' else k]==h and re.fullmatch('[a-f0-9]{64}',h));read(D/k,h)
    need(re.fullmatch('[a-f0-9]{64}',o['slot_proof']))
    files=json.loads(read(D/'FILES'))
    need(set(files)=={p.name for p in D.glob('*.py')})
    for n,h in files.items():read(D/n,h)
    need(not any(os.path.lexists(D/n) for n in ('START','HOLD','CLOSED','EXIT')))
    slot=sharing30.admission(D,o)
    identity(seed);locks(seed,slot,True)
    import session30
    session30.verify_previous(seed)
    facts=[]
    for i in range(2):
        if i:time.sleep(1)
        locks(seed,slot,True)
        facts.append(resources(seed,True,slot))
    now=time.time_ns()
    need(o['from_ns']<=now and now+o['reserve_ns']<=o['until_ns'] and o['reserve_ns']>0)
    return dict(seed=seed,order=pin,pid=os.getpid(),begin=now,facts=facts,until=o['until_ns']),slot
def main(seed,pin):
    os.umask(0o077)
    token=None;stage='admit'
    try:
        z,slot=admit(seed,pin)
        token=publish('START',z)
        def check():
            locks(seed,slot);resources(seed,False,slot)
            need(time.time_ns()<z['until'])
        stage='execute'
        import session30
        result=session30.execute(seed,token,check)
        stage='seal'
        need(len(result)==3 and sorted(x['role'] for x in result)==[0,1,2])
        check()
        publish('CLOSED',dict(seed=seed,start=token,end=time.time_ns(),results=result,science=False))
        return 0
    except BaseException as e:
        publish('HOLD',dict(stage=stage,start=token,category=type(e).__name__,time=time.time_ns()))
        return 1
if __name__=='__main__':sys.exit(main(*sys.argv[1:]))
