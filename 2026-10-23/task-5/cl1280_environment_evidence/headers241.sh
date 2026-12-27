set -eu
date -Is
CUDA_VISIBLE_DEVICES= /usr/bin/python3 -IBS - <<'PY'
from pathlib import Path as P
import hashlib,json,re
def get(p,maybe=False):
 if maybe and not p.exists():
  print('unavailable',p);return
 assert p.is_file() and not p.is_symlink() and p.stat().st_size<2**20
 b=p.read_bytes()
 return b,hashlib.sha256(b).hexdigest()
def out(p,d): print(p,json.dumps(d,sort_keys=True,separators=(',',':')))
for s in [20261006,20261007,20261008]:
 root=P('/mnt/evo/thsxw/womd_eval/formal_v1')/('phase_b_s3' if s==20261008 else 'phase_b_r3')
 m=root/f'DONE_ledger_{s}'
 if get(m,True):
  d,dh=get(m);d=json.loads(d)
  p=root/f'ledger_{s}'/'HEADER.json'
  b,h=get(p);t=json.loads(b)
  assert d['artifacts']['HEADER.json']==h and t['seed']==d['seed']==s
  out(p,dict(seed=s,header_sha256=h,receipt_sha256=dh,keys=sorted(t),values={k:t[k] for k in ['batch_size','device','gpu','deterministic','matmul_precision','torch','numpy','python'] if k in t},windows=d['windows'],resumed=d.get('resumed_windows')))
  c=root/f'ledger_{s}_console.log'
  if c.is_file() and not c.is_symlink() and c.stat().st_size<=20000000:
   data=c.read_bytes()
   out(c,dict(sha256=hashlib.sha256(data).hexdigest(),lines=len(data.splitlines()),version_hits=[(n,m.group(0)) for n,l in enumerate(data.decode('utf-8','replace').splitlines(),1) for m in re.finditer(r'(?i)(?:torch|python|numpy|cuda|cudnn)[\s_:=/"v-]{1,10}[\d.+a-z-]{3,21}',l)][:10]))
  else: print('console unavailable or beyond limit',c)
 base=P('/home/thsxw/wf_p7_cl1020/sets' if s==20261008 else '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets')
 for typ in ('reference_xy30','full_actions'):
  r=base/f's{s%100:02}_{typ}'
  f=r/'SEAL.json'
  if not get(f,True):continue
  z,zh=get(f);z=json.loads(z);p=r/'HEADER.json'; b,h=get(p);d=json.loads(b)
  assert z['files']['HEADER.json']['sha256']==h and int(d['seed'])==s
  out(p,dict(stage=typ,seed=s,header_sha256=h,receipt_sha256=zh,values={k:d[k] for k in ['model','device_name','python','numpy','batch','windows','actions','params_sha256','reference_seal_sha256'] if k in d}))
PY
