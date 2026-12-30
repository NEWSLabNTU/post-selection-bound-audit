"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_admin.txt').open('x',encoding='utf-8') as out:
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
    receipt(read(claims,'35aece53aae8d777165b9fc1c7fd97615489e221b55d839df831c4f0039f245b'),'60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4','dispatch')
    b=read(order,'60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4')
    rows=re.findall(r'^(C\d+) \| sha \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',b.decode('utf-8-sig').replace('\r\n','\n'),re.M)
    check('count',len(rows),16)
    check('IDs',sorted(k for k,_,_ in rows),["C13","C1800","C2310","C2591","C2592","C27","C2703","C3000","C3034","C3035","C3036","C3037","C3050","C3051","C3052","C3053"])
    check('paths',len({p for _,p,_ in rows}),16)
    src={k:(T/p,d) for k,p,d in rows}
    for k in ['C2592','C3035','C3037','C3051','C3053']:
        p,d=src[k]
        receipt(read(p,d),src['C'+str(int(k[1:])-1)][1],k)
    for k,(p,d) in src.items():
        if k not in ('C2592','C3035','C3037','C3051','C3053'):read(p,d)
    print('PC administrative only / 16 references, five original receipt pairs plus dispatch; no transitive checks',file=out)
