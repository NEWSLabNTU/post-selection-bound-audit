"""Local administrative inventory only."""
import json,hashlib
from pathlib import Path
T=Path(__file__).resolve().parents[2]
mt=T/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
def read(p,h):
 b=p.read_bytes()
 assert hashlib.sha256(b).hexdigest()==h
 return b
def load(n,h):
 return json.loads(read(mt/'training'/n,h))
v=read(T/'cl131_post_seed2_tools/phase_b/ssh_log/10096_10.4.42.241/stdout.txt','a09547b06d02660598f549d6be06f9ba598d8086df5768bd413d351b2ade242e').decode().splitlines()
a=load('libraries.json','281ce751432e04e624db21d6c22a4deb477618770af5faca59c2de240375f209')
l=load('late.json','c49cda86ae666f86bf86f7745a9830bfbb5e8ea16bf33f1d9fdeb315020d57dc')
r=load('sidecars.json','9841a8e881fdd4dec78fbf98887d8d26d0c8c0e42267331e4f7310f9310d14f9')
assert 'IMPORT 2.11.0+cu128 2.2.6 332 ccef82fe254eb3e836e245a85642fc2fc4bc079b1d8af00aa3be3318a62bdb6b' in v
assert {s:h for _,s,h in (x.split() for x in v if x.startswith('RECEIPT '))}==r and set(r)=={'20261006','20261007','20261008'}
live={};others={}
for line in v:
 if line.startswith(('MAPPED ','SYSTEM ','RUNTIME ')):
  k,h,n=line.split(' ',2)
  for d in live,others:
   assert d.get(n,h)==h
  (live if k=='MAPPED' else others)[n]=h
assert len(live)==332 and len(l)==19 and not live.keys()&l.keys()
assert all(others[n]==h for n,h in l.items()) and {**live,**l}==a
for n in l:print(Path(n).name)
print('PASS #10096, original actual no-GPU maps',len(live),'additional on-site paths',len(l),'total',len(a),'tensor receipt digests',len(r))
