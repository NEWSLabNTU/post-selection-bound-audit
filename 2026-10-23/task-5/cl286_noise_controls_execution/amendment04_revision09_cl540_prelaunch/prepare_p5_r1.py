"""Prepare fresh 241 fixture upload and saved execution script for P5."""
from pathlib import Path
import base64,hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent;code=B/'amendment04_revision08_candidate/amendment04'
members={}
for p in sorted(code.rglob('*')):
    if p.is_file() and '__pycache__' not in p.parts:members['source08/'+p.relative_to(code).as_posix()]=p.read_bytes()
members['test_sources/fixture_distinct_scorers.py']=(B/'amendment04_revision08_checks/test_sources/fixture_distinct_scorers.py').read_bytes()
for name in ('p2_remote_builder.py','p2_fixture_bootstrap.py','p2_remote_entry.py','p5_remote_case.py'):members[name]=(C/name).read_bytes()
members['production_config.json']=(code/'config.json').read_bytes()
members['p5_remote_case.py']=(C/'p5_remote_case_r1.py').read_bytes()
root='/home/thsxw/cl131/cl286_noise_controls_execution/cl540_p5_01'
script='from pathlib import Path\nimport base64,hashlib,json,subprocess,sys\nROOT=Path('+repr(root)+')\nROOT.mkdir(exist_ok=False)\nMEMBERS='+repr({n:dict(sha256=hashlib.sha256(v).hexdigest(),body=base64.b64encode(v).decode()) for n,v in members.items()})+'\n'
script+='''for name,item in MEMBERS.items():
    p=ROOT/name;assert p.resolve().is_relative_to(ROOT) and not p.exists()
    raw=base64.b64decode(item['body']);assert hashlib.sha256(raw).hexdigest()==item['sha256']
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(raw)
with (ROOT/'build.stdout.txt').open('xb') as out:
    build=subprocess.run([sys.executable,'-B',str(ROOT/'p2_remote_builder.py')],stdout=out)
assert build.returncode==0,build.returncode
run=subprocess.run([sys.executable,'-B',str(ROOT/'p5_remote_case.py')])
raise SystemExit(run.returncode)
'''
with (C/'p5_upload_and_run.py').open('x',encoding='utf-8',newline='\n') as f:f.write(script)
with (R/'P5_PREPARATION.json').open('x',encoding='utf-8') as f:json.dump(dict(remote_root=root,members={n:hashlib.sha256(v).hexdigest() for n,v in members.items()},script_sha256=hashlib.sha256((C/'p5_upload_and_run.py').read_bytes()).hexdigest()),f,indent=2)
