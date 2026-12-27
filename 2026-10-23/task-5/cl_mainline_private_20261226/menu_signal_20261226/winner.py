from pathlib import Path
from hashlib import sha256
from itertools import product
from collections import Counter
from decimal import Decimal as D
import math,re,csv,io
P={"p155":["cl155_seed2_posthoc_analyses/cl155_posthoc.py","4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640"],"wid0":["cl182_seed1_scoring_store_b6/results/r241/posthoc/s1/cl155_A/out/T1_A1_good_action_width.csv","a50596804c8ee9afe9399cf12a3e80e032ef10d6ced01884e9231571d47dc27f"],"wid1":["cl155_seed2_posthoc_analyses/results/out/T1_A1_good_action_width.csv","4b99b1389996ed2fbc47241f4f1e9fc9d7095992a931c2e0579632071ca6832c"],"wid2":["cl169_seed3_posthoc_replication/results/s3/cl155_A/out/T1_A1_good_action_width.csv","14e7a75e62ce4c8b6e1bbf714ca6742228fb6709d1db3843c26459989adf49ba"],"p168":["cl168_cross_seed_s2_s3/cl168_cross.py","ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902"],"rc183":["cl183_seed1_cross_seed_and_slices/REPORT_CL183.md","12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085"],"r259":["cl259_direction_prior_selection_controls/REPORT_CL259.md","0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37"]}
def check(k,x,r):
    print(k,'observed',x,'expected',r)
    if x!=r: raise ValueError(k)
docs={}
for k,(p,h) in P.items():
    b=Path(p).read_bytes();check(k,sha256(b).hexdigest(),h)
    docs[k]=b.decode('utf-8-sig')
def tab(k,i):return [x.strip() for x in docs[k].splitlines()[i-1].strip(' |').split('|')]
m=D(re.search(r'M_REF\s*=\s*([0-9.]+)',docs['p155']).group(1))
N=int(tab('rc183',69)[9].split('/')[0])
ab=[int(tab('rc183',70)[i]) for i in (3,5,7)]
same=[int(tab('rc183',69)[i]) for i in (3,5,7)]
check('same cases all pairs', [tab('rc183',t)[i] for t in [69,70] for i in (9,10,11)], [str(N)+'/40']*6)
# complete enumeration of three labels, fourth state = abstain
cnt=0
for a in product(range(4),repeat=3):
    counts=Counter(a)
    pair=sum(v*(v-1)//2 for v in counts.values())
    check('max matching votes <= 1+equal pairs '+str(a),max(counts.values())<=1+pair,True)
    cnt+=1
print('enumerated',cnt,'seed triples')
b=sum(same)+sum(ab)
bound=N+b
print('case count, same-action pairs, co-abstentions, at least all distinct, percentage',N,same,ab,N-b,100*(N-b)/N)
print('joint prediction upper for exact labels',bound,'out of',3*N,'percent',100*bound/(3*N),'miss at least',3*N-bound,100*(3*N-bound)/(3*N))
qcount=[];qualified=[];gaps=[]
for k in ['wid0','wid1','wid2']:
    rows=list(csv.DictReader(io.StringIO(docs[k])))
    def find(item,stat):
        a=[r for r in rows if r['item']==item and r['stat']==stat and r['stratum']=='all' and r['metric']=='Top-1 ADE']
        check(k+' '+item+' '+stat,len(a),1)
        return a[0]
    w=find('f_pos','day-equal mean')
    check('support count',int(w['n_windows']),N)
    q=find('rel_gap distribution','Q1')
    check('quantiles',q['note'],'window distribution, numpy.quantile linear')
    n=int(q['n_windows'])
    check('H>m N',n,int(find('f_90','day-equal mean')['n_windows']))
    g=D(q['value'])
    check('relative gap smaller than abstention',0<g<=1,True)
    # ascending linear quantile at p=1/4, 0-based. Positions ceil((n-1)/4), ..., n-1 meet Q1.
    meet=n-math.ceil((n-1)/4)
    qcount.append(meet);qualified.append(n);gaps.append(g)
    print('A1',k,'Nhigh Q1 at_least_Q1 f50 n50',n,g,meet,find('f_50','day-equal mean')['value'],find('n_50','day-equal mean')['value'])
hi=sum(qualified)
ker=sum(qcount)
miss=ker-bound
print('H>m events, missed at least, missed percent',hi,hi-bound,100*(hi-bound)/hi)
print('Q1 good events >=',ker,'missed among them >=',miss,'percent of H>m >=',100*miss/hi,'min relative loss',min(gaps),'min absolute mm if no-op included',min(gaps)*m,'min windows',math.ceil(miss/3))
# Illustrations from reviewer: in 1D with targets -1 or +1
z=[-1,1]
for p,v,g in [(1.5,-.5,[2,-1]),(.5,-1.5,[1,-2])]:
    check('ADE counterexample with '+str(p),[abs(t-p)-abs(t-v) for t in z],g)
n=D(tab('r259',55)[1].split()[0]);d=D(tab('r259',43)[1].split()[0])
print('subset main ratio',n,d,n/d,'reported line 69',tab('r259',69)[1])
print('RESULT: PASS')