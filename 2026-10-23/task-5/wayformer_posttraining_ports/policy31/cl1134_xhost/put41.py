"""CL1141. Deliver the three verified checkpoints + bound ledger implementation via audited SSH. Exclusive files, no deserialization."""
from pathlib import Path
import csv,base64,hashlib,subprocess,re,sys,time,json
q=Path(__file__).resolve().parent
t=q.parents[2]
wrapper=t/'cl131_post_seed2_tools/phase_b/ssh_log.py'
sha=lambda x:hashlib.sha256(x).hexdigest()
assert sha(wrapper.read_bytes())=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
tsv=q.parent/'cl1116_xhost/STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv'
assert sha(tsv.read_bytes())=='84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579'
seeds=list(csv.DictReader(tsv.open(),delimiter='\t'))
root='/mnt/disk1/thsxw/cl1134_wf_xhost'
body="""nvidia-smi --query-gpu=index --format=csv
set -eu
umask 077
cd /mnt/disk1/thsxw
test "$(pwd -P)" = /mnt/disk1/thsxw
if ! test -e cl1134_wf_xhost; then mkdir cl1134_wf_xhost; fi
cd cl1134_wf_xhost
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1134_wf_xhost
export TMPDIR="$PWD" CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
nice -n 19 python3 -IBS - <<'PY'
from pathlib import Path
import hashlib,base64,shutil,os
root=Path.cwd()
assert shutil.disk_usage(root).free>10000000000
def put(rel,h,data):
 p=root/rel
 p.parent.mkdir(mode=0o700,exist_ok=True)
 assert p.resolve()==p and p.is_relative_to(root)
 b=base64.b64decode(data.replace(b'_a',b'+').replace(b'_b',b'/').replace(b' ',b''),validate=True)
 assert hashlib.sha256(b).hexdigest()==h
 with p.open('xb') as f:f.write(b)
 got=hashlib.sha256(p.read_bytes()).hexdigest()
 print('readback',rel,len(b),got,flush=True)
 assert got==h
"""
def send(name,pairs):
 req=q/'records'/('transfer41_'+name+'.sh')
 with req.open('xb') as f:
  f.write(body.encode())
  for rel,p,h in pairs:
   data=p.read_bytes()
   assert sha(data)==h and re.fullmatch('[a-zA-Z0-9_./]+',rel) and '..' not in rel
   f.write(("put(%r,%r,(\n"%(rel,h)).encode())
   for i in range(0,len(data),3*16384):
    s=base64.b64encode(data[i:i+3*16384]).replace(b'+',b'_a').replace(b'/',b'_b')
    f.write(b" b'"+s+b"'\n")
   f.write(b"))\n")
  f.write(b"print('VERIFIED')\nPY\n")
 print('SENDING',req.name,req.stat().st_size,sha(req.read_bytes()),flush=True)
 start=time.monotonic()
 proc=subprocess.run([sys.executable,'-B',str(wrapper),'10.4.42.243','--script',str(req),'--timeout','7200'],capture_output=True)
 print(proc.stdout.decode(errors='replace'),proc.stderr.decode(errors='replace'),'seconds',time.monotonic()-start,flush=True)
 assert proc.returncode==0 and b'VERIFIED' in proc.stdout and b'rc=0' in proc.stdout
 assert all(h.encode() in proc.stdout for rel,p,h in pairs)
if __name__=='__main__':
 stage=t/'cl471_wayformer_training/cl787_stage_a/wfledger'
 files=[(p.name,sha(p.read_bytes())) for p in sorted(stage.glob('*.py'))]
 assert sha(json.dumps(files,separators=(',',':')).encode())==seeds[0]['code_sha256']
 send('ledger',[('wfledger/'+n,stage/n,h) for n,h in files]+[('identity.tsv',tsv,sha(tsv.read_bytes()))])
 for r in seeds:
  n=r['seed']+'.ckpt'
  send(r['seed'],[('weights/'+n,q/'inputs41'/n,r['checkpoint_sha256'])])
