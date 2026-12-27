"""PC only. Bounded, attended release command after separate SHA approval. Never use as a daemon."""
from pathlib import Path
import base64,zipfile
import subprocess,hashlib,json,sys,time,re,os,shutil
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
 require(z.returncode==0 and re.search(r'\[ssh_log\] #\d+ host=10\.4\.42\.243 rc=0\s*$',text))
 return text
def deliver(s,indices,tag,refs,folder,bound,send):
 q=Q;wrapper=SSH
 require(s in refs and tag=='extra60_'+s+'_'+str(indices[0]) and folder=='extra')
 assert re.fullmatch('[a-zA-Z0-9_]+',tag) and folder in ['sample','extra']
 assert indices==sorted(set(indices)) and 0<len(indices)<=12 and all(type(i)==int and 0<=i<2915 for i in indices)
 want=[(refs[s][i][0],refs[s][i][3]) for i in indices]
 assert all(re.fullmatch('[0-9a-f]{64}',v) for pair in want for v in pair)
 req=q/'records'/(tag+'.sh')
 text="""nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s%02d_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in %r:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
assert len(f.getbuffer())<=%d
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\\n')
PY
"""%(int(s)%100,want,bound)
 with req.open('xb') as f:f.write(text.encode())
 print('FETCH',tag,sha(req),indices,flush=True)
 proc=subprocess.Popen([sys.executable,'-B',str(wrapper),'10.4.42.241','--script',str(req)],stdout=subprocess.PIPE)
 info=''
 for l in proc.stdout:
  if l.startswith(b'[ssh_log]'):info=l.decode().strip()
 print(info,flush=True)
 assert proc.wait()==0 and 'rc=0' in info
 log=wrapper.parent/'ssh_log'/(re.search(r'#(\d+)',info)[1]+'_10.4.42.241')
 m=json.loads((log/'meta.json').read_bytes())
 assert m['request_sha256']==sha(req) and m['rc']==0
 p=q/'inputs41'/(tag+'.zip')
 with (log/'stdout.txt').open('rb') as f,p.open('xb') as out:
  marker,d=f.readline().decode().split()
  assert marker=='DATA'
  for l in f:out.write(base64.b64decode(l.strip(),validate=True))
 assert sha(p)==d
 with zipfile.ZipFile(p) as z:
  assert z.namelist()==[w+'.npz' for w,h in want]
  for w,h in want:assert hashlib.sha256(z.read(w+'.npz')).hexdigest()==h
 print('BUNDLE',tag,d,p.stat().st_size,flush=True)
 send(tag,[(folder+'/'+p.name,p,d)])

CAP=60_000_000_000
# Global headroom for both launches, requests, control receipts and logs.
BASE_RESERVE=1_000_000_000
def cost(group,rows):
 # Bound actual ZIP before any array bytes leave 241. Include both encoded
 # SSH logs, local archive, encoded transfer script, CRLF and framing.
 bound=sum(rows[i][1]*7226+1048576 for i in group)
 return bound,9*bound+2_000_000
def plan(c,refs,ix,bad,clean,limit=CAP):
 require(set(bad)==set(refs)==set(c.LAUNCH))
 used=BASE_RESERVE;todo=[];sent={s:[] for s in refs}
 wanted={s:c.selected(s,bad[s],ix,clean) for s in refs}
 capped=False
 for seed in refs:
  for off in range(0,len(wanted[seed]),8):
   group=wanted[seed][off:off+8]
   bound,charge=cost(group,refs[seed])
   if capped or used+charge>limit:
    capped=True
    break
   used+=charge
   sent[seed].extend(group)
   todo.append((seed,group,bound))
 missing={s:len(wanted[s])-len(sent[s]) for s in refs}
 return todo,dict(sent=sent,missing=missing,capped=capped,reserved=used,cap=limit)
