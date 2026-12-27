"""Raw diagnosis of the reviewer's path construction."""
from pathlib import Path
import tarfile
here=Path(__file__).resolve().parent
s=here.parent
print((here/'records/entry.txt').read_text(encoding='utf-8').splitlines()[-1])
print(*(here/'review_entry.py').read_text(encoding='utf-8').splitlines()[36:41],sep='\n')
print(*(s/'records/DIFF_call_formal.sh__call_rehearsal.sh.txt').read_text().splitlines()[:3],sep='\n')
print(*(s/'records/DIFF_shared_log.py__shared_log_rehearsal.py.txt').read_text().splitlines()[:3],sep='\n')
for name in ('call_formal.sh','shared_log.py'):
    print(name,name.replace('.','_rehearsal.'))
for pattern in ('call*rehearsal.sh','shared*rehearsal.py'):
    print([p.name for p in (s/'stage').glob(pattern)])
with tarfile.open(s.parents[1]/'deploy_womd_v4.tar','r:') as t:
    print('environment-related members',[p.name for p in t.getmembers() if 'env' in p.name])
