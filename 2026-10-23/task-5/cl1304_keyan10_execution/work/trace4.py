"""File-scope record search. No raw data, archive, workspace service, runtime, secrets or receipts directories."""
from context4 import *
import subprocess
repos=T/'cl141_timestamp_repo/repo'
rev='34690cedc2ed68b18909d01836ab83c54db509bb'
files=subprocess.check_output(['git','-C',str(repos),'ls-tree','-r','--name-only',rev]).decode().splitlines()
frozen=[s for s in files if re.search('wayformer.*womd.*(module|analysis|registration.*frozen)|mtr.*(replication|annex).*frozen',s,re.I)]
out('work/registered.txt',rev+'\n'+'\n'.join(frozen)+'\n')
pats={'WF_freeze':r'(Wayformer|WFWOMD|WF WOMD|模块).{0,60}(v0[._]5|科学冻结|训练侧私封|顺序对照 O)|(训练侧私封|模块 v0.5|顺序对照 O).{0,50}(Wayformer|WF WOMD)',
'WF_order':r'order_traj|order_probs|order_top1|training.*(private|native.error)|private.*training.side',
'roles':r'(签收|保管|见证).{0,20}(任命|在岗|管理员|由.{1,10}担任|已部署|已实装)|(保管人|管理员).{0,10}(独立|实际|负责人)',
'read':r'(Wayformer|WF WOMD|MTR WOMD).{0,40}(读取器|首读|读取|私封|训练表|T1|校正表|逐记录|已签署)'}
paths=set()
for base in T.glob('cl1???_*'):
 if not re.match('cl(10[3-9][0-9]|11[0-9]{2}|12[0-9]{2}|130[0-3])_',base.name) or 'custody' in base.name:continue
 paths.update(base.glob('*.md'))
for base in [wf.parent,reader/'wf',T/'cl807_wayformer_noise_production',T/'cl443_wayformer_plan_v0_3/out']:
 for ext in ['*.py','*.sh','*.md']:
    paths.update(base.rglob(ext))
z=[('scope','local_path','sha256','matched_lines')]
for p in sorted(paths):
 if re.search(r'(?i)truth|sealed|confirmation|真值|封存|private|credentials|raw|[\\/]records[\\/]|[\\/]data[\\/]|[\\/]inputs[\\/]|[\\/]outputs[\\/]|[\\/]seals[\\/]|\.git|admin_log',str(p.relative_to(T))) or not p.is_file():continue
 if p.stat().st_size>=2**21:continue
 try:l=lines(p)
 except UnicodeDecodeError:continue
 for k,q in pats.items():
    h=[str(i) for i,s in enumerate(l,1) if not re.match(r'^[CN]\d+ \|',s) and re.search(q,s,re.I)]
    if h:z.append([k,p.relative_to(T).as_posix(),sha(p),','.join(h)])
tab('work/TRACE.tsv',z)
print(len(paths),len(z)-1,'matched')
for k in pats:print(k,' '.join(p.split('/')[-1][:37] for x,p,a,b in z if x==k)[-600:])
