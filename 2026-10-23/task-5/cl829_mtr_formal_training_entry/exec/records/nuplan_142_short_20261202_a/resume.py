from target import remote,r
from stage import stage
from pathlib import Path
import json,hashlib
a=stage+'/ref_a'
body="""import hashlib,json
from pathlib import Path
def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''): h.update(chunk)
    return h.hexdigest()
def write(path,obj):
    with path.open('x') as f: json.dump(obj,f,sort_keys=True,indent=2); f.write(chr(10))
    return dict(path=str(path),sha256=digest(path))
root=Path.cwd()
doc=json.loads((root/'s2_bound.json').read_bytes())
f=doc['fields']
parent=Path(f['output_dir']['value'])
lineage=parent/'RUN_LINEAGE.jsonl'
rows=[json.loads(s) for s in lineage.read_text().splitlines()]
cp,=[row for row in rows if row['kind']=='checkpoint_complete' and row['epoch']==1]
p=Path(cp['checkpoint_path'])
assert cp['global_step']==2 and digest(p)==cp['checkpoint_sha256']
m=doc['mtr']
identity=m['registered_identity']
out=root.parent/'ref_c'
out.mkdir()
attempt=identity+'-c'
reg=json.loads(Path(m['registration']['path']).read_bytes())
assert attempt in reg['attempt_ids']
reason=write(out/'restart.json',dict(identity=identity,attempt_id=attempt,basis='planned_smoke_boundary',training_curve_used=False,evidence=dict(checkpoint_sha256=cp['checkpoint_sha256'],completed_epoch=1)))
for k,v in dict(run_identity=attempt,output_dir=str(root/'runs'/attempt),parent_roots=[dict(root_id=cp['root_id'],path=str(parent),lineage_sha256=digest(lineage))],verification_roots=[],approved_verification_rule_version='cl94-crossroot-v1').items(): f[k]['value']=v
m.update(restart=reason,mount_status_path=str(root/'control/mount_status_c.json'))
cfg=write(out/'s2_bound.json',doc)
print('RESUME_CONFIG',json.dumps(doc))
print('RESUME_ORIGIN',json.dumps(dict(config=cfg,checkpoint=str(p),sha256=cp['checkpoint_sha256'],run_id=cp['run_id'],root_id=cp['root_id'])))
"""
remote('prepare_ref_c',"cd "+a+" || exit 1\npython3 -B - <<'PY'\n"+body+"\nPY\n")
log=next(d for d in (r/'ssh_log').glob('????_10.2.15.142') if (d/'request.txt').is_file() and 'RESUME_ORIGIN' in (d/'request.txt').read_text())
dd=r/'ref_c'
dd.mkdir()
for row in (log/'stdout.txt').read_text().splitlines():
    key,raw=row.split(' ',1)
    if key=='RESUME_CONFIG': (dd/'s2_bound.json').write_bytes((json.dumps(json.loads(raw),sort_keys=True,indent=2)+'\n').encode())
    if key=='RESUME_ORIGIN': (dd/'origin.json').write_text(raw)
