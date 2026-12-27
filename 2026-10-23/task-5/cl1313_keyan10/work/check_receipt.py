from c13 import *
from datetime import datetime
import hashlib
def dig(x):
 return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
S=T/'cl1313_wf_a_pc_r2_final'
R=T/'cl1312_wf_a_site/WF-A-CL1312-a01'
A=j(R/'custody.json')
G=j(R/'authorized.json')
B=S/'link/cl1312_wf_restricted_handoff/BINDINGS.json'
assert G==A['grant'] and G['review']==h(V/'WF_A_r2_static.json') and G['package']==h(S/'CHAIN.json')
assert G['unit']==R.name and G['attempt']==1 and G['purpose']=='custody_only' and not A['downstream_release']
assert G['issued']<=j(R/'launch_once.json')['at']<=A['at']
assert G['deployment']==h(S/'link/DEPLOY.json') and G['followup']==h(F13)
assert set(A['records'])=={'export','receive'} and len(j(B)['files'])==6
for role,z in A['records'].items():
 assert z==j(R/(role+'_shell.json'))['response']
 c=json.loads(z['receipt']['claim'])
 d=json.loads(z['receipt']['done'])
 assert d['files']==j(B)['files'] and d['bindings']==h(B) and d['unit']==role and d['claim']==dig(c)
 assert c['ticket']['transaction']==dig(z['reserved'])
 assert z['connected']['channel']==z['reserved']['channel']==A['channel']
 assert all(z[k]['grant']==h(R/'authorized.json') for k in ['start','process','connected','shell','transport','isolation','reserved'])
 assert all(z[k]['rc']==0 for k in ['process','shell','transport']) and z['process']['raw']==0
 assert z['isolation']['pid']==z['process']['pid']
 assert z['shell']['start']<=z['transport']['start']<=z['connected']['at']<=z['process']['start']<=z['reserved']['at']<=z['receipt']['at']<=z['process']['end']<=z['transport']['end']<=z['shell']['end']
 e=j(R/(role+'_ssh_exit.json'))
 assert e==A['ssh_exits'][role] and e['rc']==0 and e['pid']==j(R/(role+'_ssh_start.json'))['pid']
 print(role,'six pins, claim, scope, transport, process, shell, SSH OK')
print('Taipei',*(datetime.fromtimestamp(x/1e9).isoformat() for x in [G['issued'],j(R/'launch_once.json')['at'],A['at']]))
print(h(R/'custody.json'),'custody only, downstream closed')
