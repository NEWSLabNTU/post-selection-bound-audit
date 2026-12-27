"""Only the two authorized aggregate JSONs. No per-window records or label access."""
from pathlib import Path
import hashlib,json,math
from statistics import fmean
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
def check(k,v,w,tol=None):
    ok=(v==w if tol is None else abs(v-w)<=tol)
    print(k,'observed',v,'target',w,'tol',tol,'match',ok)
    assert ok
def band(pair):
    return [str(Decimal(str(x)).quantize(Decimal('.001'), rounding=t)) for x,t in zip(pair,[ROUND_FLOOR,ROUND_CEILING])]
raw=[]
for f,h in [["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\first.json","5088ba23578e6c053d2c57d84432b020fe502acf41a90438477ea270fb2034e1"],["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\tail.json","946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8"]]:
    b=Path(f).read_bytes()
    check(f,hashlib.sha256(b).hexdigest(),h)
    raw.append(json.loads(b))
first,T=raw
S,CG,N='S|F0','CG|F0','N6|F0'
A,O=T['by_support']['all'],T['by_support']['own']
check('n',[A['n'],O['n'],T['n_replaceable'],first['n']],[5858,3247,3247,5858])
check('first', [first['contrast'],first['support'],first['unit'],first['same_route_W2'],first['verified_W2_cells']],['S|F0-CG|F0','all','mm',True,12])
check('first vs tail',[first[k] for k in ['point','ordinary95']],[A['pairs'][CG][k] for k in ['point','ordinary95']])
check('same counts',A['counts'],O['counts'])
check('missing',T['missing'],{})
q=O['n']/A['n']
for kind,r in T['by_support'].items():
    ps=r['pairs']; ar=r['arms']
    print(kind,'ordinary, simultaneous and points, mm')
    check('scope',(r['coverage'],len(ps),set(ps)==set(r['comparison_order'])==set(ar)-{S},r['undefined_draws']),(10,10,True,0))
    for j,d in ps.items():
        for base in ('increment','native'):
            check(kind+' '+j+' '+base,ar[S][base]-ar[j][base],d['point'],2e-12)
        if kind=='all': check('scaled '+j,O['pairs'][j]['point']*q,d['point'],2e-12)
        check(j+' nested',d['simultaneous95'][0]<=d['ordinary95'][0]<=d['point']<=d['ordinary95'][1]<=d['simultaneous95'][1],True)
        print('OUT',j,d['point'],band(d['ordinary95']),band(d['simultaneous95']))
    for key in ['ordinary95','simultaneous95']:
        print('above zero',kind,key,sorted(j for j,d in ps.items() if d[key][0]>0))
    check('positive simultaneous', sorted(j for j,d in ps.items() if d['simultaneous95'][0]>0),sorted([N,'N6-1se','M1']))
    print('min contrast versus strongest fixed arm',min((d['point'],j) for j,d in ps.items()))
    pj=[min(d['simultaneous95'][i] for d in ps.values()) for i in [0,1]]
    print(kind,'family minimum projection',pj,band(pj),'max upper',max(d['simultaneous95'][1] for d in ps.values()))
    print('denominator sensitivity CG/S',kind,{b:ar[CG][b]/ar[S][b] for b in ['native','increment']})
    print(kind,'donor',T['donor'][kind]['point'],band(T['donor'][kind]['A95']))
check('donor point scaling',q*T['donor']['own']['point'],T['donor']['all']['point'],2e-12)
H=T['H']['joint_mean']
check('native H',fmean(x['mean'] for x in T['H']['seed']),H,2e-12)
check('joint H interval',T['H']['joint95'],None)
for k,v in T['native_share_all'].items(): check(k+' share',A['arms'][k]['native']/H,v,2e-12)
w=A['pairs'][N]['point']; d=first['point']; donor=T['donor']['all']['point']
print('native-calibration',A['arms'][S]['native']-A['arms'][S]['increment'],'CG and S values',A['arms'][CG],A['arms'][S])
print('native H, gap/H',H,d/H,'CG-N6',w-d,'fraction of W2',1-d/w,'CG-borrow',donor-d,'borrow-N6',w-donor)
lo,hi=A['pairs'][CG]['simultaneous95'];l0,h0=A['pairs'][N]['simultaneous95']
print('projection CG-N6',l0-hi,h0-lo)
s=g=U=I=0
for a,b in zip(A['counts'],first['source']):
    check('seed',a['seed'],b['seed']);c=a['acted'][CG];m=a['acted'][S];n=O['n']
    check('CG closure',c+b['cg_closed'],n)
    lower=max(m-c,0); common=max(m+c-n,0)
    print('seed',a['seed'],'S',m,'CG',c,'only S range',lower,min(m,n-c),'common range',common,min(m,c),'min_share',lower/m)
    s+=m;g+=c;U+=lower;I+=common
print('sum seed-windows S, CG, min only S, min share of S, min joint, min share of S',s,g,U,U/s,I,I/s)
print('n ratio',q,'interval scaled discrepancies CG',[q*x-y for x,y in zip(O['pairs'][CG]['ordinary95'],first['ordinary95'])])
print('PASS for aggregate identities and supplied-interval interpretation only')