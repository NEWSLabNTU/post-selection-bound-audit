from pathlib import Path
from hashlib import sha256
p=Path(r'cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29H_r2.md')
q=p.with_name('CLAIMS_'+p.stem+'.txt')
c=q.read_bytes()
s=c.decode('utf-8-sig').splitlines()
target='276aa5195df2b8f01cb6bf0f637d6532cf5af1d599e6455f7296d925d64b0b20'
print(q,sha256(c).hexdigest(),'expected RESULT: PASS observed',s[-1],'expected',target,'observed',s[1])
assert target in s[1] and s[-1]=='RESULT: PASS'
d=p.read_bytes()
print(p,'expected',target,'observed',sha256(d).hexdigest())
assert sha256(d).hexdigest()==target
print('PASS')