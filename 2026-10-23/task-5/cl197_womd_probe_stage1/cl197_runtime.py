"""CL197 orchestration and persistence, without replacing bound numerical functions."""
import argparse,hashlib,json,os,sys,time,shutil,subprocess,datetime,traceback
from pathlib import Path
ROOT=Path('/mnt/evo/thsxw/womd_probe')
OUT=ROOT/'stage1'
CODE=Path('/home/thsxw/cl131/formal_s20261008/code')
UR=Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
SEEDS=(20261007,20261008)
CK={20261007:('epoch=100-b32f9d9371c094e85.ckpt','e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645'),
    20261008:('epoch=100-b64f61b32ff894cdf.ckpt','2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381')}
sys.path[:0]=[str(CODE),str(OUT/'code')]

def now():return datetime.datetime.now().astimezone().isoformat()
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(4*1024*1024),b''):h.update(b)
    return h.hexdigest()
def load(p):return json.loads(Path(p).read_text())
def verify_runtime():
    for rel,want in load(OUT/'RUNTIME_BINDINGS.json').items():
        assert sha(OUT/'code'/rel)==want,'STOP: runtime wrapper binding mismatch '+rel
def save(p,obj):
    p=Path(p);tmp=Path(str(p)+'.part')
    if p.exists() or tmp.exists():raise RuntimeError('STOP: refusing to overwrite '+str(p))
    with tmp.open('x') as f:
        json.dump(obj,f,sort_keys=True,indent=2,allow_nan=False);f.write('\n');f.flush();os.fsync(f.fileno())
    tmp.rename(p)
def stop_check():
    stops=list(OUT.glob('STOP_*'))
    if stops:raise RuntimeError('STOP: existing stop marker '+stops[0].name)
    if shutil.disk_usage('/mnt/evo').free<50_000_000_000:raise RuntimeError('STOP: disk below 50 GB')
def done(step,seed,artifacts,elapsed):
    stop_check()
    save(OUT/('DONE_%s_%s'%(step,seed)),dict(time=now(),elapsed_s=elapsed,artifacts={str(p.relative_to(OUT)):sha(p) for p in artifacts}))
def require(step,seed):
    p=OUT/('DONE_%s_%s'%(step,seed));d=load(p)
    for rel,want in d.get('artifacts',{}).items():
        assert sha(OUT/rel)==want,'STOP: done artifact mismatch '+rel
    return d
def wait_for(p):
    while not p.exists():stop_check();time.sleep(10)
    stop_check()
def state(text):
    with (OUT/'RUN_STATE.md').open('a') as f:f.write('\n'+now()+' '+text+'\n');f.flush();os.fsync(f.fileno())

def select_gpu():
    snapshot=subprocess.check_output(['nvidia-smi'],text=True)
    rows=subprocess.check_output(['nvidia-smi','--query-gpu=index,uuid,memory.free','--format=csv,noheader,nounits'],text=True)
    apps=subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_memory','--format=csv,noheader,nounits'],text=True)
    candidates=[]
    for row in rows.splitlines():
        i,uuid,free=[x.strip() for x in row.split(',')]
        i=int(i);free=int(free)
        if i!=0 or free<8192:continue
        same=[s for s in apps.splitlines() if s.split(',')[0].strip()==uuid]
        candidates.append((not same,free,i,uuid,same))
    if not candidates:raise RuntimeError('STOP: requested GPU 0 has less than 8 GiB free')
    _,free,i,uuid,same=max(candidates)
    return dict(gpu=i,uuid=uuid,free_mib=free,same_gpu_processes=same,snapshot=snapshot)

