MANIFEST='1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8'
KEYS=['features_manifest', 'folds_csv', 'ledger_header', 'ledger_index', 'cache_index', 'eval_window_list']
"""One isolated sequence. Only external status and public evidence leave the sequence."""
import datetime,hashlib,json,os,re,socket,subprocess,sys,time
from pathlib import Path as P
R=P('/home/thsxw/cl788/cl1273_standin')
C=P('/home/thsxw/cl788/wf1206/code')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(ok,why):
    if not ok:raise ValueError(why)
def event(tag,**kw):
    raw=(json.dumps(dict(event=tag,at=datetime.datetime.now().astimezone().isoformat(),**kw),separators=(',',':'))+'\n').encode()
    with (R/'events.jsonl').open('ab',buffering=0) as f:
        check(f.write(raw)==len(raw),'event')
        os.fsync(f.fileno())
def main():
    check(socket.gethostname()=='newslab-server-241' and P.cwd()==R and sha(P(__file__).read_bytes())==sys.argv[1],'runner')
    check(os.getpriority(os.PRIO_PROCESS,0)==19 and os.environ['CUDA_VISIBLE_DEVICES']=='','policy')
    check(all(os.environ[k+'_NUM_THREADS']=='4' for k in ['OMP','MKL','OPENBLAS']),'threads')
    priority=subprocess.check_output(['ionice'],text=True).strip()
    check('best-effort' in priority and priority.endswith('7'),'ionice')
    event('active',pid=os.getpid(),nice=19,ionice=priority,threads=4)
    for key,h in zip(('20261006','20261007','20261008'),sys.argv[3:],strict=True):
        full=key=='20261006'
        binding=R/(key+'.json')
        raw=binding.read_bytes()
        check(sha(raw)==h,'binding')
        b=json.loads(raw)
        root=R/key
        name='standin1273_'+key
        check(b['mode']=='standin' and b['labels']==dict(kind='standin',family='A',label_seed=1273) and b['fixture'] is None and b['run_root']==str(root) and str(b['system'])==key,'scope')
        check(b['runtime']['device']=='cpu' and b['runtime']['threads']==4,'cpu')
        for n,d in b['code'].items():check(sha((C/n).read_bytes())==d,n)
        root.mkdir(mode=0o700)
        env=dict(os.environ,HOME=str(root),TMPDIR=str(root),XDG_CACHE_HOME=str(root/'.cache'),CUBLAS_WORKSPACE_CONFIG=b['runtime']['cublas_workspace_config'],CUDA_CACHE_DISABLE='1',LC_ALL='C.UTF-8',PYTHONHASHSEED='0')
        if full:
            call=[str(C/'cl449/supervisor.py'),str(binding),str(root),name,key]
        else:
            check(sha((R/'load.py').read_bytes())==sys.argv[2],'loader')
            call=[str(R/'load.py'),str(binding),h]
        event('start',system=key,case='full' if full else 'load',binding=h,id=name)
        t=time.time(); m=time.monotonic()
        p=subprocess.run([sys.executable,'-I','-B',*call],cwd=root,env=env,timeout=None if full else b['max_runtime_s'],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        seconds=time.monotonic()-m
        event('exit',system=key,rc=p.returncode,wall_s=seconds,start_epoch=t,end_epoch=time.time())
        if full:
            dest=root/'public'/name/'RECEIPT.json'
            check(dest.resolve()==dest,'public path')
            raw=dest.read_bytes()
            r=json.loads(raw)
            event('public',system=key,receipt=r,sha256=sha(raw))
            check(p.returncode==0 and r['status']=='SUCCESS' and r['exit_status']==0 and r['schema']=='cl449-blindfit-receipt-v1' and r['entry_version']=='cl1025-wf-blindfit-1.0','status')
            check(r['launch_id']==name and r['system']==b['system'] and r['binding_sha256']==h and r['code_manifest_sha256']==MANIFEST,'identity')
            check(r['input_sha256']=={k:b['inputs'][k+'_sha256'] for k in KEYS},'inputs')
            check(r['h5_sha256'] is None and r['nonfinite_flag']==0 and re.fullmatch('[a-f0-9]{64}',r['handoff_sha256']),'flags')
            check(r['fold_counts_days_recordings_windows_replaceable']==b['expected_fold_counts'],'folds')
            slot=datetime.datetime.strptime(r['receipt_utc'],'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc).timestamp()
            check(t+900<=slot<=time.time(),'slot')
        else:
            check(p.returncode==0 and seconds<=b['max_runtime_s'],'loader exit')
            result=json.loads((root/'load.json').read_bytes())
            check(result==dict(system=b['system'],binding=h,windows=2915,folds=b['expected_fold_counts'],runtime='MATCH'),'loader')
            event('loader',**result)
        event('accepted',system=key,full=full)
    event('done')
if __name__=='__main__':
    try:main()
    except BaseException as e:
        event('STOP',reason=str(e) if type(e) is ValueError else type(e).__name__)
        sys.exit(1)
