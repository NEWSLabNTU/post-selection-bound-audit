# coding: utf-8
from context5 import *
from collections import Counter
paths=set()
for base in [wf.parent,mt,reader/'mtr',reader/'wf',T/'cl443_wayformer_plan_v0_3/out',T/'cl783_mtr_design_r10']:
 for ext in ('*.md','*.py','*.sh'):
    paths.update(base.rglob(ext))
for base in T.glob('cl[0-9]*_*'):
 if not re.search('(?i)mtr|wayformer|wfwomd|_wf_|_womd_|_ctrain|_k6',base.name):continue
 if re.search('protected|private|sealed|custody|_prior|admin|backup|remote|frozen_prior',base.name,re.I):continue
 paths.update(base.glob('*.md'))
kind={'train':r'\bC[-_ ]train\b|CL268\b|训练.{0,16}(私封|逐记录|校正表|原生误差)|training.{0,22}(calibrat|native error|per.record|private seal)|RECORDS\.npz|GATE_VALUES\.json',
      'O':r'\bO_CERT\b|顺序对照|order_traj|production of O\b|order.control',
      'sign':r'复现登记|科学冻结|[vV]0[_.]5.{0,30}(WOMD|科学|签署)|WOMD.{0,34}v0[_.]5|scientific_ledger|signature B|scientific freeze',
      'K6':r'^(?!.*[0-9a-f]{48}).{0,55}K6.{0,50}(实际|计时|授权|批准|实测)'}
q=[('code','relative_to_T5','sha256','line')];counts=Counter()
for p in sorted(paths):
 s=p.relative_to(T).as_posix()
 if re.search(r'(?i)heldout|truth|sealed|confirmation|真值|封存|private|credentials|secret|custody|raw|/records/|/data/|/inputs/|/outputs/|/seals/|\.git|admin|tokens|_prior|/remote|backup|/mirror|/standin|rehearsal|/fixture|/local_only|_auth|/cache/|/runs/|/logs/|/dev[0-9]|/push[0-9]',s):continue
 if p.is_symlink() or not p.is_file() or p.stat().st_size>1_400_000:continue
 try:z=lines(p)
 except UnicodeDecodeError:continue
 counts['files']+=1
 for k,rg in kind.items():
    hits=[str(n) for n,t in enumerate(z,1) if not re.match(r'^[CND]\d+ \|',t) and re.search(rg,t,re.I)]
    if hits:q.append([k,s,sha(p),','.join(hits)]);counts[k]+=1
tab('evidence/SEARCH.tsv',q)
print(counts)
for k,x,y,z in q[1:]:
 if k=='train' and ('mtr' in x.lower() or 'wf' in x.lower() or 'wayformer' in x.lower()):print(x.split('/')[-1][:61],z[:36])
