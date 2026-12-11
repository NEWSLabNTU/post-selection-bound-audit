import ast
import json
import zipfile
from pathlib import Path

r=Path.cwd();out=r/'outputs/cross_backbone_validation'
c=json.loads((out/'config.server.json').read_text(encoding='utf-8-sig'))
c['run_root']='/root/autodl-tmp/cross_backbone_selector_workspace_v2'
c['wf_pools_root']='/root/autodl-tmp/cross_backbone_selector_workspace_v1_2/wf_pools'
c['comparison_protocol']='within_backbone_native_pools'
c['reuse_verified_SF_gains']=True
c['gain_batch_size']={'SF':1,'WF':8}
c['relevance']['primary_scope']='same_candidate_membership94'
c['relevance']['supplementary_scope']='all100_shared_feasible_token_intersection'
(out/'config.server.json').write_text(json.dumps(c,ensure_ascii=False,indent=2),encoding='utf-8')
files=[p for p in out.rglob('*.py') if '__pycache__' not in p.parts]
for p in files:ast.parse(p.read_text(encoding='utf-8-sig'),feature_version=(3,9))
archive=r/'outputs/cross_backbone_validation.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(out.rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts and 'tmp' not in p.parts:
            z.write(p,p.relative_to(out).as_posix())
cmd="""/root/autodl-tmp/envs/confirmation/bin/python -u - <<'PY'
from pathlib import Path
import zipfile,subprocess,os
r=Path('/root/autodl-tmp/cross_backbone_validation_v2');r.mkdir(exist_ok=True)
with zipfile.ZipFile('/root/autodl-tmp/cross_backbone_validation_v2.zip') as z:
 for item in z.infolist():
  target=r/item.filename
  if r not in target.resolve().parents:raise ValueError('Unsafe archive path')
  if target.exists() and target.read_bytes()!=z.read(item):raise ValueError('Existing revision differs, preserve '+str(target))
  if not target.exists():target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(z.read(item))
env=dict(os.environ,PYTHONPATH=str(r/'legacy')+':'+str(r),OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',CUBLAS_WORKSPACE_CONFIG=':4096:8')
status=subprocess.run(['/root/autodl-tmp/envs/confirmation/bin/python','-m','unittest','discover','-s','tests','-v'],cwd=r,env=env)
if status.returncode:raise SystemExit(status.returncode)
logroot=Path('/root/autodl-tmp/cross_backbone_selector_workspace_v2/logs');logroot.mkdir(parents=True,exist_ok=True)
with (logroot/'full.log').open('wb') as log:
 p=subprocess.Popen(['/root/autodl-tmp/envs/confirmation/bin/python','-u',str(r/'run_stage.py'),'full'],cwd=r,stdout=log,stderr=subprocess.STDOUT,env=env,start_new_session=True)
print('FULL_VALIDATION_PID',p.pid)
PY"""
jobs=[dict(action='put',local=str(archive),remote='/root/autodl-tmp/cross_backbone_validation_v2.zip'),dict(action='exec',command=cmd),dict(action='close')]
(r/'work/resume_deploy_jobs.jsonl').write_text(''.join(json.dumps(x)+'\n' for x in jobs),encoding='utf-8')
print('Resume revision packaged, original native inputs retained.')
