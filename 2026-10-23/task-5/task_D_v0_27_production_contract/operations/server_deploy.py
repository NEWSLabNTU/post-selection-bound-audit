#!/usr/bin/env python3
"""One-time exact extraction into a new server package; no overwrite/delete."""
import hashlib,json,subprocess,tarfile,time
from pathlib import Path

P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
A=P/'code/task_D_continuation_v0_27.tar.gz';D=P/'code/task_D_continuation_v0_27'
ARCH='016935ba4058935775b8b826c0ac71a881563ee245c1309825283c4df2bf372d'
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
gpu=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
if gpu.returncode:raise RuntimeError('nvidia-smi failed before deploy')
if sha(A)!=ARCH:raise RuntimeError('uploaded archive hash differs')
if D.exists() or D.is_symlink():raise RuntimeError('new package target already exists')
with tarfile.open(A,'r:gz') as tar:
 members=tar.getmembers()
 if not members:raise RuntimeError('empty archive')
 for m in members:
  q=Path(m.name)
  if q.is_absolute() or '..' in q.parts or not m.isfile():raise RuntimeError('unsafe archive member: '+m.name)
 D.mkdir()
 tar.extractall(D,members=members)
manifest=json.loads((D/'DEPLOYED_FILES.json').read_text(encoding='utf-8'))
expected={r['path']:(r['sha256'],r['size']) for r in manifest['files']}
actual={p.relative_to(D).as_posix():p for p in D.rglob('*') if p.is_file()}
expected['DEPLOYED_FILES.json']=(sha(D/'DEPLOYED_FILES.json'),(D/'DEPLOYED_FILES.json').stat().st_size)
if set(actual)!=set(expected):raise RuntimeError('deployed file set differs')
bad=[rel for rel,p in actual.items() if p.is_symlink() or sha(p)!=expected[rel][0] or p.stat().st_size!=expected[rel][1]]
if bad:raise RuntimeError('deployed bytes differ: '+repr(bad))
print(json.dumps({'status':'PASS','utc_epoch':time.time(),'nvidia_exit':gpu.returncode,
 'archive_sha256':sha(A),'package':str(D),'files':len(actual),'plan_sha256':sha(D/'config/MACHINE_PLAN_V0_27.json'),
 'approval_sha256':sha(D/'config/PRODUCTION_APPROVAL.json'),'archive_retained':str(A)},sort_keys=True))
