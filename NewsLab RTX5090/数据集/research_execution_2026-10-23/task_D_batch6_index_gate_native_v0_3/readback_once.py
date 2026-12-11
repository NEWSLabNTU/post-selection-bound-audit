"""One read-only query of this fixed isolated attempt, no launch/retry/mutation."""
import base64,hashlib,json,subprocess,sys,time
from pathlib import Path
H=Path(__file__).resolve().parent
from deploy_once import SSH,P,ROOT
BODY=r'''
import base64,hashlib,json,subprocess,time
from pathlib import Path
r=Path(__ROOT__)
gpu=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30,check=True)
def identity(pid):
 try:
  a=Path('/proc',str(pid),'stat').read_text().rsplit(')',1)[1].split()
  return {'pid':pid,'start_ticks':int(a[19]),'ppid':int(a[1]),'pgid':int(a[2]),'sid':int(a[3]),'tty_nr':int(a[4]),'state':a[0]}
 except FileNotFoundError:return None
launch=json.loads((r/'LAUNCH.json').read_text())
cl=json.loads((r/'CONTROLLER_LAUNCH.json').read_text()) if (r/'CONTROLLER_LAUNCH.json').exists() else None
result={'server_ns':time.time_ns(),'gpu':gpu.stdout,'supervisor':identity(launch['pid']),'controller':identity(cl['identity']['pid']) if cl else None,'launch':launch,'controller_launch':cl,
 'final_exists':(r/'reports/FINAL.json').exists(),'index_complete':(r/'reports/INDEX_COMPLETE.json').exists(),
 'controller_stdout_tail':(r/'controller.stdout').read_text(errors='replace')[-5000:],
 'controller_stderr_tail':(r/'controller.stderr').read_text(errors='replace')[-5000:]}
files={}
if result['final_exists']:
 for p in [r/'LAUNCH.json',r/'CONTROLLER_LAUNCH.json',r/'CONTROLLER_EXIT.json',r/'DEPLOYMENT.json',r/'controller.stdout',r/'controller.stderr',r/'supervisor.stdout',r/'supervisor.stderr',*sorted((r/'reports').glob('*'))]:
  if p.is_file():
   assert p.stat().st_size<32*1024*1024
   b=p.read_bytes();files[p.relative_to(r).as_posix()]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'data':base64.b64encode(b).decode()}
 result['final']=json.loads((r/'reports/FINAL.json').read_text())
else:
 for name in ('link_checks.receipt.json','link_checks.stdout','budget_before_index.json','C_index_only.launch.json','C_index_only.receipt.json','INDEX_COMPLETE.json','E_native_autobot.launch.json'):
  p=r/'reports'/name
  if p.exists():
   b=p.read_bytes();files['reports/'+name]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'data':base64.b64encode(b).decode()}
print(json.dumps({'state':result,'files':files}),flush=True)
'''
def main():
    label=sys.argv[1];assert label.startswith('readback_') and '/' not in label and '\\' not in label
    d=H/label;d.mkdir()
    start=time.time_ns()
    with (d/'SSH.stdout').open('xb') as out,(d/'SSH.stderr').open('xb') as err:
        p=subprocess.Popen(SSH+[P+'/env/miniforge3/envs/convert_nuplan/bin/python -B -'],stdin=subprocess.PIPE,stdout=out,stderr=err)
        try:p.communicate(BODY.replace('__ROOT__',repr(ROOT)).encode(),timeout=180)
        except subprocess.TimeoutExpired:
            (d/'UNCERTAIN.json').write_text(json.dumps({'status':'READBACK_TIMEOUT_NO_SIGNAL','ssh_pid':p.pid}));return
    (d/'RUN_META.json').write_text(json.dumps({'exit_code':p.returncode,'local_start_ns':start,'local_finish_ns':time.time_ns()}))
    if p.returncode:print((d/'SSH.stderr').read_text(errors='replace'));return
    data=json.loads((d/'SSH.stdout').read_text());state=data['state']
    (d/'STATE.json').write_text(json.dumps(state,indent=2,ensure_ascii=False),encoding='utf-8')
    for rel,item in data['files'].items():
        dest=d/'files'/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        b=base64.b64decode(item['data']);assert hashlib.sha256(b).hexdigest()==item['sha256']
        with dest.open('xb') as f:f.write(b)
        del item['data']
    (d/'FILE_MANIFEST.json').write_text(json.dumps(data['files'],indent=2))
    if 'final' in state:state['final']={k:state['final'].get(k) for k in ('status','error','production_records_unchanged','scheduler','test_reservations','test_allocated_bytes')}
    print(json.dumps(state,ensure_ascii=False))
if __name__=='__main__':main()
