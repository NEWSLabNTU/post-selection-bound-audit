from inputs import H,T,read,eq,sha,json,re
from collections import Counter
from compare import eligible,read as roster,other
a=(H/'records/identity_r2.txt').read_text(encoding='utf-8-sig')
eq('identity checks',(a.count('ordered manifest expected'),a.count('binding_config expected'),'All three bound.' in a),(3,3,True))
p,b=read(142)
r=other/'REPORT_CL1120_B_r2.md'
c=(other/('CLAIMS_'+r.stem+'.txt')).read_text(encoding='utf-8-sig').splitlines()
eq('B r2',sha(r.read_bytes()),c[1].split()[-1])
eq('B receipt',c[-1],'RESULT: PASS')
for fn in ('m0_recordings.txt','dev_window_keys.txt'):
    d=sha((other/fn).read_bytes())
    eq(fn+' delivery',any(fn in x and x.endswith(d) and '| sha |' in x for x in r.read_text(encoding='utf-8-sig').splitlines()),True)
ids=roster(other/'m0_recordings.txt','9a5d78c999de8b7d2bd0a3859653575a3f5473a1f709d9ad826f141c7a255e98',False)
print('m0 distinct',len(set(ids)))
roots=json.loads(b[10])
arts={r['root_id']:r['artifact_sha256'] for r in roots}
counts=Counter()
shape=Counter()
for line in b[8].splitlines():
    r=json.loads(line)
    root=r['root_id']
    counts[root]+=1
    if r['artifact_sha256']!=arts[root] or r['h5_name']!='0.h5': raise ValueError(root)
    shape[tuple(sorted(r)),bool(re.fullmatch(r'train-s02-batch-\d{4}_sample-\d+-\d+-\d+',r['record_key']))]+=1
eq('root checks',dict(counts),{r['root_id']:r['h_count'] for r in roots})
print('f20 schemas and positional key counts',shape)
for path,raw in zip(p,b):
    print(path,'recording_id fields',raw.count(b'"recording_id"'),'recording-like IDs',len(re.findall(rb'\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+',raw)))
e2=(H/'records/e2.txt').read_text(encoding='utf-8-sig').splitlines()[-1]=='E-2 True'
print('E1 unknown (no WF recording mapping), E2',e2,'E3 eligible',eligible(None,e2))
print('END')
