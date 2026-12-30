"""Read the packaging resolution receipt and the 26 named artifacts, PC only."""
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
    r=get('cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOLVE_K407_PACKAGE_TEXT_20261227_r2.txt','2921626a44147f75d002f01925c957413d5757e047b8d1d95995a637b3786fe0').decode('utf-8-sig').splitlines()
    eq('result',r[-1],'RESULT: PASS')
    d='e25fa9ae5c473033c68a2388e4281a505a3309a711a329357c78b328d0812c58'
    eq('filled',r[1],'draft sha256 after fill: '+d)
    body=get('cl_mainline_coord_resume_20261226/takeover/RESOLVE_K407_PACKAGE_TEXT_20261227_r2.md',d).decode('utf-8-sig')
    ls=re.findall(r'^(C[0-9]+) \| sha \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',body,re.M)
    eq('references',len(ls),26)
    eq('distinct',len({s for s,p,h in ls}),26)
    rows={s:get(p,h) for s,p,h in ls}
    for text,claim in [('C2420','C2421'),('C2453','C2454'),('C2400','C2401')]:
        rr=rows[claim].decode('utf-8-sig').splitlines()
        eq(claim,rr[-1],'RESULT: PASS')
        eq(claim,rr[1],'draft sha256 after fill: '+hashlib.sha256(rows[text]).hexdigest())
    print('PC bindings only')
if __name__=='__main__':
    with (W/'records/resolve_text.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try: main()
        except Exception:
            traceback.print_exc()
            sys.exit(1)
