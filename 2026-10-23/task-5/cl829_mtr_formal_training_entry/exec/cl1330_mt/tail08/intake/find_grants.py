"""PC only. Finds the PC copies of the two old grants by digest, in this task's folder and the named folder primary30. Names and digests only."""
import hashlib,os
from pathlib import Path
M=Path(__file__).resolve().parents[2];T5=M.parents[2]
want={'0e92d90f7a2215ca66b902b6562234f439d1234f94325b22f750324f08e4c5eb':'old 08','e362462baf8b0dcf587fc82f9284af3528e41c3315a3c1ce9184ed1c5d914928':'old 07'}
seen=closed=0
for top in (M,T5/'cl1330_keyan10/mt/primary30'):
    for d,ds,fs in os.walk(top):
        if Path(d)==M:ds[:]=[x for x in ds if x not in ('tail08','link08r2')]
        for f in fs:
            p=Path(d)/f
            try:
                if p.suffix not in ('.json','.once','.txt','') or p.stat().st_size>=16384:continue
                b=p.read_bytes()
            except OSError:closed+=1;continue
            seen+=1;h=hashlib.sha256(b).hexdigest()
            if h in want:print(want[h],p)
print('files looked at',seen,'not readable',closed)
