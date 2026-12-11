"""Explicit execution lineage around the unchanged seed08 initial scientific entry."""
from pathlib import Path
from hashlib import sha256
import json,os,runpy,sys
HERE=Path(__file__).resolve().parent
import cl788_s08_shared_admission_v1 as policy
cfg=policy.load(os.environ['CL788_S08_RELEASE'],os.environ['CL788_S08_RELEASE_SHA'])
args=sys.argv[1:];request_path=Path(args[args.index('--request')+1]);request=policy.read(request_path)
phase=request['step']
if request.get('seed')!=20261008 or phase not in ('model_check','formal') or request_path.parent!=HERE or Path(request['destination']).parent!=HERE:raise ValueError('GPU wrapper outside 08 initial scope')
entry=policy.ROOT/'bundle/cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py'
if policy.digest(entry)!='0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4':raise ValueError('scientific entry differs')
sys.path[:0]=[str(entry.parent),str(policy.ROOT/'bundle/cl471_wayformer_training/cl787_stage_a')]
import gpu_rehearsal_r4 as gpu
policy.install_gpu(gpu,cfg,phase)
lineage=dict(seed=20261008,phase=phase,at=policy.now(),pid=os.getpid(),execution_release_sha256=os.environ['CL788_S08_RELEASE_SHA'],
    wrapper_sha256=policy.digest(__file__),policy_sha256=policy.digest(policy.__file__),original_entry_sha256=policy.digest(entry),
    identity='original_r6_scientific_data_identity_plus_explicit_shared_execution_v1')
policy.write(HERE/(phase+'.SHARED_EXECUTION.json'),lineage)
print('S08_SHARED_EXECUTION',json.dumps(lineage,sort_keys=True),flush=True)
sys.argv=[str(entry),*args]
runpy.run_path(str(entry),run_name='__main__')
