from c12 import *
from datetime import datetime,timezone,timedelta
tz=timezone(timedelta(hours=8))
def stamp(x):return datetime.fromtimestamp(x,tz).isoformat(timespec='seconds')
def sshcheck(n,host,script):
 d=ssh/f'{n}_10.4.42.{host}'
 m=j(d/'meta.json')
 assert m['rc']==0 and m['n']==n and m['host']==f'10.4.42.{host}'
 assert m['request_sha256']==h(script) and t(d/'request.txt')==t(script)
 assert all(m[k+'_sha256']==h(d/(k+'.txt')) for k in ('stdout','stderr'))
 return t(d/'stdout.txt')
def progress(n):
 z=sshcheck(n,241,W/'check241b.sh')
 print('PC log',n,'241',z.splitlines()[0])
 ms={int(i):(int(ts)*1e-9,int(a)) for i,ts,a in re.findall('MARK (\\d+) (\\d+) (\\d+)',z)}
 end=max(ms)
 assert list(ms)==list(range(2979,end+1))
 count=lambda k:1662938+sum(ms[i][1] for i in range(2979,k+1))
 prints=re.findall('C_PROGRESS (\\d+) 5858 (\\d+) 3150786 new (\\d+)',z)
 assert all(int(a)==count(int(i)-1) and int(b)==int(i)-2979 for i,a,b in prints if int(i)>2979)
 assert count(2995)==1674294
 print('last progress record',prints[-1], 'committed',end+1,'of',5858,'actions',count(end),'of',3150786,'percent',100*count(end)/3150786,'last',stamp(ms[end][0]))
 def report(name,nm,sec):
  speed=nm/sec
  dt=ms[end][0]+(3150786-count(end))/speed
  print(name,nm,round(sec,3),round(speed,5),'ETA compute',stamp(dt),'plus 1.5-3 hours human review and original readback')
 for k in sorted(set([2979,2995,max(end-10,2979)])):
  if k<end:report(f'since zero-based {k}',count(end)-count(k),ms[end][0]-ms[k][0])
 report('original approximate',1662938,1662938/23.98)
 report('active cumulative proxy excluding first replay until first new',1662938+count(end)-count(2979),1662938/23.98+ms[end][0]-ms[2979][0])
 print('no actions counted before new job towards recent speed, no realtime guarantee')
