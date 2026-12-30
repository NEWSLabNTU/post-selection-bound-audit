"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/ORDER_118_ENV_B01_ONLY_20261228_r4.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_ENV_B01_ONLY_20261228_r4.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_env28.txt').open('x',encoding='utf-8') as out:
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
    receipt(read(claims,'f9a2047e3d88756596500fff80b99e38ebebc779a52c03fd3dbc4f9b18a2401a'),'0eec5a5d5bfec9db481c2691dc2de43c054091281ebc7b2d3705f79249fceb35','dispatch')
    b=read(order,'0eec5a5d5bfec9db481c2691dc2de43c054091281ebc7b2d3705f79249fceb35')
    body=b.decode('utf-8-sig').replace('\r\n','\n')
    rows=re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',body,re.M)
    check('ids',sorted(k for k,_,_ in rows),["C13","C1800","C2042","C2043","C2048","C2591","C2592","C27","C2905","C3076","C3083","C3086","C3087","C3119","C3124","C3125","C3129","C3132"])
    check('exec',sorted(re.findall(r'^(C\d+) \| exec ',body,re.M)),['C2042','C2043','C3119'])
    check('plans',re.findall(r'^C\d+ \| plan \| (.+)$',body,re.M),['ENV08.SCOPE','ENV08.CALL','ENV08.REPORT'])
    check('lines',re.findall(r'^(C\d+) \| line ',body,re.M),['C3126'])
    src={k:(T/p,d) for k,p,d in rows}
    for k,(p,d) in src.items():
        buf=read(p,d)
        if k in ['C2592','C3087']: receipt(buf,src['C'+str(int(k[1:])-1)][1],k)
        if k=='C3086':check('C3126','单列原口最小无输入环境与余量核验件' in buf.decode('utf-8-sig').splitlines()[7],True)
        if k=='C3119':
            check('script',p,W/'ENV_118_08.sh')
            check('raw=wire',sha(buf.replace(b'\r\n',b'\n')),d)
            check('GPU1 first',buf.splitlines()[0],b'nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?')
    dest=src['C2042'][0].parents[1]/'records'/'dev08_diag_118_env28.txt'
    check('present '+str(dest),dest.exists() or dest.is_symlink(),False)
    print('PREP ONLY. Prior rejected drafts referenced for history only.',file=out)
