import json,datetime as dt
tz=dt.timezone(dt.timedelta(hours=8))
J=lambda l:json.loads(l.split(' ',1)[1])
r1=open('read1.txt',encoding='utf-8').read().splitlines();r2=open('read2.txt',encoding='utf-8').read().splitlines()
eta1={J(l)['seed']:J(l) for l in r1 if l.startswith('ETA_STATUS')}
eta2={J(l)['seed']:J(l) for l in r2 if l.startswith('ETA_STATUS')}
det={J(l)['seed']:J(l) for l in r2 if l.startswith('DETAIL2')}
T=380100
t1336=dt.datetime(2026,11,16,13,36,tzinfo=tz).timestamp(); t1136=t1336-7200
launch={20261006:1794740343.6674135,20261007:1794740646.309177}
def f(ts):return dt.datetime.fromtimestamp(ts,tz).strftime('%m-%d %H:%M')
for s in (20261006,20261007):
  a,b=eta1[s],eta2[s];dtm=b['timestamp']-a['timestamp'];ds=b['global_step']-a['global_step'];v=ds/dtm
  rem=T-b['global_step']
  print(s,'interval %.2fs %d steps %.4f step/s rem %d eta %.2fh end %s'%(dtm,ds,v,rem,rem/v/3600,f(b['timestamp']+rem/v)))
  vo=b['global_step']/(b['timestamp']-launch[s]);print('  launch avg %.4f eta %.2fh end %s'%(vo,rem/vo/3600,f(b['timestamp']+rem/vo)))
  ck=[(launch[s],0)]+[(t,g) for e,g,t in det[s]['ckpt_times']]+[(b['timestamp'],b['global_step'])]
  def step_at(t):
    for (t0,g0),(t1,g1) in zip(ck,ck[1:]):
      if t0<=t<=t1:return g0+(g1-g0)*(t-t0)/(t1-t0)
  sa,sb=step_at(t1136),step_at(t1336);sc=b['global_step']
  va=(sb-sa)/7200; vb=(sc-sb)/(b['timestamp']-t1336)
  print('  ckpt-interp step@11:36 %d step@13:36 %d  v1 %.4f  v2 %.4f  eta@v2 %.2fh end %s'%(sa,sb,va,vb,rem/vb/3600,f(b['timestamp']+rem/vb)))
  prev=launch[s];rows=[]
  for e,g,t in det[s]['ckpt_times']:rows.append((e,int(t-prev),f(t)));prev=t
  print('  epochs', rows[:3], rows[-14:])
