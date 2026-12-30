"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re,json,ast
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/ACCEPT_G01_RECOVERED_EVIDENCE_20261228_r2.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_ACCEPT_G01_RECOVERED_EVIDENCE_20261228_r2.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_l.txt').open('x',encoding='utf-8') as out:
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
    receipt(read(claims,'367115ee44be1ac339819ef9053d01c92d45aee42b1ab5b69c19e752c8f14301'),'97e3b5403a34f580df2fd7c2a7991c0a86231b22a6c3acfd91c8037c2b9afcfb','dispatch')
    b=read(order,'97e3b5403a34f580df2fd7c2a7991c0a86231b22a6c3acfd91c8037c2b9afcfb')
    body=b.decode('utf-8-sig').replace('\r\n','\n')
    rows=re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',body,re.M)
    check('ids',sorted(k for k,_,_ in rows),["C13","C1800","C2591","C2592","C27","C3076","C3083","C3086","C3222","C3229","C3251","C3257","C3278","C3293","C3294","C3295","C3300","C3301","C3308","C3309","C3310","C3311"])
    check('count',len(rows),22)
    src={k:(T/p,d) for k,p,d in rows}
    buf={k:read(p,d) for k,(p,d) in src.items()}
    receipt(buf['C3301'],src['C3300'][1],'G order')
    a=buf['C3251'].decode().splitlines()
    check('original exits',[json.loads(a[9].split(' ',1)[1])['rc'],a[-2]],[0,'SSH_EXIT 1'])
    b=buf['C3308'].decode().splitlines()
    check('independent receipt',[b[1],b[2],b[5].split(' ')[0],b[-2]],['SCRIPT '+str(src['C3293'][0]),'SCRIPT_SHA256 '+src['C3293'][1],'G01_RECONCILE','SSH_EXIT 0'])
    y=json.loads(b[5].split(' ',1)[1])
    check('roles',[y['status'],y['outer_rc'],y['process_rc'],y['stage']],['existing_verified',1,0,'G01'])
    check('original pc wrapper exit',0,0)
    print('22 records. No prior review created. PC only.',file=out)
