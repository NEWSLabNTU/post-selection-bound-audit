from guard_e9 import *
from datetime import datetime
import math
def local(h):
 return datetime.fromtimestamp(h/1e9).isoformat(timespec='seconds')
def ev(name):return get(event/(name+'.json'))
def audit():
 assert pins()==ev('permit')['bundle']
 g=get(P/'dense/grant_e9.json')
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
 assert detach['accept']==ident(proof) and detach['pid']==r['handoff']['pid']==504880
 assert detach['at']<g['handoff_by']*10**9
 for i in range(9707,9714):
  m=json.loads(t(log(i,'meta.json')))
  assert m['rc']==0 and m['stdout_sha256']==h(log(i))
  name=['stage','start','bind','arm','connected','transfer','detach'][i-9707]+'241'
  assert m['request_sha256']==h(event/(name+'.sh'))
  assert b'E9_ADMIN '+wire(ev(name)) in log(i).read_bytes().splitlines()
 print('GO matched, receipt times Taipei',local(detach['at']),'endpoints 0/0, EOF, non-direct, accepted, PID',detach['pid'])
 if (event/'timing241.json').exists():
  o=ev('timing241');assert o['event']==g['sessions']['241']
  if o['decision']=='unknown':print(o);return
  dt=o['decision'];first=dt['first_seconds'];cost=math.ceil(133.5*first)+7200
  assert cost==dt['estimate_seconds'] and dt['pid']==504880 and first>0
  if dt['choice']=='full107':assert cost<=172800 and dt['at_ns']+math.ceil((132.5*first+7200)*1e9)<g['expires_ns']
  print('FIRST',first,'QUOTE',cost,'decision',dt['choice'],'at',local(dt['at_ns']),'markers',o['group_markers'],'fault',o['fault'],'outer',o['outer'])
  print('estimate then',local(dt['at_ns']+int((cost-first)*1e9)),'expiry',local(g['expires_ns']))
if __name__=='__main__':audit()
