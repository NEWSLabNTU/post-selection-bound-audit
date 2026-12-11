"""Create exact new-package tar from frozen deployment inventory plus approval."""
import argparse,hashlib,json,shutil,tarfile
from pathlib import Path,PurePosixPath

REMOTE=PurePosixPath('/mnt/disk1/thsxw/unitraj_av2_v1/code/task_D_continuation_v0_27')
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--official',type=Path,required=True);a=p.parse_args()
 here=Path(__file__).resolve().parent;pkg=here/'production_bundle';pkg.mkdir()
 src=a.official/'task_D_v0_27_production_contract/outputs_final/DEPLOYMENT_SOURCES_AT_OFFICIAL_ROOT.json'
 inventory=json.loads(src.read_text(encoding='utf-8'));copied=[]
 for row in inventory['files']:
  if not row['deployment_required']:continue
  remote=PurePosixPath(row['remote_path'])
  if not remote.is_relative_to(REMOTE):raise RuntimeError('deploy target outside package: '+str(remote))
  source=Path(row['local_source'])
  if not source.is_file() or sha(source)!=row['sha256']:raise RuntimeError('source differs: '+str(source))
  rel=remote.relative_to(REMOTE);target=pkg/Path(*rel.parts);target.parent.mkdir(parents=True,exist_ok=True)
  shutil.copy2(source,target)
  if sha(target)!=row['sha256']:raise RuntimeError('copied bytes differ: '+str(target))
  copied.append({'path':rel.as_posix(),'sha256':row['sha256'],'size':target.stat().st_size})
 pending=json.loads((a.official/'task_D_v0_27_production_contract/outputs_final/PRODUCTION_APPROVAL_PENDING.json').read_text(encoding='utf-8'))
 approved=json.loads((here/'PRODUCTION_APPROVAL.json').read_text(encoding='utf-8'))
 changed=[k for k in sorted(set(pending)|set(approved)) if pending.get(k)!=approved.get(k)]
 if changed!=['approved'] or pending['approved'] is not False or approved['approved'] is not True:
  raise RuntimeError('approval differs from pending template beyond approved')
 target=pkg/'config/PRODUCTION_APPROVAL.json';target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(here/'PRODUCTION_APPROVAL.json',target)
 copied.append({'path':'config/PRODUCTION_APPROVAL.json','sha256':sha(target),'size':target.stat().st_size})
 manifest=pkg/'DEPLOYED_FILES.json'
 manifest.write_text(json.dumps({'schema':'task-d-v027-deployed-files-v1','files':copied,
  'approval_only_changed_field':['approved'],'plan_sha256':'29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47'},sort_keys=True,indent=2)+'\n',encoding='utf-8')
 copied.append({'path':'DEPLOYED_FILES.json','sha256':sha(manifest),'size':manifest.stat().st_size})
 archive=here/'task_D_continuation_v0_27.tar.gz'
 with tarfile.open(archive,'x:gz') as tar:
  for item in sorted(pkg.rglob('*')):
   if item.is_file():tar.add(item,arcname=item.relative_to(pkg).as_posix())
 result={'files':len(copied),'archive':str(archive),'archive_sha256':sha(archive),'archive_bytes':archive.stat().st_size,
  'approval_sha256':sha(target),'plan_sha256':sha(pkg/'config/MACHINE_PLAN_V0_27.json'),'only_approval_difference':changed}
 (here/'BUNDLE_RESULT.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
