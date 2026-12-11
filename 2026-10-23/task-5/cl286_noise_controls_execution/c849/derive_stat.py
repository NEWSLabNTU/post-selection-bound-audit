"""Derive per-role measurements only from saved Linux stat metadata."""
from pathlib import Path, PurePosixPath as P
import hashlib,json
D=Path(__file__).resolve().parent
raw=D/'STAT_stat.stdout'
j=json.loads(raw.read_bytes());assert j['nice']==19
files=dict(j['files']);assert len(files)==len(j['files'])
base='cases/N/'
work=base+'truth_run_01/'
seeds=('20261006','20261007','20261008')
roles=['A1','A2','A3']+[a+str(i) for i in range(1,7) for a in ('B','C')]
def unique(prefix,suffix):
    entries=[p for p in files if p.startswith(prefix) and p.endswith('/'+suffix)]
    assert len(entries)==1,(prefix,suffix,entries)
    return entries[0]
by={}
for role in roles:
    n=int(role[1:])-1
    durable=[unique(base+'data/continuation/',role+'.result.json'),work+role+'.result.json',work+role+'.actual.json']
    if role[0]=='A':
        other=[unique(base+'data/raw_gains/',role+'.npz')]
        assert P(durable[0]).parent.name==P(other[0]).parent.name
    else:
        output=base+'data/N2/'+seeds[n//2]+'/'+str(n%2)+'/'
        prefix=output+('scoring/' if role[0]=='B' else 'desc/')
        other=[p for p in files if p.startswith(prefix)]
        assert other,prefix
        if role[0]=='B':other.append(output+'scoring.sha256')
    metadata=[work+role+s for s in ('.opened.json','.draft.json','.acknowledged.json')]
    rows=lambda ps:[dict(path=p,bytes=files[p]) for p in ps]
    by[role]=dict(three=rows(durable),other_s1_products=rows(other),auxiliary_metadata=rows(metadata),three_bytes=sum(files[p] for p in durable),sum_s1_outputs=sum(files[p] for p in durable+other),sum_including_aux=sum(files[p] for p in durable+other+metadata))
max3=max(v['three_bytes'] for v in by.values())
largest=max(v['sum_s1_outputs'] for v in by.values())
s=dict(three_max=max3,three_role=[k for k,v in by.items() if v['three_bytes']==max3],cap=64*2**20,check_five_times_three_max=5*max3,within_one_fifth=5*max3<=64*2**20,max_role_bytes=largest,largest_role=[k for k,v in by.items() if v['sum_s1_outputs']==largest],reserve=5*largest)
with (D/'STAT_DERIVATION.json').open('x') as f:json.dump(dict(source_sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),summary=s,rows=by),f,indent=2)
print(json.dumps(s));assert s['within_one_fifth']
