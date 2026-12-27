"""Internal descriptive recalculation. Run from T5. No data other than released tables and pure synthetic fixture."""
import hashlib, json, math, platform, runpy, sys
from pathlib import Path
from types import SimpleNamespace
from statistics import mean, pstdev
root = Path(__file__).resolve().parents[1]
pins = {1281: ('cl1330_keyan10\\wf\\paired_candidate.py', 'ae234bcbeae004b7d621152a12a70ef6837b8a82fc13e99d088cf5a8b0f9344c'), 12: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999h\\summaries\\registered\\contrasts_theta.json.indexed', 'bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce'), 751: ('cl183_seed1_cross_seed_and_slices\\REPORT_CL183.md', '12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085'), 778: ('cl240_placebo_truth_and_round2\\REPORT_CL240.md', 'c32a34142216b54eabfc867d2d8763d4ab426e390a3720aa2f39b3acf5c4a4bf'), 754: ('cl_mainline_difficulty_20261222\\COMPARISONS.txt', '9227ea786e783b0a98e618120ecd7cdfe375b39c17c0da194ce7ef054db5c28c'), 77: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999h\\summaries\\registered\\difficulty.json', 'be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc'), 764: ('cl999_heldout_protected_build_prep\\exec_glue\\cl999h\\summaries\\registered\\b2_auc.json', '8f8ada3082bfcee84ee01e5a028c46774ea666da16580b63a9143fa9e9b8d335'), 775: ('cl_mainline_difficulty_20261222\\CONDITION_F.txt', 'b83c97d6c330eeb9bf46d8c19e87160924a8d510a9e155cffd3a11e53eb52f87')}
def get(i):
    path, want = pins[i]
    p = root/path
    assert hashlib.sha256(p.read_bytes()).hexdigest() == want, i
    return p
def read(i):
    return get(i).read_text('utf-8-sig')
def at(i, n):
    return [x.strip() for x in read(i).splitlines()[n-1].strip('|').split('|')]
def show(name, *numbers):
    print(name, ' '.join(f'{x:.9f}' for x in numbers))
def close(x,y,tol=1e-10):
    assert abs(x-y)<tol, (x,y)
print('CPython',platform.python_version(),'stdlib, deterministic. No statistical resampling. ADE change in mm.')
print('WF candidate, constructed 4 windows, one city/day/recording. Not a fit or a test of the signed pipeline.')
sys.dont_write_bytecode=True
q=SimpleNamespace(**runpy.run_path(str(get(1281))))
members=[('w'+str(i),'city','vd','car','date','rec') for i in range(4)]
A=(1,1,0,0)
F=(1,0,1,0)
match={'system':dict(shortfall=0,selected=[0,1],available=4,requested=2)}
fixed=q.before(members,dict(S={'acted':A},N6={'acted':F},W_S=match,W_N6=match))
Y=(3,0,-1,0)
Yfree=(3,1,-1,0)
print('case W1 W4 W2 DA O B_S D_I G_U Q_intersection Q_direct priority_S priority_N (priorities vs N6)')
for c,X in enumerate([(8,-2,0,0),(-2,8,0,0)]):
    raw={}
    mapped={}
    for k,(key,*_) in enumerate(members):
        # The base host uses action IDs; these dictionaries are wholly artificial.
        raw[key]=row={'C-med':20.,'N6':20.-Y[k],'n6u':20.-Yfree[k],'b:32':20.-X[k]}
        mapped[key]={q.N:row['N6'],q.WS:row['b:32' if k<2 else 'C-med'],q.WN:row['n6u' if k<2 else 'C-med']}
    assert all(x is None for x in q.contributions(fixed,raw)[1].values())
    meta,out=q.contributions(fixed,mapped)
    qi,qd=[mean(out[key].values()) for key in (q.INTERSECTION,q.DIRECT)]
    close(qi,.5)
    close(qd,1.)
    I=[a*f for a,f in zip(A,F)]
    U=[a*(1-f) for a,f in zip(A,F)]
    Z=[(1-a)*f for a,f in zip(A,F)]
    dot=lambda a,x:mean(u*v for u,v in zip(a,x))
    diff=[x-y for x,y in zip(X,Y)]
    da,o,b,di,gu=dot(A,diff),-dot(Z,Y),dot(U,X),dot(I,diff),dot(U,map(abs,X))
    ps=mean(x if a else y for x,y,a in zip(X,Y,A))-mean(Y)
    pn=mean(y if f else x for x,y,f in zip(X,Y,F))-mean(Y)
    close(ps,da)
    close(pn,b)
    close(di,ps-pn)
    close(da+o,mean(diff))
    close(di,1.25 if not c else -1.25)
    show('AB'[c],mean(X),mean(Y),mean(diff),da,o,b,di,gu,qi,qd,ps,pn)
