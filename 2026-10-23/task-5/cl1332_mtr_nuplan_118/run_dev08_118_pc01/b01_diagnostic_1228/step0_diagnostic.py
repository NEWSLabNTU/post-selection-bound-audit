"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/PREP_APPROVED_08_DIAGNOSTIC_20261228.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_APPROVED_08_DIAGNOSTIC_20261228.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_diagnostic.txt').open('x',encoding='utf-8') as out:
    def check(k,v,expected):
        print(k,'observed',v,'expected',expected,file=out,flush=True)
        if v!=expected:raise SystemExit('stop '+k)
    def read(p,expected):
        b=p.read_bytes()
        check(str(p.relative_to(T)),sha(b),expected)
        return b
    def receipt(data,pin,k):
        rows=data.decode('utf-8-sig').splitlines()
        check(k+' last',rows[-1],'RESULT: PASS')
        check(k+' body',[l for l in rows if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pin])
    receipt(read(claims,'50a338989fdc187cf0a2fd47a7ba816bafa916c550205a096cef31abdcb1836f'),'74a1992d392d89beb27233d2e367ab4c5f4d812b6fb9669e0a36dabd0137b97b','dispatch')
    b=read(order,'74a1992d392d89beb27233d2e367ab4c5f4d812b6fb9669e0a36dabd0137b97b')
    rows=re.findall(r'^(C\d+) \| sha \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',b.decode('utf-8-sig').replace('\r\n','\n'),re.M)
    check('count',len(rows),19)
    check('IDs',sorted(k for k,_,_ in rows),["C13","C1800","C2461","C2462","C2591","C2592","C2650","C27","C2905","C2906","C3000","C3050","C3066","C3067","C3076","C3077","C3083","C3084","C3085"])
    check('paths',len({p for _,p,_ in rows}),19)
    src={k:(T/p,d) for k,p,d in rows}
    for k in ['C2592','C2906','C3067','C3077']:
        p,d=src[k]
        receipt(read(p,d),src['C'+str(int(k[1:])-1)][1],k)
    for k,(p,d) in src.items():
        if k not in ('C2592','C2906','C3067','C3077'):read(p,d)
    print('PC administrative only / 19 references, four original receipt pairs plus dispatch; no transitive checks',file=out)
