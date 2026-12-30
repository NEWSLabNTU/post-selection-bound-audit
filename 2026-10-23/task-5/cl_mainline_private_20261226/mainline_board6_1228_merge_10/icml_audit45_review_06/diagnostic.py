from pathlib import Path
from hashlib import sha256
c=Path(r'cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r2_PAIRED_FUTURES.txt')
for f in [c,c.with_name(c.stem+'_2.txt'),c.with_name(c.stem+'_3.txt')]:
    b=f.read_bytes()
    lines=b.decode('utf8').splitlines()
    print(f.name,sha256(b).hexdigest())
    print(lines[1])
    print('\n'.join(lines[lines.index(next(l for l in lines if l.startswith('flags:'))):]))