"""CL v0.51 step C deploy (RESUME into the existing empty package dirs; first attempt failed before any file write): build package, create the single new isolation root, launch the finite harness detached.
Single attempt (DEPLOY_RESULT.json must not exist). No production writes."""
import base64,hashlib,json,shutil,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parent))
from common import run_remote,CONVERT_PY
BASE=HERE.parent.parent;PKG=HERE/'package'
CSRC=BASE/'task_C_v1_10_3/code'
EVID={'v0_36_SERVER_EVIDENCE.jsonl':BASE/'task_D_v0_36_postcommit_scope_readonly/SERVER_EVIDENCE.jsonl',
      'v0_37_RESULT.json':BASE/'task_D_v0_37_commit_snapshot_experiment/RESULT.json',
      'v0_33_metadata.jsonl':BASE/'task_D_v0_33_index_recovery_integration/readonly_evidence/metadata.jsonl'}
def sha(b):return hashlib.sha256(b).hexdigest()
def build():
    want=json.loads((BASE/'task_C_v1_10_3/CODE_SHA256.json').read_text())
    assert sha((BASE/'task_C_v1_10_3/CODE_SHA256.json').read_bytes())=='d2570e773916d734ac3d9c6d80f6ac24fda89fcc0314fccf7c3ef0c6ecc603ee'
    (PKG/'C').mkdir(parents=True,exist_ok=True);(PKG/'evidence_inputs').mkdir(exist_ok=True)
    assert {p.name for p in CSRC.glob('*.py')}==set(want)
    for n,h in want.items():
        b=(CSRC/n).read_bytes();assert sha(b)==h,n;(PKG/'C'/n).write_bytes(b)
    for n,src in EVID.items():shutil.copyfile(src,PKG/'evidence_inputs'/n)
    files={p.relative_to(PKG).as_posix():sha(p.read_bytes()) for p in sorted(PKG.rglob('*')) if p.is_file() and p.name!='FILES.json' and '__pycache__' not in p.parts}
    (PKG/'FILES.json').write_text(json.dumps(files,indent=2,sort_keys=True))
    return files
BODY=r'''
import base64
ROOT=P/'isolation/cl51_idx_a1';PYC=Path(__CPY__)
# Resume after first attempt wrote only three empty dirs (failed on a stray local __pycache__ entry); nothing else may exist.
assert sorted((str(p.relative_to(ROOT)),p.is_dir(),p.is_symlink()) for p in ROOT.rglob('*'))==[('package',True,False),('package/C',True,False),('package/evidence_inputs',True,False)]
assert not any(p.is_file() for p in ROOT.rglob('*')) and sorted(x.name for x in ROOT.iterdir())==['package']
data=__DATA__
D46=P/'isolation/d46_final_a1/package/code'
for name,h in data['hashes'].items():
    if name.startswith('C/'):assert sha(D46/Path(name).name)==h,'deployed C v1.10.3 differs: '+name
for name,b64 in data['files'].items():
    p=ROOT/'package'/name
    with p.open('xb') as f:f.write(base64.b64decode(b64))
    assert sha(p)==data['hashes'][name],name
out=(ROOT/'run.stdout').open('xb');err=(ROOT/'run.stderr').open('xb')
proc=subprocess.Popen([str(PYC),'-B',str(ROOT/'package/run_cl51.py')],stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=ROOT,start_new_session=True)
raw=Path('/proc',str(proc.pid),'stat').read_text();f=raw.rsplit(')',1)[1].split()
launch={'pid':proc.pid,'start_ticks':int(f[19]),'session_id':int(f[3]),'process_group_id':int(f[2]),'parent_pid':int(f[1]),
        'argv':[str(PYC),'-B',str(ROOT/'package/run_cl51.py')],'launched_ns':time.time_ns(),'files_sha256':data['hashes']}
with (ROOT/'LAUNCH.json').open('x') as fh:json.dump(launch,fh,indent=2)
RESULT=launch
'''
def main():
    assert (HERE/'DEPLOY_RESULT.json').exists() and not (HERE/'DEPLOY_RESUME_RESULT.json').exists(),'single resume only'
    hashes=build()
    files={n:base64.b64encode((PKG/n).read_bytes()).decode() for n in list(hashes)+['FILES.json']}
    hashes['FILES.json']=sha((PKG/'FILES.json').read_bytes())
    body=BODY.replace('__CPY__',repr(CONVERT_PY)).replace('__DATA__',repr({'files':files,'hashes':hashes}))
    try:
        d=run_remote(body,HERE/'deploy_resume',timeout=180)
        res={'status':'LAUNCHED','launch':d['result'],'retry':False}
    except Exception as exc:
        res={'status':'DEPLOY_FAILED','error':str(exc),'retry':False}
    (HERE/'DEPLOY_RESUME_RESULT.json').write_text(json.dumps(res,indent=2))
    print(json.dumps(res)[:2000])
if __name__=='__main__':main()
