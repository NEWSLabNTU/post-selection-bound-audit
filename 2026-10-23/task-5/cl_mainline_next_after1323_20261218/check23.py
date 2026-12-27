from pathlib import Path
from datetime import datetime,timedelta,timezone
from math import fsum
import json,csv,hashlib,re
here=Path(__file__).resolve().parent
T=here.parent
zone=timezone(timedelta(hours=8))
def line(path):return path.read_text(encoding='utf-8-sig').splitlines()
def fmt(t):return t.astimezone(zone).isoformat(timespec="seconds")
print('Descriptive audit from already accepted aggregates, units mm. D = loss(N6)-loss(S). r = min(loss(C),loss(N6))-loss(S). Positive/negative parts before member averaging, all cases in denominator.')
data=list(csv.DictReader(line(T/'cl1323_keyan10/AUTOBOT_WOMD.tsv'),delimiter='\t'))
rc=json.loads((T/'cl1323_arm241/RECEIPT_9679.json').read_bytes())
assert rc['administrative']['exit']['status']=='complete' and rc['administrative']['exit']['exit_code']==0
assert [x['member'] for x in data]==['20261006','20261007','20261008','mean']
print('member W2 net_improve net_avoid E[D+] E[D-] E[abs(D)] E[r+]=p E[r-]=p-R R')
vals=[]
for i,v in enumerate(data):
    row=[float(v[k]) for k in list(data[0])[3:]]
    assert rc['W2_side_mm'][i][3:]+rc['gain_appendix_mm'][i][3:]==row
    d,a,b,hs,hn,p,q,c1,c2,R=row
    assert max(map(abs,(a+b-d,hn-hs-b,p-a-c1,q-b-c2,R-d+hn,R-a+hs)))<1e-12
    vals.append(row)
    print(v['member'],*(f'{x:.9f}' for x in [d,a,b,p+q,c1+c2,p+q+c1+c2,p,p-R,R]))
assert max(abs(fsum(x[:3])/3-x[-1]) for x in zip(*vals))<1e-12
print('Identities: D+ = a+ + b+, D- = a- + b-, with a=X+ minus Y+, b=Y- minus X-, X=loss(C)-loss(S), Y=loss(C)-loss(N6). r=X-max(Y,0), r+ = a+. Report point summaries only.')
print('Times below are Asia/Taipei. Pure calculation from observed segments, no guarantee of resource release.')
points=[]
for line0 in line(here/'OBS_241.txt'):
    if line0.startswith('C_PROGRESS '):
        tok=line0.split()
        points.append((int(tok[1]),int(tok[3]),datetime.fromisoformat(tok[-1])))
assert points[-1][:2]==(4850,2614230)
for i in (0,-2):
    w,n,t=points[i]
    w1,n1,t1=points[-1]
    speed=(n1-n)/(t1-t).total_seconds()
    done=t1+timedelta(seconds=(3150786-n1)/speed)
    slot=done+timedelta(hours=2)
    print('241 06',w,w1,n,n1,fmt(t),fmt(t1),'actions/s',round(speed,4),'compute',fmt(done),'hypothetical +2h',fmt(slot))
    print('  If GPU free, O first (11 min) then HP07 (30.38/30.48/56.88 h), no other overhead:',*[fmt(slot+timedelta(minutes=11,hours=h)) for h in (30.38,30.48,56.88)])
pre=T/'cl829_mtr_formal_training_entry/exec/cl1312_139/c1312012_139.out'
k=next(z.split() for z in line(pre) if z.startswith('C_COUNT '))
q=next(z.split() for z in line(here/'OBS_139.txt') if z.startswith('C_COUNT '))
t0=datetime.fromtimestamp(int(k[1])/1e9,zone)
t1=datetime.fromisoformat(line(here/'OBS_139.txt')[4])
speed=(int(q[2])-int(k[3]))/(t1-t0).total_seconds()
done=t1+timedelta(seconds=(3150786-int(q[2]))/speed)
print('139 07, host clock at both ends',fmt(t0),fmt(t1),k[3],q[2],'actions/s',round(speed,4),'compute',fmt(done),'08 close scenario: same speed + 6.605 h total other work',fmt(done+timedelta(seconds=3150786/speed,hours=6.605)))
print('B3 size 3 x 9676711982 B =',3*9676711982,'B. Time proxy 14291 s =',timedelta(seconds=14291),'after effective transfer start, plus acceptance.')
print('Only 08 completion in controller, not a B3 claim:',[z for z in line(here/'OBS_118.txt') if 'accepted08' in z])

