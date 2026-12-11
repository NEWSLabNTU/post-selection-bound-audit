"""One fixed read-only SSH; preparation is local and execution is explicit."""
import argparse,ast,base64,hashlib,json,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
WORK=HERE.parent
P='/mnt/disk1/thsxw/unitraj_av2_v1'
SSH=r'C:\Windows\System32\OpenSSH\ssh.exe'
KEYGEN=r'C:\Windows\System32\OpenSSH\ssh-keygen.exe'
CONFIG=WORK/'autobot_counterexample_diagnostic_v0_1/TRANSPORT_ASCII.json'
HOST_KEY='SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc'
ITEMS=[('train-s02-batch-0001/dataset_summary.pkl','c0a6723d36ab5bdfc1013df482a9d45037351adf05e4c29174a0fbec49d59fd3'),
('train-s02-batch-0001/dataset_mapping.pkl','ddd3190c8f4d74f481e69cc07fd2ebbc8397edb70cf0384b26448f4a48cac30d'),
('task_D_dev_anchors_2026-10-23_v1/dataset_summary.pkl','b8ade8236e6eedce147637ab1aafb3437bf483c8e02cfffb88fee4c816d7fac2'),
('task_D_dev_anchors_2026-10-23_v1/dataset_mapping.pkl','6cb6175cb24f4915912c255d8145cd7099cceaf1d0428f419c8856dd696a1048')]
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def put(name,value):
    p=HERE/name;p.parent.mkdir(parents=True,exist_ok=True)
    raw=value if isinstance(value,bytes) else (json.dumps(value,ensure_ascii=True,indent=2)+'\n').encode('ascii')
    with p.open('xb') as f:f.write(raw)
def prepare():
    cfg=load(CONFIG)
    if cfg['host']!='thsxw@10.4.42.243' or cfg['host_fingerprint']!=HOST_KEY:raise RuntimeError('transport identity')
    files=[{'path':P+'/data/scenarionet/'+p,'sha256':h} for p,h in ITEMS]
    req={'project':P,'files':files,'per_file_cap':128*1024*1024,'total_cap':256*1024*1024,'read_seconds':60,
         'authorization':{'parent_thread':'01a1633e-5afd-70fe-82ac-c43894b9e01e',
         'user_quote':'批准，vpn已开启','scope':'only four registered indexes, SHA then restricted local metadata parse; no scenes/SDK/ledger/H5'}}
    payload=('REQUEST='+repr({'project':P,'files':files})+'\n').encode('ascii')+(HERE/'collect_remote.py').read_bytes()
    compile(payload,'<fixed-readonly-stdin>','exec')
    argv=[SSH,'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','HostKeyAlgorithms=ssh-ed25519',
          '-o','ConnectTimeout=15','-o','ConnectionAttempts=1','-o','UserKnownHostsFile='+cfg['known_hosts'],
          '-i',cfg['identity_file'],cfg['host'],P+'/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -']
    put('REQUEST.json',req);put('stdin.py',payload)
    put('STATIC_CHECK.json',{'argv':argv,'files':files,'duplicate_paths':False,'local_python':sys.executable,
         'local_version':sys.version,'local_ns':time.time_ns(),'config_sha256':sha(CONFIG.read_bytes()),
         'payload_sha256':sha(payload),'payload_bytes':len(payload),
         'scripts':{n:sha((HERE/n).read_bytes()) for n in ('read_once.py','collect_remote.py')}})
    print(json.dumps({'status':'PREPARED_NO_SSH','files':len(files),'payload_sha256':sha(payload)}))
