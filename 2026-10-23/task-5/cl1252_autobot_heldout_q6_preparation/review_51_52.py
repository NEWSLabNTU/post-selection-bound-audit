"""Read only administrative bindings and existing synthetic receipts, invoked at T5."""
import csv, json, hashlib, re
from collections import Counter
from pathlib import Path
base=Path(r'wayformer_posttraining_ports\policy31\cl1206_7b')
w=base/'cl1251_review'
q=Path(r'cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline')
h=lambda b: hashlib.sha256(b).hexdigest()
def tsv(n):
    with (w/n).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
manifest=tsv('manifest_43.tsv')
expected=(base/'cl1229b_offline'/'production.manifest.sha256').read_text().splitlines()
assert len(expected)==len(manifest)==43
for i,(r,line) in enumerate(zip(manifest,expected),1):
    assert int(r['ordinal'])==i and line.split(maxsplit=1)==[r['proposed'],r['relative']]
changed=[r for r in manifest if r['proposed']!=r['prior']]
assert len(changed)==1 and changed[0] is manifest[4] and changed[0]['relative']=='cl449/supervisor.py'
assert h((base/'cl1229b_offline'/'supervisor.py').read_bytes())==changed[0]['proposed']
print('Manifest names and projected pins 43/43. Change 5 only.')
for seed in ('20261006','20261007','20261008'):
    b=(base/'fit241'/(seed+'.json')).read_bytes()
    r=json.loads((w/(seed+'.review.json')).read_text(encoding='utf-8-sig'))['evidence']['identity']
    assert h(b)==r['before'] and len(r['byte_spans'])==1
    s,=r['byte_spans']
    assert s==dict(offset=718,length=64,old=changed[0]['prior'],proposed=changed[0]['proposed'])
    assert b[718:782].decode()==s['old']
    a=b[:718]+s['proposed'].encode()+b[782:]
    v=json.loads(b)
    v['code']['cl449/supervisor.py']=s['proposed']
    assert json.loads(a)==v and h(a)==r['projected']
    print(seed,'local projection match',h(a))
c=Counter(t['historical_state'] for t in tsv('host_415.tsv'))
print('Historical administration only',sorted(c.items()))
assert c==dict(DEFERRED=33,MATCH=167,MISSING=49,UNPINNED=166)
summary=(q/'SHA256_CL1252.txt').read_text(encoding='utf-8-sig').splitlines()
checked=0
for s in summary:
    digest,p=s.split(maxsplit=1)
    path=Path(p).resolve()
    assert path.is_relative_to(Path.cwd())
    if path.suffix not in ('.py','.md','.txt','.diff') or path.name.startswith('ho_'): continue
    assert h(path.read_bytes())==digest, path.name
    checked+=1
print('Synthetic and administrative textual pins',checked,'of',len(summary))
a=(q/'TRACE_01.txt').read_text(encoding='utf-8-sig')
assert re.findall(r'monotonic last sequence (\d+)',a)==['0','1','3','5','7']
assert re.findall(r'^(\S+) evaluations=1 Q6=(\d+).*restart blocked replay and continuation',a,re.M)[-5:]==[('zero','0'),('directory','1'),('interrupt','2'),('close-fault','2'),('success','2')]
assert 'real mode refused by provider before evaluation' in a and 'unknown-stop' in a
assert "'readback': True" not in a and "'readback': False" in a
print('Trace cases and last sequence match. Static review only.')
