"""Recompute from released aggregates only. Run with python -I -B verify.py."""
from pathlib import Path
from statistics import fmean as avg
from itertools import product
import json
R = Path(__file__).resolve().parents[1]
reg = R / 'cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered'
def j(p):
    return json.loads((R / p).read_text(encoding='utf-8-sig'))
def same(x,y):
    assert abs(x-y)<1e-8, (x,y)
def line(k,*xs):
    print(k,*[f'{x:.8f}' if isinstance(x,float) else x for x in xs])
def block(name,cols,rows,pooled=True):
    print(name,cols)
    for s,r in zip(ids,rows):
        line(s[-2:], *r)
    if pooled:
        line('avg', *map(avg,zip(*rows)))
ids = ['20261006','20261007','20261008']
t = j(reg/'contrasts_theta.json.indexed')['tables']
d = j(reg/'displacement_v11.json.indexed')
a = j(reg/'action_rates.json')
op = j(reg/'o3_pairs.json')['systems']
grid = j(reg/'o3_selection.json')
o16 = j(reg/'o16.json')
dev = j('cl259_direction_prior_selection_controls/results/real/out/SUMMARY.json')['results']
f = j('cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt')
done = j('cl1330_keyan10/q6/station/Q6-CL1330-a01-resume/DONE.json')
assert done['windows_read']==4817 and done['exit_code']==done['child_failures']==0
assert done['main_sealed'] and done['label_openings']==1
m = f['mm']
g = f['supplement']['gain21_tables']
r = f['supplement']['contribution_mm']
delta = f['delta_mm']
def point(key,s):
    return t[key][s]['point']
def q(k,s,arm='N6'):
    return m[f'S_{k}-{arm}'][s]['point']
hp = {}
for row in (R/'cl1329_keyan11/hp07/a05/BOUNDS_HP07_A05_20261220.md').read_text(encoding='utf-8-sig').splitlines():
    if not row.startswith('| H '):
        continue
    stage,arm,k,*res = (v.strip() for v in row.strip(' |').split('|'))
    if stage.endswith(' U'):
        hp[int(k),arm]=float(res[-1])
line('DELTA',delta)
for key,tab in [('S-N6',t['S-N6']),('D_A',d['bands']['C_x']),('S-A-S',t['S-A-S'])]:
    z=tab['average']
    line(key,z['point'],*[z[b][side] for b in ('day','cluster') for side in ('low','high')])
ks=(2,3,5)
print('Q6 contrast mean day.lo hi cluster.lo hi avgHPbound mean-bound mean+bound marginVsDelta')
passed=[]
for arm in ('N6','S'):
    for k in ks:
        key=f'S_{k}-{arm}'
        z=m[key]['average']
        u=z['point']
        same(u,avg(q(k,s,arm) for s in ids))
        bb=hp[k,arm]
        line(key,u,*z['day'],*z['cluster'],bb,u-bb,u+bb,u-delta)
        if arm=='N6' and u>=delta and min(z['day'][0],z['cluster'][0])>0:
            passed.append(k)
        if arm=='S':
            assert all(z[h][0]<0<z[h][1]<delta for h in ('day','cluster'))
        for s in ids+['average']:
            same(q(k,s)-q(k,s,'S'), point('S-N6',s))
assert passed==f['positive_k']==[2,3]
print('PASS_K',passed)
print('positive over S per seed',[(s,k) for s in ids for k in ks if q(k,s,'S')>0])
block('POINTS','S-v-N6 S2-v-N6 S3-v-N6 S5-v-N6 S2-v-S S3-v-S S5-v-S',
      [[point('S-N6',s),*[q(k,s) for k in ks],*[q(k,s,'S') for k in ks]] for s in ids])
