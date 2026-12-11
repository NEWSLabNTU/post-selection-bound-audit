import json
import zipfile
from pathlib import Path

root=Path.cwd()
package=root/'outputs/cross_backbone_validation'
archive=root/'outputs/cross_backbone_validation.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(package.rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts and 'tmp' not in p.parts:
            z.write(p,p.relative_to(package).as_posix())
remote='/root/autodl-tmp/cross_backbone_validation_v1_2'
command="""/root/autodl-tmp/envs/confirmation/bin/python -u - <<'PY'
from pathlib import Path
import zipfile,hashlib,os,subprocess
root=Path('/root/autodl-tmp/cross_backbone_validation_v1_2')
root.mkdir(exist_ok=True)
with zipfile.ZipFile('/root/autodl-tmp/cross_backbone_validation_v1_2.zip') as z:
 for item in z.infolist():
  target=root/item.filename
  if root not in target.resolve().parents: raise ValueError('Unsafe archive path')
  if target.exists() and target.read_bytes()!=z.read(item): raise ValueError('Existing package differs; preserve '+str(target))
  if not target.exists():
   target.parent.mkdir(parents=True,exist_ok=True)
   target.write_bytes(z.read(item))
env=dict(os.environ,PYTHONPATH=str(root/'legacy')+':'+str(root),OMP_NUM_THREADS='4',MKL_NUM_THREADS='4')
print('PACKAGE',root)
result=subprocess.run(['/root/autodl-tmp/envs/confirmation/bin/python','-m','unittest','discover','-s','tests','-v'],cwd=root,env=env)
if result.returncode: raise SystemExit(result.returncode)
result=subprocess.run(['/root/autodl-tmp/envs/confirmation/bin/python','-u','-m','cross_backbone','lock','--config','config.server.json'],cwd=root,env=env)
raise SystemExit(result.returncode)
PY"""
jobs=[dict(action='put',local=str(archive),remote='/root/autodl-tmp/cross_backbone_validation_v1_2.zip'),
      dict(action='exec',command=command),dict(action='close')]
(root/'work/deploy_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
