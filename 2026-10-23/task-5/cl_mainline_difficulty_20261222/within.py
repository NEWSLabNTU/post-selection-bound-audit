"""Partial identification from aggregate counts and means. Full-day weight in all identities.
From project root, python -IB -X utf8 cl_mainline_difficulty_20261222/within.py
No network, individual records or sampling.
"""
from pathlib import Path
import hashlib, json, statistics as st, math, sys
root=Path(__file__).resolve().parents[1]
pins={11: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/action_rates.json', '6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001'), 12: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/contrasts_theta.json.indexed', 'bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce'), 14: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/coverage.json', '567f97c7d5684a67641f10dd1e33fef2710260a2bd44f4cd1f9debf60c651b3e'), 16: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/speed.json', '2b7af28e662b820e9ad306f79267e8b61072d8b9c60a36084a65a86c5aaba10f'), 18: ('cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt', 'd1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf'), 77: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/difficulty.json', 'be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc'), 764: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/b2_auc.json', '8f8ada3082bfcee84ee01e5a028c46774ea666da16580b63a9143fa9e9b8d335'), 772: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/o10.json', '4a5aa89dd57884e80855490ccc2da6884ce64fc5088c31240bf7998173f6f703')}
def read(i):
    f,h=pins[i]
    b=(root/f).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h,(i,h)
    return b.decode('utf-8-sig')
def j(i):return json.loads(read(i))
def check(a,b,tol=1e-8):assert abs(a-b)<tol,(a,b)
def emit(*v):print(*(f'{x:.10f}' if type(x) is float else x for x in v))
ks=['20261006','20261007','20261008']
mean=st.fmean
print('Python',sys.version.split()[0],'descriptive, full-precision inputs, no random draws')
s=j(18)['supplement'];rates=j(11);c=j(14);main=j(12)['tables']
dif=j(77);spe=j(16)['bands'];auc=j(764);ordr=j(772)
days=c['effective_days']; cap=20; n=c['eligible']; T=days*cap; slack=T-n
assert days==c['recordings']==c['split_vehicle_days']==243
assert n==4817 and slack==43 and c['replaceable']==4081
assert T==4860 and n-c['L0_windows']==4081
def bin_count(g,arm):
    z=g[arm+'_rate'];r=z['raw']*g['counts']['windows']
    check(r,round(r))
    assert all(g['counts'][i]==z['day_equal'][i] for i in ['windows','days','recordings'])
    return round(r)
def parse(cells,r,expect):
    out=[]
    for name,g in cells.items():
        w=g['counts']['windows'];d=g['counts']['days']
        assert w>=d>=1 and d==g['counts']['recordings']
        assert w<=cap*d and all(g['N6 - C-med'][m]==g['counts'][m] for m in ['days','windows','recordings'])
        a=bin_count(g,'S');f=bin_count(g,'N6')
        assert 0<=a<=w and 0<=f<=w
        out.append((name,w,d,a,f,g['N6 - C-med']['value']))
    assert sum(v[1] for v in out)==expect
    for i,arm in [(3,'S'),(4,'N6')]:
        assert sum(v[i] for v in out)==r[arm]['acted']
    return out
def bound(rows,surplus,sgn,amount,verbose=False):
    # Assign all spare mass to S in a cell, one cell at a time. This is a relaxation.
    coeff=[(a+surplus)/(w+surplus) if a else 0. for name,w,d,a,f,y in rows]
    forced=[max(0.,sgn*y)*d/T for name,w,d,a,f,y in rows]
    assert sum(forced)<=amount+1.e-8
    best=max(coeff)
    z=best-sum((best-v)*b for v,b in zip(coeff,forced))/amount
    # Independent calculation: fill compulsory amounts, place all leftover in the highest-rate bin.
    check(z,(sum(v*b for v,b in zip(coeff,forced))+best*(amount-sum(forced)))/amount)
    return rows[coeff.index(best)][0],best,sum(forced),z
print('AUC fit S_P F_P S_J F_J spearman_P_J')
for k in ks:
    assert all(v['support']==4081 and v['excluded']==0 for v in auc[k].values())
    assert ordr[k]['counts']['windows']==4081
    emit('AUC',k,*(auc[k][q]['value'] for q in ('S|P_diff','N6|P_diff','S|J_native','N6|J_native')),ordr[k]['value'])
