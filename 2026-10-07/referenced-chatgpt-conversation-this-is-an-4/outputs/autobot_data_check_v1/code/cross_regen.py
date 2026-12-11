import os,sys,json,subprocess,time
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');I=N/'item10';(I/'tmp').mkdir(exist_ok=True)
env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='20261013',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',WANDB_MODE='disabled',AUTOBOT_PREP_INPUT_ROOT=str(I/'in'),AUTOBOT_PREP_OUTPUT_ROOT=str(I/'regen'),AUTOBOT_PREP_TMP_DIR=str(I/'tmp'))
s=json.loads((I/'crossmachine_samples.json').read_text())['samples'];units=sorted({(x['role'],x['vehicle_day']) for x in s})
for role,day in units:
 for mode in [role,'cache'+role]:
  name=mode+'_'+day.replace('|','_');t=time.time()
  with (N/'logs'/f'cross_{name}.log').open('wb') as f:
   p=subprocess.Popen(['nice','-n','19','/root/miniconda3/envs/autobot_v1/bin/python','-B',str(N/'source/prepare_mini_param.py'),mode,day],env=env,stdout=f,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,cwd=N)
   with (N/'logs/pids.jsonl').open('a') as pf:pf.write(json.dumps(dict(pid=p.pid,name='cross_'+name,time=time.time()))+'\n')
   rc=p.wait()
  assert rc==0,(name,rc)
  print('CROSS_REGEN',name,'seconds',time.time()-t,flush=True)
subprocess.run(['nice','-n','19','/root/miniconda3/envs/autobot_v1/bin/python','-B',str(I/'compare_frozen.py')],env=env,cwd=N,check=True)
print('CROSS_DONE',flush=True)
