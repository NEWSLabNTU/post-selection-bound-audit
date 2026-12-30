from pathlib import Path
from hashlib import sha256
import sys
def H(x):return sha256(x.read_bytes()).hexdigest()
print('runtime',sys.version)
p=Path(r'cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_STUDENT_PASS_AND_DATASETS_20261228.md')
h='0e49f8ba0a2e3f147b6645ab5378404a493b5c5b533bde29e01fc1f579d9c6d1'
ls=sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt'))
print('receipts for this file only',[x.name for x in ls])
ok=[]
for item in ls:
 z=item.read_text(encoding='utf-8-sig').strip()
 print('receipt',item.name,H(item),'last',z.splitlines()[-1],'expected RESULT: PASS','expected reported hash',h,'seen',h in z.lower())
 if z.endswith('RESULT: PASS') and h in z.lower():ok.append(item.name)
print('matching receipts',len(ok),'expected at least 1')
assert ok
print('observed',H(p),'expected',h)
assert H(p)==h
for n,x in enumerate(p.read_text(encoding='utf-8-sig').splitlines(),1):print(n,x)
print('RESULT: PASS')