rates=[]; trends=[]; cuts=[]; splits=[]; margins=[]; switch=[]; acts=[]; groups=[]; ctr=[]
by=[]
for i,s in enumerate(ids):
    S,N,L=[a[s][arm] for arm in ('S','N6','N6-1se')]
    for z in (S,N,L):
        same(z['acted']/4817,z['raw_rate'])
    assert o16[s]['N']==o16[s]['counts']['4_finite_nonzero']==4081
    x,y,w=[point(key,s) for key in ('S-C-med','N6-C-med','S-N6')]
    same(x-y,w)
    c=r[s]
    da,off,to=(c[k] for k in ('D_A','off_signed','T_off'))
    same(da,d['systems'][s]['C_x'])
    same(da+off,w)
    row=g['W2_side_mm'][i]
    ap=g['gain_appendix_mm'][i]
    assert row[1]==ap[1]==[int(s)]
    _,_,_,w2,aa,b=row
    _,_,_,hs,hn,p,u,cp,cu,rr=ap
    for left,right in [(w2,w),(aa+b,w),(hn-hs,b),(p-cp,aa),(u-cu,b),(rr,w-hn)]:
        same(left,right)
    by.append([x,y,w,aa,b,da,off,to,hs,hn,rr])
    sa,nb,lb=(e['day_equal_rate'] for e in (S,N,L))
    qd=dev['systems'][s]['arms']
    rates.append([S['acted'],N['acted'],S['raw_rate'],N['raw_rate'],sa,nb,x/sa,y/nb,(y+2*hn)/nb])
    trends.append([*[qd[arm+'|F0']['2_action_rate_count']['acted'] for arm in ('S','N6')],
                   *[qd[arm+'|F0']['2_action_rate_count']['value'] for arm in ('S','N6')],
                   *[qd[arm+'|F0']['5_share_of_acted_D<0']['value'] for arm in ('S','N6')]])
    ly=op[s]['N6-1se - C-med']['value']
    advance=op[s]['N6-1se - N6']['value']
    same(ly-y,advance)
    cuts.append([L['acted'],lb,ly,advance,x-ly,*[q(k,s)-advance for k in ks],(y-ly)/(nb-lb)])
    assert nb>lb
    yp=(to-off)/2
    yn=(to+off)/2
    # Y+, Y- on A^c. Y is zero on B^c.
    same((y+hn-yp)-(hn-yn),x-da)
    aon=aa+yp
    bon=b-yn
    same(aon+bon,da)
    splits.append([yp,yn,y+hn-yp,hn-yn,x-da,aon,bon,1-to/(y+2*hn)])
    margins.append([x-da/2,x-w/2,bon,da/2-bon,w/2-bon,-cu,p])
    switch.append([x-point('S-A-S',s),w-point('S-A-S',s),S['acted']-N['acted'],max(0,S['acted']+N['acted']-4081),min(N['acted'],S['acted'])])
    xx=d['systems'][s]['groups']['V_prime']['group_U']
    dd=d['systems'][s]['groups']['V']['group_U']
    groups.append([xx,xx-dd,dd,x-xx,x-xx-da+dd,da-dd,off,(w-dd)/w])
    ctr.append([x+hs,hs,y+hn,hn,p+u,cp+cu,rr])
    for j1 in ('x','x_prime'):
        assert d['systems'][s]['anchors'][j1]['passed']
for i,val in enumerate(g['W2_side_mm'][-1][3:]):
    same(val,avg(b[2+i] for b in by))
for i,key in enumerate(['D_A','off_signed','T_off']):
    same(avg(b[5+i] for b in by),r['average'][key])
block('SEEDS','X Y W2 a b DA OFF Toff h_S h_N R',by)
block('DEVELOPMENT','S.n N.n S.raw N.raw S.loss_given_on N.loss_given_on',trends)
block('HELDOUT','S.n N.n S.raw N.raw S.day N.day X/S.day Y/N.day absY/N.day',rates,False)
block('1SE','n day Y1 Y1-Y S-L S2-L S3-L S5-L (Y-Y1)/(rN-rL)',cuts)
block('SUPPORT','Yoff+ Yoff- Yboth+ Yboth- Yboth aA bA shareAbsYboth',splits)
block('TEST','ZcutAB ZcutW2 lower_Ynonpositive DA/2-bA W2/2-bA Ulo Uhi',margins)
block('ORIGINAL','grossS lossS grossN lossN D+ D- R',ctr)
block('Vprime','Xlarge Ylarge Dlarge XrestA YrestA DrestA Doff fracOutsideLarge',groups)
block('COUNTS','A-S_vs_C A-S_vs_N6 countA-countB overlap.min overlap.max',switch,False)
print('LEAVE_OUT omitted X Y W2 a b S2-N6 S3-N6 S5-N6')
for i,s in enumerate(ids):
    line(s[-2:],*[avg(p[col] for j1,p in enumerate(by) if j1!=i) for col in range(5)],
         *[avg(q(k,u) for u in ids if s!=u) for k in ks])
print('O3GRIDS',*[grid[s]['pair'] for s in ids])
slack=3*(point('S-N6','average')-delta)
inc=avg(rates[i][5] for i in [1,2])-rates[0][5]
line('sensitivity_if_only_N06_changes additionalY inc.rate needPerAdded',slack,inc,slack/inc)
line('share_b',avg(z[4] for z in by)/point('S-N6','average'))
for v in ('00','01','11','10'):
    rows=[]
    for s in ids:
        z=d['systems'][s]['cells'][v]
        u=z['x']['counts']
        assert u==z['x_prime']['counts']
        if u['windows']<30 or u['days']<5:
            assert v=='10' and set(z['x'])=={'counts'}
            line('suppressed-counts',s,u['windows'],u['recordings'],u['days'])
            continue
        x=z['x_prime']['group_U']
        w=z['x']['group_U']
        rows.append([u['windows'],u['recordings'],u['days'],z['x']['pi'],z['x']['sigma'],x,x-w,w,w/x])
    if rows:
        block('CELL'+v,'n rec days pi sigma X Y D D/X',rows,False)
        rate,mass,x,y,w=map(avg,list(zip(*rows))[3:8])
        line('agg'+v,rate,mass,x,y,w,w/x,w/r['average']['D_A'],w/point('S-N6','average'))
        if v=='00':
            line('00.without06_share_in_DA',sum(b[7] for b in rows[1:])/sum(b[5] for b in by[1:]))
