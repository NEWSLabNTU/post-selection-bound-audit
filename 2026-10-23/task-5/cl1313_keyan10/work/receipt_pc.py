from c13 import *
from datetime import datetime
r=X/'WF-PC-CL1313-a01'
e=j(V/'pc_outer/exit.json')
a,b,z=[j(r/(n+'.json')) for n in ('start','end','result')]
assert a['pid']==b['pid']==e['pid']==z['pid'] and e['rc']==0 and not t(V/'pc_outer/stderr.txt') and not t(V/'pc_outer/stdout.txt')
assert b['result']==h(r/'result.json') and b['start']==h(r/'start.json') and e['cmd'][-3:]==a['pins']
assert a['pins']==[h(X/'wf/pc_once.py'),h(X/'OWNER_PC.txt'),h(V/'review_pc.txt')]
assert e['review']==h(V/'review_pc_evidence.txt')
assert a['manifest']==h(X/'wf/SOURCE.tsv') and a['time']<=z['time']<=b['time']
assert [k for k,g,y in z['rows']]==['null','signal','broken'] and z['count']==500
assert z['columns']==['B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3']
secs=(datetime.fromisoformat(e['end'])-datetime.fromisoformat(e['start'])).total_seconds()
print('WF-PC-CL1313-a01, synthetic only, mm, one local process, no GPU. Exit 0. Changed rows',z['count'])
print(e['start'],e['end'],secs,'seconds')
print('arm n gate_pass model_minus_CV low95 high95',*z['columns'])
for k,g,y in z['rows']:
 B,W3,W4,N6,W2,W1,S,d=y
 assert g['n']==1000 and g['pass']==(g['high']<0)
 assert max(abs(W1-W2-W4),abs(B+W1-S),abs(B+W4-N6),abs(B-W3-d))<1e-7
 print(k,g['n'],g['pass'],g['point'],g['low'],g['high'],*y)
print('receipt and current aggregate identities verified. No additional fit or simulation.')
print('result',h(r/'result.json'),'outer exit',h(V/'pc_outer/exit.json'))
