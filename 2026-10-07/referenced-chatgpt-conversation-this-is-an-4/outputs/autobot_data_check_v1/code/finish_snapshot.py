import os,sys,json,time
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');host=sys.argv[1];roots=json.loads((N/'source/snapshot_roots.json').read_text());before=json.loads((N/'snapshots/before.json').read_text());old={x['path']:x for x in before};now={}
for root in roots:
 for p in Path(root).rglob('*'):
  if p.is_file():
   st=p.stat();now[str(p)]=dict(path=str(p),bytes=st.st_size,mtime_ns=st.st_mtime_ns)
changes=[]
for p,x in old.items():
 if p not in now:changes.append(dict(path=p,change='removed'))
 elif now[p]!=x:changes.append(dict(path=p,change='size/mtime changed',before=x,after=now[p]))
added=[x for p,x in now.items() if p not in old]
# Only the formally authorized training-data path is allowed to grow on 48329.
expected_added=[x for x in added if host=='48329' and x['path'].startswith('/root/autodl-tmp/autobot_prepare_v1/cache/')]
other_added=[x for x in added if x not in expected_added]
(N/'snapshots/after.json').write_text(json.dumps(list(now.values())))
res=dict(host=host,time=time.time(),before_files=len(old),after_files=len(now),changed_existing=changes,authorized_cache_files_added=expected_added,other_files_added=other_added)
(N/'snapshots/comparison.json').write_text(json.dumps(res,indent=1));print('SNAPSHOT',host,'changed',len(changes),'cache_added',len(expected_added),'other_added',len(other_added))
