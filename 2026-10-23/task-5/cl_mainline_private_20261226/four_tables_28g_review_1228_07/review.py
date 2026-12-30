"""Internal aggregate-only scientific review. No fitting, data extraction or bootstrap rerun.
Compute reported contrasts from constituent point estimates, not the reported contrast itself.
No disjoint-group independence, no subtraction of marginal confidence endpoints as a CI.
"""
from pathlib import Path
from math import fsum,sqrt
from collections import defaultdict
from itertools import combinations
import json,sys
print('Stdlib',sys.version.split()[0],'input: three authorized printouts, 28G. No raw data.')
root=Path(r'cl_mainline_coord_resume_20261226/takeover/private_print28g_01/delivery/')
def file(name):
    return json.loads((root/name).read_text(encoding='utf-8-sig'))
miss=file('missing_first.json')
o=file('overall.json')
a=file('additional.json')
print('delivery',miss)
t1=a['table1']; ch=a['table2_children']; t34=a['table3_4']; arms=a['table3_arms']
models=['AutoBot','NDPNet','Wayformer']
names=['32-44','45-64','65+']
stats=['E','rm1','rm3','rm7','rm15','H']
a3=['S','CG(F0)','N6']
C=defaultdict(list)
def check(name,x,y):
    C[name].append(abs(x-y))
def pt(d):return d['point']
def fmt(d,f=1.):
    return '%.7f [%.7f,%.7f]'%tuple(f*x for x in [pt(d)]+d['A95'])
def q(x):return ' '.join('%.7f'%y for y in x)
def avg(x):return fsum(x)/len(x)
def weighted(x,w):return fsum(a*b for a,b in zip(x,w))/sum(w)
def ranges(d):
    if isinstance(d,dict):
        if 'invalid_draws' in d:yield d
        else:
            for v in d.values():yield from ranges(v)
    elif isinstance(d,list):
        for v in d:yield from ranges(v)
rv=list(ranges(o))+list(ranges(a))
print('stored statistics',len(rv),'invalid-draw sum',sum(d['invalid_draws'] for d in rv),'absent point/band',sum(pt(d) is None or d['A95'] is None for d in rv))
def member(panel,model,k,unit='fraction_E'):
    return panel['models'][model][k][unit]
def val(panel,model,k,unit='fraction_E'):
    return pt(member(panel,model,k,unit))
def getpair(p,l,r):return p['pairs'][l+'-'+r]
def mdelta(p,l,r,k,unit='fraction_E'):
    z=getpair(p,l,r)
    h=z['equal_budget']['delta'] if k=='match' else z['delta'][k]
    return h[unit]
def n(v):return [sum(x) for x in v]
def colsum(v):return [sum(x) for x in zip(*v)]
def cv(x):
    rows=n(x);cols=colsum(x);nt=sum(rows)
    chi=fsum((a-r*c/nt)**2/(r*c/nt) for r,row in zip(rows,x) for c,a in zip(cols,row))
    return sqrt(chi/(nt*(min(len(rows),len(cols))-1)))
def tv(x):
    return sum(abs(i/sum(x[0])-j/sum(x[-1])) for i,j in zip(x[0],x[-1]))/2
print('SPEED AND SCOPE')
l10=t1['common_eligible_by_ndp_outer_layer_0_to_9'][3:]
l3=[z[1][:3] for z in t1['common'][3:]]
for label,arr in [('common',t1['common'])]+list(t1['models'].items()):
    for block in arr:
        for x,y in zip(block[0],colsum(block[1:])):check('status partition',x,y)
    for x,y in zip(arr[2][1],colsum([b[1] for b in arr[3:]])):check('eligible bands',x,y)
    tot,elig=[colsum([v[j] for v in arr[:3]]) for j in [0,1]]
    print('scope',label,'n/slow/share-all',sum(tot),tot[0],tot[0]/sum(tot),'n/slow/share-eligible',sum(elig),elig[0],elig[0]/sum(elig))
all3=[v[0][:3] for v in t1['common'][:3]]
print('all windows outer categories',all3,'slow shares',q([100*x[0]/sum(x) for x in all3]),'V physical-speed',cv(all3))
for k,x in [('ten',l10),('physical',l3)]:
    print(k,'counts',x,'V',cv(x),'endpoint TV',tv(x))
    for u,v in zip(n(x),[ch[s]['n'] for s in names]):check('N per bin',u,v)
    for u,v in zip(colsum(x),t34[k]['weight_counts']):check('all 3 source weights',u,v)
