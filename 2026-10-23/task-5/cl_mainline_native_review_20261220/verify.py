"""Offline aggregate-only recheck. Run with python -I -B verify.py. No imports from project code."""
from pathlib import Path
from hashlib import sha256
from statistics import mean
from math import log, hypot
import sys,json,zipfile
P=Path(__file__).resolve().parents[1]
def read(p): return (P/p).read_text(encoding='utf-8-sig')
def j(p): return json.loads(read(p))
def h(p): return sha256(p if isinstance(p,bytes) else (P/p).read_bytes()).hexdigest()
def row(*args): print(' '.join(f'{x:.9f}' if isinstance(x,float) else str(x) for x in args))
def check(a,b): assert abs(a-b)<1e-8,(a,b)
def avg(seq): return [mean(v) for v in zip(*seq)]
def rep(y):return y['value'],y['band']['low'],y['band']['high']
seeds=['20261006','20261007','20261008']
row('python -I -B verify.py',sys.version.split()[0],'no random draws; units mm, proportions as fractions')
def dev(base,fn,scripts):
    x=j(base+'/results/real/out/SUMMARY.json')
    assert h(base+'/'+fn)==x['meta']['spec_sha256']
    for k in scripts: assert h(base+'/code/'+k)==x['meta']['script_sha256'][k]
    check(x['meta']['delta_mm'],3.1852250056378315)
    return x['results']
s=dev('cl247_bias_audit_native_rerank','SPEC_CL247_v1_0.md',['cl247_core.py','cl247_run.py'])
t=dev('cl259_direction_prior_selection_controls','SPEC_CL259_v1_2.md',['cl259_run.py','cl245_run.py'])
row('CL247 dev. Hswap, Hnat eligible zero, Hnat all, ratios, Hswap and Hnat conditional')
for i in seeds+['average']:
    sub=s['section2'][i]
    H,Z,F,C,N=[sub[k]['value'] for k in ['H_swap','H_nat_replaceable_only_zero_extended','H_nat','H_swap_on_replaceable_windows','H_nat_on_replaceable_windows']]
    row(i,H,Z,F,Z/H,F/H,C,N,N/C)
    assert Z>H
for key,z in s['paired']['average'].items():
    if key.split(':')[0] not in ['1','x','3a','3b','3a-all','3b-all']:continue
    l,r=key.split(': ')[1].split(' - '); r=r.split(' (CL244')[0]
    a,c=[s['average'][m]['1_U']['value'] for m in [l,r]]
    check(a-c,z['1_U']['value'])
    row(key,a,c,'delta, nominal day band',*rep(z['1_U']))
row('CL247 vs S0, CL259 vs Cmed. act/N, Pr(negative|act), Pr(<-Delta|act), Pr(>Delta|act), Pr(<-Delta|negative), win-tail minus loss-tail / act')
def shares(z):
    a,b,c=[z['5_share_of_acted_D'+k]['value'] for k in ('<0','<-Delta','>Delta')]
    return z['2_action_rate_count']['value'],a,b,c,b/a,c-b
for pol in ['R-native(med)','S-PI-med','R-native(mean)','S-PI-mean']:
    row(pol,*shares(s['average'][pol]))
for pol in ['S|F0','N6|F0','Sdonor|F0','N4|F0']:
    out=[]
    for i in seeds:
        arm=t['systems'][i]['arms'][pol]; val=shares(arm)
        row(pol,i,*val)
        out.append(val)
    row(pol,'mean of seed stats',*avg(out),'gain',t['average']['arms'][pol]['1_U_increment_over_Cmed']['value'])
    for x,y in zip(shares(t['average']['arms'][pol])[:4],avg(out)[:4]):check(x,y)
for i in seeds:
    (a,b,c,d,_,_),(e,f,g,k,_,_)=[shares(t['systems'][i]['arms'][m+'|F0']) for m in ('S','N6')]
    assert b<f and c>g and d>k and c/b>g/f