print('WITHIN fit G sign top_cell max_rate compulsory_mm mixed_cap eta gap gap_mm relaxed_cap43')
print('COMMON fit n_Fonly_min_by_P_J_speed max_common_share_in_F etaPlus etaMinus etaAbs min_avgPlus_ratio min_avgMinus_ratio min_avgAbs_ratio')
allbounds=[]
for i,k in enumerate(ks):
    row=rates[k];c0=s['contribution_mm'][k]
    y=main['N6-C-med'][k]['point'];D=main['S-N6'][k]['point']
    off=D-c0['D_A'];check(off,c0['off_signed'])
    u=(c0['T_off']-off)/2;v=(c0['T_off']+off)/2
    assert min(u,v)>0
    gain=s['gain21_tables']['gain_appendix_mm'][i]
    assert gain[1]==[int(k)] and gain[2]=='mm'
    hn=gain[4]
    pos,neg=y+hn,hn
    eta=[1-u/pos,1-v/neg,1-(u+v)/(pos+neg)]
    check(eta[0]*pos+eta[1]*neg,eta[2]*(pos+neg))
    check(eta[0]*pos-eta[1]*neg,y+off)
    ss,fs=[T*row[arm]['day_equal_rate']-row[arm]['acted'] for arm in ('S','N6')]
    assert 0<=min(ss,fs)<=max(ss,fs)<=slack
    emit('AMOUNTS',k,pos,neg,u,v,ss,fs)
    collections=[]
    for part in ['P_diff','actual_J']:
        rows=parse(dif[part][k]['cells'],row,4081)
        assert len(rows)==15
        collections.append(rows)
        for side,amount,frac in [(1,pos,eta[0]),(-1,neg,eta[1])]:
            top,m,must,z=bound(rows,ss,side,amount)
            ignored=bound(rows,slack,side,amount)[-1]
            assert z<=ignored+1e-8
            emit('WITHIN',k,part,'+' if side>0 else '-',top,m,must,z,frac,frac-z,(frac-z)*amount,ignored)
            allbounds.append((frac-z,frac-ignored,frac-m))
        if part=='P_diff':
            for g,w,d,a,f,y in rows:
                if g=='Q5|L>=53':emit('Q5check',k,w,a,d,ss,(a+ss)/(w+ss))
    collections.append(parse({b:g[k] for b,g in spe.items()},row,4817))
    only=[sum(max(f-a,0) for name,w,d,a,f,y in rows) for rows in collections]
    fmass=row['N6']['day_equal_rate']*T
    upper=min(sum(min(a,f) for name,w,d,a,f,y in rows)+min(ss,fs) for rows in collections)/fmass
    upper2=min(1-max(only)/fmass,(row['N6']['acted']-max(only)+ss)/fmass)
    check(upper,upper2)
    ratio=[e*(1-upper)/(upper*(1-e)) for e in eta]
    assert min(ratio)>1
    emit('COMMON',k,*only,upper,*eta,*ratio)
print('min gap signed and loose gap with full 43-window spare weight; without forced masses')
emit('MIN',*(min(v[h] for v in allbounds) for h in range(3)))
# Two conditional-null synthetic worlds. Both have identical Y, E(X), E(A), eta and gross X, but unequal selection gains.
# F=1, Y=+6 or -6 with equal probabilities on hard, +1 or -1 on easy, prevalence 1/2 each.
# A is independent given latent class: 90% on hard, 10% on easy. Fractions implemented by repeated deterministic types.
for same in [1,-1]:
    z=[(scale,sign*scale,a,sign*scale*a*same) for scale in (1,6) for sign in (1,-1) for i in range(10) for a in [int(i<(9 if scale==6 else 1))]]
    p=mean(a for g,y,a,x in z)
    rates2=[]
    for sg in [1,-1]:
        rates2.append(sum(a*max(sg*y,0) for g,y,a,x in z)/sum(max(sg*y,0) for g,y,a,x in z))
        for val in [1,6]:
            vals=[(a,max(sg*y,0)) for g,y,a,x in z if g==val]
            check(mean(a*b for a,b in vals),mean(a for a,b in vals)*mean(b for a,b in vals))
    emit('SYNTHETIC',same,p,*rates2,mean(x for g,y,a,x in z),mean(y for g,y,a,x in z),mean(abs(x-y) for g,y,a,x in z),mean(max(x,y) for g,y,a,x in z))
