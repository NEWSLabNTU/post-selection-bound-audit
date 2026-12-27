from guard_a02 import *
from datetime import datetime
import math
def local(h):
 return datetime.fromtimestamp(h/1e9).isoformat(timespec='seconds')
def ev(name):return get(event/(name+'.json'))
def audit():
 assert pins()==ev('permit')['bundle']
 g=get(P/'dense/grant_a02.json')
 issued=ev('issue');assert issued==ev('proposed') and issued['grant']==ident(g)
 v=ev('bind241');assert v==ev('bind118') and ident(v)==issued['prepared']
 assert v['authorization']==ident(g) and v['sessions']==g['sessions']
 assert g['pairs']==ev('permit')['pairs'] and len(set(g['pairs'].values()))==3
 for host in ('118','241'):
  assert g['facts'][host]==ident(ev('start'+host)) and g['sessions'][host]==ident(ev('stage'+host))
  assert ev('connected'+host)==dict(host=host,event=g['sessions'][host],go=ident(issued))
  assert ev('arm'+host)==dict(host=host,armed=g['sessions'][host],go=ident(issued))
 assert ev('binary-exits')==dict(outer=[0,0],direct=False,eof=True)
 l,r=ev('transfer118'),ev('transfer241')
 for s,x in zip(('118','241'),(l,r)):
  assert x['handoff']['pid']==ev('start'+s)['pid'] and x['leg']['eof'] is True
  assert x['leg']['event']==g['sessions'][s] and x['handoff']['plans']==v['plans']
 assert l['handoff']['headers']==r['handoff']['headers'] and l['exit']['rc']==0
 assert l['leg']['rx']==r['leg']['tx']==3105 and l['leg']['tx']==r['leg']['rx']==36372
 proof=dict(go=ident(issued),grant=ident(g),leg241=ident(r['leg']),leg118=ident(l['leg']),source_rc=0,
  source_exit=ident(l['exit']),argv=issued['argv'],headers=r['handoff']['headers'],codes=[0,0],eof=True,until=g['handoff_by'])
 detach=ev('detach241')
 assert detach['accept']==ident(proof) and detach['pid']==r['handoff']['pid']==ev('start241')['pid']
 assert detach['at']<g['handoff_by']*10**9
 print('HANDOFF',local(detach['at']),detach['pid'],local(g['expires_ns']))
 for name in 'stage start bind arm connected transfer detach cached timing exit'.split():
  name+='241'
  if not (event/(name+'.json')).exists():continue
  key=h(event/(name+'.sh'))
  seq=[int(z.name.split('_')[0]) for z in src.glob('*_10.4.42.241') if z.name.split('_')[0].isdigit() and int(z.name.split('_')[0])>=9718 and (z/'meta.json').exists() and json.loads(t(z/'meta.json')).get('request_sha256')==key]
  assert len(seq)==1,seq
  i=seq[0];m=json.loads(t(log(i,'meta.json')))
  assert m['rc']==0 and m['stdout_sha256']==h(log(i))
  assert b'E9_ADMIN '+wire(ev(name)) in log(i).read_bytes().splitlines()
  print(name,i)
  if name in ('cached241','timing241','exit241'):
   o=ev(name); print(o);assert name=='exit241' or o['event']==g['sessions']['241']
   if o.get('status') in ('unknown','failure'):return
   if name=='cached241':
    row=o['cache'];assert row['pid']==detach['pid']; I=round(row['init_seconds']*10**9)
    print('cache',local(row['at_ns']),I,row['peak_kib']/2**20)
   if name=='timing241':
    dt=o['decision'];assert dt['pid']==detach['pid'] and dt['peak_kib']>=row['peak_kib'] and dt['init_seconds']==row['init_seconds']
    G=round(dt['group_seconds']*10**9);q=(2*I+267*G+1999999999)//2000000000+7200
    assert q==dt['estimate_seconds'] and I>0 and G>0 and round(dt['first_seconds']*1e9)==I+G
    at=dt['at_ns'];remain=106*5*G//4+7200*10**9
    if dt['choice']=='full107':assert q<=172800 and at+remain<g['expires_ns']
    print('decision',local(at),dt['choice'],'peak GiB',dt['peak_kib']/2**20,'cost',q,'expiry',local(g['expires_ns']),'scenario',local(at+remain),'same pace',local(at+106*G))
if __name__=='__main__':audit()