count=j('cl887_flip_definition_overlap_count/exec/RESULTS_CL887.json')['pooled']
gain=j('cl891_gain_by_flip_cell/exec/RESULTS_CL891.json')['systems']
mass=j('cl900_excess_over_displacement_bands/exec/RESULTS_CL900.json')['average']
for pol in ['S-PI-med','S-PI-mean']:
    sub=s['section2']['average']['decomposition|'+pol]
    U,S,W=[sub[k]['value'] for k in ('U','U_switch','U_within')]
    check(U,S+W)
    L=[gain[i][pol] for i in seeds]; cc=count[pol]
    check(mean(a['total_U'] for a in L),U)
    check(mean(sum(k['U_switch'] for k in a['cells'].values())/a['total_U'] for a in L),sub['switch_contribution_share_of_U']['value'])
    row('CL891',pol,'U Dsw Din mean-of-shares ratio-means',U,S,W,sub['switch_contribution_share_of_U']['value'],S/U)
    for code in ['00','10','01','11','1*','*1']:
        def group(a):
            v=[q for k,q in a['cells'].items() if all(b=='*' or b==c for b,c in zip(code,k))]
            return [sum(q[n] for q in v) for n in ('n','U','U_switch','U_within')]
        ns,u,d,w=zip(*(group(a) for a in L))
        if '*' not in code: assert sum(ns)==cc['cells'][code]
        check(mean(u),mean(d)+mean(w))
        row(code,'count total frac U Dsw Din U/meanU',sum(ns),cc['n'],sum(ns)/cc['n'],mean(u),mean(d),mean(w),mean(u)/U)
    for key in ('top20','10','11'):
        z=mass[pol][key];band=z['V']
        row('CL900',key,'mass, U, share, excess, lo, hi',z['sigma'],z['group_U_mm'],z['group_U_mm']/U,*[band[a] for a in ('point_mm','low_mm','high_mm')])
base='cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/'
d=j(base+'displacement_v11.json.indexed')
tab=j(base+'contrasts_theta.json.indexed')['tables']
row('HELDOUT S-C, N6-C, W2; full denominator. Each triple: X Y X-Y. Gprime and cells are different partitions.')
mat={}
def tri(x,d):return x,x-d,d
for i in seeds:
    q=d['systems'][i];g=q['groups']
    assert all(a['passed'] for a in q['anchors'].values()) and not any(q['violations'].values())
    get=lambda k:tab[k][i]['point']
    all3=tri(get('S-C-med'),get('S-N6'));check(all3[1],get('N6-C-med'))
    on=tri(all3[0],q['C_x']);off=tri(0.,all3[2]-on[2])
    a,b=g['V_prime'],g['V']
    assert a['counts']==b['counts'] and a['sigma']==b['sigma']
    high=tri(a['group_U'],b['group_U']);rest=tri(all3[0]-high[0],on[2]-high[2])
    for z in (a,b):
        assert z['counts']['windows']>=30 and z['counts']['days']>=5
    for k,v in [('all',all3),('on',on),('Gprime',high),('on-low',rest),('off',off)]:
        mat.setdefault(k,[]).append(v)
    for key in ('00','01'):
        x=q['cells'][key]
        for v in x.values():assert v['counts']['windows']>=30 and v['counts']['days']>=5
        z=x['x'];p=x['x_prime']
        check(z['sigma'],p['sigma'])
        mat.setdefault(key,[]).append([*tri(p['group_U'],z['group_U']),z['pi'],z['sigma'],z['counts']['windows'],z['counts']['days']])
    row('difficulty',i,'S N',get('S-C-med')-get('S-W-S-system'),get('N6-C-med')-get('N6-W-N6-system'))
for k,rows in mat.items():
    for i,v in zip(seeds+['avg'],rows+[avg(rows)]):row(k,i,*v)
for ix in range(3):
    check(sum(avg(mat[k])[ix] for k in ('Gprime','on-low','off')),avg(mat['all'])[ix])
for k in ('C_x','V_prime','V_double'):
    v=d['bands'][k]['average']
    row(k,'point day-bounds cluster-bounds',v['point'],*[v[key][side] for key in ('day','cluster') for side in ('low','high')])
for k in ['S-A-S','S-W-S-system','N6-W-N6-system','S-N6','S-C-med','N6-C-med']:
    v=tab[k]['average'];row(k,v['point'],*[v[key][side] for key in ('day','cluster') for side in ('low','high')])
N=avg(mat['all'])[1]; D=tab['N6-W-N6-system']['average']['point']
for overlap in [0.,-2.]:row('illustration own-only, overlap, added',N-overlap,overlap,N-D-overlap)
row('00 fraction of W2, DA',avg(mat['00'])[2]/avg(mat['all'])[2],avg(mat['00'])[2]/avg(mat['on'])[2])
def split(f,i,k):return float(read(f).splitlines()[i-1].split('|')[k])
loss=[split(*x) for x in [('cl182_seed1_scoring_store_b6/REPORT_CL182.md',122,5),('cl152_seed2_oracle_descriptives/REPORT_CL152.md',50,2),('cl167_seed3_scoring_and_descriptives/REPORT_CL167.md',124,2)]]
D=json.loads('\n'.join(read('cl286_noise_controls_execution/REPORT_CL286.md').splitlines()[138:4797]))['search']
row('dev matching. H/L*,P1/L1,P3/L3,prob3,mix/H,power/H,d_m,log slope 1-3, slope before, slope after hypothetical exact H')
for arm in ['N1','N1b']:
    vals=[]
    for i,w in zip(seeds,loss):
        a,b=[D[i][arm][k] for k in ['1.0','3.0']]
        H=a['H'];check(H,s['section2'][i]['H_swap']['value'])
        l,r=[x['worst']['point'] for x in (a,b)]
        p,q=[x['P']['point'] for x in (a,b)]
        assert p<H<q and l<w<r
        mix=(w-l)/(r-l); u=log(w/l)/log(r/l)
        vals.append([H/w,p/l,q/r,mix,((1-mix)*p+mix*q)/H,p*(q/p)**u/H,3**u,log(q/p)/log(r/l),(H-p)/(w-l),(q-H)/(r-w)])
        row(arm,i,*vals[-1])
    row(arm,'avg-seed',*avg(vals))
