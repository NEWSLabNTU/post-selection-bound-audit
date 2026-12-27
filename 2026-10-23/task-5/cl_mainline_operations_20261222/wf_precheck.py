"""Offline review of the five-model board's outstanding Wayformer nuPlan row.
No connection, input listing, policy or label access. Not a production permit.
"""
from pathlib import Path
import hashlib, json, csv, re
from datetime import datetime
T = Path(__file__).resolve().parents[1]
F = T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330'
S = F/'split/pc22/sources/site241'
R = F/'wf_k31_day_mt/r2'
A = T/'cl1330_keyan10/wf/approval22'
K = T/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc'
DEV = T/'cl788_wayformer_ledger_stage_b/records'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(p, pin):
    assert p.is_file() and sha(p)==pin, p.name
    return p
def bound(p,n,pin):
    rows = list(csv.reader(verify(p,pin).read_text(encoding="utf-8-sig").splitlines(),delimiter="\t"))[1:]
    assert len(rows)==n==len(set(v[-1] for v in rows))
    decoded={}
    for role,pin,path in rows:
        f=(T/path).resolve()
        assert T in f.parents or (f.name in {'synthetic_validation.py','stat_inference.py'} and
            f.parents[1].name=='pretraining_readiness_2026-10-21')
        verify(f,pin)
        if p.name=='SOURCES.tsv':
            assert role not in decoded
            decoded[role]=(f,pin)
            if role.endswith('.py'):
                compile(f.read_bytes(),role,'exec')
    print(p.parent.name,p.name,n,'matched',sha(p))
    return decoded
p1=bound(S/'SOURCES.tsv',50,'e3254f837fefc5c80ffc8fd520d9d08efb86feee90d39f6b499cd29575e034bf')
p2=bound(S/'close_r2/SOURCES.tsv',50,'a7603159aa9b2188246a8c604c8932f35e9b9dfae6f905d2da1c946e2e956062')
assert set(p1)==set(p2) and [k for k in p2 if p2[k][1]!=p1[k][1]]==['phase.py']
a0=p1['phase.py'][0].read_bytes().splitlines()
a1=p2['phase.py'][0].read_bytes().splitlines()
assert len(a1)==len(a0)+1 and a1[:178]+a1[179:]==a0 and b'channel.finish(result)' in a1[178]
print('Closure delta checked. Only confirmation of channel completion was added.')
old=(verify(T/'cl447_wayformer_train_h5_build/REPORT_CL447_SUPPLEMENT_14.md','63de16690c021c1145abae74b5813a9a5f52334dab81a8ca5943bf1961347a92')).read_text(encoding='utf8').splitlines()
writer=p2['build142.py'][0].read_text(encoding='utf8')
assert 'newslab-server-241' in old[53]
for i in (60,61,62,63):
    pin, = re.findall('[a-f0-9]{64}',old[i-1])
    assert pin in writer
print('CL447 development build 241, base, config, entry and native source pins match')
m='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
ev=T/'cl471_wayformer_training/remote/ssh142_log/3261_10.2.15.142'
meta=json.loads((ev/'meta.json').read_bytes())
assert meta['rc']==0 and meta['stdout_sha256']==sha(ev/'stdout.txt') and m in (ev/'stdout.txt').read_text(encoding='utf8')
wall=[]
for name,pin in zip(['s20261006_formal_first_readback/formal_gpu.json','S07_FORMAL_AVAILABLE_BINDINGS_20261205.json','S08_STATUS_20261205_03_RAW.txt'],[
'454abe58bee86252fa9da18dc5c5849aa22b258539d76b551051d8c9c76d866b',
'37728d09cc86370983e06b2e290ffd05a2cf64e1bfae60f525df468472571722',
'1a8eb75d2782252776042048f6e5dc4bd01f2d5bfed9a6c5eceb0e10bbb10a1a']):
    dev=verify(DEV/name,pin).read_text(encoding='utf8')
    assert set(re.findall(r'MIG-[0-9a-f-]{36}',dev))=={m}
    t,=set(float(x) for x in re.findall('"wall_seconds"\\s*:\\s*([0-9.]+)',dev) if float(x)>1000)
    wall.append(t)
print('All development forwards match the MIG identifier in #3261. Runtime equivalence not asserted.')
print('Historical forward stage wall seconds',wall,'linear 4817/2915 proxy hours',round(sum(wall)*4817/2915/3600,3))
d=json.loads(verify(A/'desk22.json','9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48').read_bytes())
assert d['desk_only'] and not d['approval'] and not d['archive_attested_independently'] and len(d['versions'])==5
seeds=[20261006,20261007,20261008]
assert [v['system'] for v in d['systems']]==seeds
for v,first in zip(d['systems'],[10266,10272,10277]):
    assert v['checkpoint_epoch']==150 and v['evidence']=='ACCOUNTED_DECLARATION_ONLY'
    for tag,num in [('first_log',first),('exit_log',first+1)]:
        assert v[tag][0]==num
        verify(T/f'cl131_post_seed2_tools/phase_b/ssh_log/{num}_10.4.42.241/stdout.txt',v[tag][1])
print('Five frozen versions, three epoch-150 systems, six evidence hashes. Declaration only.')
p=verify(K/'WF241_OWN_BASE_CATALOG.json','c5f56c9bc4e241d1d71f334624e3a61cdcb2a13b63b1678bd470c786e90f4fb4')
cat=json.loads(p.read_bytes())
for path,pin in cat['pc_sources_sha256'].items():
    assert T in (T/path).resolve().parents
    verify(T/path,pin)
groups=cat['learned']+cat['hcv']
assert len(groups)==9 and {(row['system'],row['policy']) for row in groups}=={(s,p) for s in seeds for p in ('P_del','G_direct','H_cv')}
allfiles={k:v for row in groups for k,v in row['files'].items()}
assert len(allfiles)==33 and len([x for x in allfiles.values() if x])==3
print('33 named entries, 3 historical selection pins. No runtime or deployment claims.')
bound(R/'BINDINGS.tsv',36,'6714c6566573d34ac24f1493daab512d903bb3fd09721080aa880cca16858fc0')
for filename in ('joined_02.txt','five_city.txt','first_run.txt'):
    row=json.loads((R/filename).read_text(encoding='utf8').splitlines()[-1])
    assert row['synthetic_only'] and row['systems']==3 and row['actions_each']==10952
    if filename=='joined_02.txt':
        assert row['days_each']==101 and row['folded_cells']==64 and row['stopped_on_changed_seal'] and row['missing_not_zero']
    else:
        assert row['replicates']==10000 and row['effects']==16 and row['cells']==64 and row['nonfinite_keeps_support']
assert 'SYNTHETIC_ONLY PASS L=0,1,19,20,44,45' in (R/'edge_run.txt').read_text(encoding='utf8')
print('Matched synthetic 3 x 101, 10952 actions each, 16 effects, 64 cells, 10000 resamples and boundary tests.')
