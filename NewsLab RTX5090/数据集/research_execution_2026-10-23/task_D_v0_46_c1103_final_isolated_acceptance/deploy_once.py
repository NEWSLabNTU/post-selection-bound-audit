"""Authorized last isolated round; any failed stage prevents subsequent launch."""
import ast,base64,hashlib,json,subprocess,tarfile
from pathlib import Path
R=Path(__file__).resolve().parent;P=R/'package'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
C=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_C_v1_10_3')
for p in (P/'code').glob('*.py'):assert sha(p)==sha(C/'code'/p.name)
assert sha(P/'font_discovery_policy.json')=='f9c4e95a9ecfbd6759c895524e50f55baba4dcba010fb2d3c90cc3436501738a'
for p in P.rglob('*.py'):ast.parse(p.read_bytes(),filename=str(p))
files={p.relative_to(P).as_posix():sha(p) for p in P.rglob('*') if p.is_file()}
with (P/'RUN_FILES.json').open('x') as f:json.dump(files,f,indent=2)
with tarfile.open(R/'package.tar','w') as t:
 for p in sorted(P.rglob('*')):
  if p.is_file():t.add(p,arcname='package/'+p.relative_to(P).as_posix())
b=(R/'package.tar').read_bytes()
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
code=r'''
import base64,hashlib,io,json,os,shutil,subprocess,tarfile,time
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1');root=P/'isolation/d46_final_a1'
assert not root.exists(),'fresh namespace required'
assert shutil.disk_usage(P).free-2*4294967296-2899304448>=4000000000000
root.mkdir();(root/'reports').mkdir();(root/'work').mkdir()
def save(name,obj):
 with (root/'reports'/name).open('x') as f:json.dump(obj,f,indent=2)
save('DEPLOY_PREFLIGHT.json',{'nvidia_smi':gpu.stdout,'date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'free_bytes':shutil.disk_usage(P).free,'bootstrap_fixed_envelope_bytes':4294967296,'prior_failed_test_unwritten_withheld':2899304448,'production_authorized':False})
'''+"\ndata=base64.b64decode("+repr(base64.b64encode(b).decode())+")\nassert hashlib.sha256(data).hexdigest()=="+repr(hashlib.sha256(b).hexdigest())+r'''
with tarfile.open(fileobj=io.BytesIO(data)) as t:
 for m in t.getmembers():assert m.isfile() and m.name.startswith('package/') and '..' not in Path(m.name).parts
 t.extractall(root)
pkg=root/'package';files=json.loads((pkg/'RUN_FILES.json').read_text())
assert all(hashlib.sha256((pkg/n).read_bytes()).hexdigest()==h for n,h in files.items())
env=dict(os.environ);env.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',NUPLAN_DATA_STORE='local',NUPLAN_CACHE_FROM_S3='false')
py=P/'env/miniforge3/envs/convert_nuplan/bin/python'
def run_once(label,argv,timeout=90):
 started=time.time_ns()
 with (root/'reports'/(label+'.stdout')).open('xb') as out,(root/'reports'/(label+'.stderr')).open('xb') as err:
  proc=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=out,stderr=err,env=env,cwd=root/'work')
  try:rc=proc.wait(timeout=timeout)
  except subprocess.TimeoutExpired:
   save(label+'.json',{'argv':argv,'pid':proc.pid,'started_ns':started,'timeout':True,'state':'UNKNOWN_PRESERVED_NO_SIGNAL_NO_RETRY'})
   raise
 result={'argv':argv,'pid':proc.pid,'exit_code':rc,'started_ns':started,'finished_ns':time.time_ns(),'stdout':(root/'reports'/(label+'.stdout')).read_text(),'stderr':(root/'reports'/(label+'.stderr')).read_text()}
 save(label+'.json',result)
 if rc:raise RuntimeError(label+' failed; no next stage or retry: '+result['stderr'][-4000:])
 return result
try:
 font=run_once('FONT_POLICY_PREFLIGHT',[str(py),'-B',str(pkg/'code/sync_font_discovery.py'),'--policy',str(pkg/'font_discovery_policy.json'),'--policy-sha256',hashlib.sha256((pkg/'font_discovery_policy.json').read_bytes()).hexdigest()])
 fixtures=run_once('MAP_FIXTURE_RESULT',[str(py),'-B',str(pkg/'tests/test_readonly_maps.py'),'--root',str(root/'map-fixtures'),'--evidence-root',str(pkg/'fixture_evidence')])
 assert json.loads(fixtures['stdout'])['status']=='PASS'
 capture=run_once('MAP_BASELINE_CAPTURE',[str(py),'-B',str(pkg/'code/readonly_maps.py'),'--map-root',str(P/'data/raw/nuplan/maps/extracted/nuplan-maps-v1.0'),'--capture-current-baseline',str(root/'reports/maps.current.json')],120)
 controls=run_once('CONTROL_RESULT',[str(py),'-B',str(pkg/'tests/test_process_fence.py'),'--linux-controls','--isolation-root',str(root),'--output-root',str(root/'process-fence')],45)
 assert json.loads(controls['stdout'])['status']=='PASS'
 known=Path('/proc/1722555/stat');save('UNRELATED_KNOWN_IDENTITY.json',{'stat':known.read_text() if known.exists() else 'ABSENT','cwd_fd_read':False})
 out=(root/'reports/lifecycle_controller.stdout').open('xb');err=(root/'reports/lifecycle_controller.stderr').open('xb')
 run=[str(py),'-B',str(pkg/'run_lifecycle.py')]
 proc=subprocess.Popen(run,stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=root/'work',env=env,start_new_session=True)
 raw=Path('/proc',str(proc.pid),'stat').read_text();v=raw.rsplit(')',1)[1].split()
 launch={'pid':proc.pid,'start_ticks':int(v[19]),'parent_pid':int(v[1]),'sid':int(v[3]),'pgid':int(v[2]),'tty_nr':int(v[4]),'argv':run,'started_ns':time.time_ns(),'code_manifest_sha256':hashlib.sha256((pkg/'RUN_FILES.json').read_bytes()).hexdigest(),'production_authorized':False}
 save('LIFECYCLE_LAUNCH.json',launch)
 print(json.dumps({'map_fixture_cases':len(json.loads(fixtures['stdout'])['cases']),'map_baseline':json.loads(capture['stdout']),'controls':json.loads(controls['stdout']),'launch':launch}),flush=True)
except BaseException as exc:
 save('PREFLIGHT_FAILED.json',{'error':repr(exc),'retry':False,'production_authorized':False,'next_stage_launched':False})
 raise
'''
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=300)
for n,data in [('DEPLOY.stdout',q.stdout),('DEPLOY.stderr',q.stderr)]:
 with (R/n).open('xb') as f:f.write(data)
print(q.stdout.decode(errors='replace'));print(q.stderr.decode(errors='replace'));assert q.returncode==0
