"""Save all exact upload bytes and local input manifests before P2 execution."""
from pathlib import Path
import base64,hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
source=B/'amendment04_revision08_candidate/amendment04'
assert sha(source/'cl286_truth.py')=='c3f83f217b4a0f490f94a15076addcdc7e0ee661f60dceef8f2349a5a97084f3'
members={}
for p in sorted(source.rglob('*')):
    if p.is_file() and '__pycache__' not in p.parts:members['source08/'+p.relative_to(source).as_posix()]=p.read_bytes()
for name in ('fixture_distinct_scorers.py','acceptance.py','test_support.py'):
    members['test_sources/'+name]=(B/'amendment04_revision08_checks/test_sources'/name).read_bytes()
for name in ('p2_remote_builder.py','p2_fixture_bootstrap.py','p2_remote_entry.py'):members[name]=(C/name).read_bytes()
members['production_config.json']=(source/'config.json').read_bytes()
remote='/home/thsxw/cl131/cl286_noise_controls_execution/cl540_p2_01'
script='from pathlib import Path\nimport base64,hashlib,json,os,subprocess,sys\nROOT=Path('+repr(remote)+')\nROOT.mkdir(exist_ok=False)\nMEMBERS='+repr({n:dict(sha256=hashlib.sha256(v).hexdigest(),body=base64.b64encode(v).decode()) for n,v in members.items()})+'\n'
script+='''for name,item in MEMBERS.items():
    p=ROOT/name
    assert p.resolve().is_relative_to(ROOT) and not p.exists()
    raw=base64.b64decode(item['body']);assert hashlib.sha256(raw).hexdigest()==item['sha256']
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(raw)
done=subprocess.run([sys.executable,'-B',str(ROOT/'p2_remote_builder.py')])
raise SystemExit(done.returncode)
'''
with (C/'p2_upload_and_build.py').open('x',encoding='utf-8',newline='\n') as f:f.write(script)
with (R/'P2_PREPARATION.json').open('x',encoding='utf-8') as f:json.dump(dict(remote_root=remote,members={n:hashlib.sha256(v).hexdigest() for n,v in members.items()},scripts={str(p):sha(p) for p in C.glob('p2_*.py')},plan_sha256=sha(C/'P2_PLAN.txt')),f,indent=2)
print(json.dumps(dict(remote_root=remote,files=len(members))))
