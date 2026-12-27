from intake import *
import json
session=Path.home()/'.codex/sessions/2026/12/12/rollout-2026-12-12T22-17-50-01a26a9e-04c4-7343-b2c4-dd5d75cf25e4.jsonl'
beg=False
for i,b in enumerate(session.read_bytes().splitlines(),1):
    z=json.loads(b).get('payload',{})
    if z.get('type')!='user_message': continue
    if '85b8f55a3421617fe1482c0efce963f56aa2db1bbe21212f80461331fe1265d2' in z.get('message',''):beg=True
    if beg and z.get('message','').strip()=='确认':
        print('own session',session.name,'line',i,'expected confirmation of corrected three scopes observed 确认')
        break
for k,p,ns in [('M',f['C04'],[42,43,44,45,46]),('AN',Path('cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/analysis_spec/DISPATCH_WOMD_NDPNET_DENSETNT_ANALYSIS.md'),[23,33])]:
    print('SRC',k,p)
    print('DIGEST',k,sha(p))
    print('expected fit, tuning, views and boundary clauses observed below')
    for n in ns: print('REF',k+':'+str(n),lines(p)[n-1])
for c,n,s in [(7,11,8),(11,7,8),(7,8,11)]:
    print('C raw gains',c,n,s,'observed W4 W2 W1',n-c,s-n,s-c,'expected baseline 4 -3 1, C/N swap -4 1 -3, N/S swap 1 3 4')
for axis,res in [(1,1),(-1,1),(1,-1)]:
    print('N6 active axis',axis,'predicted residual',res,'observed unit correction before subtraction',axis*(1 if axis*res>0 else -1),'expected baseline +1, axis-only +1, residual-only -1')