q=j('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json')
for m in ['swap','native']:
    rat=[q['12a'][m+'|'+k] for k in ['donor','sign','rot']]
    for v in rat:check(mean(z['point'] for z in v['per_seed'].values()),v['pooled_mean_of_ratios'])
    row('AB WOMD',m,'donor sign rot',*[v['pooled_mean_of_ratios'] for v in rat])
def geometry(M):
    def best(a,b):return max([0]+[1-hypot(a+x,b+y) for x,y in M])
    return (best(1,0),best(-1,0),.5*(best(0,1)+best(0,-1)))
p=1000/1831
x=geometry([(-p,0),(.693*p,0),(0,.138*p),(0,-.138*p)])
y=avg([geometry([(-1,0)])]*1000+[geometry([(1,0)])]*693+[geometry([(0,1),(0,-1)])]*138)
for v,z in zip(x,y):check(v,z)
row('toy common vs disjoint. Both H,Hsign,Hrot:',*x,*y)
wp=Path('cl1328_keyan10/wf/cpu28/wf24')
f=j('cl1328_keyan10/wf/freeze28.json')
assert f['manifest']==h(wp.parent/'MANIFEST.json')
assert f['code']==j(wp/'WF21.json')['code']
with zipfile.ZipFile(P/wp/'WF21_tree.zip') as z:
    assert len(f['code'])==81
    assert all(h(z.read(name))==digest for name,digest in f['code'].items())
row('WF21 zip 81 matching code entries, manifest matches freeze28')
w=json.loads(read('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[-1])
assert all(w['gates'][i]['pass'] for i in seeds)
assert w['threshold'][0]==list(map(int,seeds))
L=[r[4] for r in w['native'] if r[1:4]==['S0','ok',5858]]
assert len(L)==4
check(mean(L[:3]),L[-1])
check(w['threshold'][4]-L[1],100*w['threshold'][3]-L[1])
row('Wayformer all S0 ADE, minADE6, Hnat, seed07 Hnat',100*w['threshold'][1],L[-1],100*w['threshold'][1]-L[-1],w['threshold'][4]-L[1])
row('W2 WF',*[e for e in w['core'] if len(e[3])==3 and e[4]=='W2'])
dp=Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30')
for p,m in [('tree','FILES.json'),('outer30_r2','outer30_r2.json')]:
    files=j(dp/m)
    for path,digest in files.items():
        assert h(dp/p/path)==digest,path
    row('Dense local matches',p,len(files))
row('Sensitivity only. Concave P(L) between .1 and 3. Slopes 0.1->0.3, 0.3->1, 1->3. Upper P/H.')
for arm in ('N1','N1b'):
    bounds=[]
    for i,L in zip(seeds,loss):
        a=D[i][arm]
        points=[(a[k]['worst']['point'],a[k]['P']['point']) for k in ('0.1','0.3','1.0','3.0')]
        u,v,w0=[(o-n)/(r-p) for (p,n),(r,o) in zip(points,points[1:])]
        assert u>=v>=w0>0
        l1,p1=points[2]
        upper=(p1+v*(L-l1))/a['1.0']['H']
        assert upper*a['1.0']['H']<=points[3][1]
        bounds.append(upper)
        row(i,arm,u,v,w0,upper)
    row('avg upper',arm,mean(bounds))
for typ in ['Gprime','on-low','00','01']:
    a,c,diff=avg(mat[typ])[:3]
    row(typ,'X/totalX, Y, D/totalD, D/DA',a/avg(mat['all'])[0],c,diff/avg(mat['all'])[2],diff/avg(mat['on'])[2])
for k in ['FILES.json','outer30_r2.json']:
    assert h(dp/k) in read('cl1330_keyan10/t1/REQUEST_r4.md')
assert h('cl949_heldout_v1_1_scripts/exec_r2/displacement.py') in read('cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_entry.py')
row('DONE aggregate checks')
