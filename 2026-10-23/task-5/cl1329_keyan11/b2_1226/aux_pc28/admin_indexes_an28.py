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

def pick(d,dirs=False):
    ck('designated '+d.name,d.resolve()==d,True)
    out=[]
    for p in sorted(d.iterdir()):
        s=p.name
        if omit.search(s) or re.search('^CLAIMS_|^STOP_|error|refuse|rejected|failed|hold_|return_|cache|^tmp|^scratch|^fix|staging|^bad|^replay|^test|^mt[0-9]+',s,re.I):continue
        if p.suffix.lower()=='.md' or (p.suffix.lower() in ('.txt','.py') and re.search('SCHEDUL|OWNER|HAND|COVER|MEMO|README|REVIEW|PROTOCOL|DISPATCH|DELEG|INDEX|order|sign|noise|zero|strict|ten[_0-9]|check10|tenwindow|t3|k2',s,re.I)) or (dirs and not p.suffix and not re.search('^(deliv|private|exec|files|data|out|store|old|payload|read|raw|result|manifests|snap|run|artifact|test|logs|temp|reports|bundle|res|origin|object|local|backup|archiv|monitor|numbers|sealed|reject|values|artifact|blobs|matrix|records|tsv|tables|csv|prod|response|images|abc|dt)$',s,re.I)):
            out.append(s)
    print('public names',d.relative_to(T),' '.join(out))

for d in (Q/'k31_cl1027',R/'ndp243',R/'ndp_t1',R/'ndp_s5_port',R/'deep_1225'):
    pick(d,True)
for d in (R/'resp',R/'resp_b',R/'deliv_1225b',R/'b2_1226/deliv',R/'b2_1226/deliv3',R/'b2_1226/pc_handover_1226_01', R/'b2_1226/pc_schedule_1228',R/'b2_1226/pc_b3_speed_handoff_1226_01'):
    pick(d)
print('No listed target read. Public names only.')
