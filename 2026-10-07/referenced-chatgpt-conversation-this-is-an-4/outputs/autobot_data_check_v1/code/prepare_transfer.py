import json,hashlib,shutil
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prepare_v1');manifest=json.loads((N/'item7/CACHE_MANIFEST.json').read_text())
expected={r['path']:r for r in manifest['files']};old=[]
for p in P.rglob('*'):
 if not p.is_file():continue
 rel=str(p.relative_to(P));assert rel in expected,('existing non-prep-cache file',rel)
 h=hashlib.sha256(p.read_bytes()).hexdigest();assert h==expected[rel]['sha256'];old.append(dict(path=rel,sha256=h,mtime_ns=p.stat().st_mtime_ns,bytes=p.stat().st_size))
free=shutil.disk_usage(P.parent).free;required=sum(x['bytes'] for x in manifest['files'])-sum(x['bytes'] for x in old)
assert free>required+2*(1<<30),('not enough free space',free,required)
(N/'item8/existing_cache_verified.json').write_text(json.dumps(dict(rows=old,free_bytes=free,required_new_bytes=required),indent=1))
(N/'item8/cache_paths.txt').write_text('\n'.join(expected)+'\n')
print('EXISTING_CACHE_PASS',len(old),'required_new_GB',required/1e9,'free_GB',free/1e9)
