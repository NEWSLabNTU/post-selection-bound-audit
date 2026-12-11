"""Foreground pair only; no stop, restart, resume or production mutation."""
from pathlib import Path
import datetime,hashlib,json,os,subprocess,time
ROOT=Path(__file__).parent
W=ROOT.parent.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def production():
    p=Path('/proc/631116')
    return dict(pid=631116,start_ticks=(p/'stat').read_text().split()[21],cmdline=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode(),
                entry_sha256=sha(W/'entry/predict_ledger_133.py'),bridge_sha256=sha(W/'sources/densetnt/formal/scenario_to_m2i.py'))
before=production()
assert before['entry_sha256']=='68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109'
assert before['bridge_sha256']=='c6be75c165b4528ee1b4057859c80516c4fce2c5fbf8b846b4a46f2f02bd2355'
assert sha(W/'checkpoints/densetnt/20261006/last.pt')=='3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce'
env=os.environ.copy()
env.update(PYTHONPATH=str(W/'runtime/dense06_np1264')+os.pathsep+str(W/'entry'),CUDA_VISIBLE_DEVICES='GPU-d009f623-6933-aef3-659f-46d609b322b8',PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
(ROOT/'runtime').mkdir()
for k in ['TMPDIR','XDG_CACHE_HOME','XDG_CONFIG_HOME','MPLCONFIGDIR','TORCH_HOME','CUDA_CACHE_PATH']:
    env[k]=str(ROOT/'runtime')
receipt=dict(started_at=datetime.datetime.now().astimezone().isoformat(),production_before=before,runs=[],source_hashes={p.name:sha(p) for p in ROOT.iterdir() if p.is_file()})
for label,entry in [('old','predict_old_measured.py'),('cached','predict_cached_measured.py')]:
    gpu=subprocess.check_output(['nvidia-smi','--query-gpu=uuid,memory.free,memory.used,utilization.gpu','--format=csv,noheader'],text=True)
    command=[str(W/'venv/bin/python'),'-B',str(ROOT/entry),'--rehearsal','--model','densetnt','--seed','20261006','--device','cuda:0','--checkpoint',str(W/'checkpoints/densetnt/20261006/last.pt'),'--inputs',str(W/'native_v1'),'--output',str(ROOT/(label+'_output'))]
    start=time.perf_counter();stamp=datetime.datetime.now().astimezone().isoformat()
    with (ROOT/(label+'.log')).open('xb') as f:
        run=subprocess.run(command,env=env,cwd=ROOT,stdout=f,stderr=subprocess.STDOUT)
    receipt['runs'].append(dict(label=label,command=command,started_at=stamp,seconds=time.perf_counter()-start,returncode=run.returncode,gpu_before=gpu))
    (ROOT/'run_receipt.json').write_text(json.dumps(receipt,indent=2))
    if run.returncode:
        print((ROOT/(label+'.log')).read_text());raise SystemExit(run.returncode)
receipt['production_after']=production();assert receipt['production_after']==before
receipt['finished_at']=datetime.datetime.now().astimezone().isoformat()
(ROOT/'run_receipt.json').write_text(json.dumps(receipt,indent=2))
subprocess.run([str(W/'venv/bin/python'),'-B',str(ROOT/'compare.py')],env=env,cwd=ROOT,check=True)
