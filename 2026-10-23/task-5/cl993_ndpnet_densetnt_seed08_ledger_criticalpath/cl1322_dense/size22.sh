set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
import os,pwd,stat,socket,re
from pathlib import Path
assert socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
root=Path('/home/thsxw/dense_checks118_20261214')
assert root.resolve()==root
for p in sorted(root.iterdir()):
 if not re.fullmatch(r'(?:ndp07_rehearsal_0[1-4]|subset_rehearsal_01)(?:_scripts|_n2|_subset|_spoiled)?|r8_test_0[12]|after06_test_0[12]|subset_test_0[234]|subset_trial_01|ndp07_test_01|storage_test|tests02',p.name):continue
 files=[];bad=[];ds=[p]
 while ds:
  q=ds.pop()
  a=q.lstat()
  if a.st_uid!=os.getuid() or a.st_dev!=root.stat().st_dev:bad.append(q);continue
  if stat.S_ISDIR(a.st_mode):ds.extend(q.iterdir())
  elif stat.S_ISREG(a.st_mode) and a.st_nlink==1:files.append((a.st_blocks*512,q.relative_to(p).as_posix()))
  else:bad.append(q)
 print(p.name,len(files),sum(a for a,_ in files),'bad',len(bad),sorted(files,reverse=True)[:2])
PY
command -v fuser || true
