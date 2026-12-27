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
doc=pair(A/'DISPATCH_DENSE_DONOR_OWNER_ONCE_20261226_r2.md','65937b8854798065cdb986002395a707dc227bd2370d8e7c83148db8485f3cd0','334e721a6d514de786cecf6c87a5a94135427b21f223cd63e6d7f8f6474d3f57')

import os, sys, stat, json, datetime
from collections import Counter
print(datetime.datetime.now().astimezone().isoformat())
counts=Counter()
paths={}
pins={}
for line in doc[45:73]:
    k,typ,path,*rest=line.split(' | ')
    ck(k+' root',path.startswith('T5\\'),True)
    p=T/path[3:]
    paths[k]=p
    counts[typ]+=1
    if typ=='line':
        ck(k+' designated',p==D.parent/'look_item4_03_done.txt' and (k,rest[0]) in [('C71','569'),('C72','572')],True)
        with p.open('rb') as f:
            for _ in range(int(rest[0])):raw=f.readline()
        wanted=json.loads(rest[1].split('contains ',1)[1])
        ck(k+' admin field',wanted if wanted.encode() in raw else None,wanted)
    else:
        ck(k+' regular',stat.S_ISREG(p.lstat().st_mode),True)
        pins[k]=rest[0]
        ck(k+' '+p.name,hashlib.sha256(p.read_bytes()).hexdigest(),rest[0])
ck('scope',dict(counts),dict(sha=20,exec=6,line=2))
ck('exec set',sorted(row.split(' | ')[0] for row in doc if ' | exec | ' in row),['C17','C34','C35','C36','C37','C39'])
ck('current authority',paths['C19'].read_text(encoding='utf-8-sig').splitlines()[8],pins['C02'])
for key,receipt in (('C02','C04'),('C40','C41'),('C45','C46')):
    x=paths[receipt].read_text(encoding='utf-8-sig').splitlines()
    ck(receipt+' tail',x[-1],'RESULT: PASS')
    ck(receipt+' draft',x[1],'draft sha256 after fill: '+pins[key])
report=pair(D/'REPORT_DONOR_OWNER_PC_20261226.md','9ad8cd04d1ad52e622a79a61529d7ab52a913a25ea189674b21d899770b1bd68','b86cbcfaead0d56e6bf31b5550fb04c1dd36d1c0d07a31292285a75bf3c851f5')
want='pwsh.exe -NoProfile -NonInteractive -File '+paths['C35'].relative_to(T).as_posix()+' -Mode Once -ReviewedSha '+pins['C35']
ck('reviewed CLI', [s.split('  #')[0] for s in report if s.startswith('pwsh.exe ')],[want])
for k in ('C42','C43','C47','C48'):
    rows=paths[k].read_text(encoding='utf-8-sig').splitlines()
    ck(k+' exit',rows[-1],'exit observed 0 expected 0')
    ck(k+' PASS',sum(ln.startswith('PASS ') for ln in rows),1)
for rel in ('request.sh','records/attempt_r2.txt','records/received_r2.json'):
    ck(rel+' occupied',os.path.lexists(D/rel),False)
sys.path.insert(0,str(D))
from transfer_zero import local_console
ck('current account',os.environ.get('USERNAME')=='12254',True)
ck('active local interactive desktop',local_console(),True)
print('PC only. Handoff, absence of withdrawal and exclusion per current coordinator message and local custodian. No viewer launched.')
