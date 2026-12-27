"""Collect static Q6 issue material. No session, signature, ledger or resource assertion."""
from pathlib import Path
import hashlib,json,os
d=Path(__file__).resolve().parent
t=d.parents[1]
h=lambda b:hashlib.sha256(b).hexdigest()
def fixed(rel,digest):
    p=t/rel
    raw=p.read_bytes()
    if h(raw)!=digest:raise ValueError(rel)
    return raw
base='cl1330_hp_origin/'
pc=base+'pc30_r2/'
cold=base+'site30/delivery1/'
refs={
'operator':['cl1330_keyan10/q6/OWNER.txt','8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069'],
'origin':[base+'records_r2/ORIGIN_Q6_10122.txt','e940c7de9da3170cd59e54f7724717e73dd96ec52cbe8866300d1be09a608db3'],
'review':['cl1005_multi_object_autobot_dev/heldout_port/cl1330_q6/records/review_desktop03.tsv','e64938c75130dc3f63f29cb70fa389109b1eed542d79cf5e199d7105feb1ff78'],
'mounts':[cold+'mount30.json','d2975d726a4a8aff2318584ba848ee2173a40a389b0010bccee6408baf8a3d58']}
r={k:fixed(*x) for k,x in refs.items()}
pins=json.loads(fixed(cold+'pins.json','e433193255384957efcea51ad05428a6e27fc107963561f094be51a85553e57c'))
lines=[s.split('\t') for s in r['review'].decode('utf-8').splitlines()[1:]]
paths={q:sha for q,sha,*_ in lines if q.endswith('.py') and not q.endswith('desktop_chain3.py')}
for key,digest in pins.items():
    if key.startswith('outer/site/custody30/') or key in ('outer/exchange30.py','outer/relay30.py'):
        name=pc+key[6:]
        if paths.setdefault(name,digest)!=digest:raise ValueError(name)
for rel,digest in paths.items():fixed(rel,digest)
e=fixed('cl131_post_seed2_tools/phase_b/ssh_log/10119_10.4.42.241/stdout.txt',
        '8ccf946fa1bfe09f50b5947ec5a04f28c1bc03545939a1bc57d240d42e8d752f')
choices={v[1]:dict(config_sha=v[2],release_sha=v[3]) for v in map(str.split,e.decode().splitlines()) if v and v[0]=='branch/config/release'}
if set(choices)!={'A','C'}:raise ValueError('offer')
raw=json.dumps(dict(evidence=refs,desktop=paths,options=choices,scope='AutoBot-nuPlan-heldout-multi-entry-2',
                    operator='Research10'),allow_nan=False,sort_keys=True,separators=(',',':')).encode()
with (d/'desk_material.json').open('xb') as f:
    f.write(raw); f.flush(); os.fsync(f.fileno())
print(h(raw),len(paths),'static files, branches',sorted(choices),'no admission or issue')