def controller(resume_reason=None):
    stop_check()
    verify_runtime()
    assert (OUT/'DONE_inputs_shared').exists(),'STOP: inputs not completed'
    inp=load(OUT/'DONE_inputs_shared')
    assert sha(OUT/'INPUT_SUMMARY.json')==inp['summary_sha256']
    assert sha(OUT/'cache/WINDOWS.jsonl')==inp['cache_index_sha256']
    summary=load(OUT/'INPUT_SUMMARY.json')
    assert sha(OUT/'INCLUDED_WINDOW_INDICES.json')==summary['included_indices_sha256']
    assert summary['final_windows']==5954-summary['excluded_windows'] and summary['excluded_windows']<=59
    assert summary['checks']['windows']==summary['checks']['native_bitwise']==summary['checks']['slot_identity']==summary['final_windows']
    if not (OUT/'STORAGE_POLICY.json').exists():
        actions=summary['actions']['two_seed_total'];free=shutil.disk_usage('/mnt/evo').free
        full=actions*(6*60*5*4+6*4+2+1+2+4+130)
        xy30=actions*(6*30*2*4+6*4+2+1+2+4+130)
        score_reserve=10_000_000_000
        store='full' if free-full-score_reserve>=50_000_000_000 else 'xy30'
        estimate=full if store=='full' else xy30
        assert free-estimate-score_reserve>=50_000_000_000,'STOP: projected outputs would leave less than 50 GB'
        save(OUT/'STORAGE_POLICY.json',dict(store=store,free_bytes_before_models=free,
            two_seed_output_estimate_bytes=estimate,scoring_and_statistics_reserve_bytes=score_reserve,
            projected_free_bytes=free-estimate-score_reserve))
        state('Output storage policy: '+store+'; projected free bytes '+str(free-estimate-score_reserve))
    lock=OUT/'CONTROLLER_LOCK'
    if lock.exists():
        assert resume_reason,'STOP: existing controller lock; a resume reason is required'
        assert not (OUT/'DONE_run_shared').exists(),'STOP: run already completed'
        prior=[int(lock.read_text().strip())]
        for p in OUT.glob('LAUNCH_*.json'):prior.append(load(p)['pid'])
        assert not any(Path('/proc/%d'%pid).exists() for pid in prior),'STOP: previous task process still exists'
        lock=OUT/('CONTROLLER_LOCK_resume_%d'%os.getpid())
        state('Resume reason: '+resume_reason)
    with lock.open('x') as f:f.write(str(os.getpid())+'\n')
    state('Controller PID %d; no future truth access before both complete ledgers.'%os.getpid())
    state('User scheduling update before any forward: GPU 0 only; serial seeds 20261007 then 20261008 within each stage.')
    for stage in ['gate','ledger','score','stats']:
        for seed in SEEDS:
            if (OUT/('DONE_%s_%d'%(stage,seed))).exists():require(stage,seed);continue
            stop_check()
            if stage in ['gate','ledger']:info=select_gpu()
            else:info=dict(gpu=None,snapshot=subprocess.check_output(['nvidia-smi'],text=True))
            env=dict(os.environ,CUDA_VISIBLE_DEVICES='0' if info['gpu']==0 else '',CUBLAS_WORKSPACE_CONFIG=':4096:8',
                PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',
                MPLCONFIGDIR=str(OUT/'mpl'))
            suffix='' if not resume_reason else '_resume_%d'%os.getpid()
            log=(OUT/('seed_%d_%s%s.log'%(seed,stage,suffix))).open('x')
            p=subprocess.Popen([PY,'-B',str(OUT/'code/seed_worker.py'),'--seed',str(seed),'--stage',stage],
                stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,env=env,start_new_session=True)
            log.close()
            info.update(seed=seed,stage=stage,pid=p.pid,time=now());save(OUT/('LAUNCH_%d_%s%s.json'%(seed,stage,suffix)),info)
            state('Seed %d stage %s PID %d GPU %s free %s MiB; same GPU processes: %s'%(seed,stage,p.pid,info['gpu'],info.get('free_mib'),info.get('same_gpu_processes',[])))
            while p.poll() is None:
                stop_check();time.sleep(10)
            assert p.returncode==0,'STOP: seed %d stage %s exited rc=%s'%(seed,stage,p.returncode)
            require(stage,seed)
        for s in SEEDS:require(stage,s)
        if (OUT/('DONE_all_%s_shared'%stage)).exists():require('all_'+stage,'shared')
        else:done('all_'+stage,'shared',[],0)
        state('Both seeds completed '+stage)
    done('run','shared',[OUT/('summary_%d.json'%s) for s in SEEDS],0)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--resume-reason');args=ap.parse_args()
    try:controller(args.resume_reason)
    except BaseException as exc:
        traceback.print_exc()
        p=OUT/'STOP_controller_shared'
        if not p.exists():save(p,dict(reason=str(exc),time=now()))
        sys.exit(1)
