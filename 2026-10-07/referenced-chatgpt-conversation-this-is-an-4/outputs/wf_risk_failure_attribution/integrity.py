"""Verify every actually read cached fit file against its frozen original manifest."""
from pathlib import Path
import json,hashlib,zipfile
ROOT=Path(__file__).resolve().parent;TOP=ROOT.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
source=json.loads((ROOT/'results/SOURCE_MANIFEST.json').read_text());verified=0;model=0;features=0;unmapped=[];cache={}
for name,h in source.items():
 p=Path(name);assert sha(p)==h,(name,'changed during audit')
 if p.name in ['complete.json']:continue
 found=False
 for par in p.parents:
  if par==TOP:break
  cp=par/'complete.json'
  if cp.exists():
   if str(cp) not in cache:cache[str(cp)]=json.loads(cp.read_text())
   meta=cache[str(cp)];project=next((r for r in p.parents if r.name in ['selector_selection_conditioned_v1','selector_risk_veto_v1','selector_listwise_v1']),None)
   if project is not None:
    key=p.relative_to(project).as_posix();expected=meta.get('files',{}).get(key)
    if expected is not None:assert h==expected,(name,'original fit checksum mismatch');verified+=1;model+=p.name in ['model.pt','ranker.pt'];found=True;break
 if not found:unmapped.append(name)
 # Every loaded risk model and saved score MUST have an original fit checksum.
 if p.name in ['model.pt','ranker.pt'] or ('/results/' in name and any(x in name for x in ['/deep/risk/','/deep/R-sham/','/deep/R1/','/outer/risk/','/outer/R-sham/','/outer/R1/','/B20/','/calibration/B/'])) and p.suffix=='.npz':assert found,name
out=dict(passed=True,read_files=len(source),fit_files_original_hash_verified=verified,model_snapshots_verified=model,non_fit_cache_paths=unmapped,all_read_files_unchanged=True)
(ROOT/'results/integrity.json').write_text(json.dumps(out,indent=2));print('FROZEN_INTEGRITY_PASSED',len(source),verified,model,flush=True)
