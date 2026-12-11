"""One authenticated deployment; uncertain outcome stops rather than relaunches."""
import base64,hashlib,json,subprocess,time
from pathlib import Path
H=Path(__file__).resolve().parent
P='/mnt/disk1/thsxw/unitraj_av2_v1'
ROOT=P+'/isolation/task_D_batch6_index_gate_native_v0_3_attempt1'
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
 '-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
def save(p,d):
    with p.open('x',encoding='utf-8') as f:json.dump(d,f,indent=2,ensure_ascii=False);f.write('\n')
BODY=r'''
import base64,hashlib,json,os,shutil,sqlite3,subprocess,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1');ROOT=Path(__ROOT__)
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
gpu=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30,check=True)
print(json.dumps({'phase':'NVIDIA_PREFLIGHT','stdout':gpu.stdout,'stderr':gpu.stderr,'server_ns':time.time_ns()}),flush=True)
assert not ROOT.exists() and not ROOT.is_symlink(),'requested new root already exists'
cfgp=P/'configs/task_C_cross_stage_ledger_v1_0/production.json'
assert sha(cfgp)=='1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3'
cfg=json.loads(cfgp.read_text());db=sqlite3.connect(Path(cfg['ledger_path']).as_uri()+'?mode=ro',uri=True)
db.row_factory=sqlite3.Row;db.execute('PRAGMA query_only=ON');db.execute('BEGIN')
data={t:[dict(x) for x in db.execute('SELECT * FROM '+t+' ORDER BY rowid')] for t in ('reservations','artifacts','events','budgets','metadata')};db.close()
raw=Path('/proc/893054/stat').read_text().rsplit(')',1)[1].split();assert int(raw[19])==629264735
for p in (cfg['ledger_path'],cfg['ledger_path']+'-wal',cfg['ledger_path']+'-shm',cfg['endpoint']['path']):
 r=subprocess.run(['fuser',p],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
 assert set(r.stdout.split())=={'893054'},(p,r.stdout,r.stderr)
unsettled=[r for r in data['reservations'] if r['state'] in ('ACTIVE','HELD')]
assert {r['token'] for r in unsettled}=={'973eb53b534e4845af2ae608751484f2','0c32815340eb493787ceeb2b2bb9c852'}
assert all(r['state']=='HELD' for r in unsettled)
prod={'business_sha256':hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
 'counts':{k:len(v) for k,v in data.items()},'unsettled':unsettled,'server_ns':time.time_ns(),'free_bytes':shutil.disk_usage(P).free}
print(json.dumps({'phase':'PRODUCTION_READ_ONLY_PREFLIGHT','result':prod}),flush=True)
payload=__PAYLOAD__
assert sum(len(base64.b64decode(v)) for v in payload['files'].values())<128*1024*1024
assert shutil.disk_usage(P).free-__FUTURE__>4000000000000
# Full global budget check also runs before any reservation. These writes are only the bounded package.
ROOT.mkdir();(ROOT/'package').mkdir()
for rel,b64 in payload['files'].items():
 p=ROOT/'package'/rel;assert p.is_relative_to(ROOT/'package')
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(base64.b64decode(b64))
 assert sha(p)==payload['hashes'][rel],rel
assert {p.relative_to(ROOT/'package').as_posix() for p in (ROOT/'package').rglob('*') if p.is_file()}==set(payload['files'])
with (ROOT/'DEPLOYMENT.json').open('x') as f:json.dump({'files':payload['hashes'],'production_before':prod,'gpu':gpu.stdout},f,indent=2)
env=dict(os.environ);env.update(CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1')
argv=[str(P/'env/miniforge3/envs/convert_nuplan/bin/python'),'-B',str(ROOT/'package/supervise_once.py')]
out=(ROOT/'supervisor.stdout').open('xb');err=(ROOT/'supervisor.stderr').open('xb')
proc=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=ROOT,env=env,start_new_session=True)
st=Path('/proc',str(proc.pid),'stat').read_text().rsplit(')',1)[1].split()
result={'pid':proc.pid,'start_ticks':int(st[19]),'ppid':int(st[1]),'pgid':int(st[2]),'sid':int(st[3]),'tty_nr':int(st[4]),'argv':argv,'server_ns':time.time_ns(),'deployed_files':len(payload['files'])}
with (ROOT/'LAUNCH.json').open('x') as f:json.dump(result,f,indent=2)
print('__LAUNCH__'+json.dumps(result),flush=True)
'''
def main():
    assert not (H/'DEPLOY_ATTEMPT.json').exists(),'one deployment attempt only'
    fp=subprocess.run(['ssh-keygen','-F','10.4.42.243','-f',r'C:\Users\12254\.ssh\known_hosts'],capture_output=True,check=True)
    checked=subprocess.run(['ssh-keygen','-lf','-'],input=fp.stdout,capture_output=True,check=True)
    text=checked.stdout.decode();assert 'SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc' in text
    files={p.relative_to(H/'package').as_posix():p.read_bytes() for p in (H/'package').rglob('*') if p.is_file()}
    hashes={n:hashlib.sha256(b).hexdigest() for n,b in files.items()}
    registered=json.loads((H/'package/FILES.json').read_text())
    assert {n:h for n,h in hashes.items() if n!='FILES.json'}==registered
    body=BODY.replace('__ROOT__',repr(ROOT)).replace('__PAYLOAD__',repr({'files':{n:base64.b64encode(b).decode() for n,b in files.items()},'hashes':hashes})).replace('__FUTURE__',str(json.loads((H/'package/inputs/BUDGET.json').read_text())['total_future_ceiling_bytes']))
    save(H/'DEPLOY_ATTEMPT.json',{'local_start_ns':time.time_ns(),'host_fingerprint':text.strip(),'files':hashes,'root':ROOT,'single_attempt':True})
    with (H/'deploy.stdout').open('xb') as out,(H/'deploy.stderr').open('xb') as err:
        p=subprocess.Popen(SSH+[P+'/env/miniforge3/envs/convert_nuplan/bin/python -B -'],stdin=subprocess.PIPE,stdout=out,stderr=err)
        try:p.communicate(body.encode(),timeout=600)
        except subprocess.TimeoutExpired:
            save(H/'DEPLOY_RESULT.json',{'status':'OUTCOME_UNCERTAIN_TIMEOUT_NO_SIGNAL_NO_RETRY','ssh_pid':p.pid});return
    stdout=(H/'deploy.stdout').read_text(errors='replace');launch=[json.loads(l[len('__LAUNCH__'):]) for l in stdout.splitlines() if l.startswith('__LAUNCH__')]
    result={'exit_code':p.returncode,'local_finish_ns':time.time_ns(),'launch':launch,'status':'LAUNCHED' if p.returncode==0 and len(launch)==1 else 'DEPLOY_FAILED_STOP_NO_RETRY'}
    save(H/'DEPLOY_RESULT.json',result);print(json.dumps(result))
if __name__=='__main__':main()
