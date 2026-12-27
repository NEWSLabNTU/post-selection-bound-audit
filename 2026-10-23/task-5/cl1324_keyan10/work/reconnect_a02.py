"""PC-only reconciliation of two administrative observations. No remote entry."""
from events_a02_r2 import *
from decimal import Decimal
from zoneinfo import ZoneInfo
def ns(v):
 x=Decimal(str(v))*10**9
 assert x==int(x)
 return int(x)
def load_admin(n,script):
 meta=json.loads(t(log(n,'meta.json')))
 assert meta['n']==n and meta['rc']==0 and meta['host']=='10.4.42.241'
 assert h(d/script)==meta['request_sha256']
 assert meta['stdout_sha256']==h(log(n)) and meta['stderr_sha256']==h(log(n,'stderr.txt'))
 assert not log(n,'stderr.txt').read_bytes()
 return json.loads(log(n).read_bytes())
def reconcile():
 audit()
 assert h(P/'dense/grant_a02.json')=='bcab549e2c1bd982922a8c476040ed7cdcccee91bf0f02262203b42cdd84c69c'
 assert h(log(9726,'request.txt'))=='66f78bd6822519e11076924dd3529560ffe0a24ac3158d39c548c6ea00fd3892'
 assert t(log(9726,'request.txt'))==t(event/'timing241.sh')
 initial=load_admin(9727,'a02_reconcile241.sh')
 terminal=load_admin(9728,'a02_final241.sh')
 assert h(log(9727))=='c3b4d02d9469c1962e1cfa13564e4cab734224b55c1b051f6757834039e18313'
 for item in (initial,terminal):
  assert item['host']=='newslab-server-241' and item['pid']==ev('start241')['pid']==531296
  assert item['outer_pid']==531294
  for k in ('session','go','issued','spawn'):assert item['pins'][k]==initial['pins'][k]
 assert initial['pins']['go']==ident(ev('issue')) and initial['pins']['session']==ident(ev('stage241'))
 assert initial['pins']['cpu-independent']==ident(ev('detach241'))
 cache=initial['cache']
 assert initial['pins']['cache-time']==ident(cache) and cache==ev('cached241')['cache']
 assert not initial['pending'] and not initial['fault_marker'] and 'decision-time' in initial['absent']
 assert initial['live']['state']=='R' and initial['live']['kib']['VmHWM']>=cache['peak_kib']
 assert terminal['at_ns']>initial['at_ns'] and terminal['status'] in ('failed','closed')
 end=terminal['exit']
 assert initial['at_ns']<end['when']<=terminal['at_ns'] and end['maxrss_kib']>=initial['live']['kib']['VmHWM']
 print('Exit',local(end['when']),end['rc'],'peak',end['maxrss_kib']/2**20,'GiB')
 if terminal['status']=='failed':
  assert end['rc']!=0 and terminal['failure_match']
  print('failure',terminal['failure'])
  return initial,terminal
 assert terminal['budget_match'] and terminal['returned_match'] and end['rc']==0 and not terminal['pending']
 decision=terminal['decision'];budget=terminal['budget']
 assert initial['at_ns']<decision['at_ns']<=end['when']
 assert end['maxrss_kib']>=decision['peak_kib']>=cache['peak_kib']
 assert decision['init_seconds']==cache['init_seconds'] and not budget['release'] and budget['budget']==decision['receipt']
 assert terminal['pins']['budget-close']==ident(budget)
 I,G=map(ns,[decision['init_seconds'],decision['group_seconds']])
 assert I>0 and G>0
 cost=(2*I+267*G+2_000_000_000-1)//2_000_000_000+7200
 assert decision['estimate_seconds']==cost
 assert decision['choice']==budget['choice']
 if cost>172800:assert budget['groups']==1 and budget['choice']=='stop'
 print('budget',budget['choice'],'groups',budget['groups'],'I G ns',I,G,'cost s',cost,'h',cost/3600,'over s',cost-172800,'speed needed',133.5*G/(165600*1e9-I))
 return initial,terminal
if __name__=='__main__':reconcile()
