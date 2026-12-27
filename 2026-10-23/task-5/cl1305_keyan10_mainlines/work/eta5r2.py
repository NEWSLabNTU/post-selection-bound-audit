from context5 import *
from datetime import datetime as DT,timedelta as TD,timezone
from statistics import mean
tz=timezone(TD(hours=8))
def tm(x):return DT.fromisoformat(x.replace('+0800','+08:00')).astimezone(tz)
q=[('role','source','last_point','progress','period','speed','compute_finish','unit_no_acceptance')]
def add(role,key,t,pt,method,rate,dt,unit):
    q.append((role,key,t.isoformat(timespec='seconds'),pt,method,round(rate,6),(t+TD(seconds=dt)).isoformat(timespec='seconds'),unit))
start=tm(next(l.split()[1] for l in doc('YS15') if ':ENTER_C ' in l));rows={}
for line in doc('YS15')+doc('YS30')+doc('YS33'):
    if ':C_PROGRESS ' not in line:continue
    z=line.split('C_PROGRESS ')[1].split();rows[int(z[0])]=(tm(z[-1]),int(z[2]))
n=max(rows);t,c=rows[n]
for s,a,b in [('cumulative',start,0),('last50',*rows[n-50])]:
    rate=(c-b)/(t-a).total_seconds()
    add('MTR 06 C','YS15 YS30 YS33',t,str(n)+'/'+str(c),s,rate,(3150786-c)/rate,'actions/sec')
for job in ('N1','N2'):
    lines2=doc('YS18')
    durations=[float(v.split('minutes ')[1].split()[0]) for v in lines2 if ' SHARD_RC '+job+'_' in v]
    l=next(v for v in lines2 if ' SHARD_START '+job+'_' in v)
    t=tm(l.split(':',1)[1].split()[0])+(tm(json.loads(identify('YS20').read_text())['start'])-tm(lines2[0]))
    done=int(l.split('_s')[1][:2])
    for count in (6,4,1):
        u=mean(durations[-count:]);add(job+' s06','YS18 YS20',t,done,'last '+str(count),u,60*u*(48-done),'minutes/shard; PC offset')
times=[tm(row('YS21',i).split(':',1)[1].split()[0])for i in range(23,35)]
for lag in (4,8):
    cost=mean((b-a).total_seconds()*4/lag for a,b in zip(times[-4-lag:-lag],times[-4:]))
    add('Dense 118 subset','YS21',times[-1],68,'last '+str(lag),cost/60,cost*55,'minutes/four')
a=[float(row('YS22',j).split(':')[1])for j in range(21,37,3)]
now=tm(row('YS22',2));spent=float(row('YS22',39).split(':')[1])-a[-1]
for k in (1,4):
    pace=(a[-1]-a[-1-k])/k;add('MTR 07','YS22',now,'6/8178','last '+str(k),pace,35*pace-spent,'seconds/epoch')
tab('site/ETA_r2.tsv',q)
for r in q[1:]:print(r[0],r[4:7])
