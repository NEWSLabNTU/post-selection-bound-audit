"""PC issuance after the recorded direct decision. No host I/O or launch."""
import csv, hashlib, json
from pathlib import Path
here = Path(__file__).resolve().parent
t5 = here.parent
wf = t5/'wayformer_posttraining_ports/policy31/cl1206_7b'
base = '/home/thsxw/cl788/wf1206'
def digest(b):
    return hashlib.sha256(b).hexdigest()
def checked(p, sha):
    raw = p.read_bytes()
    if digest(raw) != sha:
        raise ValueError(str(p))
    return raw
def compact(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()

source = json.loads(checked(here/'SOURCE_CL1271.json','224fb1449fc764cbc2978fee46aec68b9054d12245dc9e4ee3d4bf34bfb8761e'))
decision = checked(Path(source['decision_path']),source['decision_sha256']).decode('utf8')
for c in source['signed_documents']:
    checked(Path(c['path']),c['sha256'])
if source['launch_authorized'] or source['scope'] != 'CL1206_DEV_BLIND_FIT_ONLY':
    raise ValueError('scope')
with Path(source['signed_documents'][1]['path']).open(encoding='utf-8-sig') as f:
    table = list(csv.DictReader(f, delimiter='\t'))
sign_sha = 'e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c'
sign = json.loads(checked(wf/'cl1258_place/sign.json',sign_sha))
checked(wf/'fit241/launch241.py',sign['launcher'])
checked(wf/'fit241/code/launch/blindfit_launch.sh',sign['shell'])
drafts = ["cl812_wayformer_s06_dev_scoring_prelaunch\\drafts\\scoring.unlock.DRAFT.json","cl1001_wayformer_s07_s08_f3_scoring_prep\\p5_s07\\scoring.unlock.DRAFT.json","cl1001_wayformer_s07_s08_f3_scoring_prep\\p5_s08\\scoring.unlock.DRAFT.json"]
batch = {}
for seed,path in zip((20261006,20261007,20261008),drafts):
    item = sign['systems'][str(seed)]
    attempt = f'wf{seed}_a01'
    if decision.count(attempt) != 1:
        raise ValueError(attempt)
    checked(wf/'fit241/plan.md',item['plan'])
    binding = json.loads(checked(wf/f'cl1258_place/{seed}.json',item['binding']))
    lines = checked(wf/'cl1229b_offline/production.manifest.sha256',item['manifest']).decode().splitlines()
    if len(lines)!=43 or any(binding['code'][line[66:]] != line[:64] for line in lines):
        raise ValueError('manifest')
    unlock = json.loads(checked(t5/path,item['draft']))
    if not (unlock['draft'] and unlock['seed']==seed and unlock['purpose']=='scoring' and unlock['registration_sha256']==item['plan']):
        raise ValueError('draft')
    unlock.update(draft=False,registration_path=base+'/plan.md',phrase='DEV-UNBLIND:scoring:'+item['plan'])
    release = dict(schema='cl449-release-v1',system=seed,binding_sha256=item['binding'],code_manifest_sha256=item['manifest'],phrase='RELEASE-CL449-BLIND-FIT:%d:%s'%(seed,item['binding']))
    owner = {k:source[k] for k in ['owner','signed_at','scope','decision_path','decision_sha256']}
    owner.update(sign_sha256=sign_sha,attempt=attempt,seed=seed,binding=item['binding'],release=item['release'])
    for kind, obj in [('unlock',unlock),('release',release),('owner',owner)]:
        name=f'{seed}.{kind}.json'
        row, = [r for r in table if r['kind']==kind and r['attempt']==attempt]
        raw = compact(obj)
        if row['target_241']!=base+'/authority/'+name or row['binding_sha256']!=item['binding'] or row['unsigned_table_sha256']!=sign_sha:
            raise ValueError(name)
        if kind!='owner' and not (digest(raw)==row['proposed_sha256']==item[kind]):
            raise ValueError(name)
        batch[name]=raw
if len(batch)!=len(table) or len(table)!=9:
    raise ValueError('inventory')
out = here/'authority'
out.mkdir()
with (here/'ISSUED_CL1271.tsv').open('x',encoding='utf8',newline='') as rec:
    w=csv.writer(rec,delimiter='\t',lineterminator='\n')
    w.writerow(['file','bytes','sha256','target'])
    for name,raw in batch.items():
        p=out/name
        with p.open('xb') as f: f.write(raw)
        checked(p,digest(raw))
        w.writerow([name,len(raw),digest(raw),base+'/authority/'+name])
        print(name,len(raw),digest(raw))