print('Same two day marginals U,V do not determine the spread of the paired series.')
u=[1,2,3,4]
for v in [u,u[::-1]]:
    show('SD(U) SD(V) SD(U-V)',pstdev(u),pstdev(v),pstdev(x-y for x,y in zip(u,v)))
t=json.loads(read(12))['tables']
print('AB nuPlan existing W2, S - W-S(system), W-S(system) - N6. Last column is a derived point only.')
for k,row in t['S-N6'].items():
    w=row['point']
    g=t['S-W-S-system'][k]['point']
    show(k,w,g,w-g)
print('CL183 AB nuPlan dev. rankH rankIn same among2455 LBdifferent_above_m(forward/reverse) transferGapPair')
src_components=[]
dst_components=[]
for p in range(3):
    c=3+2*p
    v=lambda r:float(at(751,r)[c])
    assert v(70)==0
    show(at(751,58)[c-1],v(40),v(47),v(69)/2455,v(71)-v(69),v(83)-v(69),(v(59)+v(62)-v(58)-v(61))/2)
    for start,self_start,base in [(439,466,58),(448,457,61)]:
        vals=lambda a:[float(at(751,r)[c+2]) for r in range(a,a+5)]
        src=vals(start)
        dst=vals(self_start)
        assert at(751,start)[c+1].split(' -> ')[1]==at(751,self_start)[c+1].split(' -> ')[1]
        close(sum(src),v(base))
        close(sum(dst),v(base+1))
        close(sum(src)/sum(dst),v(base+2))
        src_components.append(src)
        dst_components.append(dst)
print('6-direction means: self, transferred, absolute drop, ratio-of-means, min ratio, max ratio, fraction of total drop')
drops=[]
for label,xx,yy in zip(('mu','out','in','interaction','L1'),zip(*src_components),zip(*dst_components)):
    v=[a/b for a,b in zip(xx,yy)]
    d=mean(yy)-mean(xx)
    drops.append(d)
    show(label,mean(yy),mean(xx),d,mean(xx)/mean(yy),min(v),max(v),d/(mean(map(sum,dst_components))-mean(map(sum,src_components))))
show('loss, share out+in',sum(drops),sum(drops[1:3])/sum(drops))
print('CL240 low mid high ratios, window-count approximation of high share and of total conditional mean, published conditional mean, mismatch.')
for p in range(3):
    for d in [0,1]:
        base=254+10*p+d
        rows=[at(778,base+x) for x in (4,6,8)]
        n=[int(r[2].split('/')[0]) for r in rows]
        assert n==[819,818,818]
        a=[k*float(r[5]) for r,k in zip(rows,n)]
        m=sum(a)/sum(n)
        old=float(at(778,base+2)[5])
        show(rows[0][4],*[float(r[7]) for r in rows],a[2]/sum(a),m,old,m-old)
print('C754. Hbar Tbar Gbar Gbar/Hbar Hbar-Gbar (mean bidirectional same-response distance threshold).')
for line in read(754).splitlines():
    if line.startswith('LINK ') and line.split()[1] in ('AB-W','WF-W','AB-dev'):
        h,t,product,g=map(float,line.split()[2:6])
        show(line.split()[1],h,t,g,g/h,h-g)
        if line.split()[1]=='AB-dev':close(h-g,sum(drops),1e-8)
show('equal predictions at G/H',.2286347321/.7567906285)
print('Equal normalized distance, different error cosines, one frame repeated 30 times.')
for a,b in [((3.,0.),(1.,0.)),((1.,0.),(.5,math.sqrt(.75)))]:
    na,nb=math.hypot(*a),math.hypot(*b)
    show('ratio cosine',math.dist(a,b)/(na+nb),sum(x*y for x,y in zip(a,b))/(na*nb))
print('AUC continuous S N6. Raw 5-bin gap, Q1 component, Q1 fraction.')
auc=json.loads(read(764))
for k in ('20261006','20261007','20261008'):
    rows=json.loads(read(77))['actual_J'][k]['margins']
    bins=[rows['Q%d|all L'%i] for i in range(1,6)]
    def parts(arm):
        N=[j['counts']['windows'] for j in bins]
        a=[round(j[arm+'_rate']['raw']*n) for j,n in zip(bins,N)]
        b=[z-x for z,x in zip(N,a)]
        assert sum(N)==4081
        return [sum(a[j]*b[i]-a[i]*b[j] for j in range(i+1,5))/(2*sum(a)*sum(b)) for i in range(4)]
    diff=[x-y for x,y in zip(parts('S'),parts('N6'))]
    show(k,auc[k]['S|J_native']['value'],auc[k]['N6|J_native']['value'],sum(diff),diff[0],diff[0]/sum(diff))
lines=[s.split() for s in read(775).splitlines() if s.startswith('conditioning_F ') and s.split()[2]!='speed']
print('F conditional, two 15-cell tables: rows, unresolved, improved cap >=.999',len(lines),sum(float(x[8])<=0 for x in lines),sum(float(x[7])>=.999 for x in lines))
print('All arithmetic checks passed.')
