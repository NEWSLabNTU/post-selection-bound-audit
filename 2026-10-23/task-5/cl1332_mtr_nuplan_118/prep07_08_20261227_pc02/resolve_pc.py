"""Read the path resolution receipt and the 28 named artifacts, PC only."""
import hashlib, re, sys, traceback
from pathlib import Path
from contextlib import redirect_stdout,redirect_stderr
W=Path(__file__).resolve().parent
T=W.parents[1]
def eq(k,a,b):
    print(k,"observed",a,"expected",b,flush=True)
    if a!=b: raise ValueError(k)
def get(p,h):
    data=(T/p).read_bytes()
    eq(p,hashlib.sha256(data).hexdigest(),h)
    return data
def main():
    r=get('cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOLVE_NUPLAN_118_PC_PATH_20261227.txt','cfff7be40ced72c933a02464cf10dc78ff0a195e69b610c4747bd8eddb9b70e0').decode('utf-8-sig').splitlines()
    eq('result',r[-1],'RESULT: PASS')
    d='5861250ef4ffcbd2e2adfbb701f207df840608c7ca1e820f05d16290cf71d263'
    eq('filled',r[1],'draft sha256 after fill: '+d)
    body=get('cl_mainline_coord_resume_20261226/takeover/RESOLVE_NUPLAN_118_PC_PATH_20261227.md',d).decode('utf-8-sig')
    ls=re.findall(r'^(C[0-9]+) \| sha \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',body,re.M)
    eq('references',len(ls),28)
    eq('distinct',len({s for s,p,h in ls}),28)
    rows={s:get(p,h) for s,p,h in ls}
    for text,claim in [('C2420','C2421'),('C2436','C2437')]:
        rr=rows[claim].decode('utf-8-sig').splitlines()
        eq(claim,rr[-1],'RESULT: PASS')
        eq(claim,rr[1],'draft sha256 after fill: '+hashlib.sha256(rows[text]).hexdigest())
    print('PC bindings only')
if __name__=='__main__':
    with (W/'records/resolve_pc.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try: main()
        except Exception:
            traceback.print_exc()
            sys.exit(1)
