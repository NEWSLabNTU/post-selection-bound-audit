from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import re
R=T/'cl1329_keyan11'
Q=T/'cl436_womd_reader_implementation'
omit=re.compile(r'(?i)private|results?|raw|restricted|\.old|outputs?|trace.cut|held|donor|sealed|truth|data|label|holdout|forecast|logs?|records?|history|dense|sensitive|backup|refus|reject|旧拒|封存|受限|私有|拒件|逐窗|数据|混存|预测')
topic=re.compile(r'(?i)noise|zero|t3|幅|十窗|ten|strict|k2|check10|womd|b[123]|speed|resp|dyn|ndp|hand|sched|batch|layer|deep|strat|transfer|range|table|sign|cl13|keyan|coord|follow|supp|task|deliver|extend|second|decomp|统筹|验收|交接|摘要|分档|补量|实验')
def names(d,folders=False):
    ck('named dir '+d.name,d.resolve()==d,True)
    for p in sorted(d.iterdir()):
        if omit.search(p.name) or p.name.startswith(('CLAIMS_','claim_','claims_','STOP_')):continue
        if (topic.search(p.name) or (folders and not p.suffix)) and p.suffix.lower() in ('.md','.txt','.rst',''):
            if p.suffix.lower()=='.txt' and not re.match('(?:OWNER|ORDER|DISPATCH|ADMIN|HAND|README|CHARTER|NOTICE|DELEG|SIGN|COVER|TASK|REVIEW)',p.name,re.I):continue
            print('name',d.relative_to(T),p.name)

for p in (R,Q,R/'b2_1226'):
    names(p,True)
print('Filtered one-level public engineering names, no data or session archives.')
