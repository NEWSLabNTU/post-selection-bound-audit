"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re,json,ast
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/PREP_D01_VERDICT_ONLY_PC_20261228.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_D01_VERDICT_ONLY_PC_20261228.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_n.txt').open('x',encoding='utf-8') as out:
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
    receipt(read(claims,'1c742da906dcf164ebb5bba0d503102d025da1d1b8ee300051ea24ae6d4f3f46'),'aa3e2abb9d4b8ffb3230e074634e6d8c61819ffdb84a5b152fe74e31cb0668f7','dispatch')
    b=read(order,'aa3e2abb9d4b8ffb3230e074634e6d8c61819ffdb84a5b152fe74e31cb0668f7')
    body=b.decode('utf-8-sig').replace('\r\n','\n')
    rows=re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',body,re.M)
    check('ids',sorted(k for k,_,_ in rows),["C13","C1800","C2042","C2043","C27","C3083","C3086","C3166","C3221","C3229","C3336","C3351","C3356","C3357"])
    check('count',len(rows),14)
    src={k:(T/p,d) for k,p,d in rows}
    buf={k:read(p,d) for k,(p,d) in src.items()}
    rows=buf['C3356'].decode().splitlines()
    check('D01 command',rows[1:3],['SCRIPT '+str(src['C3221'][0]),'SCRIPT_SHA256 '+src['C3221'][1]])
    check('terminal order',[l.split()[0] for l in rows[8:12]],['BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG'])
    a,b,c,d=[json.loads(l.split(' ',1)[1]) for l in rows[8:12]]
    check('same D01',[x['stage'] for x in (a,b,c,d)],['D01']*4)
    check('original',[b['rc'],c['rc'],c['state'],c['workers'],d['rc'],rows[-2]],[3,3,'criteria_stop',3,3,'SSH_EXIT 3'])
    check('review pin',bool(re.fullmatch('[0-9a-f]{64}',c['proof'])),True)
    check('matched admin',buf['C3357'].decode().splitlines()[-1].startswith('ADMIN_ONLY D01 criteria_stop '),True)
    check('admin transcript pin',src['C3356'][1] in buf['C3357'].decode(),True)
    print('14 PC bindings. No station operations. D01 remains stopped.',file=out)
