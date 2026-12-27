"""Grouped ordinal AUC with fixed denominator, plus aggregate-only policy checks."""
from pathlib import Path
import json
from fractions import Fraction as F
from statistics import mean
base=Path(__file__).resolve().parent.parent
def read(p):return json.loads((base/p).read_text(encoding="utf8"))
reg=Path("cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered")
q=read(reg/"difficulty.json")["actual_J"]
auc=read(reg/"b2_auc.json")
dev=read("cl259_direction_prior_selection_controls/results/real/out/SUMMARY.json")["results"]
ids=['20261006','20261007','20261008']
def show(*args):print(" ".join(f"{float(x):.8f}" if isinstance(x,(F,float)) else str(x) for x in args))
show("Raw quintile pair contributions above 0.5; ties within bin. NOT continuous day-weighted AUC.")
show("seed arm registered grouped touch_Q1 touch_Q2_not_Q1 only_Q3to5 contribution_sum")
for s in ids:
    cells=[q[s]['margins'][f'Q{k}|all L'] for k in range(1,6)]
    dif=[]
    for name in ('S','N6'):
        Ns=[c['counts']['windows'] for c in cells]
        raw=[n*c[name+'_rate']['raw'] for n,c in zip(Ns,cells)]
        a=[round(x) for x in raw]
        assert all(abs(x-y)<1e-8 for x,y in zip(a,raw))
        b=[n-i for n,i in zip(Ns,a)]
        assert sum(Ns)==auc[s][name+'|J_native']['support']==4081
        size=sum(a)*sum(b)
        terms=[F(sum(a[j]*b[i]-a[i]*b[j] for j in range(i+1,5)),2*size) for i in range(5)]
        grouped=F(1,2)+sum(terms)
        assert grouped==F(sum(a[j]*(2*sum(b[:j])+b[j]) for j in range(5)),2*size)
        z=[terms[0],terms[1],sum(terms[2:])]
        show(s,name,auc[s][name+'|J_native']['value'],grouped,*z,sum(z))
        dif.append(z)
    dz=[x-y for x,y in zip(*dif)]
    show(s,"S-N6","--",sum(dz),*dz,sum(dz))
show("Development. Each seed: act counts and number of its five folds with alpha=0.1.")
for arm in ['S','Sdir','S+','Sperm','Sdonor','N6','N1','N2']:
    k=arm+'|F0'
    rec=[dev['systems'][s]['arms'][k] for s in ids]
    show(arm,*(r['2_action_rate_count']['acted'] for r in rec),'alpha=.1',*(sum(f['chosen']['alpha']==.1 for f in dev['per_fold'][s][k]) for s in ids),'mean',mean(r['1_U_increment_over_Cmed']['value'] for r in rec))
for name in ['d: S_dir(F0) - S(F0)','d: S+(F0) - S(F0)','d: S(F0) - S_perm(F0)','E7: S(F0) - S_donor(F0)','K6: S(F0) - N6(F0)']:
    r=dev['average']['pairs'][name]['1_U']
    show(name,r['value'],r['band']['low'],r['band']['high'])
show('done')
