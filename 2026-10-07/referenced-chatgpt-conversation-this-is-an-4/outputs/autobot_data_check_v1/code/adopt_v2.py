import json,hashlib,shutil,tarfile
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prep_v1')
frozen={}
for line in (P/'smoke_v2/frozen_code_sha256.txt').read_text().splitlines():
 if line.strip():h,name=line.split(None,1);frozen[name]=h
assert not (N/'impl_v2').exists()
rows=[]
for name in ['train_wrapper.py','simple_models.py','metrics.py','autobot_optim_compat.py']:
 src=P/'impl_v2'/name;got=hashlib.sha256(src.read_bytes()).hexdigest();assert got==frozen['impl_v2/'+name]
 (N/'impl_v2').mkdir(exist_ok=True);shutil.copy2(src,N/'impl_v2'/name);rows.append(dict(path='impl_v2/'+name,sha256=got))
dest=N/'source/prep_followup1';dest.mkdir(exist_ok=True)
for name in ['PROMPT_FOLLOWUP1.txt','fu1/report_supplement.md','smoke_v2/frozen_code_sha256.txt','smoke_v2/frozen_at_utc.txt','fu1/probe/native_sampler_probe.json','fu1/cmp12/native_vs_wrapper.json','tests_v2/test_followup1_results.json']:
 p=P/name;shutil.copy2(p,dest/p.name)
(dest/'adoption.json').write_text(json.dumps(dict(note='v2 is frozen and followup complete; only copied into new task directory; original v1 copy kept',files=rows),indent=1))
with tarfile.open(N/'frozen_v2.tgz','w:gz') as t:
 t.add(N/'impl_v2',arcname='impl_v2');t.add(dest,arcname='source/prep_followup1')
print('V2_HASHES_MATCH',json.dumps(rows))
