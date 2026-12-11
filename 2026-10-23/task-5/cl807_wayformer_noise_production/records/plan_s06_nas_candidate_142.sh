#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/s06_nas_input_prep'
printf '%s  %s\n' \
  '07e312a884b2d03f65f1dacaa4e26d0569560f6434ca1698b442962bbf8ac9dc' "$root/run_cl807_production_nas_r3.py" \
  'e3cf1d70eba7fe1657050ec7fb4dc52ffba72e52814edbf3a28422654e3995b1' "$root/cl807_nas_input_r1.py" \
  'd914f2503f6d48eacd819c6ef38ae38e56afa4e39cf8408c884a89e8263c8ab0' "$root/cl807_mtr_control_r1.py" \
  '623a916e127b23997522e5463b2441dc1a54faa0ddf8bbaa46250585025ef485' "$root/NAS_INPUT_BINDING_S06_r1.json" \
  '70e1bf3179990ee8c4b7e05584604203ed30af4f02d5b54b8b6239c90f7a5112' "$root/PRODUCTION_RELEASE_TEMPLATE_CL807_S06_NAS_r3.json" \
  '0d68a41a337585908ce22614c5cee58d853effb636d8053fab0b3cf5a7953671' "$root/NAS_COPY_RECEIPT_S06.json" \
  '46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c' '/tmp3/thsxw_wf/cl807/r4_scopefix_a03/WAVE.json' | sha256sum -c
test ! -e '/tmp3/thsxw_wf/cl807/production_s20261006_r1'
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
/home/thsxw/cl464/venv310/bin/python -B - <<'PY'
import json,os,runpy,sys
from pathlib import Path
root=Path('/tmp3/thsxw_wf/cl807/s06_nas_input_prep')
binding=json.loads((root/'NAS_INPUT_BINDING_S06_r1.json').read_bytes())
cache=binding['cache_path']
local=binding['source_cache_path']
production='/tmp3/thsxw_wf/cl807/production_s20261006_r1'
observed=[]
def audit(event,args):
    if event!='open' or not isinstance(args[0],(str,bytes)):return
    path=os.fsdecode(args[0])
    if path==local or path.startswith(local+'/'):raise ValueError('plan attempted local history-cache read')
    if path.startswith(cache+'/'):
        if args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC):raise ValueError('plan attempted NAS input write')
        observed.append(dict(path=path,mode=args[1],flags=args[2]))
    if path==production or path.startswith(production+'/'):raise ValueError('non-forward plan attempted production access')
sys.addaudithook(audit)
sys.path.insert(0,str(root))
sys.argv=[str(root/'run_cl807_production_nas_r3.py'),str(root/'PRODUCTION_RELEASE_TEMPLATE_CL807_S06_NAS_r3.json'),
    '70e1bf3179990ee8c4b7e05584604203ed30af4f02d5b54b8b6239c90f7a5112','plan']
runpy.run_path(sys.argv[0],run_name='__main__')
wave=json.loads(Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03/WAVE.json').read_bytes())
expected={cache+'/INDEX.json',*(cache+'/'+wid+'.npz' for wid in wave['windows'])}
if {r['path'] for r in observed}!=expected:raise ValueError('actual NAS read paths differ from plan')
print('CL807_NAS_ACTUAL_READ_TRACE',json.dumps(observed,sort_keys=True))
print('CL807_NAS_NON_FORWARD_PLAN_PASS',json.dumps(dict(actual_read_paths=len(expected),
    local_history_reads=0,NAS_writes=0,production_submitted=False,admission_retried=False)))
PY
test ! -e '/tmp3/thsxw_wf/cl807/production_s20261006_r1'
nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader
