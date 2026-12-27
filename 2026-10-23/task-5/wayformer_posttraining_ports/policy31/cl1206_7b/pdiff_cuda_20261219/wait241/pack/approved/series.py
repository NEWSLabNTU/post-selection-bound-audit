"""Two launches of one cuda:0 stand-in binding, then one comparison. Stand-in labels only. No real label, release or unlock path.
Derived from cl1273_full/series_r2.py. The supervisor and the 43 code files are the ones already placed for CL1258/CL1273."""
MANIFEST='1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8'
KEYS=['features_manifest', 'folds_csv', 'ledger_header', 'ledger_index', 'cache_index', 'eval_window_list']
GPU_NAME='NVIDIA GeForce RTX 5090'
NEED_FREE_MIB=7449
RUNTIME={'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}
import datetime,hashlib,json,os,re,socket,subprocess,sys,threading,time
from pathlib import Path as P
R=P('/home/thsxw/cl788/wfpdiff_cuda_standin')
C=P('/home/thsxw/cl788/wf1206/code')
KEY='20261006'
LEGS=('a','b')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(ok,why):
    if not ok:raise ValueError(why)
def event(tag,**kw):
    raw=(json.dumps(dict(event=tag,at=datetime.datetime.now().astimezone().isoformat(),**kw),separators=(',',':'))+'\n').encode()
    with (R/'events.jsonl').open('ab',buffering=0) as f:
        check(f.write(raw)==len(raw),'event')
        os.fsync(f.fileno())
def smi(query):
    return subprocess.check_output(['nvidia-smi','-i','0','--query-'+query,'--format=csv,noheader,nounits'],text=True,timeout=60)
def card():
    name,total,used=[x.strip() for x in smi('gpu=name,memory.total,memory.used').strip().split(',')]
    return name,int(total)-int(used),int(used)
def users():
    return [(int(p),int(m) if m.strip().isdigit() else 0) for p,m in (l.split(',') for l in smi('compute-apps=pid,used_memory').splitlines() if l.strip())]
def parent(pid):
    try:return int(re.search(r'^PPid:\s+(\d+)',P('/proc/%d/status'%pid).read_text(),re.M).group(1))
    except (OSError,AttributeError):return -1
def wait_for_memory(leg):
    told=False
    while True:
        name,free,used=card()
        check(name==GPU_NAME,'card name')
        if free>=NEED_FREE_MIB:
            event('card',leg=leg,name=name,free_mib=free,used_mib=used,need_mib=NEED_FREE_MIB,others=users())
            return
        if not told:event('waiting',leg=leg,free_mib=free,need_mib=NEED_FREE_MIB)
        told=True
        time.sleep(60)
def sample(leg,pid,stop,peak):
    """Reads only. One line every 2 s: time, card used, memory of the direct child of our supervisor, number of other users."""
    with (R/('gpu_%s.tsv'%leg)).open('x') as f:
        while not stop.wait(2):
            try:
                rows=users()
                mine=sum(m for p,m in rows if parent(p)==pid)
                used=card()[2]
                f.write('%d\t%d\t%d\t%d\n'%(time.time(),used,mine,sum(parent(p)!=pid for p,_ in rows)))
                f.flush()
                peak['worker_mib']=max(peak['worker_mib'],mine)
                peak['card_mib']=max(peak['card_mib'],used)
                peak['samples']+=1
            except (OSError,ValueError,subprocess.SubprocessError):
                peak['misses']+=1
def launch(leg,binding,raw,b,h):
    root=R/('run_'+leg)
    name='standin_pdiffcuda_%s_%s'%(KEY,leg)
    root.mkdir(mode=0o700)
    env=dict(os.environ,HOME=str(root),TMPDIR=str(root),XDG_CACHE_HOME=str(root/'.cache'),CUBLAS_WORKSPACE_CONFIG=b['runtime']['cublas_workspace_config'],CUDA_CACHE_DISABLE='1',LC_ALL='C.UTF-8',PYTHONHASHSEED='0')
    call=[str(C/'cl449/supervisor.py'),str(binding),str(root),name,KEY]
    event('start',leg=leg,binding=h,id=name)
    t=time.time(); m=time.monotonic()
    peak=dict(worker_mib=0,card_mib=0,samples=0,misses=0)
    stop=threading.Event()
    p=subprocess.Popen([sys.executable,'-I','-B',*call],cwd=root,env=env,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    watcher=threading.Thread(target=sample,args=(leg,p.pid,stop,peak),daemon=True)
    watcher.start()
    rc=p.wait()
    stop.set()
    watcher.join(120)
    event('exit',leg=leg,rc=rc,wall_s=time.monotonic()-m,start_epoch=t,end_epoch=time.time(),gpu=peak)
    dest=root/'public'/name/'RECEIPT.json'
    check(dest.resolve()==dest,'public path')
    raw=dest.read_bytes()
    r=json.loads(raw)
    event('public',leg=leg,receipt=r,sha256=sha(raw))
    check(rc==0 and r['status']=='SUCCESS' and r['exit_status']==0 and r['schema']=='cl449-blindfit-receipt-v1' and r['entry_version']=='cl1025-wf-blindfit-1.0','status')
    check(r['launch_id']==name and r['system']==b['system'] and r['binding_sha256']==h and r['code_manifest_sha256']==MANIFEST,'identity')
    check(r['input_sha256']=={k:b['inputs'][k+'_sha256'] for k in KEYS},'inputs')
    check(r['h5_sha256'] is None and r['nonfinite_flag']==0 and re.fullmatch('[a-f0-9]{64}',r['handoff_sha256']),'flags')
    check(r['fold_counts_days_recordings_windows_replaceable']==b['expected_fold_counts'],'folds')
    slot=datetime.datetime.strptime(r['receipt_utc'],'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc).timestamp()
    check(t+900<=slot<=time.time(),'slot')
    event('accepted',leg=leg)
    return r['handoff_sha256']
def main():
    check(socket.gethostname()=='newslab-server-241' and P.cwd()==R and sha(P(__file__).read_bytes())==sys.argv[1],'runner')
    check(os.getpriority(os.PRIO_PROCESS,0)==19 and os.environ['CUDA_VISIBLE_DEVICES']=='','policy')
    check(all(os.environ[k+'_NUM_THREADS']=='4' for k in ['OMP','MKL','OPENBLAS']),'threads')
    priority=subprocess.check_output(['ionice'],text=True).strip()
    check('best-effort' in priority and priority.endswith('7'),'ionice')
    event('active',pid=os.getpid(),nice=19,ionice=priority,threads=4)
    check(sha((R/'compare.py').read_bytes())==sys.argv[2],'compare')
    binding=R/(KEY+'.json')
    raw=binding.read_bytes()
    h=sys.argv[3]
    check(sha(raw)==h,'binding')
    b=json.loads(raw)
    check(b['mode']=='standin' and b['labels']==dict(kind='standin',family='A',label_seed=1273) and b['fixture'] is None and b['run_root']==str(R) and str(b['system'])==KEY,'scope')
    check(b['runtime']==RUNTIME,'runtime')
    for n,d in b['code'].items():check(sha((C/n).read_bytes())==d,n)
    digests=[]
    for leg in LEGS:
        wait_for_memory(leg)
        digests.append(launch(leg,binding,raw,b,h))
    event('pair',handoff_sha256=digests,identical=digests[0]==digests[1])
    with (R/'compare.log').open('xb') as log:
        p=subprocess.run([sys.executable,'-I','-B',str(R/'compare.py'),h,*digests],cwd=R,env=dict(os.environ,HOME=str(R),TMPDIR=str(R)),stdin=subprocess.DEVNULL,stdout=log,stderr=log)
    check(p.returncode==0,'compare exit %d'%p.returncode)
    event('result',**json.loads((R/'RESULT.json').read_bytes()))
    event('done')
if __name__=='__main__':
    try:main()
    except BaseException as e:
        event('STOP',reason=str(e) if type(e) is ValueError else type(e).__name__)
        sys.exit(1)
