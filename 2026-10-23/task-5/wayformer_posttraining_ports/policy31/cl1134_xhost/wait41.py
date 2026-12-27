"""PC only. Bounded, attended release command after separate SHA approval. Never use as a daemon."""
from pathlib import Path
import subprocess,hashlib,json,sys,time,threading,re,os,shutil
Q=Path(__file__).resolve().parent
T=Q.parents[2]
SSH=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
D='/mnt/disk1/thsxw/cl1134_wf_xhost'
TIMEOUT=12*3600
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(x):
 if not x:raise RuntimeError('CL1134 release check failed')
def remote(body):
 p=Q/'records'/('live_'+str(time.time_ns())+'.sh')
 with p.open('xb') as f:f.write(('nvidia-smi --query-gpu=index --format=csv\nset -eu\numask 077\ncd '+D+'\ntest "$(pwd -P)" = '+D+'\n'+body+'\n').encode())
 print(p.name,sha(p),flush=True)
 z=subprocess.run([sys.executable,'-B',str(SSH),'10.4.42.243','--script',str(p),'--timeout','172800'],capture_output=True)
 text=z.stdout.decode('utf8','replace')
 print(text,z.stderr.decode('utf8','replace'),flush=True)
 require(z.returncode==0 and 'rc=0' in text)
 return text
def relay(stop,table,deliver,errors):
 seen=set()
 try:
  while not stop.wait(30):
   text=remote("""if test -d comparison; then
for f in comparison/extra_*.ready; do
 test -f "$f" || continue
 test ! -L "$f"
 tag=$(basename "$f" .ready)
 test ! -e "comparison/$tag.done" || continue
 test ! -L "comparison/$tag.request"
 printf 'REQ %s ' "$tag"
 cat "comparison/$tag.request"
 echo
done
fi""")
   for l in text.splitlines():
    if not l.startswith('REQ '):continue
    _,tag,x=l.split()
    m=re.fullmatch(r'extra_(2026100[678])_(\d{1,4})',tag)
    require(m and tag not in seen)
    ix=json.loads(x)
    require(ix and str(ix[0])==m[2] and len(ix)<=8 and all(type(i)==int and 31<=i<2915 for i in ix))
    require(shutil.disk_usage(Q).free>16*1024**3)
    seen.add(tag)
    deliver(m[1],ix,tag,table,'extra')
    remote('set -C; printf 1 >comparison/'+tag+'.done')
 except Exception as e:errors.append(str(e))
def main():
 import argparse
 a=argparse.ArgumentParser()
 for k in ('approved-compare','approved-start','approved-wait'):a.add_argument('--'+k,required=True)
 opt=a.parse_args()
 require(not sys.flags.optimize and os.name=='nt')
 pins={'compare41.py':opt.approved_compare,'start41.py':opt.approved_start,'wait41.py':opt.approved_wait,
 'put41.py':'62b941a5ef58d2009ca2fc8c83a8785ab15a9eb02a7be1ef61efd816a8eb491e',
 'reference41.py':'682f722372148abfcdccb07ec8819d306db86a3c35a6e7b05c14724ecda7800b',
 'refs41.json':'5f6f20f21511a36312864bd66fe227e49e9cced4b1781807867d6f9b1bc14296'}
 require(opt.approved_compare=='ef591273b1ee5fa2f33973e3d426501221c786bd002169ad90f725340c562e8f' and opt.approved_start=='aef55d5f99e5de20a3f169ed839a5028fd5158867a701d71a85fec8ddeb41b1c')
 require(all(sha(Q/k)==h for k,h in pins.items()) and sha(SSH)=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
 require(shutil.disk_usage(Q).free>=32*1024**3)
 from reference41 import deliver
 from put41 import send
 table=json.loads((Q/'refs41.json').read_bytes())
 # Only after separate approval. A subsequent invocation must be separately reviewed.
 send('approved_programs',[(n,Q/n,pins[n]) for n in ('compare41.py','start41.py')])
 deadline=time.monotonic()+TIMEOUT
 checks=''.join("test $(sha256sum "+n+" | cut -d' ' -f1) = "+pins[n]+"\n" for n in ('compare41.py','start41.py'))
 while time.monotonic()<deadline:
  stop=threading.Event();errors=[]
  thread=threading.Thread(target=relay,args=(stop,table,deliver,errors))
  thread.start()
  try:
   text=remote(checks+"""export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export HOME="$PWD/cpu_check41" TMPDIR="$PWD/cpu_check41" XDG_CACHE_HOME="$PWD/cpu_check41" MPLCONFIGDIR="$PWD/cpu_check41" WANDB_MODE=disabled
nice -n 19 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS start41.py reviewed-start""")
  finally:
   stop.set();thread.join()
  require(not errors)
  if 'CL1134 COMPLETE' in text:return
  require('CL1134 WAIT' in text)
  time.sleep(max(0,min(120,deadline-time.monotonic())))
 raise TimeoutError('12 hour launch window closed')
if __name__=='__main__':main()
