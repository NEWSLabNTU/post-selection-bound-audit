from context4 import *
from datetime import datetime as DT,timedelta as TD,timezone
tz=timezone(TD(hours=8))
def tm(x):return DT.fromisoformat(x.replace('+0800','+08:00')).astimezone(tz)
def date_of(x):return x.strftime('%m-%d %H:%M:%S')
def calc(k,name):
    lines=[('line','probe','raw_stop_or_base','counter','reference','rate_or_minutes','estimated_end_Taipei','scope')]
    def add(n,t,point,x,b,s,v,kind):lines.append((n,t,date_of(point),x,b,round(s,6),date_of(v),kind))
    start=tm(next(l.split()[1] for l in doc(k) if ':ENTER_C ' in l))
    rows={}
    for l in doc(k):
        if 'C_PROGRESS ' in l:
            z=l.split('C_PROGRESS ')[1].split()
            rows[int(z[0])]=(tm(z[-1]),int(z[2]))
    n=max(rows)
    t,c=rows[n]
    for label,tt,q,ref in [('first500',rows[500][0],rows[500][1],start),('cumulative',t,c,start),('last50',t,c-rows[n-50][1],rows[n-50][0])]:
        rate=q/(tt-ref).total_seconds();end=t+TD(seconds=(3150786-c)/rate)
        add('MTR C',k,t,f'{n}/{c}',label,rate,end,'actions/s; before readback and release')
    for p,lo,hi in [('N1',14,19),('N2',24,29)]:
        durations=[float(row('SS29',i).split('minutes ')[1].split()[0])for i in range(lo,hi+1)]
        line=row('SS29',hi+1)
        st=tm(line.split(':',1)[1].split()[0])+(tm(json.loads(identify('SS36').read_text())['start'])-tm(row('SS34',1)))
        finished=int(line.split('_s')[1][:2])
        for cnt in [6,4,1]:
            cost=statistics.mean(durations[-cnt:])
            add('NDP '+p,'SS29 SS34 SS36',st,finished,'last '+str(cnt),cost,st+TD(minutes=cost*(48-finished)),'minutes/shard; host offset corrected; no total')
    times=[tm(row('SS32',i).split(':',1)[1].split()[0])for i in range(23,35)]
    for lag in [4,8]:
        avg=statistics.mean([(b-a).total_seconds()/60/(lag/4) for a,b in zip(times[-4-lag:-lag],times[-4:])])
        add('Dense subset','SS32',times[-1],60,'4 lanes, lag '+str(lag),avg,times[-1]+TD(minutes=avg*57),'min/four; remaining 228; before seed readbacks')
    starts=[float(row('SS27',i).split(':')[1])for i in range(17,33,3)]
    now=tm(row('SS27',2))
    spent=float(row('SS27',35).split(':')[1])-starts[-1]
    for a in (1,4):
        pace=(starts[-1]-starts[-1-a])/a
        add('MTR nuPlan 07','SS27',now,'6/3012','last '+str(a),pace,now+TD(seconds=35*pace-spent),'s/epoch, natural finish; no interruption')
    tab(name,lines)
    for r in lines[1:]:print(r[0],r[3],r[4],r[5],r[6])
if __name__=='__main__':calc(sys.argv[1],sys.argv[2])
