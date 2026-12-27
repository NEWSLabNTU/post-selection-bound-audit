from context7 import *
from datetime import datetime as dt,timedelta as td,timezone
from statistics import mean
tz=timezone(td(hours=8))
def tm(k,i):return dt.fromisoformat(re.search(r'2026-\d\d-\d\dT\S+',row(k,i))[0].replace('+0800','+08:00')).astimezone(tz)
def val(i):return float(row('ZV01',i).split(':')[-1])
a=[('target','proxy','seconds_per_unit','remaining','ETA_Taipei','basis','extra')]
def add(*v):
 a.append(v);print(v[0],v[1],v[4])
end=tm("ZV08",19)
for k,i,done in [('SV11',19,0),('ZV08',13,1164309)]:
 sec=(end-tm(k,i)).total_seconds()/(1320577-done)
 add('241 MTR06 C','actions cumulative' if not done else 'last 300 windows',round(sec,6),3150786-1320577,(end+td(seconds=sec*(3150786-1320577))).isoformat(timespec='minutes'),k+' L'+str(i)+' + ZV08 L19','readback + 1.5-3h review + release')
ts=[tm('ZV00',n)for n in range(25,37)]
for b in (4,8):
 rate=mean((x-y).total_seconds()for x,y in zip(ts[-4:],ts[-4-b:-b]))/b
 add('118 subset','rolling '+str(b),rate,160,(ts[-1]+td(seconds=160*rate)).isoformat(timespec='minutes'),'ZV00 L21–36','totals + exits + space')
for b,i in [(1,31),(4,22)]:
 dur=(val(34)-val(i))/b
 add('142 MTR nuPlan07','last '+str(b),round(dur,4),31,(tm('ZV01',53)+td(seconds=31*dur-val(51)+val(34))).isoformat(timespec='minutes'),'ZV01 L22–53','terminal')
for x in readtsv(identify('OB79'))[-4:]:
 t=list(x.values());add(t[0],t[3],t[1],t[2],t[4],'OB79 previous clock offset; ZV12 L7–9,16,29',t[5])
tab('ETA_CURRENT.tsv',a)
s=[('source','vol0','vol1','copies','slack_B','stage')]
for k in ('ZX10','ZV00'):
 free=[int(l.split()[3])for l in doc(k) if l.startswith('/dev/') and l.strip().split()[-1] in ['/','/mnt/renegade']]
 assert len(free)==2
 for n in (2,3):
  slack=sum(free)-45000000000-1024000000-896234890-2*n*5858*4095-3299254*n*5845
  s.append((k,*free,n,slack,'aggregate planning, not allocation'));print(s[-1][:5])
tab('dense/SPACE.tsv',s)
