from c16 import *
from datetime import datetime,timedelta
import re
def pin(p,d):
    print(p.name,h(p),d)
    assert h(p)==d
    return t(p)
a=pin(dd/'n0_entry/records/cl1316_c05_02','a75d4d6d0e17d8e3e24c1f1150757d9af124a561f0b0d3950711f4c0ad149753')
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
for speed in [n/(stamp-start).total_seconds(),(n-2241298)/(stamp-dt('2026-12-17T18:30:15+08:00')).total_seconds()]:
    for target in (3299254,9897762):
        t1=stamp+td((target-n)/speed/3600)
        print('118 pure',target,speed,t1,'plus proxy relay ONLY, excludes readback etc',t1+td(14291/3600) if target==9897762 else None)
