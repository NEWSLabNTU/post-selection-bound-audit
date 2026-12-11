"""CL v0.51b deploy: build the registered package, verify its exact file list and SHAs locally, then one SSH command
creates the new isolation root, writes the files and launches the finite harness. Any failure stops; no resume script."""
import base64,hashlib,json,shutil,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parent))
from common import run_remote,CONVERT_PY
BASE=HERE.parent.parent;PKG=HERE/'package'
CSRC=BASE/'task_C_v1_10_3/code'
COPY={'structure_compare.py':(BASE/'task_D_v0_47_scene_structure_readonly/structure_compare.py','67f40c06391648102d94ae062d5c8191df597d54fc0b65de4dd9bcde884e4cec'),
      'evidence_inputs/v0_36_SERVER_EVIDENCE.jsonl':(BASE/'task_D_v0_36_postcommit_scope_readonly/SERVER_EVIDENCE.jsonl',None),
      'evidence_inputs/v0_37_RESULT.json':(BASE/'task_D_v0_37_commit_snapshot_experiment/RESULT.json',None),
      'evidence_inputs/v0_33_metadata.jsonl':(BASE/'task_D_v0_33_index_recovery_integration/readonly_evidence/metadata.jsonl',None)}
def sha(b):return hashlib.sha256(b).hexdigest()
def build():
    want=json.loads((BASE/'task_C_v1_10_3/CODE_SHA256.json').read_text())
    assert sha((BASE/'task_C_v1_10_3/CODE_SHA256.json').read_bytes())=='d2570e773916d734ac3d9c6d80f6ac24fda89fcc0314fccf7c3ef0c6ecc603ee'
    (PKG/'C').mkdir(exist_ok=True);(PKG/'evidence_inputs').mkdir(exist_ok=True)
    assert {p.name for p in CSRC.glob('*.py')}==set(want)
    for n,h in want.items():
        b=(CSRC/n).read_bytes();assert sha(b)==h,n;(PKG/'C'/n).write_bytes(b)
    for rel,(src,h) in COPY.items():
        b=src.read_bytes()
        if h:assert sha(b)==h,rel
        (PKG/rel).write_bytes(b)
    registered={'C/'+n for n in want}|set(COPY)|{'batch6_expected_scenes.json','run_cl51b.py'}
    present={p.relative_to(PKG).as_posix() for p in PKG.rglob('*') if p.is_file()}-{'FILES.json'}
    dirs={p.relative_to(PKG).as_posix() for p in PKG.rglob('*') if p.is_dir()}
    if present!=registered or dirs!={'C','evidence_inputs'}:
        raise SystemExit('package file list differs from registration: extra=%s missing=%s dirs=%s'%(sorted(present-registered),sorted(registered-present),sorted(dirs)))
    if any('__pycache__' in p or p.endswith('.pyc') for p in present|dirs):raise SystemExit('compiled artifacts present')
    files={n:sha((PKG/n).read_bytes()) for n in sorted(registered)}
    (PKG/'FILES.json').write_text(json.dumps(files,indent=2,sort_keys=True))
    return files
BODY=r'''
import base64
ROOT=P/'isolation/cl51b_idx_a1';PYC=Path(__CPY__)
assert not ROOT.exists() and not ROOT.is_symlink(),'new isolation root must not exist'
data=__DATA__
D46=P/'isolation/d46_final_a1/package/code'
for name,h in data['hashes'].items():
    if name.startswith('C/'):assert sha(D46/Path(name).name)==h,'deployed C v1.10.3 differs: '+name
# Section 3 binding: production C that wrote batches 2-6 uses this same tree-hash module.
assert sha(P/'code/task_D_continuation_v0_27/C/native_h5_ledger_adapter.py')==data['hashes']['C/native_h5_ledger_adapter.py']
ROOT.mkdir();(ROOT/'package').mkdir();(ROOT/'package/C').mkdir();(ROOT/'package/evidence_inputs').mkdir()
for name,b64 in data['files'].items():
    p=ROOT/'package'/name
    with p.open('xb') as f:f.write(base64.b64decode(b64))
    assert sha(p)==data['hashes'][name],name
assert sorted(p.relative_to(ROOT/'package').as_posix() for p in (ROOT/'package').rglob('*') if p.is_file())==sorted(data['hashes'])
out=(ROOT/'run.stdout').open('xb');err=(ROOT/'run.stderr').open('xb')
proc=subprocess.Popen([str(PYC),'-B',str(ROOT/'package/run_cl51b.py')],stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=ROOT,start_new_session=True)
raw=Path('/proc',str(proc.pid),'stat').read_text();f=raw.rsplit(')',1)[1].split()
launch={'pid':proc.pid,'start_ticks':int(f[19]),'session_id':int(f[3]),'process_group_id':int(f[2]),'parent_pid':int(f[1]),
        'argv':[str(PYC),'-B',str(ROOT/'package/run_cl51b.py')],'launched_ns':time.time_ns(),'files_sha256':data['hashes'],
        'production_native_h5_ledger_adapter_sha256':data['hashes']['C/native_h5_ledger_adapter.py']}
with (ROOT/'LAUNCH.json').open('x') as fh:json.dump(launch,fh,indent=2)
RESULT=launch
'''
def main():
    assert not (HERE/'DEPLOY_RESULT.json').exists(),'single attempt only'
    hashes=build()
    hashes['FILES.json']=sha((PKG/'FILES.json').read_bytes())
    files={n:base64.b64encode((PKG/n).read_bytes()).decode() for n in hashes}
    body=BODY.replace('__CPY__',repr(CONVERT_PY)).replace('__DATA__',repr({'files':files,'hashes':hashes}))
    try:
        d=run_remote(body,HERE/'deploy',timeout=240)
        res={'status':'LAUNCHED','launch':d['result'],'retry':False}
    except Exception as exc:
        res={'status':'DEPLOY_FAILED_STOP','error':str(exc),'retry':False,'resume':False}
    (HERE/'DEPLOY_RESULT.json').write_text(json.dumps(res,indent=2))
    print(json.dumps(res)[:1500])
if __name__=='__main__':main()
