"""CL1240 r2. PC-only stratified draw from the public action-count manifest."""
import sys, json, csv, hashlib, random, platform
from pathlib import Path
from fractions import Fraction
assert __debug__ and sys.version_info[:2] == (3,9)
here=Path(__file__).resolve().parent
def take(p,expected):
    data=(here.parent/p).read_bytes()
    assert hashlib.sha256(data).hexdigest()==expected
    return data
take(r'cl1240_mtr_batch_bound_plan\PLAN_CL1240_MTR_WOMD08_BATCH_IMPACT_r2.md','eb4365a1b7fd03437dfc6fd2e20fc1027f9ee624c7ba4108a964872bb7e44c5b')
tab=take(r'cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv','c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506')
row,=[a for a in csv.DictReader(tab.decode().splitlines(),delimiter='\t') if a['seed']=='20261008']
assert row['host']=='139' and row['LEDGER.jsonl_sha256']=='0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55'
source=take(r'cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\formal_LEDGER_s08.jsonl',row['LEDGER.jsonl_sha256'])
items=[json.loads(line) for line in source.splitlines()]
assert len(set(r['window_id'] for r in items))==len(items)==5858
pops=[[],[],[]]
L=[]
for k,x in enumerate(items):
    n=x['n_actions']
    assert 0<n<=32 or (n>32 and (n-32)%31==0)
    z=0 if n<=32 else (n-32)//31
    L.append(z)
    pops[0 if z==0 else (1 if z<=3 else 2)].append(k)
assert list(map(len,pops))==[2611,307,2940]
rng=random.Random(2026121508)
picked=[]
for g,(pool,num) in enumerate(zip(pops,[8,24,32])):
    for k in rng.sample(pool,num):
        n=items[k]['n_actions']
        picked.append(dict(group=g,ordinal=k,L=L[k],rows=1+31*L[k],formal_count=n,
              global_weight=str(Fraction(len(pool),num*5858)),
              within_weight=str(Fraction(len(pool),num*(2940 if g==2 else 2918))),
              window_id=items[k]['window_id'],file=items[k]['file'],sha256=items[k]['sha256']))
assert len(set(a['ordinal'] for a in picked))==64
assert sum(Fraction(a['global_weight']) for a in picked)==1
details=dict(seed=2026121508,python=platform.python_version(),ledger=row['LEDGER.jsonl_sha256'],checkpoint=row['checkpoint_sha256'],selected=picked)
with (here/'BIND_TARGETS_64.json').open('xb') as f:
    f.write((json.dumps(details,sort_keys=True,indent=1)+'\n').encode())
out=['CL1240 r2 | 08 | Python '+platform.python_version()+' | random.Random(2026121508) | source '+details['ledger'],
     'group\tpopulation\tn\tper_window_global\tper_window_stratum\tsingle_calls\tformal_actions\tordinal_in_draw_order']
for g,pool in enumerate(pops):
    aa=[a for a in picked if a['group']==g]
    out.append('\t'.join(map(str,[('L=0','1<=L<=3','L>=4')[g],len(pool),len(aa),aa[0]['global_weight'],aa[0]['within_weight'],sum(a['rows'] for a in aa),sum(a['formal_count'] for a in aa),','.join(str(a['ordinal']) for a in aa)])))
out.append('total windows 64 | single_calls '+str(sum(a['rows'] for a in picked))+' | formal_actions '+str(sum(a['formal_count'] for a in picked)))
with (here/'DRAW_CL1240.txt').open('xb') as f:
    f.write(('\n'.join(out)+'\n').encode())
print('\n'.join(out))
