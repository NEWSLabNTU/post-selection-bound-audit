"""One fresh C1.10.2 round. Controls precede actual locked SDK lifecycle."""
import ast,base64,hashlib,json,subprocess,tarfile
from pathlib import Path
R=Path(__file__).resolve().parent;P=R/'package'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
C=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_C_v1_10_2')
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
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1');root=P/'isolation/d43_full_a1'
assert not root.exists(),'fresh namespace required'
assert shutil.disk_usage(P).free-2*4294967296-1450029056>=4000000000000
root.mkdir();(root/'reports').mkdir();(root/'work').mkdir()
def save(name,obj):
 with (root/'reports'/name).open('x') as f:json.dump(obj,f,indent=2)
save('DEPLOY_PREFLIGHT.json',{'nvidia_smi':gpu.stdout,'date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'free_bytes':shutil.disk_usage(P).free,'bootstrap_fixed_envelope_bytes':4294967296,'prior_failed_test_reservations_preserved':True})
'''+"\ndata=base64.b64decode("+repr(base64.b64encode(b).decode())+")\nassert hashlib.sha256(data).hexdigest()=="+repr(hashlib.sha256(b).hexdigest())+r'''
with tarfile.open(fileobj=io.BytesIO(data)) as t:
 for m in t.getmembers():assert m.isfile() and m.name.startswith('package/') and '..' not in Path(m.name).parts
 t.extractall(root)
pkg=root/'package';files=json.loads((pkg/'RUN_FILES.json').read_text())
assert all(hashlib.sha256((pkg/n).read_bytes()).hexdigest()==h for n,h in files.items())
env=dict(os.environ);env.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
py=P/'env/miniforge3/envs/convert_nuplan/bin/python'
policy=[str(py),'-B',str(pkg/'code/sync_font_discovery.py'),'--policy',str(pkg/'font_discovery_policy.json'),'--policy-sha256',hashlib.sha256((pkg/'font_discovery_policy.json').read_bytes()).hexdigest()]
q=subprocess.run(policy,stdin=subprocess.DEVNULL,capture_output=True,env=env,cwd=root/'work',timeout=40)
save('FONT_POLICY_PREFLIGHT.json',{'exit_code':q.returncode,'stdout':q.stdout.decode(),'stderr':q.stderr.decode(),'argv':policy});assert q.returncode==0,q.stderr.decode()
argv=[str(py),'-B',str(pkg/'tests/test_process_fence.py'),'--linux-controls','--isolation-root',str(root),'--output-root',str(root/'process-fence')]
start=time.time_ns();q=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,env=env,cwd=root/'work',timeout=45)
controls={'argv':argv,'exit_code':q.returncode,'started_ns':start,'finished_ns':time.time_ns(),'stdout':q.stdout.decode(),'stderr':q.stderr.decode()}
save('CONTROL_RESULT.json',controls);assert q.returncode==0,q.stderr.decode();assert json.loads(q.stdout)['status']=='PASS'
# Existing known old identity only. Do not reread its denied cwd/fd.
known=Path('/proc/1722555/stat');save('UNRELATED_KNOWN_IDENTITY.json',{'stat':known.read_text() if known.exists() else 'ABSENT','cwd_fd_read':False})
out=(root/'reports/lifecycle_controller.stdout').open('xb');err=(root/'reports/lifecycle_controller.stderr').open('xb')
run=[str(py),'-B',str(pkg/'run_lifecycle.py')]
p=subprocess.Popen(run,stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=root/'work',env=env,start_new_session=True)
raw=Path('/proc',str(p.pid),'stat').read_text();v=raw.rsplit(')',1)[1].split()
launch={'pid':p.pid,'start_ticks':int(v[19]),'parent_pid':int(v[1]),'sid':int(v[3]),'pgid':int(v[2]),'tty_nr':int(v[4]),'argv':run,'started_ns':time.time_ns(),'code_manifest_sha256':hashlib.sha256((pkg/'RUN_FILES.json').read_bytes()).hexdigest(),'production_authorized':False}
save('LIFECYCLE_LAUNCH.json',launch)
print(json.dumps({'controls':controls,'launch':launch}))
'''
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=110)
for n,data in [('DEPLOY.stdout',q.stdout),('DEPLOY.stderr',q.stderr)]:
 with (R/n).open('xb') as f:f.write(data)
print(q.stdout.decode(errors='replace'));print(q.stderr.decode(errors='replace'));assert q.returncode==0
