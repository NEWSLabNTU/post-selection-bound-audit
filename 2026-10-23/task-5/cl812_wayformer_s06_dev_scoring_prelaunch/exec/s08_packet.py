"""Bind originals and build the authorized 241 request, keeping the shared log content out of console output."""
from base64 import b64encode
from hashlib import sha256
import json
from pathlib import Path
import re
import zlib

task=Path(__file__).resolve().parents[1]
top=task.parent
records=task/'records'
cl447=top/'cl447_wayformer_train_h5_build/evidence/s14/real/real'
def digest(p):return sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def compare(name,a,b):
    print(name,'expected',b,'observed',a)
    if a!=b:raise ValueError(name)

for stem,h in [('SUPPLEMENT_08_CL812_PRODUCTION_PREPARATION','d5ba1d879792885e58ba0d614462458b0f91c51ebc64d085183c0c09b4d2587b'),
               ('GATE_CL812_DELIVERY_S06','87adfb5248a3fbcb3d2121db9c08cb1c2ddfac1aa2586c2f7679f183afd568fd')]:
    rc=(task/('CLAIMS_'+stem+'.txt')).read_text(encoding='utf-8-sig').splitlines()
    compare(stem,digest(task/(stem+'.md')),h)
    compare('receipt digest',rc[1],'draft sha256 after fill: '+h)
    compare('receipt result',rc[-1],'RESULT: PASS')

plan=top/'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md'
plan_sha=digest(plan)
compare('plan original',plan_sha,'405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e')
a1_path=top/'cl149_seed2_usability_gate/results/A1_REHEARSAL.json'
base=read(a1_path)
build_path=cl447/'h5/dev-v1-wayformer-full/build_receipt.json'
products_path=cl447/'run/product.sha256'
product={name.lstrip('*'):h for h,name in (line.split(None,1) for line in products_path.read_text().splitlines())}
built=read(build_path)
bindings=read(top/'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json')['dev']
build_log=top/'cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/build_log_full.json'
compare('build receipt SHA',digest(build_path),product['build_receipt.json'])
compare('receipt H5 binding',built['h5'],bindings['h5'])
compare('CL447 H5 checksum',product['0.h5'],built['h5']['sha256'])
compare('CL788 H5 record',read(build_log)['h5_sha256'],product['0.h5'])
compare('sidecar binding',built['provenance_jsonl'],bindings['provenance'])
compare('CL447 sidecar checksum',product['provenance.jsonl'],built['provenance_jsonl']['sha256'])
compare('base writer',built['provenance_base_sha256'],bindings['provenance_base_dataset']['sha256'])
build_plan=cl447/'plan.json'
compare('build plan',digest(build_plan),built['plan_sha256'])
log=top/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
raw=log.read_bytes()
lines=raw.decode('utf-8-sig').splitlines()
table=[]
headings=[]
in_index=True
for line in lines:
    if line.startswith('## '):
        in_index=False
    if in_index and line.startswith('|'):
        col=line.split('|')[1].strip()
        if col.isdecimal():table.append(int(col))
    if line.startswith('#'):
        mark=re.search(r'第\s*(\d+)\s*条',line)
        if mark:headings.append(int(mark[1]))
info=dict(plan_sha256=plan_sha,a1={k:base[k] for k in ('identities_sha256','eval_windows')},a1_source_sha256=digest(a1_path),
          build_sha256=digest(build_path),product_manifest_sha256=digest(products_path),build_plan_sha256=digest(build_plan),
          h5_sha256=product['0.h5'],sidecar_sha256=product['provenance.jsonl'],log_sha256=sha256(raw).hexdigest(),
          maximum=max(table+headings),table_max=max(table),heading_max=max(headings))
print('INPUTS',json.dumps(info,sort_keys=True))
info_bytes=json.dumps(info,sort_keys=True).encode()
with (records/'S08_INPUTS.json').open('xb') as f:f.write(info_bytes)
checker=task/'exec/s08_prepare_241.py'
compile(checker.read_bytes(),str(checker),'exec')
root='/home/thsxw/cl812_s06_production_01'
trial='/home/thsxw/cl812_s06_rehearsal_01/s08_trial_01'
parts=[('prod','wayformer_plan_v1_0.md',plan.read_bytes()),('prod','input_receipts.json',info_bytes),
       ('trial','log_snapshot.md',raw),('trial','s08_prepare_241.py',checker.read_bytes())]
code=['nvidia-smi','set -eu','umask 077',"/usr/bin/python3 -ISB - <<'CL812'",
      'from pathlib import Path','from hashlib import sha256','import base64,zlib',
      'prod=Path('+repr(root)+')','trial=Path('+repr(trial)+')',
      'assert not prod.exists() and not trial.exists() and prod.resolve()==prod and trial.resolve()==trial',
      'prod.mkdir(mode=0o700)','trial.mkdir(mode=0o700)',
      'def write(p,t,h):','    t=t.replace("_s","/").replace("_p","+")',
      '    b=zlib.decompress(base64.b64decode(t+"="*(-len(t)%4),validate=True))',
      '    assert sha256(b).hexdigest()==h','    with p.open("xb") as f:f.write(b)',
      '    assert sha256(p.read_bytes()).hexdigest()==h','    print("DEPLOY",p,len(b),h,flush=True)']
for parent,name,data in parts:
    token=b64encode(zlib.compress(data)).decode().replace('/','_s').replace('+','_p').rstrip('=')
    code.append(f'write({parent}/{name!r},{token!r},{sha256(data).hexdigest()!r})')
code.extend(['CL812','export PYTHONPATH=/home/thsxw/cl812_s06_rehearsal_01/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code',
             "export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1",
             'exec nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u '+trial+'/s08_prepare_241.py'])
with (records/'S08_PREPARATION_241.sh').open('xb') as f:f.write(('\n'.join(code)+'\n').encode())
