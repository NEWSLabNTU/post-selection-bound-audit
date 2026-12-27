from c20 import *
from hashlib import sha256
def digest(v):return sha256((json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()).hexdigest()
base=p18/'WF_CL1318_BINDING.json'
a=j(T/'cl1318_wf_main/PREPARED.json')['code']
assert digest(a)==j(base)['plan_code']
def chk(f):
 d={}
 for row in t(f).splitlines():
  pin,key,x=row.split('\t')
  assert h(T/x)==pin and key not in d
  d[key]=pin
 return d
old=chk(q(43))
layout=work/'WF_LAYOUT.tsv'
new=chk(layout)
assert all(a[k]==v for k,v in old.items() if not k.startswith('review_only/'))
assert len(old)==83 and len(new)==84 and old.keys()<=new.keys()
delta={k:v for k,v in new.items() if v!=old.get(k)}
assert set(delta)=={'wf16/parent.py','wf16/output.py','wf16/gain20.py'}
a.update(delta)
v=dict(kind='UNISSUED_CL1320_DESCRIPTION',base_pin=h(base),base_request=h(q(42)),frozen_science=h(q(25)),record=h(P/'RECORD_CL1320.md'),original_code=j(base)['plan_code'],plan_code=digest(a),layout=h(layout),delta=delta,runtime_files=77,review_only=7,administrative_references=3,authority=False,release=False,A=None,B=None,O_receipts=None,code=a)
assert len(a)==80 and not any(k.startswith('review_only/') for k in a)
f=P/'WF20_CANDIDATE.json'
with f.open('x',encoding='utf8',newline='\n') as o:json.dump(v,o,sort_keys=True,indent=2);o.write('\n')
print(h(f),digest(a))
