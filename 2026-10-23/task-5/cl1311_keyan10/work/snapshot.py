from c11 import *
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
if __name__=='__main__':
 progress(int(sys.argv[1]))
 for host in (118,133,139,142):
  s=t(W/('obs%d'%host+('c' if host in (118,142) else 'b')+'.txt'))
  assert s.strip().endswith('status 0') and h(W/('check%d'%host+('c' if host in (118,142) else 'b')+'.sh')) in s
 sshcheck(9604,243,W/'check243b.sh');sshcheck(9606,241,W/'limits241.sh')
 z=t(W/'obs118c.txt')
 times=[datetime.fromisoformat(q) for q in re.findall(r'(?m)^\d+:(\S+) SHARD_RC .*? rc=0 ',z)]
 for gap in (4,8):
  pace=(times[-1]-times[-gap-1])/gap
  print('118',gap,pace,(times[-1]+104*pace).isoformat())
 print('139 bytes per arm',3150786*17113+5858*60)
 print('139 main array static miss (2 arms)',2*(3150786*17113+5858*60)-66464550912)
 print('WF-T actual clock / proxy',28139.69145/3600/1.39,'eligible per second',36854/28139.69145)

 sshcheck(9611,243,T/'cl1309_keyan10/work/check243.sh')
 tails=[float(x) for x in re.findall(r'"end_s":([0-9.]+)',t(W/'obs142c.txt'))]
 for periods in [4,1]:
  est=29*(tails[4]-tails[4-periods])/periods-(tails[-1]-tails[4])
  print('142',periods,datetime.fromisoformat(t(W/'obs142c.txt').strip().splitlines()[-1].split()[0])+timedelta(seconds=est))
