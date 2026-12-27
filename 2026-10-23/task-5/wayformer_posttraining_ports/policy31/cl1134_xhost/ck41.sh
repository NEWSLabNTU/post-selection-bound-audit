nvidia-smi --query-gpu=index --format=csv >&2
set -eo pipefail
nice -n 19 python3 -IBS - <<'PY'
import os,hashlib,sys,base64,stat
files=[
('/tmp3/thsxw_wf/train/formal-s20261006-v1/checkpoints/epoch=150-bddd2883f92674868.ckpt','aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f'),
('/tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt','1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f'),
('/tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints/epoch=150-b38af0583069d4375.ckpt','112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5')]
print('nice',os.nice(0),file=sys.stderr)
for path,expected in files:
 h=hashlib.sha256()
 with os.fdopen(os.open(path,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
  s=os.fstat(f.fileno())
  if not stat.S_ISREG(s.st_mode):raise ValueError(path)
  for b in iter(lambda:f.read(3*1024*1024),b''):
   h.update(b)
   sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
 print(path,s.st_size,h.hexdigest(),file=sys.stderr,flush=True)
 if h.hexdigest()!=expected:raise ValueError('digest differs')
 sys.stdout.buffer.write(b'END\n')
PY