def main():
 import argparse
 a=argparse.ArgumentParser()
 for k in ('approved-compare','approved-start','approved-wait','approved-decision','scope'):
  a.add_argument('--'+k,required=True)
 a.add_argument('--approved-241-relay',action='store_true')
 opt=a.parse_args()
 require(not sys.flags.optimize and os.name=='nt' and opt.scope in ('subset','full'))
 pins={'compare60.py':opt.approved_compare,'start60.py':opt.approved_start,'wait60.py':opt.approved_wait,
       'put41.py':'62b941a5ef58d2009ca2fc8c83a8785ab15a9eb02a7be1ef61efd816a8eb491e',
       'refs41.json':'5f6f20f21511a36312864bd66fe227e49e9cced4b1781807867d6f9b1bc14296',
       'subset41.json':'d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026',
       'records/loaded51.tsv':'47379b29071d709b82b7591b7c58b79dac1b62c2ed62d54978811017498e48bd'}
 require(opt.approved_compare=='ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d' and opt.approved_start=='558101e867e65f92e11eeb4e6673cb976d9242a8433a69460e4bcf90eb621053')
 pin=opt.approved_decision
 require(pin=='pending' or re.fullmatch('[a-f0-9]{64}',pin))
 if pin!='pending':pins['decision60.json']=pin
 require(all(sha(Q/k)==h for k,h in pins.items()) and sha(SSH)=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
 import compare60 as c
 status=c.decision(Q,pin)
 subset=opt.scope=='subset'
 require(c.permit(status,'A' if subset else 'full') and (subset or opt.approved_241_relay))
 require(shutil.disk_usage(Q).free>=32*1024**3)
 from put41 import send
 table=json.loads((Q/'refs41.json').read_bytes())
 ix=json.loads((Q/'subset41.json').read_bytes())['indices']
 require(ix==list(range(31)))
 # Exclusive attempt per phase. No retries or reset of the cap across invocations.
 def lock(scope):return Q/'records'/('reserved60_'+scope+'.json')
 if not subset:
  prior=json.loads(lock('subset').read_bytes())
  require(prior['pin'] in ('pending',pin) and prior['scripts']==[pins[k] for k in ('compare60.py','start60.py','wait60.py')])
 with lock(opt.scope).open('x') as f:
  json.dump(dict(pin=pin,scripts=[pins[k] for k in ('compare60.py','start60.py','wait60.py')]),f)
 if subset:
  send('approved60',[(Path(k).name,Q/k,pins[k]) for k in ('compare60.py','start60.py','records/loaded51.tsv')])
 if pin!='pending' and (subset or prior['pin']=='pending'):
  send('identity60',[('decision60.json',Q/'decision60.json',pin)])
 checks=''.join("test $(sha256sum "+n+" | cut -d' ' -f1) = "+pins[n]+"\n" for n in ('compare60.py','start60.py'))
 def invoke(scope):
  return remote(checks+"""export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export HOME="$PWD/cpu_check41" TMPDIR="$PWD/cpu_check41" XDG_CACHE_HOME="$PWD/cpu_check41" MPLCONFIGDIR="$PWD/cpu_check41" WANDB_MODE=disabled
nice -n 19 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS start60.py reviewed-start """+scope+' '+pin)
 deadline=time.monotonic()+TIMEOUT
 while time.monotonic()<deadline:
  text=invoke(opt.scope)
  if 'CL1160 COMPLETE' in text:break
  require('CL1160 WAIT' in text)
  time.sleep(max(0,min(120,deadline-time.monotonic())))
 else:raise TimeoutError('12 hour launch window closed')
 clean,=re.findall(r'^SUBSET60 ([01])$',text,re.M)
 if subset:
  print('SUBSET ONLY',clean,'identity',status,'share',False)
  return
 requests=re.findall(r'^REQUEST60 (2026100[678]) (\[.*\])$',text,re.M)
 require(len(requests)==3)
 todo,receipt=plan(c,table,ix,{s:json.loads(x) for s,x in requests},clean=='1')
 require(shutil.disk_usage(Q).free>=receipt['reserved']+16*1024**3)
 p=Q/'records/relay60.json'
 with p.open('xb') as f:f.write(c.canon(receipt))
 print('RELAY60',receipt,flush=True)
 for seed,group,bound in todo:
  deliver(seed,group,'extra60_'+seed+'_'+str(group[0]),table,'extra',bound,send)
 send('receipt60',[('comparison60/relay60.json',p,sha(p))])
 text=invoke('finish')
 require('RESULT60 ' in text)
if __name__=='__main__':main()
