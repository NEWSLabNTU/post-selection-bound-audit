set -eu
date -Is
python3 -I -B - <<'PY'
import os,json,hashlib
from pathlib import Path
p=Path('/mnt/evo/thsxw/womd_eval/wf_p7_cl1020')
h=Path('/home/thsxw/wf_p7_cl1020')
for folder in [p,h,h/'sets']:
    if not folder.exists():
        print('MISSING',folder)
        continue
    info=os.statvfs(folder)
    print(folder,'real',folder.resolve(),'directory',folder.is_dir(),'writable',os.access(folder,os.W_OK),'free_bytes',info.f_bavail*info.f_frsize)
for folder,pattern in [(p,'*s08*'),(p/'RELEASE','*S08*'),(p/'sets','s08_*'),(h/'sets','s08_*')]:
    print('existing',folder,pattern,sorted(x.name for x in folder.glob(pattern)),'expected []')
chain=p/'waiter_s07_later'
record=json.loads((chain/'EXIT.json').read_bytes())
print('predecessor status',record['status'],'expected completed')
launch=[json.loads(line)['release_sha256'] for line in (chain/'events.jsonl').read_bytes().splitlines() if json.loads(line)['kind']=='launch']
release=p/'RELEASE/RELEASE_P7_S07_LATER.json'
print('release',hashlib.sha256(release.read_bytes()).hexdigest() if release.exists() else 'missing','launch',launch)
PY
