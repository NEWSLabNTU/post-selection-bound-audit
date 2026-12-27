"""Local published aggregates only. python -I -B verify.py. No project imports."""
from pathlib import Path
from statistics import fmean as avg
import ast,json,math,re
root=Path(__file__).resolve().parent.parent
def read(name): return (root/name).read_text(encoding="utf-8-sig")
def js(name): return json.loads(read(name))
dirh='cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/'
def reg(name): return js(dirh+name)
def emit(*x): print(*(f"{v:.7f}" if isinstance(v,float) else v for v in x))
def check(a,b): assert abs(a-b)<1e-8,(a,b)
def rowavg(lst): return [avg(col) for col in zip(*lst)]
def block(head,rows,mean=True):
    emit(head)
    for sid,row in zip(('06','07','08'),rows): emit(sid,*row)
    if mean: emit('avg',*rowavg(rows))
T=reg('contrasts_theta.json.indexed')['tables']
A=reg('action_rates.json')
L=reg('o3_pairs.json')['systems']
I=reg('o16.json')
D=reg('difficulty.json')
U=reg('b2_auc.json')
P=reg('displacement_v11.json.indexed')
h=js('cl247_bias_audit_native_rerank/results/real/out/SUMMARY.json')['results']
devdir='cl259_direction_prior_selection_controls/results/real/out/'
dev=js(devdir+'SUMMARY.json')['results']['systems']
checks=js(devdir+'RUN_CHECKS.json')['systems']
w=js('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json')
f=js('cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt')
ids=['20261006','20261007','20261008']
M=f['mm'];delta=f['delta_mm'];g=f['supplement']['gain21_tables']
def tp(k,s='average'):return T[k][s]['point']
def tbl(k,arm,s='average'): return M['S_%d-%s'%(k,arm)][s]['point']
def count(z,k): 
    a=z[k+'_rate']['raw']*z['counts']['windows']
    check(a,round(a))
    return round(a)
emit('Delta',delta)
for k in ('S-N6','S-A-S','N6-W-N6-system','S-W-S-system','N6-W-N6-recording','S-W-S-recording'):
    u=T[k]['average'];check(tp(k),avg(tp(k,s) for s in ids))
    emit(k,tp(k),*[u[b][side] for b in ('day','cluster') for side in ('low','high')])