def execute():
    check=load(HERE/'STATIC_CHECK.json');req=load(HERE/'REQUEST.json');payload=(HERE/'stdin.py').read_bytes()
    if sha(payload)!=check['payload_sha256'] or sha(CONFIG.read_bytes())!=check['config_sha256']:raise RuntimeError('binding changed')
    for n,h in check['scripts'].items():
        if sha((HERE/n).read_bytes())!=h:raise RuntimeError('script changed')
    put('START.json',{'local_ns':time.time_ns(),'authorization':req['authorization'],'argv':check['argv'],'single_attempt':True})
    parser=WORK/'autobot_counterexample_diagnostic_v0_1/validation_entry.py'
    fn=next(n for n in ast.parse(parser.read_text(encoding='utf-8')).body if isinstance(n,ast.FunctionDef) and n.name=='pinned_ed25519_keys')
    env={'base64':base64,'hashlib':hashlib,'HOST_KEY':HOST_KEY}
    exec(compile(ast.Module(body=[fn],type_ignores=[]),str(parser),'exec'),env)
    key=subprocess.run([KEYGEN,'-F','10.4.42.243','-f',load(CONFIG)['known_hosts']],capture_output=True,timeout=5,check=False)
    put('KEY_LOOKUP.json',{'exit':key.returncode,'stdout_sha256':sha(key.stdout),'stderr':key.stderr.decode('utf-8','replace'),'parser_sha256':sha(parser.read_bytes())})
    if key.returncode:raise RuntimeError('known host lookup failed')
    put('HOST_KEY_CHECK.json',env['pinned_ed25519_keys'](key.stdout.decode('utf-8')))
    start=time.time_ns();mono=time.monotonic();child=subprocess.Popen(check['argv'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    put('SSH_STARTED.json',{'pid':child.pid,'local_ns':time.time_ns()});timeout=False
    try:out,err=child.communicate(payload,timeout=80);code=child.returncode
    except subprocess.TimeoutExpired as exc:out,err=exc.output or b'',exc.stderr or b'';code=child.poll();timeout=True
    put('stdout.raw',out);put('stderr.raw',err)
    receipt={'local_started_ns':start,'local_finished_ns':time.time_ns(),'elapsed_seconds':time.monotonic()-mono,
      'exit_code':code,'timeout':timeout,'stdout_bytes':len(out),'stderr_bytes':len(err),
      'stdout_sha256':sha(out),'stderr_sha256':sha(err),'ssh_attempts':1,'signals_sent':[]}
    put('SSH_EXIT.json',receipt)
    records=[];final=None;error=None;allowed={r['path']:r for r in req['files']};seen=set();total=0
    try:
        for line in out.splitlines():
            row=json.loads(line)
            if final is not None:raise RuntimeError('data after final')
            if row['kind']=='file':
                p=row['path']
                if p not in allowed or p in seen:raise RuntimeError('unexpected/duplicate path')
                raw=base64.b64decode(row.pop('data_b64'),validate=True);total+=len(raw)
                if len(raw)!=row['bytes'] or len(raw)>req['per_file_cap'] or total>req['total_cap'] or sha(raw)!=row['sha256'] or sha(raw)!=allowed[p]['sha256']:raise RuntimeError('actual bytes/hash/cap')
                if row['before']!=row['after'] or row['before']!=row['after_fd']:raise RuntimeError('unstable server stat')
                rel='originals/'+p[len(P)+1:];put(rel,raw);row['local_path']=rel;records.append(row);seen.add(p)
            elif row['kind']=='final':final=row
            else:raise RuntimeError('unknown frame')
        if code!=0 or timeout or final is None or final['status']!='READ_ONLY_COMPLETE' or seen!=set(allowed) or final['completed']!=[r['path'] for r in records] or total!=final['bytes']:raise RuntimeError('incomplete retrieval')
    except Exception as exc:error={'type':type(exc).__name__,'message':str(exc)}
    put('READBACK.json',{'receipt':receipt,'records':records,'final':final,'error':error,'accepted':error is None})
    print(json.dumps({'accepted':error is None,'receipt':receipt,'final':final,'error':error},ensure_ascii=True))
    return 1 if error else 0
if __name__=='__main__':
    ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--prepare',action='store_true');g.add_argument('--execute',action='store_true');a=ap.parse_args()
    if a.prepare:prepare()
    else:raise SystemExit(execute())
