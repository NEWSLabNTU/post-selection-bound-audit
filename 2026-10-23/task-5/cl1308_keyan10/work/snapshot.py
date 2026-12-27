from datetime import datetime as dt,timedelta as td,timezone
from statistics import mean
import json, math
tz=timezone(td(hours=8))
def tm(k,i):return dt.fromisoformat(re.search(r'2026-\d\d-\d\dT\S+',row(k,i))[0].replace('+0800','+08:00')).astimezone(tz)
def val(i):return float(row('XS01',i).split(':')[-1])
a=[('target','proxy','seconds_per_unit','remaining','ETA_Taipei','basis','extra')]
def add(*v):
 a.append(v);print(v[0],v[1],v[4])
for i in range(4):
 k='XS0'+str(i)
 assert doc(k)[-1].endswith(' status 0') and sha(identify('XS0'+str(i+4)))==row(k,1).split()[-1]
for k,req,meta in [('XS08','XS09','XS10'),('XS12','XS13','XS14')]:
 m=json.loads(identify(meta).read_bytes())
 import hashlib
 assert m['rc']==0 and sha(identify(k))==m['stdout_sha256']
 cmd=identify(req).read_text('utf8')
 assert cmd==(W/('check'+m['host'].split('.')[-1]+'.sh')).read_text('utf8')
 assert hashlib.sha256(cmd.encode()).hexdigest()==m['request_sha256']
end=tm("XS08",19)
count=int(row('XS08',19).split()[3]);print('MTR C',count,count/3150786*100)
for k,i,done in [('SV11',19,0),('XS08',13,int(row('XS08',13).split()[3]))]:
 sec=(end-tm(k,i)).total_seconds()/(count-done)
 add('241 MTR06 C','actions cumulative' if not done else 'last 300 windows',round(sec,6),3150786-count,(end+td(seconds=sec*(3150786-count))).isoformat(timespec='minutes'),k+' L'+str(i)+' + XS08 L19','readback + 1.5-3h review + release')
ts=[tm('XS00',n)for n in range(25,37)]
remaining=288-sum(int(row('XS00',i).split()[0])for i in (21,22))
for b in (4,8):
 rate=mean((x-y).total_seconds()for x,y in zip(ts[-4:],ts[-4-b:-b]))/b
 add('118 subset','rolling '+str(b),rate,remaining,(ts[-1]+td(seconds=remaining*rate)).isoformat(timespec='minutes'),'XS00 L21–36','totals + exits + space')
for b,i in [(1,31),(4,22)]:
 dur=(val(34)-val(i))/b
 add('142 MTR nuPlan07','last '+str(b),round(dur,4),31,(tm('XS01',53)+td(seconds=31*dur-val(51)+val(34))).isoformat(timespec='minutes'),'XS01 L22–53','terminal')
delta=dt.fromisoformat(json.loads(identify('XS14').read_bytes())['start'])-tm('XS12',1)
for name,remain,i,j in [('N1',93,14,15),('N2',30,22,23)]:
 e=tm('XS12',j)+delta
 rate1=float(re.search(r'minutes ([0-9.]+)',row('XS12',j))[1])*60
 rate2=mean([rate1,float(re.search(r'minutes ([0-9.]+)',row('XS12',i))[1])*60])
 for b,rate in enumerate((rate1,rate2),1):
  add('243 '+name,'last '+str(b),rate,remain,(e+td(seconds=remain*rate)).isoformat(timespec='minutes'),'XS12 L%d-%d; clock +%ds using XS14'%(i,j,delta.total_seconds()),'excludes extra readback, gaps and any contention changes')
def part(i):
 s=row('XS12',i);assert 'rc=0 CHECK_ZERO ' in s
 # The status script truncates the negatives section. Use only complete fields through gate.
 prefix,sep,unused=s.split('CHECK_ZERO ')[1].partition(', "negatives":')
 assert sep
 x=json.loads(prefix+'}');assert not any(x[k] for k in ['keys_failed','identity_failed','values_failed'])
 if i==25:assert x['gate']==json.loads(row('XS12',28).split('_a1 ')[1])
 return x
n1,n2=map(part,(17,25))
assert ('_s02_'in n1['run'] and '_s17_'in n2['run'])
for x in [n1,n2]:print(x['product'],x['windows'],x['rows'],x['gate'])
print('N2',1943+n2['windows'],1112744+n2['rows'])
s=[('source','vol0','vol1','copies','slack_B','stage')]
for k in ('XP00','XS00'):
 free=[int(row(k,i).split()[3])for i in (15,16)]
 for n in [2,3]:
  slack=sum(free)-45000000000-1024000000-896234890-2*n*5858*4095-3299254*n*5845
  s.append((k,*free,n,slack,'planning only. Re-evaluate actual B2 occupancy, quota, per-volume scratch and whole windows at release.'))
  print(k,n,slack)
tab('ETA_CL1308.tsv',a)
tab('dense/SPACE.tsv',s)
