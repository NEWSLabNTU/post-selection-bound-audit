"""Local report-only arithmetic. No access to trial rows, targets, processes, or networks.
Call from T5 with Python 3.9+; outputs go to stdout. All scores are millimetres.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction as Fr
from math import isclose
import re
files = {
 "fd2": "cl1329_keyan11/b2_1226/look_sec2_02_call01.txt",
 "fd4": "cl1329_keyan11/b2_1226/look_item4b_02_done.txt",
 "V242": "cl_mainline_gate_action_20261222/JOINT.txt",
 "Ea1902": "cl_mainline_board_dense_20261222/REVIEW.txt",
 "Fh425": "cl_mainline_private_20261226/wf_nuplan_heldout_join_20261231/external_readonly_reviews/verify_weighting_20270101.txt"
}
src = {k:Path(v).read_text(encoding='utf-8-sig').splitlines() for k,v in files.items()}
def line(k,i):
    return src[k][i-1]
def field(l,key):
    return float(re.search(r'(?:^| )'+re.escape(key)+r'=([^ ]+)',l).group(1))
def gain(t):
    """Best sample gain of one common choice per cell vs best common fixed method."""
    assert len(t)>0
    v=sum(abs(z) for z in t)-abs(sum(t))
    a=sum(max(0,z) for z in t)-max(0,sum(t))
    assert abs(v/2-a)<1e-9
    if len(t)<5:
        assert abs(max(sum(b*z for b,z in zip(row,t)) for row in product([0,1],repeat=len(t)))-max(0,sum(t))-a)<1e-9
    return a
def pair(d,ad):
    assert ad>=abs(d)-1e-9
    return (ad-abs(d))/2
print('Correcting for the stronger constant; all-window weights, choice per seed-window before pooling.')
v={}
for j,tag in enumerate(('AB-N','AB-W','WF-W')):
    w=line('V242',17+j).split()
    assert w[0]==tag
    d,ad=map(float,w[3:5])
    seeds=[line('V242',3+3*j+i).split() for i in range(3)]
    assert all(a[0]==tag for a in seeds)
    assert abs(ad-sum(float(a[10]) for a in seeds)/3)<1e-8
    v[tag]=pair(d,ad)
    print(f'{tag} D={d:.9f} abs={ad:.9f} full_choice={v[tag]:.9f}')
t=line('Ea1902',37).split(' DA-u ')[1].split()
d=sum(map(float,t[:2]))
ad=float(line('Ea1902',40).split(' fraction ')[1].split()[2])
print(f'DT-W D={d:.9f} abs={ad:.9f} full_choice={pair(d,ad):.9f}')
for name,i,j in [('NDPNet',40,324),('AutoBot',42,449),('Wayformer',44,577)]:
    l,r=line('fd2',i),line('fd4',j)
    assert f'{name} all n=5858' in l and f'{name} all corr=N6' in r
    d,da,o=[field(l,k) for k in ('W2','D_A','O')]
    u,fb=field(r,'comb_minus_corr'),field(r,'comb_minus_S')
    assert abs(d-da-o)<1e-10 and abs(fb-u+d)<1e-10
    cap=gain([u,da-u,o])
    print(f'{name} single_flag={gain([da,o]):.9f} U={u:.9f} I={da-u:.9f} Z={o:.9f} both_flags={cap:.9f} R-S={fb:.9f}', '(proxy only)' if name=='Wayformer' else '')
    if name=='Wayformer':continue
    if name=='AutoBot':
        print(f'AB-W reconstructed matched flags only. fractions cap={cap/v["AB-W"]:.9f} R-S={fb/v["AB-W"]:.9f}')
    rows=[r for r in src['fd4'] if r.startswith('I4B_LAYER '+name+' v')]
    assert len(rows)==10 and sum(field(w,'n') for w in rows)==5858
    # Each number is already averaged within each separate stratum. Use full precision.
    bins=[[field(w,'n')*z/5858 for z in [0.,field(w,'inc:N6|F0'),field(w,'inc:CG|F0'),field(w,'inc:S|F0')]] for w in rows]
    fixed=list(map(sum,zip(*bins)))
    assert abs(fixed[3]-fixed[1]-d)<1e-10
    print('C/N6/CG/S means',' '.join(f'{x:.9f}' for x in fixed))
    for k in (1,2):
        t=[b[3]-b[k] for b in bins]
        print(f' speed S vs {["C","N6","CG"][k]} pooled advantage={sum(t):.9f} bin_cap={gain(t):.9f} S loses in {[i for i,a in enumerate(t) if a<0]}')
        if k==1 and name=='NDPNet':print(f' ND gate share at most {cap/gain(t):.9f} (using speed as lower bound only)')
        if k==1 and name=='AutoBot':print(f' AB-W speed share={gain(t)/v["AB-W"]:.9f}')
    def split(k):
        return sum(max(b[:k]) for b in bins)
    print(f' 4-choice speed: best fixed={max(fixed):.9f} best bins={split(4):.9f} bin_cap={split(4)-max(fixed):.9f}')
    print(f' direct-only speed={split(3):.9f} gain_by_adding_S={split(4)-split(3):.9f} best_fixed_plus_S={max(fixed):.9f}')
    print(' winners',','.join(['C','N','G','S'][r.index(max(r))] for r in bins))
d,u,i,z=map(float,line('Fh425',44).split(']) ')[-1].split()[-4:])
gu=float(line('Fh425',46).split()[-4])
s=float(line('Fh425',12).split()[7])
assert abs(d-u-i-z)<1e-8 and abs(s-1.096764692)<1e-8
lu=(gu-u)/2
print(f'WF-N S vs N6 both-gate cap={gain([u,i,z]):.9f} S-only losses={lu:.9f} full-choice lower bound vs C={s+lu:.9f}')
# Exact counterexample: five independent signs, method S predicts p_a=(5+sum_{j!=a} Y_j)/10;
# baseline predicts zero, absolute loss. Other four out-of-fold score differences suffice.
all_gain=[]
full=[]
for y in product([-1,1], repeat=5):
    pred=[Fr(5+sum(y)-y[i],10) for i in range(5)]
    gaps=[abs(z)-abs(z-p) for z,p in zip(y,pred)]
    received=0
    for a in range(5):
        tr=[b for b in range(5) if b!=a]
        b=tr[0]
        recovered=10*abs(gaps[b])-5-sum(1 if gaps[j]>0 else -1 for j in tr[1:])
        assert recovered==y[a]
        received+=(gaps[a] if recovered>0 else 0)
    all_gain.append(received/5)
    full.append(max(0, sum(gaps)/5))
print('Toy only. 32 equiprobable worlds. Recovered signs=160/160. Leaky vs fixed zero',sum(all_gain)/32,'vs best empirical constant',sum(all_gain)/32-sum(full)/32,'honest population gain=0.')
