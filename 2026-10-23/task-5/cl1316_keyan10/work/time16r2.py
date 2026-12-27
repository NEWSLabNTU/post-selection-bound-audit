from c16 import *
from datetime import datetime,timedelta
import re
def pin(p,d):
    print(p.name,h(p),d)
    assert h(p)==d
    return t(p)
a=pin(dd/'n0_entry/records/cl1316_c05_01','330dcaaecf37f44ccbc65cc1c1c7802f63b200e111729b601c5f9788139df809')
rows=[tuple(map(int,k)) for k in re.findall(r'20261006\.[01]/windows w=(\d+) a=(\d+) disk0=(\d+) disk1=(\d+) other=0',a)]
assert len(rows)==2 and 'EXIT 0' in a
q0=json.loads(next(l for l in a.splitlines() if l.startswith('[{')))
free=[min(int(re.search(r'^'+x['device']+r'\s+(\d+)',a,re.M)[1]),x['available']) for x in q0]
w,n,*blocks=map(sum,zip(*rows))
print('118 06',w,n)
for i,(base,floor) in enumerate(((8948588544,30*10**9),(10347745280,15*10**9))):
    assert q0[i]['site_criterion'] and q0[i]['block']==4096 and blocks[i]%4096==0
    total=free[i]+blocks[i]
    print(i,free[i],blocks[i],'after06/07',total-base,total-2*base,'07/08 require',floor+2*base,floor+base,'margin',total-3*base-floor,'incl scratch',total-3*base-floor-512000000)
dt=datetime.fromisoformat
td=lambda h:timedelta(hours=h)
start=dt('2026-12-17T14:29:59+08:00')
stamp=dt(re.search(r'PC_END (\S+)',a)[1])
for speed in [n/(stamp-start).total_seconds(),(n-2164721)/(stamp-dt('2026-12-17T18:21:27+08:00')).total_seconds()]:
    for target in (3299254,9897762):
        t1=stamp+td((target-n)/speed/3600)
        print('118 pure',target,speed,t1,'plus proxy relay ONLY, excludes readback etc',t1+td(14291/3600) if target==9897762 else None)
s=pin(T/'cl1316_wf_main/records/site.txt','01f7e8b894517ecfd835ea60a73986e62e3d78c17f5b043c10844d229e2c2388')
available=int(re.search(r'MemAvailable:\s+(\d+) kB',s)[1])*1024
print('241 observed',available,'less HP & WF strict residual',available-74987715475-7144328420-1,'if combo buffers retained',available-74987715475-7144328420-42229316-1)
print('O 3 memfd bytes with counts',3*(148468*30*2*8+5858*4),'excl common; PCG',20000*5858*8,'action planes+u1',3150786*25)
path=T/'cl829_mtr_formal_training_entry/exec/cl1316_mt/records/interval.txt'
s=pin(path,'1e6d169139c295c42a51a244f5d5a06047f8f92e169fc79d27a1e612c019f3f3')
pin(D/'mt/compare.py','d4e258cafecd4eca33ddc0d07438cebb11f20a75b4da295060d3d9e2bc9672a0')
sys.path.insert(0,str(D/'mt'))
from compare import compare,N
assert '678956' in s and '2204773' in s
stamp=dt('2026-12-17T18:27:54+08:00')
ready=dt(re.search(r'06 since 2980 .*conditional (\S+ \S+)',s)[1])
assert ready.utcoffset()==td(8) and ready.hour==11
print('241 nominal',ready,'O only',ready+td(.182))
for hp in (30.38,30.48,56.88):
    finish=ready+td(hp+.182)
    print('O+HP',hp,finish,'plus training prediction only',finish+td(.94))
for label in ('since start','aligned','prior 200 stress'):
    v=float(re.search(label+r' (\S+) 07 C',s)[1])
    for retain in (.45,.6):
        a,b=compare((N-678956)/v/3600,1.855,N/v/3600,2,.5,2,.25,*([retain]*4))
        base=max(0,(ready-stamp).total_seconds()/3600+.182+56.88+.94)
        print(label,v,retain,'serial',stamp+td(max(a)),'parallel',stamp+td(max(b)),'gain h',max(base,*a)-max(base,*b))
print('No real slot, startup, H, extra interference, training pairing, approvals, reader time or label access inferred.')
