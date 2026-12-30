from pathlib import Path
from hashlib import sha256
p=Path(r'cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_FOUR_TABLES_20261228.md')
h='c0a1a2a6148a792ee5890825a4e1a9bc319c3767965e48c53f1165fe7f695b00'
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