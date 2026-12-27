"""Only the predetermined subset or digest-different rows can be requested by the reviewed comparison."""
from put41 import q,t,wrapper,sha,send,seeds
import sys,json,re,subprocess,time,base64,zipfile
SUB='d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026'
def subset():
 p=q/'subset41.json'
 assert sha(p.read_bytes())==SUB
 return json.loads(p.read_bytes())
def build(number):
 d=wrapper.parent/'ssh_log'/(str(number)+'_10.4.42.241')
 m=json.loads((d/'meta.json').read_bytes())
 assert m['rc']==0 and m['request_sha256']==sha((q/'refs41.sh').read_bytes())
 data=(d/'stdout.txt').read_bytes()
 assert sha(data)==m['stdout_sha256']
 refs={r['seed']:[] for r in seeds}
 with zipfile.ZipFile(q/'inputs41/cache0000.zip') as f:index=f.read('INDEX.json')
 assert sha(index)==seeds[0]['cache_index_sha256']
 windows=json.loads(index)['windows']
 for l in data.decode().splitlines():
  if not l.startswith('REF '):continue
  _,s,i,w,n,meta,shard,a,b,c=l.split()
  r=windows[int(i)]
  assert int(i)==len(refs[s]) and w==r['window_id']
  assert int(n)==1+(sum(x is not None for x in r['slot_ids'])-1)*(1+len(r['candidate_ids']))
  assert all(re.fullmatch('[a-f0-9]{64}',k) for k in (w,meta,shard,a,b,c))
  refs[s].append([w,int(n),meta,shard,a,b,c])
 for r in seeds:
  s=r['seed']
  assert len(refs[s])==len(windows) and sum(x[1] for x in refs[s])==2563170
  assert ('INDEX '+s+' '+r['ledger_index_sha256']).encode() in data and ('DONE '+s+' 2915 2563170 ').encode() in data
  assert [x[:3] for x in refs[s]]==[x[:3] for x in refs[seeds[0]['seed']]]
 p=q/'refs41.json'
 with p.open('xb') as f:f.write(json.dumps(refs,separators=(',',':')).encode())
 print('table',sha(p.read_bytes()),p.stat().st_size,'windows per seed',len(windows),flush=True)
def deliver(s,indices,tag,refs,folder):
 assert s in {r['seed'] for r in seeds} and re.fullmatch('[a-zA-Z0-9_]+',tag) and folder in ['sample','extra']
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
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\\n')
PY
"""%(int(s)%100,want)
 with req.open('xb') as f:f.write(text.encode())
 print('FETCH',tag,sha(req.read_bytes()),indices,flush=True)
 proc=subprocess.Popen([sys.executable,'-B',str(wrapper),'10.4.42.241','--script',str(req)],stdout=subprocess.PIPE)
 info=''
 for l in proc.stdout:
  if l.startswith(b'[ssh_log]'):info=l.decode().strip()
 print(info,flush=True)
 assert proc.wait()==0 and 'rc=0' in info
 log=wrapper.parent/'ssh_log'/(re.search(r'#(\d+)',info)[1]+'_10.4.42.241')
 m=json.loads((log/'meta.json').read_bytes())
 assert m['request_sha256']==sha(req.read_bytes()) and m['rc']==0
 p=q/'inputs41'/(tag+'.zip')
 with (log/'stdout.txt').open('rb') as f,p.open('xb') as out:
  marker,d=f.readline().decode().split()
  assert marker=='DATA'
  for l in f:out.write(base64.b64decode(l.strip(),validate=True))
 assert sha(p.read_bytes())==d
 with zipfile.ZipFile(p) as z:
  assert z.namelist()==[w+'.npz' for w,h in want]
  for w,h in want:assert sha(z.read(w+'.npz'))==h
 print('BUNDLE',tag,d,p.stat().st_size,flush=True)
 send(tag,[(folder+'/'+p.name,p,d)])
if __name__=='__main__':
 if sys.argv[1]=='build':build(int(sys.argv[2]))
 elif sys.argv[1]=='sample':
  p=q/'refs41.json'
  assert sha(p.read_bytes())==sys.argv[2]
  table=json.loads(p.read_bytes())
  ix=subset()['indices']
  send('tables',[('refs41.json',p,sys.argv[2]),('subset41.json',q/'subset41.json',SUB)])
  for s in table:
   for j in range(0,len(ix),8):deliver(s,ix[j:j+8],'sample_'+s+'_'+str(j),table,'sample')
