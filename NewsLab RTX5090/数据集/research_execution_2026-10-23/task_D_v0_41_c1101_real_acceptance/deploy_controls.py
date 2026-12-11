"""Single fresh isolated deployment and C real-Linux controls; no ledger calls."""
import base64,datetime,hashlib,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
prefix=r'''
import base64,hashlib,io,json,os,shutil,subprocess,tarfile,time,traceback
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1');root=P/'isolation/d41_life_a1'
assert not root.exists(),'fresh isolation root required'
assert shutil.disk_usage(P).free-4*1024**3>=4000000000000,'real floor'
root.mkdir();(root/'reports').mkdir();(root/'work').mkdir()
def save(name,obj):
 with (root/'reports'/name).open('x') as f:json.dump(obj,f,indent=2)
save('PREFLIGHT.json',{'server_time':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'nvidia_smi':gpu.stdout,'free_bytes':shutil.disk_usage(P).free,'fixed_evidence_envelope_bytes':4294967296,'production_writes':False,'ledger_calls':0})
'''
tar=(R/'package.tar').read_bytes()
payload=prefix+"\ndata=base64.b64decode("+repr(base64.b64encode(tar).decode())+")\nassert hashlib.sha256(data).hexdigest()=="+repr(hashlib.sha256(tar).hexdigest())+r'''
with tarfile.open(fileobj=io.BytesIO(data)) as t:
 for m in t.getmembers():
  assert m.name.startswith('package/') or m.name=='package'
  assert '..' not in Path(m.name).parts and (m.isfile() or m.isdir())
 t.extractall(root)
pkg=root/'package';files=json.loads((pkg/'FILES.json').read_text())
assert all(hashlib.sha256((pkg/n).read_bytes()).hexdigest()==h for n,h in files.items())
env=dict(os.environ);env.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
py=P/'env/miniforge3/envs/convert_nuplan/bin/python'
argv=[str(py),'-B',str(pkg/'tests/test_process_fence.py'),'--linux-controls','--isolation-root',str(root),'--output-root',str(root/'process-fence')]
start=time.time_ns();q=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,env=env,cwd=root/'work',timeout=45)
(root/'reports/CONTROLS.stdout').write_bytes(q.stdout);(root/'reports/CONTROLS.stderr').write_bytes(q.stderr)
result={'argv':argv,'exit_code':q.returncode,'started_ns':start,'finished_ns':time.time_ns(),'stdout':q.stdout.decode(errors='replace'),'stderr':q.stderr.decode(errors='replace'),'production_writes':False,'new_ledger_calls':0}
save('CONTROL_RESULT.json',result)
# Only already-known unrelated process identity, not cwd/fd/argv or permissions.
try: result['known_unrelated_stat']=Path('/proc/1722555/stat').read_text()
except FileNotFoundError:result['known_unrelated_stat']='ABSENT'
print(json.dumps(result))
'''
start=datetime.datetime.now().astimezone().isoformat()
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=payload.encode(),capture_output=True,timeout=100)
for n,data in [('DEPLOY_CONTROL_SSH.stdout',q.stdout),('DEPLOY_CONTROL_SSH.stderr',q.stderr)]:
    with (R/n).open('xb') as f:f.write(data)
with (R/'DEPLOY_RECEIPT.json').open('x') as f:json.dump({'local_start':start,'local_end':datetime.datetime.now().astimezone().isoformat(),'ssh_exit':q.returncode},f,indent=2)
print(q.stdout.decode(errors='replace'));print(q.stderr.decode(errors='replace'));assert q.returncode==0