rows=[];support=[];r1=[];r2=[];r3=[];diff=[];co=[];q5=[];gap=[];moves=[];devdiag=[];gs=[]
for i,s in enumerate(ids):
    x,y,net=[tp(k,s) for k in ('S-C-med','N6-C-med','S-N6')]
    check(x-y,net)
    _,_,_,n,plus,avoid=g['W2_side_mm'][i]
    check(net,n);check(plus+avoid,n)
    c=f['supplement']['contribution_mm'][s]
    da,off,t=[c[k] for k in ('D_A','off_signed','T_off')]
    check(da,P['systems'][s]['C_x']);check(da+off,net)
    bA=avoid-(t+off)/2
    xuni=x-tp('S-A-S',s)
    rows.append([x,y,net,plus,avoid,da,off,t,bA,xuni])
    support.append([x-da,da-delta,da,x-da/2,x-net/2])
    aa,b,l=(A[s][k] for k in ('S','N6','N6-1se'))
    assert I[s]['counts']['4_finite_nonzero']==4081
    for v in (aa,b,l):check(v['raw_rate'],v['acted']/4817)
    nb,nl=b['day_equal_rate'],l['day_equal_rate']
    adv=L[s]['N6-1se - N6']['value']; check(y+adv,L[s]['N6-1se - C-med']['value'])
    assert nb>nl
    r1.append([aa['acted'],b['acted'],l['acted'],b['acted']-l['acted'],1-l['acted']/b['acted'],nb,nl,-adv/(nb-nl),adv,net-adv])
    r2.append([tp('N6-W-N6-system',s),y-tp('N6-W-N6-system',s),tp('S-W-S-system',s),x-tp('S-W-S-system',s)])
    r3.append([tbl(k,'N6',s)-adv for k in (2,3,5)])
    assert checks[s]['N_forced_not_acting_outer_windows']['N6|F0']==0
    xy=[]
    for arm,u,ar in [('S',x,aa),('N6',y,b)]:
        v=dev[s]['arms'][arm+'|F0']
        r0=v['2_action_rate_day_mean']['value']; r=ar['day_equal_rate']
        u0=v['1_U_increment_over_Cmed']['value']
        m0,m=u0/r0,u/r
        a1=(r-r0)*(m+m0)/2; a2=(m-m0)*(r+r0)/2
        check(u-u0,a1+a2)
        moves.append([s[-2:],arm,r0,r,m0,m,u0,u,u-u0,a1,a2])
        xy.append(u0)
    devdiag.append([*xy,xy[0]-xy[1],net-(xy[0]-xy[1])])
    diff.append([U[s][arm+'|'+variable]['value'] for variable in ('J_native','P_diff') for arm in ('S','N6')])
    assert all(z['support']==4081 for z in U[s].values())
    z=D['actual_J'][s];assert z['suppressed']['cells']==0 and len(z['cells'])==15
    totals=[[cell['counts']['windows'],count(cell,'S'),count(cell,'N6')] for cell in z['cells'].values()]
    assert [sum(v) for v in zip(*totals)]==[4081,aa['acted'],b['acted']]
    low=sum(max(0,p+q-nw) for nw,p,q in totals)
    high=sum(min(p,q) for nw,p,q in totals)
    aN,bN=aa['acted'],b['acted']
    co.append([abs(aN-bN),low,high,aN-high,aN-low,bN-high,bN-low,aN+bN-2*high,aN+bN-2*low,(aN+bN-2*high)/4081])
    for rank in range(1,6):
        cell=z['margins'][f'Q{rank}|all L']
        base,inc=(cell[k]['value'] for k in ('N6 - C-med','S - N6'))
        q5.append([s[-2:],rank,cell['counts']['windows'],count(cell,'S'),count(cell,'N6'),cell['J_native']['value'],base+inc,base,inc])
    for arm,key in [('S-PI-med','3_oracle_mean'),('R-native(med)','3_oracle_H_nat')]:
        v=h['systems'][s][arm];hh=v[key]['value'];gg=v['1_U']['value']
        gap.append([s[-2:],arm,v['2_action_rate_count']['acted'],hh,gg,hh-gg,v['5_share_of_acted_D<0']['value']])
    gs.append([tbl(k,'S',s) for k in (2,3,5)])
block('holdout X Y W2 a b DA off T_off b_A uniform-C',rows)
block('support E[AY] u_at_Delta u_equal Z_equal_split_A Z_half_W2',support)
block('S.n N.n strict.n n_removed raw_share_removed rN r1se mean_removed strict-N S-strict',r1,False)
block('ownN-diffN diffN-C ownS-diffS diffS-C',r2)
block('S2-strict S3-strict S5-strict',r3)
emit('Relative to 08: W2 difference=delta X+minus delta Y; share delta X')
for s,z in zip(ids[:2],rows[:2]):
    dx=z[0]-rows[-1][0];dy=rows[-1][1]-z[1];dn=z[2]-rows[-1][2]
    check(dx+dy,dn);emit(s[-2:],dn,dx,dy,dx/dn)
savg=tp('S-N6'); up=rowavg(r1)[8]
emit('strict shift on heldout, S-strict, fraction of W2, fraction of excess above Delta',up,savg-up,up/savg,up/(savg-delta))
emit('Only change 07 to strict: avg, further gain needed from 06 alone to reach Delta',savg-r1[1][8]/3,3*(savg-delta)-r1[1][8])
ws=w['descriptive']['N6-1se-N6']; w2=w['endpoints']['W2']['point']
emit('WOMD W2 Delta_W strict-N A95.lo hi S-strict',w2,w['thresholds']['delta_W_mm'],ws['point'],*ws['A95'],w2-ws['point'])
emit('heldout minus WOMD original, strict',savg-w2,savg-up-w2+ws['point'])
for i,s in enumerate(ids):
    emit('drop',s[-2:],'W2, b',*[avg(v[k] for j,v in enumerate(rows) if j!=i) for k in (2,4)])