print('detail slow pct',q([100*x[0]/sum(x) for x in l3]),'common',o['n'])
print('BUDGET on common windows: (native mm, R15 mm, H mm) and fractions in % with paired-across-scenes nominal limits')
for b,p in [('all',o)]+list(ch.items()):
    print('PANEL',b,p['n'])
    for m in models:
        E=val(p,m,'E','mm')
        for k in stats:
            check('ratio from mean mm',val(p,m,k),val(p,m,k,'mm')/E)
        print(m,'mm',q([E,val(p,m,'rm15','mm'),val(p,m,'H','mm')]),'fraction%, R15',fmt(member(p,m,'rm15'),100),'H',fmt(member(p,m,'H'),100),'extra beyond 15 pp',100*(val(p,m,'H')-val(p,m,'rm15')))
    for l,r in combinations(models,2):
        p1=getpair(p,l,r)
        z=p1['equal_budget']
        check('menu-length categories',sum(p1['left_short_equal_long']),p['n'])
        print(l+'-'+r,p1['left_short_equal_long'],'pp full, matched, R15',*[fmt(mdelta(p,l,r,k),100) for k in ['H','match','rm15']])
        print('    lost pp left/right',q([100*(val(p,m,'H')-pt(z[s]['fraction_E'])) for m,s in [(l,'left'),(r,'right')]]))
        for u in ['mm','fraction_E']:
            for k in stats+['match']:
                x=mdelta(p,l,r,k,u); y=mdelta(p,r,l,k,u)
                want=val(p,l,k,u)-val(p,r,k,u) if k!='match' else pt(z['left'][u])-pt(z['right'][u])
                check('pair differences',pt(x),want)
                for i,j in zip(x['A95'],reversed(y['A95'])):check('reverse stored band',i,-j)
        for m,s in [(l,'left'),(r,'right')]:
            check('match denominator',pt(z[s]['fraction_E']),pt(z[s]['mm'])/val(p,m,'E','mm'))
    print('END PANEL',b)
L,H=ch[names[0]],ch[names[-1]]
ns=[ch[k]['n'] for k in names]
check('common n',sum(ns),o['n'])
for m in models:
    for k in stats:
        check('recombined panel means',weighted([val(ch[b],m,k,'mm') for b in names],ns),val(o,m,k,'mm'))
print('BUDGET DECOMPOSITION, high minus low, pp. Overall sign uses an individual empirical percentile overlap bound, not a paired CI.')
for m in models:
    def delta(z):return 100*(val(H,m,z)-val(L,m,z))
    def limits(z):
        a0,b0=member(L,m,z)['A95'];a1,b1=member(H,m,z)['A95']
        return 100*(a1-b0),100*(b1-a0)
    print(m,'full / 15 / difference',q([delta('H'),delta('rm15'),delta('H')-delta('rm15')]),'separate one-sided 95pct empirical bounds full and 15',q(limits('H')),q(limits('rm15')))
    print(m,'H and 15 raw high-low mm',q([val(H,m,k,'mm')-val(L,m,k,'mm') for k in ('H','rm15')]),'R15/H low-high %',q([100*val(v,m,'rm15')/val(v,m,'H') for v in [L,H]]))
for r,l in combinations(models,2):
    def rev(p,k):return 100*pt(mdelta(p,l,r,k))
    def wid(k):return rev(H,k)-rev(L,k)
    print(l+' minus '+r,'full gap low mid high',q([rev(ch[s],'H') for s in names]),'matched',q([rev(ch[s],'match') for s in names]))
    print('overall change pp, relative shrink %, change low and high pp',q([rev(o,'match')-rev(o,'H'),100*(1-abs(rev(o,'match')/rev(o,'H'))),rev(L,'match')-rev(L,'H'),rev(H,'match')-rev(H,'H')]))
    print('gap widening at full vs matched, relative shrink %',q([wid('H'),wid('match'),100*(1-wid('match')/wid('H'))]))
    for side in ['left','right']:
        check('matched recombination mm',weighted([pt(getpair(ch[band],l,r)['equal_budget'][side]['mm']) for band in names],ns),pt(getpair(o,l,r)['equal_budget'][side]['mm']))
