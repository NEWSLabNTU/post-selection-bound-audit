"""Single fresh isolated deployment, pre-write code reservation, finite launch."""
import base64,hashlib,json,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent;PKG=HERE/'package'
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
 '-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
REMOTE=r'''
import base64,hashlib,json,os,resource,shutil,sqlite3,subprocess,sys,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1');ROOT=P/'isolation/cl50_mem_a1'
PY=P/'env/miniforge3/envs/unitraj_cu128/bin/python'
assert Path(sys.executable).resolve()==PY.resolve()
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True).stdout
assert not ROOT.exists() and not ROOT.is_symlink(),'new root must not exist'
C=P/'isolation/d46_final_a1/package/code'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(C/'cross_stage_ledger.py')=='81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f'
data=PAYLOAD
for name,h in data['hashes'].items():
    if name.startswith('C/'):assert sha(C/Path(name).name)==h,name
sys.path.insert(0,str(C))
from ledger_client import LedgerClient
from runtime_contract import proc_identity
from native_h5_ledger_adapter import tree_allocated_bytes,sha256_manifest
from reservation_semantics_v1 import reservation_for_logical_limit
for key in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[key]='1'
os.environ.update(CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0')
resource.setrlimit(resource.RLIMIT_FSIZE,(16*1024**2,16*1024**2))
files={n:base64.b64decode(v) for n,v in data['files'].items()}
assert sum(len(b) for b in files.values())<=64*1024**2
assert all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in files)
assert all(hashlib.sha256(b).hexdigest()==data['hashes'][n] for n,b in files.items())
plan=json.loads(files['plan.json']);assert hashlib.sha256(files['plan.json']).hexdigest()==data['plan_sha256']
for src in plan['external_sources']:assert sha(src['path'])==src['sha256'],src['path']
font=json.loads(files['font_policy.json'])
for key in ('font_manager','subprocess_module','executable'):assert sha(font[key]['path'])==font[key]['sha256'],key
plat=json.loads(files['platform_policy.json'])
for key in ('platform_module','subprocess_module','executable'):assert sha(plat[key]['path'])==plat[key]['sha256'],key
# Existing production/prior test reservations are read-only external commitments.
oldplan=json.loads((P/'code/task_D_continuation_v0_27/config/MACHINE_PLAN_V0_27.json').read_text())
prodcfg=json.loads(Path(oldplan['scheduler_config']['path']).read_text())
paths=[Path(prodcfg['ledger_path'])]+[P/'isolation'/n/'regular/test.sqlite3' for n in ('d41_life_a1','d43_full_a1','d46_final_a1')]+[P/'isolation/d49_mem_a1/test.sqlite3']
external=[]
for path in paths:
    c=sqlite3.connect(path.as_uri()+'?mode=ro',uri=True)
    rows=c.execute("SELECT token,state,reserved_bytes,actual_written_bytes FROM reservations WHERE state IN ('ACTIVE','HELD')").fetchall();c.close()
    external.append({'database':str(path),'unsettled':rows})
unwritten=sum(max(0,r[2]-r[3]) for item in external for r in item['unsettled'])
code_reserve=sum(reservation_for_logical_limit(logical_limit_bytes=len(b)).reservation_bytes for b in files.values())+2*4096
next_total=code_reserve+plan['total_reports_reserved']+plan['total_runtime_reserved']+16*1024**2
free=shutil.disk_usage(P).free
assert free-unwritten-next_total>=4000000000000
ROOT.mkdir()
def save(p,x):
    with Path(p).open('x') as f:json.dump(x,f,indent=2)
save(ROOT/'PREFLIGHT.json',{'time_ns':time.time_ns(),'nvidia_smi':gpu,'free_bytes':free,'external_unwritten':unwritten,
 'external_records':external,'test_full_future_bytes':next_total,'projected_free':free-unwritten-next_total,
 'memory':Path('/proc/meminfo').read_text(),'production_mutations':False,'code_reserve':code_reserve})
cfg={'schema':'cross-stage-budget-config-v1','project_root':str(ROOT),'ledger_path':str(ROOT/'test.sqlite3'),
 'reserve_free_bytes':4000000000000,'endpoint':{'kind':'unix','path':str(ROOT/'s')},
 'allocation_quantum_bytes':4096,'per_artifact_allocation_margin_bytes':65536,'legacy_committed':[],
 'budgets':{s:{'cap_bytes':cap,'fixed_overhead_bytes':16*1024**2 if s=='scenes' else 0} for s,cap in
 [('scenes',900000000000),('autobot_h5',1100000000000),('wayformer_h5',2250000000000)]}}
assert cfg['endpoint']!=prodcfg['endpoint'] and cfg['ledger_path']!=prodcfg['ledger_path']
save(ROOT/'config.json',cfg)
servercode="import sys;from pathlib import Path;sys.path.insert(0,"+repr(str(C))+");from cross_stage_ledger import LedgerConfig,serve;serve(LedgerConfig.load(Path("+repr(str(ROOT/'config.json'))+")))"
out=(ROOT/'service.stdout').open('xb');err=(ROOT/'service.stderr').open('xb')
service=subprocess.Popen([str(PY),'-B','-c',servercode],stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True,cwd=ROOT)
ident=proc_identity(service.pid);save(ROOT/'service.json',ident)
for i in range(100):
    if (ROOT/'s').exists():break
    if service.poll() is not None:raise RuntimeError('isolated scheduler exited')
    time.sleep(.1)
else:raise RuntimeError('isolated scheduler not ready')
client=LedgerClient(cfg['endpoint']);client.status()
token=client.reserve(task_id='cl50-code',stage='scenes',component='code_config_identity',output_root=str(ROOT/'pkg'),bytes_requested=code_reserve)
client.authorize_write(token=token['token'],actual_written_bytes=0,next_write_bytes=code_reserve)
(ROOT/'pkg').mkdir();(ROOT/'pkg/C').mkdir()
for name,b in files.items():
    with (ROOT/'pkg'/name).open('xb') as f:f.write(b)
assert all(sha(ROOT/'pkg'/n)==data['hashes'][n] for n in files)
actual=tree_allocated_bytes(ROOT/'pkg');assert actual<=code_reserve
committed=client.commit(token=token['token'],actual_allocated_bytes=actual,artifact_path=str(ROOT/'pkg'),sha256=sha256_manifest(ROOT/'pkg'))
save(ROOT/'CODE_COMMIT.json',{'reservation':token,'commit':committed,'files':data['hashes'],'plan_sha256':data['plan_sha256']})
cout=(ROOT/'controller.stdout').open('xb');cerr=(ROOT/'controller.stderr').open('xb')
controller=subprocess.Popen([str(PY),'-B',str(ROOT/'pkg/run_comparison.py')],stdin=subprocess.DEVNULL,
    stdout=cout,stderr=cerr,start_new_session=True,cwd=ROOT)
launch={'controller':proc_identity(controller.pid),'service':ident,'plan_sha256':data['plan_sha256'],'root':str(ROOT),
 'stdout':str(ROOT/'controller.stdout'),'stderr':str(ROOT/'controller.stderr'),'stdin':'/dev/null','launched_ns':time.time_ns()}
save(ROOT/'LAUNCH.json',launch);print(json.dumps(launch),flush=True)
'''
def main():
    assert not (HERE/'DEPLOY_RESULT.json').exists(),'single attempt only'
    files={p.relative_to(PKG).as_posix():p.read_bytes() for p in PKG.rglob('*') if p.is_file()}
    data={'files':{n:base64.b64encode(b).decode() for n,b in files.items()},'hashes':{n:hashlib.sha256(b).hexdigest() for n,b in files.items()},
          'plan_sha256':hashlib.sha256(files['plan.json']).hexdigest()}
    script=REMOTE.replace('PAYLOAD',repr(data))
    # No remote shell temp file, no key content access. New command only.
    cp=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -'],input=script.encode(),capture_output=True,timeout=120)
    (HERE/'DEPLOY.stdout').write_bytes(cp.stdout);(HERE/'DEPLOY.stderr').write_bytes(cp.stderr)
    (HERE/'DEPLOY_RESULT.json').write_text(json.dumps({'returncode':cp.returncode,'plan_sha256':data['plan_sha256'],'retry':False},indent=2))
    print(cp.stdout.decode(errors='replace'));print(cp.stderr.decode(errors='replace'));raise SystemExit(cp.returncode)
if __name__=='__main__':main()
