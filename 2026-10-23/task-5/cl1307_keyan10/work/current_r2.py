from context7 import *
from datetime import datetime as dt,timedelta as td,timezone
from statistics import mean
tz=timezone(td(hours=8))
def tm(k,i):return dt.fromisoformat(re.search(r'2026-\d\d-\d\dT\S+',row(k,i))[0].replace('+0800','+08:00')).astimezone(tz)
def val(i):return float(row('ZS01',i).split(':')[-1])
a=[('target','proxy','seconds_per_unit','remaining','ETA_Taipei','basis','extra')]
def add(*v):
 a.append(v);print(v[0],v[1],v[4])
end=tm("ZT00",19)
for k,i,done in [('SV11',19,0),('ZT00',13,1249844)]:
 sec=(end-tm(k,i)).total_seconds()/(1399226-done)
 add('241 MTR06 C','actions cumulative' if not done else 'last 300 windows',round(sec,6),3150786-1399226,(end+td(seconds=sec*(3150786-1399226))).isoformat(timespec='minutes'),k+' L'+str(i)+' + ZT00 L19','readback + 1.5-3h review + release')
ts=[tm('ZS00',n)for n in range(25,37)]
for b in (4,8):
 rate=mean((x-y).total_seconds()for x,y in zip(ts[-4:],ts[-4-b:-b]))/b
 add('118 subset','rolling '+str(b),rate,156,(ts[-1]+td(seconds=156*rate)).isoformat(timespec='minutes'),'ZS00 L21–36','totals + exits + space')
for b,i in [(1,31),(4,22)]:
 dur=(val(34)-val(i))/b
 add('142 MTR nuPlan07','last '+str(b),round(dur,4),31,(tm('ZS01',53)+td(seconds=31*dur-val(51)+val(34))).isoformat(timespec='minutes'),'ZS01 L22–53','terminal')

for name,remain,i,j in [('N1',94,14,15),('N2',31,22,23)]:
 e=tm('ZS12',j)+td(seconds=204)
 rate1=float(re.search(r'minutes ([0-9.]+)',row('ZS12',j))[1])*60
 rate2=mean([rate1,float(re.search(r'minutes ([0-9.]+)',row('ZS12',i))[1])*60])
 for b,rate in enumerate((rate1,rate2),1):
  add('243 '+name,'last '+str(b),rate,remain,(e+td(seconds=remain*rate)).isoformat(timespec='minutes'),'ZS12 L%d-%d; clock +204s using ZS14'%(i,j),'excludes extra readback, gaps and any contention changes')
tab('ETA_CL1307_r2.tsv',a)
