from target import remote,r
from stage import stage,sha
import json,sys,shlex
arm=sys.argv[1]
d=stage+'/'+arm
f=r/arm/'s2_bound.json'
v={k:z['value'] for k,z in json.loads(f.read_bytes())['fields'].items()}
uid=v['required_process_env']['CUDA_VISIBLE_DEVICES']
environ=dict(v['required_process_env'],HOME=d+'/home',TMPDIR=d+'/tmp',TMP=d+'/tmp',TEMP=d+'/tmp',XDG_CACHE_HOME=d+'/cache',XDG_CONFIG_HOME=d+'/cache',XDG_DATA_HOME=d+'/cache',MPLCONFIGDIR=d+'/cache',CUDA_CACHE_PATH=d+'/cache',TORCH_HOME=d+'/cache',TORCH_EXTENSIONS_DIR=d+'/cache',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',WANDB_MODE='disabled')
args={'s1':['check_attention_s1_real.py',sha(f)],'s2':['run_womd_s2_241_r2.py',sha(f)]}.get(arm,['-I','-S','entry/entry_launcher.py','--mode','segment','--config',str(d+'/s2_bound.json'),'--config-sha256',sha(f)])
if arm=='ref_c':
    origin=json.loads((r/arm/'origin.json').read_bytes())
    assert sha(f)==origin['config']['sha256']
    args=['-I','-S',stage+'/ref_a/entry/entry_launcher.py','--mode','resume','--config',d+'/s2_bound.json','--config-sha256',sha(f),'--resume-checkpoint',origin['checkpoint'],'--resume-sha256',origin['sha256'],'--resume-run-id',origin['run_id'],'--resume-root-id',origin['root_id']]
    for k in tuple(environ):
        if environ[k].startswith(d+'/'): environ[k]=environ[k].replace('/ref_c/','/ref_a/')
body=f"""set -eu
cd {d}
nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,mig.mode.current,memory.free --format=csv
test "$(nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,mig.mode.current --format=csv,noheader)" = "{uid}, 00000001:01:00.0, Disabled"
test -z "$(nvidia-smi -i 1 --query-compute-apps=pid --format=csv,noheader)"
vmstat 1 2
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
set +e
timeout -k 20s 1200s env """+' '.join(shlex.quote(k+'='+val) for k,val in environ.items())+' '+v['interpreter_path']+' -B -u '+' '.join(map(shlex.quote,args))+' > stdout.log 2> stderr.log\nrc=$?\nvmstat 1 2\ntail -c 7500 stdout.log\ntail -c 7500 stderr.log >&2\nnvidia-smi -i 1 --query-compute-apps=pid --format=csv\nexit "$rc"\n'
remote('run_'+arm,body,1240)