# Exhaustive sign and gate algebra on artificial scalars, including exact zeros.
count=0
for A,B,x,y in product((0,1),(0,1),range(-3,4),range(-3,4)):
    if (not A and x) or (not B and y):
        continue
    diff=x-y
    xx,yy=max(x,0),max(y,0)
    nx,ny=max(-x,0),max(-y,0)
    jpart=(xx if y<=0 else nx)
    same(A*(y<=0)*diff,A*(ny-nx)+jpart)
    same(A*diff,A*(1-B)*x+A*B*(x-y))
    same(A*(1-B)*x+x*A*B,x)
    assert -max(nx-ny,0)<=A*(1-B)*x<=max(xx-yy,0)
    count+=1
line('sign-and-gate-cases',count,'OK')
# Cell-wise Frechet bounds use only displayed integer counts, never average cell effects.
dif=j(reg/'difficulty.json')
auc=j(reg/'b2_auc.json')
print('PARTITION seed table overlap.min overlap.max Sonly.min max Nonly.min max XOR.min max XOR.min/repl')
for s in ids:
    sn,nn=[a[s][arm]['acted'] for arm in ('S','N6')]
    for col in ['P_diff','actual_J']:
        cells=dif[col][s]['cells']
        assert len(cells)==15 and not dif[col][s]['suppressed']['cells']
        parts=[]
        for cell in cells.values():
            n=cell['counts']['windows']
            assert n>=30 and cell['counts']['days']>=5
            counts=[]
            for arm in ('S','N6'):
                raw=cell[arm+'_rate']['raw']*n
                same(raw,round(raw))
                counts.append(round(raw))
            parts.append([n,*counts])
        assert list(map(sum,zip(*parts)))==[4081,sn,nn]
        lo=sum(max(x+y-n,0) for n,x,y in parts)
        hi=sum(min(x,y) for n,x,y in parts)
        line(s[-2:],col,lo,hi,sn-hi,sn-lo,nn-hi,nn-lo,sn+nn-2*hi,sn+nn-2*lo,(sn+nn-2*hi)/4081)
print('AUC seed J_S J_N P_S P_N')
for s in ids:
    assert all(e['support']==4081 for e in auc[s].values())
    line(s[-2:],*[auc[s][arm+'|'+z]['value'] for z in ['J_native','P_diff'] for arm in ['S','N6']])
print('07 actual-J and P_diff quintiles, all L. Subset conditional means: J, N6-C, S-C, S-N6.')
for col in ('actual_J','P_diff'):
    for i in range(1,6):
        v=dif[col]['20261007']['margins'][f'Q{i}|all L']
        assert v['counts']['windows']>=30 and v['counts']['days']>=5
        jj,y,w=[v[name]['value'] for name in ['J_native','N6 - C-med','S - N6']]
        line(col,i,jj,y,y+w,w)
print('Matched artificial worlds. S always acts, B defined by Y!=0 for these examples only. Sums before division by n.')
def toy(x,y):
    pos=lambda t:max(0,t)
    w=sum(x)-sum(y)
    p=sum(pos(pos(u)-pos(v)) for u,v in zip(x,y))
    q=sum(pos(pos(-v)-pos(-u)) for u,v in zip(x,y))
    z=sum(u for u,v in zip(x,y) if v!=0)
    h=sum(u-v for u,v in zip(x,y) if v<=0)
    return (w,sum(map(pos,[-i for i in x])),sum(map(pos,[-i for i in y])),p,q,z,sum(x)-z,h)
print('W2 hS hN p q Z U M')
for x1,x2,y in [([1,3],[3,1],[1,0]),([2,8,1],[8,2,1],[-1,2,0])]:
    u,v=toy(x1,y),toy(x2,y)
    assert u[:5]==v[:5]
    if len(y)==2:
        assert 2*v[6]<v[0]<2*u[6]
    else:
        assert u[5]==v[5] and 2*u[7]<u[0]<2*v[7]
    print(*u)
    print(*v)
line('DA vs W2 ratio',r['average']['D_A']/point('S-N6','average'))
line('uniform_implied_vs_C',point('S-C-med','average')-point('S-A-S','average'))
line('Gprime Xshare Dshare',avg(z[0] for z in groups)/point('S-C-med','average'),avg(z[2] for z in groups)/point('S-N6','average'))
line('07 vs 08 X, Y, W2 diffs',*[by[1][i]-by[2][i] for i in range(3)])
line('Y absolute share both from pooled magnitudes',1-avg(b[7] for b in by)/(avg(b[1]+2*b[9] for b in by)))
