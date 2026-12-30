from pathlib import Path
from hashlib import sha256
import re
w=Path(__file__).resolve().parent
t=w.parents[1]
with (w/'records/bound08.txt').open('x',encoding='utf8') as log:
    def eq(k,a,b):
        print(k,'observed',a,'expected',b,file=log,flush=True)
        if a!=b:raise SystemExit(k)
    def verify(f,h):
        data=(t/f).read_bytes()
        eq(f,sha256(data).hexdigest(),h)
        return data
    claims=verify('cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOLVE_DEV08_PATTERN_20261227.txt','f7b6423c424180401b904dba290adc8ba6ed0dc39c59e7be7171c0d4020d02ee').decode('utf8').splitlines()
    eq('last',claims[-1],'RESULT: PASS')
    sha='0e395ad6726aa1e5395a4bd6b107a12878f2b7ba5d37e69cf3a904c731059879'
    eq('fill',claims[1],'draft sha256 after fill: '+sha)
    d=verify('cl_mainline_coord_resume_20261226/takeover/RESOLVE_DEV08_PATTERN_20261227.md',sha).decode('utf8')
    c=re.findall(r'^(C[0-9]+) \| sha \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',d,re.M)
    eq('count',len(c),18)
    eq('unique',len(set(x[0] for x in c)),18)
    for _,name,h in c:verify(name,h)
    print('PASS step0',file=log)
