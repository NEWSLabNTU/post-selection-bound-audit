from pathlib import Path
from hashlib import sha256
p=Path(r'cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_BUDGET_AND_MENU_20261228.md')
h='2822bf949c9e496cb870167cf4a82edad764e49b39e52936fb2a22ead8d3b985'
matching=[]
for c in sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt')):
 b=c.read_bytes();l=b.decode('utf-8-sig').splitlines()
 print('receipt',c.name,sha256(b).hexdigest(),l[1],l[-1])
 if h in l[1] and l[-1]=='RESULT: PASS':matching.append(c)
print('expected matching receipt >=1',len(matching))
assert matching
raw=p.read_bytes()
print('expected',h,'observed',sha256(raw).hexdigest())
assert sha256(raw).hexdigest()==h
for i,x in enumerate(raw.decode('utf-8-sig').splitlines(),1): print(i,x)
print('RESULT: PASS')