emit('Dev to heldout, arm r0 r1 m0 m1 U0 U1 diff rate-term active-mean-term')
for z in moves:emit(*z)
block('dev X Y W2, heldout-minus-dev W2',devdiag)
block('AUC S-J N-J S-P N-P restricted eligible 4081',diff,False)
block('15 cells: |nA-nB| AB.lo hi Aonly.lo hi Bonly.lo hi mismatch.lo hi min.fraction',co,False)
emit('Actual-J bins: seed rank n #S #N J S-C N-C S-N conditional means (do not add)')
for z in q5: emit(*z)
emit('CL247 eligible 2455 per seed: seed arm acted ceiling realized gap raw-loss-rate|on')
for z in gap:emit(*z)
for i in range(2):emit('mean',gap[i][1],*rowavg([z[3:6] for z in gap[i::2]]))
emit('Q6 paired, k mean day.lo hi cluster.lo hi')
for arm in ('N6','S'):
    for k in (2,3,5):
        v=M[f'S_{k}-{arm}']['average']
        check(v['point'],avg(tbl(k,arm,s) for s in ids))
        for s in ids+['average']:
            check(tbl(k,'N6',s)-tbl(k,'S',s),tp('S-N6',s))
        if arm=='S':
            assert all(v[b][0]<0<v[b][1]<delta for b in ('day','cluster'))
        emit(arm,k,v['point'],*v['day'],*v['cluster'])
assert f['positive_k']==[2,3]
block('Q6 S2-S S3-S S5-S',gs)
# Derive descriptive increments only from the published, rounded multi-object rows.
v=read('cl1005_multi_object_autobot_dev/REPORT_CL1005.md').splitlines()
c=read('cl1183_gate_multiobj_womd_reading_and_heldout_prep/CHECK_CL1183_01.txt').splitlines()
c1,c2=[ast.literal_eval(c[i].split(' ',1)[1]) for i in [32,33]]
hp={}
for line in v[72:76]:
    z=[w.strip().split()[0] for w in line.strip('| ').split('|')]
    hp[z[0]]=list(map(float,z[1:3]))
emit('Posted scores, rounded. dataset k H Hp H/H1 Hp/H dH dHp dHp/dH dH-dHp')
for ds,t in [('dev',hp),('womd',{k:[c1[k],c2[k]] for k in c1})]:
    for k in ('2','3','5'):
        h0,p0=t['1'];hk,pk=t[k]
        emit(ds,k,hk,pk,hk/h0,pk/hk,hk-h0,pk-p0,(pk-p0)/(hk-h0),hk-h0-pk+p0)
sdev=rowavg(devdiag)[0]
aux=[float(v[i].strip('| ').split('|')[2].split()[0]) for i in [52,53,54]]
add=[float(x) for x in re.findall(r'\+(\d+\.\d+)',v[122].split('S_k')[-1])]
assert len(add)==3
emit('dev k add-S actual-S actual-add (rounded table inputs)')
for k,z,b in zip((2,3,5),add,aux): emit(k,z-sdev,b-sdev,b-z)
# Arithmetic identifiability check only. The following numbers are hypothetical.
# A,B, native difficulty rank, observed S,N, realized decomposition are fixed.
# Equal-weight Aonly, Bonly, both, neither. Shift only a non-executed N6 step.
for hidden in (0,12):
    p=[(1,0,4,hidden),(0,1,-1,2),(1,1,5,3),(0,0,-3,-2)]
    V=[avg([row[i]*row[j] for row in p]) for i in [0,1] for j in [2,3]]
    ss,sn,ns,nn=V
    check((ss-sn)+(sn-nn),ss-nn)
    check((ss-ns)-(sn-nn),avg((a-b)*(x-y) for a,b,x,y in p))
    emit('toy: hidden n, SS SN NS NN W2 SS-SN SN-NN interaction',hidden,*V,ss-nn,ss-sn,sn-nn,ss-sn-ns+nn)
emit('aggregate arithmetic checks passed')
