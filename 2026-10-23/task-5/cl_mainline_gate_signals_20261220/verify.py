"""Only previously released aggregates, local arithmetic, no model or case data."""
import math,json,ast,re
from statistics import mean
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(p): return (root/p).read_text(encoding='utf-8-sig')
def load(p): return json.loads(read(p))
def out(*items): print(' '.join(f'{v:.6f}' if isinstance(v,float) else str(v) for v in items))
def chk(x,y): assert abs(x-y)<1e-8,(x,y)
reg=Path('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered')
J=load(reg/'difficulty.json')['actual_J']
auc=load(reg/'b2_auc.json')
rates=load(reg/'action_rates.json')
speed=load(reg/'speed.json')['bands']
ids=['20261006','20261007','20261008']
def concordance(nums,totals):
    # Score is increasing quintile, outcome is action on/off, unweighted counts.
    pos=sum(nums);neg=sum(totals)-pos
    below=sum(c*sum(t-n for n,t in zip(nums[:i],totals[:i])) for i,c in enumerate(nums))
    ties=sum(c*(t-c) for c,t in zip(nums,totals))
    return (below+.5*ties)/(pos*neg)
out('G1 eligible held-out. S/N6 published weighted AUC for J and Pdiff; counts are unweighted.')
out('seed q n nS nN rawS rawN wS wN J H C-S0 Jc S-C N-C W2 minStepS maxStepS minStepN maxStepN rateTerm mixTerm')
for s in ids:
    cells=[J[s]['margins'][f'Q{i}|all L'] for i in range(1,6)]
    out(s,'AUC',*[auc[s][b+'|'+k]['value'] for k in ('J_native','P_diff') for b in ('S','N6')])
    counts=[[],[]];tot=[];bounds=[]
    for i,q in enumerate(cells,1):
        ns=q['counts'];tot.append(ns['windows'])
        def val(t):
            item=q[t]['day_equal'] if t.endswith('_rate') else q[t]
            assert all(item[k]==ns[k] for k in ('windows','days','recordings'))
            return item['value']
        raw=[q[b+'_rate']['raw'] for b in ('S','N6')]
        for arr,r in zip(counts,raw):
            c=round(ns['windows']*r);chk(c,ns['windows']*r);arr.append(c)
        pa,pb=val('S_rate'),val('N6_rate')
        j,h,c=val('J_native'),val('H_native'),val('C-med - S0')
        jc=j-c;y=val('N6 - C-med');d=val('S - N6');x=d+y
        # per-query ADE step is zero when off, and lies between
        # |J_c - J_arm| and J_c + J_arm. Common cell weights before division.
        ls,us=abs(x)/pa,(2*jc-x)/pa
        ln,un=abs(y)/pb,(2*jc-y)/pb
        assert 0<=ln<=un and 0<=ls<=us;bounds.append((ln,un))
        m1,m2=x/pa,y/pb
        rate=(pa-pb)*(m1+m2)/2;mix=(pa+pb)*(m1-m2)/2
        chk(rate+mix,d)
        out(s,i,ns['windows'],counts[0][-1],counts[1][-1],*raw,pa,pb,j,h,c,jc,x,y,d,ls,us,ln,un,rate,mix)
    for arm,nums in zip(('S','N6'),counts):
        assert sum(nums)==rates[s][arm]['acted'] and sum(tot)==auc[s][arm+'|J_native']['support']==4081
        out(s,arm,'nAct',sum(nums),'raw-AUC grouped J all | Q2:5 | Q3:5',*[concordance(nums[i:],tot[i:]) for i in (0,1,2)])
    out(s,'Q5/Q1 lower-bound on ratio of mean N-step given act',bounds[4][0]/bounds[0][1])
out('G2 reported v0 bands: seed, band, all n, native J, raw S and N rates incl nonreplaceable')
for s in ids:
    for key in ('v0<0.5','0.5<=v0<5','v0>=5'):
        m=speed[key][s]
        out(s,key,m['J_native']['windows'],m['J_native']['value'],m['S_rate']['raw'],m['N6_rate']['raw'])
out('G3 development: per-fold alpha match, lambda, thresholds (S,N)')
dev=load('cl259_direction_prior_selection_controls/results/real/out/SUMMARY.json')['results']
for s in ids:
    ss,nn=[dev['per_fold'][s][b+'|F0'] for b in ('S','N6')]
    assert len(ss)==len(nn)==5
    for i,(m,n) in enumerate(zip(ss,nn)):
        a,b=m['chosen'],n['chosen'];assert a['alpha']==b['alpha']==0.1
        out(s,i,a['alpha'],b['alpha'],a['lam'],a['tau'],b['tau'])
out('G4 gains vs C: S, Srand58, N6, W2, Rand58-N6, Rand58/S, (Rand58-N6)/W2')
cols=[]
for s in ids:
    arm=dev['systems'][s]['arms']
    cols.append([arm[k+'|F0']['1_U_increment_over_Cmed']['value'] for k in ('S','Srand58','N6')])
for s,(x,r,y) in zip(ids+['equal'],cols+[[mean(v) for v in zip(*cols)]]):
    out(s,x,r,y,x-y,r-y,r/x,(r-y)/(x-y))
for arm in ['S','Srand58','N6']:
    out(arm,'forwards all/eligible',*[mean(dev['systems'][s]['arms'][arm+'|F0']['forwards'][k] for s in ids) for k in ('mean_all','mean_replaceable')])
out('G5 CL253 C2 published rounded: coverage, gnat, gsw, gsw-gnat and paired band')
p=read('cl253_swap_information_final_and_cg_f1/REPORT_CL253.md').splitlines()
num=lambda x:[float(y) for y in re.findall(r'[+-]\d+\.\d+',x.replace('−','-'))]
for i,r in enumerate((.02,.05,.10,.20),2):
    a,b=[num(p[k].split('|')[i]) for k in (450,451)];assert len(b)==6
    assert abs(b[0]-a[0]-b[3])<=.00101
    out(r,a[0],b[0],*b[3:])
out('G6 rounded mean inputs. dataset k H Hp gap delta_H delta_Hp delta_gap delta_gap/delta_H S_k-S')
d=read('cl1005_multi_object_autobot_dev/REPORT_CL1005.md').splitlines()
w=read('cl1183_gate_multiobj_womd_reading_and_heldout_prep/CHECK_CL1183_01.txt').splitlines()
hv={}
for line in d[72:76]:
    z=[w.strip().split()[0] for w in line.strip('| ').split('|')];hv[z[0]]=list(map(float,z[1:3]))
a,b=[ast.literal_eval(w[i].split(' ',1)[1]) for i in (32,33)]
hw={k:(a[k],b[k]) for k in a}
for ds,table,extra in [('dev',hv,[num(d[i])[0] for i in (52,53,54)]),('womd',hw,[float(w[i].split('point ')[1].split()[0]) for i in (7,9,11)])]:
    x0,y0=table['1']
    for k,gain in zip(['1','2','3','5'],[0]+extra):
        x,y=table[k];u=x-x0;v=y-y0
        out(ds,k,x,y,x-y,u,v,u-v,(u-v)/u if k!='1' else 'NA',gain)
    out(ds,'5 minus 3 gap, gain',table['5'][0]-table['5'][1]-table['3'][0]+table['3'][1],extra[2]-extra[1])
out('G7 toy cases only: fixed projection 4, step 6. one frame absolute error vs same inner product.')
for r in [(4,0),(4,30)]:
    out(r,'estimated reduction',math.hypot(*r)-math.hypot(r[0]-6,r[1]))
out('done')
