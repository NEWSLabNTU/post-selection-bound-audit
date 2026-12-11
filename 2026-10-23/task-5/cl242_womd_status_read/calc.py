import json,datetime as dt
tz=dt.timezone(dt.timedelta(hours=8));T=380100
J=lambda l:json.loads(l.split(' ',1)[1])
def eta(fn):return {J(l)['seed']:J(l) for l in open(fn,encoding='utf-8') if l.startswith('ETA_STATUS')}
def det(fn):return {J(l)['seed']:J(l) for l in open(fn,encoding='utf-8') if l.startswith('DETAIL')}
e1,e2,d1,d2=eta('read1.txt'),eta('read2.txt'),det('read1.txt'),det('read2.txt')
base={20261006:(1794826812.7034748,175640),20261007:(1794826812.7036417,182572)}
f=lambda t:dt.datetime.fromtimestamp(t,tz).strftime('%m-%d %H:%M')
for s in base:
  t0,g0=base[s]
  for tag,e in (('read1',e1[s]),('read2',e2[s])):
    v=(e['global_step']-g0)/(e['timestamp']-t0);rem=T-e['global_step']
    print(s,'long vs CL232 19:00 ->',tag,'dt %.1fs ds %d v %.4f rem %d eta %.2fh end %s'%(e['timestamp']-t0,e['global_step']-g0,v,rem,rem/v/3600,f(e['timestamp']+rem/v)))
  a,b=e1[s],e2[s];v=(b['global_step']-a['global_step'])/(b['timestamp']-a['timestamp']);rem=T-b['global_step']
  print(s,'short dt %.2fs ds %d v %.4f eta %.2fh end %s'%(b['timestamp']-a['timestamp'],b['global_step']-a['global_step'],v,rem/v/3600,f(b['timestamp']+rem/v)))
  ct=d2[s]['ckpt_times_tail'];print(s,'epoch dur',[(ct[i][0],int(ct[i][2]-ct[i-1][2]),f(ct[i][2])) for i in range(1,len(ct))])
