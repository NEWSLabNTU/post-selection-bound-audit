"""Local arithmetic. Independent explicit scenario, no host calls."""
import hashlib,json,re
from pathlib import Path
from datetime import datetime,timedelta
d=Path(__file__).resolve().parent
q=d.parent/'cl1312_139'
def check(p,h):
    b=p.read_bytes()
    a=hashlib.sha256(b).hexdigest()
    print(p.name,a,'expected',h)
    if a!=h:raise ValueError('digest')
    return b.decode()
def read(tag):
    p=q/(tag+'_139.out')
    meta=json.loads(p.with_suffix('.json').read_bytes())
    print(tag,meta['start'],meta['end'],meta['rc'],'expected 0')
    assert meta['rc']==0
    s=check(p,meta['stdout'])
    check(q/'Csample.sh',meta['request'])
    def row(key):return next(t.split() for t in s.splitlines() if t.startswith(key+' '))
    c=row('C_COUNT')
    p=row('PROC certificate_produce')
    print(c,p,row('GPU0'),row('GPU_COMPUTE_PID_COUNT'),'expected stable, 4126006 parent 2496744')
    assert c[-1]=='True' and p[2]=='4126006' and p[4]=='2496744' and 'END_FLAGS []' in s
    return (datetime.fromisoformat(meta['end']),float(row('C_PID_ELAPSED_S')[1]),
            [int(v) for v in [c[1],c[2],c[3],row('TIME_NS')[1],p[5],p[6],p[7],p[8],p[10],p[11],
                              row('DISK nvme0n1p2')[11],row('DISK sda1')[11]]])
_,_,a=read('c1312006')
t,age,b=read('c1312008')
dt,w,n,ns,start,u,k,delay,r,wr,nv,home=[y-x for x,y in zip(a,b)]
assert start==0
print('count seconds',dt/1e9,'resource seconds',ns/1e9,'windows',w,'actions',n,'mean',n/w,
      'CPU s',(u+k)/100,'delay ticks',delay,'read write B',r,wr,'NVMe home busy s',nv/1000,home/1000)
N=3150786
for label,v in [('since start',b[2]/age),('aligned',n*1e9/dt),('recent 32',15361e9/1250968856399)]:
    end=t+timedelta(seconds=(N-b[2])/v)
    print(label,v,'07 C',end,'07 +2h',end+timedelta(hours=2),'08 close, same rate +2h per close, 0.25h handoff, 1.855h F, 0.5h F readback',
          end+timedelta(seconds=N/v,hours=4+.25+1.855+.5))
log=Path('cl131_post_seed2_tools/phase_b/ssh_log/9664_10.4.42.241')
m=json.loads((log/'meta.json').read_bytes())
check(d.parent/'cl1316_mt/status241.sh',m['request_sha256'])
s=check(log/'stdout.txt',m['stdout_sha256'])
print(m['start'],m['end'],m['rc'],'expected 0')
assert m['rc']==0
marks={int(i):(int(ts),int(n)) for i,ts,n in re.findall(r'^mark (\d+) (\d+) (\d+)$',s,re.M)}
last=max(marks)
ts,total=marks[last]
print('4033 expected 539756',marks[4033][1])
assert marks[4033][1]==539756
done=2202694-539756+total
print('06',last,done,'target 5858',N)
for i in [2980,last-200,last-50]:
    x,y=marks[i]
    v=(total-y)*1e9/(ts-x)
    end=datetime.fromtimestamp(ts/1e9,datetime.fromisoformat(m['end']).tzinfo)+timedelta(seconds=(N-done)/v)
    print('06 since',i,v,'C',end,'+2h conditional',end+timedelta(hours=2))

# CL1318: PC elapsed between accepted 241 samples. Keep both prior failures.
old=log.parent/'9659_10.4.42.241'
om=json.loads((old/'meta.json').read_bytes())
prior=check(old/'stdout.txt',om['stdout_sha256'])
oldlast,oldsum=map(int,re.findall(r'^mark (\d+) \d+ (\d+)$',prior,re.M)[-1])
seconds=(datetime.fromisoformat(m['end'])-datetime.fromisoformat(om['end'])).total_seconds()
print('241 sample delta',last-oldlast,total-oldsum,seconds,(total-oldsum)/seconds)
raw=(q/'c1312008_139.out').read_text()
assert 'C_RECENT_INTERVALS 32 ACTIONS_AFTER_BASE 15361 ELAPSED_NS 1250968856399' in raw
print('139 recent 32 expected and observed',15361,1250968856399)