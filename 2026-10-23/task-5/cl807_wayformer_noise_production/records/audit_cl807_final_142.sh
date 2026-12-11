#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
exec /home/thsxw/cl464/venv310/bin/python -B - <<'PY'
from datetime import datetime
from hashlib import sha256
import csv,json
from pathlib import Path
from shutil import disk_usage
import numpy as np

root=Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03')
digest=lambda p:sha256(p.read_bytes()).hexdigest()
read=lambda p:json.loads(p.read_bytes())
def need(value,message):
    if not value:raise ValueError(message)
wave=read(root/'WAVE.json')
need(digest(root/'WAVE.json')=='46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c','wave')
manifest=root/'BUNDLE_SHA256.txt'
need(digest(manifest)==wave['code_manifest_sha256'],'manifest')
for line in manifest.read_text().splitlines():
    sha,name=line.split('  ',1)
    need(digest(root/'bundle'/name)==sha,'member '+name)
trace=root/'records/gpu_chain_01'
need(all((trace/(p+'_exit.txt')).read_text().strip()=='0' for p in ('zero','rehearsal','access')),'phase exits')
need((trace/'exit.txt').read_text().strip()=='0','chain exit')
adoption=read(root/'records/CPU_RECEIPT_ADOPTION.json')
need(len(adoption['receipts'])==18 and adoption['status']=='pass','CPU adoption')
for r in adoption['receipts']:
    need(digest(Path(r['source']))==r['source_sha256'],'old CPU receipt')
    need(digest(Path(r['target']))==r['target_sha256'],'adopted CPU receipt')
gates={}
for scope in ('rehearsal','production'):
    for gate in ('P','T','U','K','PREFIX','PSEUDO','CONSTRUCTED_LOCAL','ZERO_RS','RECON','R','V','B10','RANK'):
        p=root/f'records/{scope}_{gate}.json'
        doc=read(p)
        need(doc['status']=='pass' and doc['scope']==scope and doc['gate']==gate,'gate status')
        need(doc['binding']['code_sha256']==wave['code_manifest_sha256'],'gate code binding')
        gates[scope+'_'+gate]=dict(sha256=digest(p),data=doc)
    detail=root/f'records/{scope}_b10_detail.json'
    need(digest(detail)==gates[scope+'_B10']['data']['evidence']['raw_sha256'],'B10 detail SHA')
    d=read(detail)
    informative=[r for r in d['details'] if r['informative']]
    need(len(informative)==d['informative'] and all(r['top1_same'] and r['maximum_xy_m']<=1e-3 for r in informative),'B10 numerical evidence')
    gates[scope+'_B10']['detail_summary']=dict(informative=len(informative),total=len(d['details']),max_xy_m=max(r['maximum_xy_m'] for r in informative))
files=read(root/'records/REHEARSAL_PREDICTION_MANIFEST.json')
need(len(files)==64 and len({r['path'] for r in files})==64,'manifest count')
out=root/'data_rehearsal'
actual={str(p.relative_to(out)) for p in out.glob('*/*') if p.is_file()}
need(actual=={r['path'] for r in files},'manifest exact file set')
decoded=0
for r in files:
    p=out/r['path']
    need(digest(p)==r['sha256'] and p.stat().st_size==r['bytes'],'prediction manifest file')
    if p.suffix=='.npz':
        index=read(p.with_suffix('.json'))
        header=read(p.parent/'HEADER.json')
        need(index['sha256']==r['sha256'] and header==r['identity'],'shard identity')
        with np.load(p,allow_pickle=False) as a:
            wire=json.loads(a['side_json'].tobytes())
            need(wire==dict(identity=header,window=index['meta']),'embedded metadata')
            n=len(index['meta']['keys'])
            shape=(n,6,60,5) if header['method']=='N2' else (n,6,30,2)
            need(a['trajectory'].shape==shape and a['trajectory'].dtype==np.float32,'trajectory schema')
            need(a['probability'].shape==(n,6) and a['top1'].shape==(n,),'probability schema')
            need(np.isfinite(a['trajectory']).all() and np.isfinite(a['probability']).all(),'nonfinite predictions')
            need(np.array_equal(a['probability'].argmax(axis=1),a['top1']),'Top-1 schema')
        decoded+=1
events=[]
for line in (trace/'stdout.txt').read_text().splitlines():
    tag,sep,raw=line.partition(' ')
    if tag in ('CL807_SHARE','CL807_EXPECTED_REFUSAL','CL807_MANIFEST'):events.append(dict(event=tag,data=json.loads(raw)))
gpu={}
for purpose in ('zero_rehearsal','zero_production','N1_a0_R','N1_a0_S','N1b_a0_R','N1b_a0_S','N2_a1_R','N2_a1_S','N1_a0_R_resume','b10_rehearsal','b10_production'):
    p=root/f'records/{purpose}.gpu.json'
    doc=read(p)
    need(doc['status']=='pass','GPU receipt '+purpose)
    gpu[purpose]={k:doc[k] for k in ('status','started','ended','wall_seconds','actions','forward_seconds')}
    gpu[purpose]['peak_allocated_bytes']=max((r['peak_allocated_bytes'] for r in doc['forward_batches']),default=0)
    gpu[purpose]['peak_reserved_bytes']=max((r['peak_reserved_bytes'] for r in doc['forward_batches']),default=0)
timing={}
for scope in ('rehearsal','production'):
    end=datetime.fromisoformat(gpu['b10_'+scope]['ended']).timestamp()
    timing[scope+'_rank_seconds_from_b10_end']=(root/f'records/{scope}_RANK.json').stat().st_mtime-end
result=dict(at=datetime.now().astimezone().isoformat(timespec='seconds'),status='pass',root=str(root),
    wave=wave,gates=gates,CPU_adoption_sha256=digest(root/'records/CPU_RECEIPT_ADOPTION.json'),
    manifest_sha256=digest(root/'records/REHEARSAL_PREDICTION_MANIFEST.json'),
    manifest_files=len(files),decoded_shards=decoded,actual_bytes=sum(r['bytes'] for r in files),
    events=events,gpu=gpu,timing=timing,free_bytes=disk_usage(root).free,
    phase_exit_mtimes={p:datetime.fromtimestamp((trace/(p+'_exit.txt')).stat().st_mtime).astimezone().isoformat() for p in ('zero','rehearsal','access')})
print('CL807_FINAL_EVIDENCE',json.dumps(result,sort_keys=True),flush=True)
PY
