"""Display precision only, from saved administrative estimates. No new timing run."""
from pathlib import Path
import hashlib,re
from decimal import Decimal
b=(Path(__file__).parent/'records/ndp_s5_cost_model02.txt').read_bytes()
assert hashlib.sha256(b).hexdigest()=='96764cfccdbf574c0112566783aa43335fc4c6607fea1edd237ec6492e37084b'
lines=b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig').splitlines()
values=[re.findall(r'\d+\.\d+',s) for s in lines[5:9]]
assert len(values)==4 and list(map(len,values))==[3,4,4,4] and lines[5].startswith("prior wall h ")
print('time estimates for planning only, two decimals in hours')
for i,row in enumerate(values):
    if i:
        assert row[0]==row[1] and row[2]==row[3] and lines[5+i].startswith(f'width {i} ')
    print(('prior, hypothetical debit, remaining' if not i else f'width {i} wall, comparison, CPU, comparison'),*[str(Decimal(v).quantize(Decimal('0.01'))) for v in row])
