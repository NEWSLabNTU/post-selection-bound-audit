#!/bin/bash
set -eu
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free --format=csv
cd /home/thsxw/mtr_formal_241/cl1138_gpu1
df -B1 /home
python3 -IB - <<'PY'
import hashlib,json,pathlib
P=pathlib.Path
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for seed,root,cf,k in [('08',P('s08'),'config_s08_a0004.json',5660),('06',P('.'),'config_s06_a0016.json',1162)]:
 r=root/('rt'+seed)
 cfg=json.loads((r/cf).read_bytes())
 v={k:z['value'] for k,z in cfg['fields'].items()}
 print(seed,'fields',sorted(x for x in v if 'sha' in x or 'determin' in x),list(cfg['mtr']))
 print('PARAMS',[(key,v[key]) for key in ['deterministic','benchmark','float32_matmul_precision','precision']])
 print('ent',list(v['entry_code_sha256']),'src',len(v['bound_source_sha256']))
 for key in ('upstream_config_yaml','method_yaml'):
    print(key, v[key])
 for a in [r/'runtime/bin/python',r/'shared/entry_evo/entry_determinism.py',r/'shared/code/cl722_mtr_trial_dispatch/trial_eval.py',r/'shared/code/cl131_post_seed2_tools/tools/cl131/common.py',root/'pkg/host_check.py',root/'pkg/verify_zero_seg.py',r/cf,*sorted((r/'tools').glob('*.py'))]:
    print(str(a),sha(a))
 for a in sorted((root/'out').glob('s'+seed+'*/**/HOST_CHECK_formal*.json')):
    o=json.loads(a.read_bytes())
    print(str(a),o.get('pass'),o.get('gpu_uuid'),o.get('receipt'),sha(a))
 for a in sorted((root/'out'/('s'+seed+'_zero')).glob('HOST_CHECK*')):
    print('check',str(a))
 seg=root/'out'/('s'+seed+'_zero')/'zero'/('seg_%04d_%04d'%((k//750)*750,min((k//750)*750+750,5858)))
 rr=next(json.loads(x) for x in (seg/'R_WINDOWS.jsonl').read_bytes().splitlines() if json.loads(x)['ordinal']==k)
 print('R',k,rr['rows'],rr['last_batch_rows'],rr['max_six_m'],rr['top1_same'])
 print('n2 ledger',list(json.loads((seg/'n2'/'LEDGER.jsonl').read_bytes().splitlines()[0])))
 print('input',sha(r/'full_inputs'/'INPUT.json'))
 print('det_lines',[(i,x.strip()) for i,x in enumerate((r/'shared/entry_evo/entry_determinism.py').read_text().splitlines(),1) if any(w in x for w in ['benchmark','deterministic_algorithms','tf32'])][:14])
PY
