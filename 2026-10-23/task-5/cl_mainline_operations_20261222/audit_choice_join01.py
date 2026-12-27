"""PC-only test. Exact frozen full fixture to main store, then optional computation."""
from pathlib import Path
import json,sys,hashlib,types,math,random,csv
T=Path(__file__).resolve().parents[1]
wf=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt'
base=T/'cl1330_keyan10/wf/approval22/addenda'
def ck(name,a,b):
 print(name,'observed',a,'expected',b)
 assert a==b
def raw(p,h):
 b=p.read_bytes()
 ck(p.name,hashlib.sha256(b).hexdigest(),h)
 return b
def load(p,h,cut=None):
 src=raw(p,h)
 if cut:
  assert src.count(cut)==1
  src=src.split(cut)[0]
 m=types.ModuleType(p.stem)
 m.__file__=str(p)
 exec(compile(src,str(p),'exec'),m.__dict__)
 return m
files=raw(wf/'preseal13_22/FILES.tsv','4ba3316dd8bd42048304f9046d1f2b9faf0140a1f2b922cf74fb5822f7b13eff')
for r in csv.DictReader(files.decode().splitlines(),delimiter='\t'):
 raw(T/r['t5_relative'],r['sha256'])
after=load(base/'after_host22.py','93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d')
pred=load(base/'predictions22.py','cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00')
choice=load(wf/'choice22/choice_r2.py','598be300f1aff40f0e2bf39b0751cc331160c5996860f346cd9c9dd67b119624')
fixture=load(wf/'a13_22/chain.py','1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f',b'def check(z):')
host=fixture.h
m=host.main
vault=[]
def canonical(z):
 d=json.loads(json.dumps(z,allow_nan=False,default=lambda x:x.item()))
 return hashlib.sha256(json.dumps(d,sort_keys=True,allow_nan=False).encode()).hexdigest()
def commit(z):
 ck('first only',len(vault),0)
 ck('frozen object',canonical(z),'65d3c2c3c33b81608d55bca9661000ee76d0f1fa2c132839a8b5b80ba4ec3b3b')
 vault.append(z)
 return 'committed'
r,res=choice.complete(host,commit,pred,after,fixture.x.adapter)
ck('main',r[0],'committed')
ck('pred',r[1]['status'],'checked')
ck('after',canonical(vault[0]),'65d3c2c3c33b81608d55bca9661000ee76d0f1fa2c132839a8b5b80ba4ec3b3b')
ck('seeds, days, windows',(len(m.rows),res['days'],m.n),(3,101,101))
for s in m.rows:
 r=res['results'][str(s)]
 ck('valid '+str(s),r['status'],'ok')
 p=m.packages[s]['private'];v=m.data[s]
 for k in ['U','I','Z']:
  js=[i for i in range(m.n) if (bool(p['S']['acted'][i]),bool(p['N6']['acted'][i]))==dict(U=(1,0),I=(1,1),Z=(0,1))[k]]
  ck('count '+k,r['coverage'][k]['windows'],len(js))
  if k=='U':
   x=[v['C-med'][i]-v['S'][i] for i in js]
   assert abs(math.fsum(x)/m.n-r['points_mm']['B_S'])<1e-9
   assert abs(math.fsum(map(abs,x))/m.n-r['points_mm']['G_U'])<1e-9
  if k=='I':
   assert abs(math.fsum(v['N6'][i]-v['S'][i] for i in js)/m.n-r['points_mm']['D_I'])<1e-9
   if js:
    ck('indices',r['D_I_vs_zero']['day']['index_sha256'],vault[0]['bands']['tables']['S-N6'][str(s)]['day']['index_sha256'])
print('PC SYNTHETIC PASS. No real data. Primary unchanged, all seeds matched.')
