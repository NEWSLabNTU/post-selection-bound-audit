"""Build a deterministic, file-hashed deployment packet. Historical data and result files are excluded."""
import base64
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import tarfile

task = Path(__file__).resolve().parents[1]
t5 = task.parent
stage = t5/'cl471_wayformer_training/cl787_stage_a/wfledger'
cl788=t5/'cl788_wayformer_ledger_stage_b'
cl807=t5/'cl807_wayformer_noise_production/code'
name=sys.argv[1]
records=task/'records'
dest='/home/thsxw/cl812_s06_rehearsal_01/'+name
members={}
def add(relative,path):
    members[relative]=path.read_bytes()

for src in ('registered_scores','f3_inputs','preconditions','rehearsal_faults','access_io','scoring_entries','rehearse',
            'verify_pair','final_relay_check'):
    add(src+'.py',task/'exec'/(src+'.py'))
for p in sorted(stage.glob('*.py')):
    add('wfledger/'+p.name,p)
add('packing_gate.py',cl788/'code/packing_gate.py')
for n in ('cl807_forward.py','run_cl807.py'):
    add(n,cl807/n)
add('S03_INPUTS.json',records/'S03_INPUTS.json')
for n in ('DIFFERENCES.jsonl','packing_receipt.json','access_check.json'):
    add('paired/'+n,cl788/'records/rehearsal_r5_exec_01'/n)
cache=cl788/'records/rehearsal_r5_i3_cache'
add('pair_cache/INDEX.json',cache/'INDEX.json')
for row in json.loads(members['pair_cache/INDEX.json'])['windows']:
    filename=row['window_id']+'.npz'
    add('pair_cache/'+filename,cache/filename)
    assert hashlib.sha256(members['pair_cache/'+filename]).hexdigest()==row['shard_sha256']
dev=json.loads((cl788/'PRODUCTION_BINDINGS_CL788.json').read_bytes())['dev']
members['dev_bindings.json']=json.dumps({'provenance':dev['provenance']}).encode()
log=(t5/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md').read_text(encoding='utf-8-sig')
headers=re.findall(r'^#{1,6}\s*第\s*(\d+)\s*条',log,re.M)
last=max(map(int,headers))
members['log-format.md']=(f'# CL812 合成演练访问日志\n\n## 第 {last} 条（共用日志末个显式编号，只供演练接号）\n').encode()
manifest={n:hashlib.sha256(b).hexdigest() for n,b in members.items()}
members['candidate_manifest.json']=json.dumps(manifest,sort_keys=True).encode()
with (records/(name+'_manifest.json')).open('xb') as f: f.write(members['candidate_manifest.json'])
for n,data in members.items():
    if n.endswith('.py'):
        compile(data,n,'exec')
archive=io.BytesIO()
with tarfile.open(fileobj=archive,mode='w') as t:
    for n,data in members.items():
        entry=tarfile.TarInfo(n)
        entry.size=len(data)
        t.addfile(entry,io.BytesIO(data))
packed=gzip.compress(archive.getvalue(),compresslevel=2,mtime=0)
token=base64.b64encode(packed).decode().replace('/','_s').replace('+','_p').rstrip('=')
sha=hashlib.sha256(packed).hexdigest()
script=f"""set -eu
/usr/bin/python3 -ISB - <<'CL812'
import gzip,tarfile,base64,hashlib,json,io
from pathlib import Path
dest=Path({dest!r})
s={token!r}.replace('_s','/').replace('_p','+')
data=base64.b64decode(s+'='*(-len(s)%4),validate=True)
assert hashlib.sha256(data).hexdigest()=={sha!r}
dest.mkdir()
with tarfile.open(fileobj=io.BytesIO(gzip.decompress(data))) as t:
    for item in t:
        p=dest/item.name
        assert item.isfile() and dest in p.resolve().parents
        p.parent.mkdir(exist_ok=True,parents=True)
        with p.open('xb') as f: f.write(t.extractfile(item).read())
manifest=json.loads((dest/'candidate_manifest.json').read_bytes())
for n,h in manifest.items(): assert hashlib.sha256((dest/n).read_bytes()).hexdigest()==h,n
print('DEPLOY',dest,len(manifest),hashlib.sha256((dest/'candidate_manifest.json').read_bytes()).hexdigest())
CL812
"""
with (records/(name+'_241.sh')).open('x',encoding='ascii',newline='\n') as f:f.write(script)
print('PACKET',name,len(manifest),'members, archive SHA',sha,'upload bytes',len(script))
