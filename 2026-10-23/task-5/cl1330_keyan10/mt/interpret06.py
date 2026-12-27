"""Only the approved CAUSE administrative projection, no per-action data access."""
from pathlib import Path
import hashlib,json
P=Path('cl131_post_seed2_tools/phase_b/ssh_log')
def original(i,h):
 b=(P/(str(i)+'_10.4.42.241')/'stdout.txt').read_bytes()
 assert hashlib.sha256(b).hexdigest()==h
 return b.decode().splitlines()
src=original(10115,'a0fb5c14735f1c97e6b579fb33fb623d715646c14955d76517439bdcd33e9960')
x=json.loads(original(10116,'b50a63f8f3c5f470fd64c230e327f2ca8de63cddc470073deb7f81f1cf02336a')[1])
assert 'SEALED 06 '+x['receipt'] in src and src[23]=='0'
a=x['aggregate']; z=a['counts']
assert a['windows']==5858 and a['actions']==3150786 and a['breaks']==[2979]
for order in (['full','tail'],['segment.before','segment.at','segment.after'],['position.'+str(k) for k in range(128)]):
 assert [sum(row) for row in zip(*(z[k] for k in order),strict=True)]==z['all']
for k,v in z.items():
 n,f,o,w,t,j,s,ff,oo,ww,ws,wf,wj,ss=v
 assert f-ff<=t and o-oo<=j and ww+wj==ws+ss==w and ss<=wj and wf<=t
 if k.startswith('position.') and t==0:continue
 print(k,v,'per million',*[round(q*10**6/n,3) for q in (f,o,w,t)])
print('F/C probability gaps and twice largest difference, ratios to limit')
for f,c,p in a['gap_F_C_maxdiff']:
 assert 0<max(f,c)<=2*p
 print(f,c,2*p,f/(2*p),c/(2*p))
assert a['hold_N4'] is False and len(a['gap_F_C_maxdiff'])==z['all'][4]
print('outside S0',a['S0_replaceable_outside'],a['replaceable_windows'],'outside unique',a['outside_unique_max'],a['unique_max_actions'])
