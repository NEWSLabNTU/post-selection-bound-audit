from pathlib import Path
from hashlib import sha256
r=Path(r"cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.txt")
for suffix in ('','_2','_3'):
    p=r.with_name(r.stem+suffix+r.suffix)
    d=p.read_bytes()
    lines=d.decode('utf-8-sig').strip().splitlines()
    print(p,sha256(d).hexdigest(),*lines[:3],*lines[-3:],sep='\n')