print('BUDGET 15 paired point and stored bands in pp')
for r,l in combinations(models,2):
    print(l+'-'+r,'R15',fmt(mdelta(o,l,r,'rm15'),100),'full',fmt(mdelta(o,l,r,'H'),100),'matched',fmt(mdelta(o,l,r,'match'),100))
print('RECONSTRUCT arms, mm, endpoints high-low within layers, direct standardization. Ten-layer endpoints also give unadjusted contrast.')
for k,x in [('ten',l10),('physical',l3)]:
    weights=colsum(x)
    src=arms[k]['by_layer']
    tab=t34[k];aout=arms[k]['standardized_high_minus_low']
    seq=[src[str(i)] for i in range(len(weights))]
    for d,low,high in zip(seq,x[0],x[-1]):
        check('arms count low',d['low_n'],low)
        check('arms count high',d['high_n'],high)
    raw=[]; adjusted=[]
    for m in models:
        calc=[];unadj=[];ept=[]
        for u in a3:
            by=[pt(d['high_minus_low'][m][u]) for d in seq]
            if k=='ten':
                lo=[pt(d['low'][m][u]) for d in seq]
                hi=[pt(d['high'][m][u]) for d in seq]
                for f,g,h in zip(lo,hi,by):check('10-layer endpoints',g-f,h)
                unadj.append(weighted(hi,x[-1])-weighted(lo,x[0]))
                ept.extend((weighted(lo,weights),weighted(hi,weights)))
                by=[g-f for f,g in zip(lo,hi)]
            calc.append(weighted(by,weights))
            check('layer arm weighted',calc[-1],pt(aout[m][u]))
        if k=='ten':
            print(m,'S CG N6 standard low/high in pairs',q(ept),'unadjusted high-low',q(unadj))
            raw.append([unadj[0]-v for v in unadj[1:]])
        print(k,m,'S CG N6 high-low',q(calc),'A95',*[fmt(aout[m][u]) for u in a3])
        adjusted.append(calc)
        for j,nm in enumerate(['S-CG(F0)','S-N6']):
            check('contrast reconstructed',calc[0]-calc[j+1],pt(tab['by_model'][m][nm]))
    eq=[avg(list(u)) for u in zip(*adjusted)]
    print(k,'equal arms S CG N6 high-low',q(eq))
    for j,nm in enumerate(['S-CG(F0)','S-N6']):
        diff=[a[0]-a[j+1] for a in adjusted]
        norm=[v/val(o,m,'E','mm')*100 for v,m in zip(diff,models)]
        z=tab['equal'][nm]
        check('equal weights',avg(diff),pt(z))
        print(k,nm,'model differences',q(diff),'equal',fmt(z),'average w/o AB',avg(diff[1:]),'AB fraction',diff[0]/fsum(diff),'crossing factor',pt(z)/(pt(z)-z['A95'][0]))
        print('nominal ratios fixed common E %, by model, mean, AB fraction',q(norm),avg(norm),norm[0]/fsum(norm))
        if raw:
            print(nm,'unadjusted, per model, mean',q([u[j] for u in raw]),avg([u[j] for u in raw]))
    if k=='ten':
        w=[]
        for i,d in enumerate(seq):
            ds=[avg([pt(d['high_minus_low'][m][q0]) for m in models]) for q0 in a3]
            dd=[ds[0]-d1 for d1 in ds[1:]]
            w.append([v*weights[i]/fsum(weights) for v in dd])
            print('layer',i,'S-CG S-N6 high-low',q(dd),'contributions',q(w[-1]))
for nm in ('S-CG(F0)','S-N6'):
    fl=t34['ten']['equal'][nm]['A95'][0]>0 and t34['physical']['equal'][nm]['point']>0
    print(nm,'from original decision rule',fl,'delivered',t34['descriptive_only'][nm])
    check('rule',fl,t34['descriptive_only'][nm])
print('Checks of aggregate arithmetic: n and maximum abs residual. Intervals are stored, not regenerated.')
for k,v in C.items():print(k,len(v),max(v),'expected 0 up to rounding')
print('TOTAL',sum(map(len,C.values())),'max residual',max(max(v) for v in C.values()))
print('No raw windows or draws opened. Results limited to the supplied aggregation.')
