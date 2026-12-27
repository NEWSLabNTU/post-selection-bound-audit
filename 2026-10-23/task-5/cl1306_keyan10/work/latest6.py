from context6 import *
from datetime import datetime as dt,timedelta as td,timezone
from statistics import mean
def tm(k,i):
 t=re.search(r'2026-\d\d-\d\dT\S+',row(k,i))[0]
 return dt.fromisoformat(t.replace('+0800','+08:00'))
def fmt(z):return z.astimezone(timezone(td(hours=8))).strftime('%m/%d %H:%M')
def val(k,i):return float(row(k,i).split(':')[-1])
A=[('target','model','seconds_per_unit','remaining','estimate_Taipei','observations','excludes')]
def add(name,why,rate,rest,start,ref,omit):
 A.append((name,why,'%.6f'%rate,rest,fmt(start+td(seconds=rate*rest)),ref,omit))
end=tm('SV24',13)
for k,i,n,a in [('SV11',19,2150,1225973),('SV24',12,50,35356)]:
 s=(end-tm(k,i)).total_seconds()
 for label,rate,left in [('windows',s/n,5858-2150),('actions',s/a,3150786-1225973)]:
    add('241 C',label+' last '+str(n)+' windows',rate,left,end,k+'#'+str(i)+' & SV24#13','readback, 1.5-3h review, release')
print("memory",int(row("SV24",7).split()[-1])-75288148215)
ts=[tm('SV31',n) for n in range(30,42)]
for b in (4,8):
 rate=mean((a-bb).total_seconds()for a,bb in zip(ts[-4:],ts[-4-b:-b]))/b
 add('118','4-lane vs '+str(b),rate,288-124,ts[-1],'SV31#26-41','seed check, release')
for n in (2,3):
 slack=int(row('SV31',20).split()[3])+int(row('SV31',21).split()[3])-45000000000-1024000000-2*n*5858*4095-646234890-250000000-3299254*5845*n
 print(n,slack)
for n,i in [(1,30),(4,21)]:
 s=(val('SV32',33)-val('SV32',i))/n
 add('142 07','epochs last '+str(n),s,41-9,tm('SV32',52)-td(seconds=val('SV32',50)-val('SV32',33)),'SV32#20-34,48-52','final packaging, verification')
for a in readtsv(identify('OB79'))[-4:]:
 t=list(a.values())
 A.append((t[0],t[3],t[1],t[2],fmt(dt.fromisoformat(t[4])),'SV14#15-21,75-80,101 SV16#4, SV28#8-10',t[5]))
tab("ETA_CURRENT.tsv",A)
for x in A[1:]:print(*x[:5])
