import json,csv,hashlib,base64,sys
from pathlib import Path
Q=Path(__file__).resolve().parent
T=Q.parents[2]
def sha(b):return hashlib.sha256(b).hexdigest()
def canonical(v):return json.dumps(v,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
tsv=Q.parent/'cl1116_xhost/STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv'
assert sha(tsv.read_bytes())=='84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579'
seeds=list(csv.DictReader(tsv.open(),delimiter='\t'))
stage=T/'cl471_wayformer_training/cl787_stage_a/wfledger'
files=[(f.name,sha(f.read_bytes())) for f in sorted(stage.glob('*.py'))]
print('ledger.py:21-24',files,sha(canonical(files)))
log=T/'cl131_post_seed2_tools/phase_b/ssh_log/7422_10.4.42.241/stdout.txt'
for r,l in zip(seeds,[l for l in log.read_text().splitlines() if l.startswith('HEADER ')]):
 b=base64.b64decode(l.split()[3],validate=True)
 assert sha(b)==r['ledger_header_sha256']
 h=json.loads(b)
 print(r['seed'],h['model'],'code',h['code_sha256'],'local_stage_A_equivalent',sha(canonical(files))==h['code_sha256'],'control_keys',sorted(json.loads(h['control_record_utf8'])))
 for k,c in [('config','configuration'),('source','source'),('checkpoint','checkpoint')]:assert h['model'][k+'_sha256']==r[c+'_sha256']
 assert h['code_sha256']==r['code_sha256'] and h['cache_sha256']==r['cache_index_sha256']
if len(sys.argv)>1:
 d=T/'cl471_wayformer_training/remote/ssh142_log'/(sys.argv[1]+'_10.2.15.142')
 m=json.loads((d/'meta.json').read_bytes())
 print(m)
 assert m['rc']==0 and m['request_sha256']==sha((Q/'ck41.sh').read_bytes())
 assert sha((d/'stderr.txt').read_bytes())==m['stderr_sha256']
 print((d/'stderr.txt').read_text())
 data=Q/'inputs41'
 data.mkdir(exist_ok=True)
 raw=hashlib.sha256()
 with (d/'stdout.txt').open('rb') as f:
  for r in seeds:
   p=data/(r['seed']+'.ckpt')
   h=hashlib.sha256()
   with p.open('xb') as out:
    for line in f:
     raw.update(line)
     if line==b'END\n':break
     b=base64.b64decode(line.rstrip(b'\n'),validate=True)
     h.update(b)
     out.write(b)
   print(p.name,p.stat().st_size,h.hexdigest(),r['checkpoint_sha256'])
   assert h.hexdigest()==r['checkpoint_sha256']
  assert not f.read(1)
 assert raw.hexdigest()==m['stdout_sha256']
 print('PC VERIFIED ALL')
