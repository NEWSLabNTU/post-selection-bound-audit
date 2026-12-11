"""Local manifest assembly and single authorized fixed-file readback; no retry."""
import argparse
import ast
import base64
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
ENV = P + '/env/miniforge3/envs/unitraj_cu128'
RESEARCH = Path('D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23')
REMOTE = ENV + '/bin/python -B -I -S -'
SSH = r'C:\Windows\System32\OpenSSH\ssh.exe'
KEYGEN = r'C:\Windows\System32\OpenSSH\ssh-keygen.exe'
CONFIG = WORK/'autobot_counterexample_diagnostic_v0_1/TRANSPORT_ASCII.json'
HOST_KEY = 'SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc'


def sha(data): return hashlib.sha256(data).hexdigest()
def load(path): return json.loads(Path(path).read_text(encoding='utf-8-sig'))
def put(name, value):
    path = HERE/name
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = value if isinstance(value, bytes) else (json.dumps(value, ensure_ascii=True, indent=2)+'\n').encode('ascii')
    with path.open('xb') as f: f.write(raw)


def prepare():
    if (HERE/'REQUEST.json').exists(): raise RuntimeError('preparation already exists')
    deploy_path = WORK/'task_D_batch6_recovery_approval_final_v0_2/final/DEPLOYMENT_FILES_PROPOSED.json'
    deployment = load(deploy_path)
    by_sha = {r['sha256']:r['source'] for r in deployment['files']}
    files = []
    reused = []
    missing = []
    seen = set()

    def add(path, expected, evidence, local=None, category='metadata', mode='capture', dependency=False):
        if path in seen: raise RuntimeError('duplicate fixed path: '+path)
        seen.add(path)
        if not path.startswith(P+'/') or '/..' in path or not path.endswith(('.json','.py')):
            raise RuntimeError('unapproved path kind')
        candidate = Path(local or by_sha.get(expected, '')) if (local or expected in by_sha) else None
        if candidate is not None and candidate.is_file():
            raw = candidate.read_bytes()
            if sha(raw) != expected: raise RuntimeError('local complete copy SHA mismatch: '+str(candidate))
            if mode == 'capture':
                reused.append({'path':path,'sha256':expected,'bytes':len(raw),'local_path':str(candidate),
                               'local_mtime_ns':candidate.stat().st_mtime_ns,
                               'historical_acquisition_time':'not inferred from mtime; source evidence recorded below',
                               'source_evidence':evidence,'status':'REUSED_COMPLETE_HASH_MATCHED_NOT_CURRENT_SERVER_CHECK'})
                return
        row = {'path':path,'expected_sha256':expected,'source_evidence':evidence,'mode':mode,
               'category':category,'max_bytes':512*1024 if category=='source' else 64*1024*1024}
        if dependency: row['dependency_root']=True
        files.append(row)

    site = ENV+'/lib/python3.10/site-packages/filelock/'
    add(site+'__init__.py',None,'CL50 historical traceback: filelock/__init__.py:38',category='source')
    add(site+'_strict.py',None,'CL50 historical traceback: _strict.py:73,79; exact source not yet obtained',category='source',dependency=True)
    add(ENV+'/lib/python3.10/platform.py','87e7d2f54b21b290b35dfa2bdcb66e4d80a275be8c9b6abd0fae3ceb3dd62547',
        'task_D_v0_49_memory_tensor_compare/platform.py.source and CL50 preflight',category='source',mode='hash_only')
    history = WORK/'task_D_batch6_recovery_glue_v0_5/delivery_final_03/history'
    for n in range(1,6):
        src=history/('train-s02-batch-%04d.json'%n)
        obj=load(src)
        for key in (('manifest',) if n==1 else ('index','manifest')):
            r=obj[key];add(r['path'],r['sha256'],{'path':str(src),'sha256':sha(src.read_bytes()),'field':key})
        missing.append({'batch':n,'file':'conversion_binding.json','reason':'exact server path/SHA not registered in preceding bounded extraction; not guessed'})
        if n==1: missing.append({'batch':1,'file':'scene_manifest.json','reason':'separate scene_manifest path not registered; existing batch_index.json retained locally and not re-requested'})
    snapshot = WORK/'task_D_recovery_morning_snapshot_20261026/evidence'
    for n in range(6,21):
        v=snapshot/('files/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-%04d/INDEX_VALIDATION_RECORD.json'%n)
        obj=load(v)
        for name in ('scene_manifest.json','production_manifest.json','conversion_binding.json'):
            r=obj['products'][name]
            add(r['path'],r['sha256'],{'path':str(v),'sha256':sha(v.read_bytes()),'field':'products.'+name})
    dev=RESEARCH/'task_D/config/dev_conversion.actual.json'
    obj=load(dev)
    add(obj['dev']['output']+'/production_manifest.json','9b5e688bee2d7602aa7d32846726d173420bd2b35a6f9c1265df2e076fc40fe4',
        {'path':str(dev),'sha256':sha(dev.read_bytes())},RESEARCH/'task_D/reports/server/dev_production_manifest.json')
    add(obj['bindings']['c_bound_dev_list'],obj['bindings']['c_bound_dev_list_sha256'],
        {'path':str(dev),'sha256':sha(dev.read_bytes()),'field':'bindings.c_bound_dev_list'})
    add(P+'/configs/task_C_cross_stage_ledger_v1_0/production.json','1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3',
        'morning SOURCE_FILE_BINDINGS.json',snapshot/'files/configs/task_C_cross_stage_ledger_v1_0/production.json',mode='hash_only')
    inv=WORK/'task_D_batch6_index_gate_native_v0_6/package/inputs/BUDGET_INVENTORY_EFFECTIVE.json'
    add(P+'/isolation/task_D_batch6_index_gate_native_v0_6_attempt1/package/inputs/BUDGET_INVENTORY_EFFECTIVE.json',
        '3a5a5fcc01e0af76b5c89a8dfb84ecac7ba3554081a0a8d607d0771d73a0b01a','existing v0.6 deployment package',inv,mode='hash_only')
    conditional={n:{'path':ENV+'/lib/python3.10/'+n+'.py','category':'source','mode':'capture','max_bytes':512*1024,
                    'expected_sha256':None,'condition':'actual direct import only'} for n in ('tempfile','shutil')}
    assert len(seen)==len(files)+len(reused)
    request={'project':P,'remote_files':files,'conditional_files':conditional,'reuse':reused,'missing_fixed_paths':missing,
             'totals':{'source':2*1024*1024,'metadata':256*1024*1024},'read_deadline_seconds':60,
             'no_database_or_pkl':True,'no_scene_reads':True,'no_directory_scan':True,'four_gates':'NOT_RUN',
             'authorization_reference':{'parent_instruction':'one bounded server read-only retrieval; no H5 test/change',
                'user_quotes':['保持着','我要睡觉了，现在我已经关闭屏幕，但是vpn和网络连接依旧开着，后续的任务有你负责推进了，切记细致负责、顾全大局，独立思考。']}}
    payload=('REQUEST='+repr({k:request[k] for k in ('project','remote_files','conditional_files','totals')})+'\n').encode('utf-8')+(HERE/'collect_remote.py').read_bytes()
    compile(payload,'<fixed-readonly-stdin>','exec')
    config=load(CONFIG)
    if config['host']!='thsxw@10.4.42.243' or config['host_fingerprint']!=HOST_KEY:raise RuntimeError('transport binding')
    argv=[SSH,'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','HostKeyAlgorithms=ssh-ed25519',
          '-o','ConnectTimeout=15','-o','ConnectionAttempts=1','-o','UserKnownHostsFile='+config['known_hosts'],
          '-i',config['identity_file'],config['host'],REMOTE]
    put('REQUEST.json',request);put('stdin.py',payload)
    put('STATIC_CHECK.json',{'status':'FIXED_LIST_PREPARED_NO_SSH','remote_file_count':len(files),'local_reuse_count':len(reused),
        'conditional_source_count':len(conditional),'duplicates':False,'remote_argv':argv,'local_python':sys.executable,
        'python_version':sys.version,'transport_config':str(CONFIG),'transport_sha256':sha(CONFIG.read_bytes()),
        'payload_sha256':sha(payload),'payload_bytes':len(payload),'created_local_ns':time.time_ns(),
        'scripts':{p.name:sha(p.read_bytes()) for p in (HERE/'read_once.py',HERE/'collect_remote.py')}})
    print(json.dumps({'prepared':True,'remote':len(files),'reused':len(reused),'payload_sha256':sha(payload)}))


def execute():
    if (HERE/'START.json').exists():raise RuntimeError('single attempt marker exists; no retry')
    request=load(HERE/'REQUEST.json');check=load(HERE/'STATIC_CHECK.json');payload=(HERE/'stdin.py').read_bytes()
    if sha(payload)!=check['payload_sha256']:raise RuntimeError('stdin changed')
    for name,digest in check['scripts'].items():
        if sha((HERE/name).read_bytes())!=digest:raise RuntimeError('local runner changed')
    if sha(CONFIG.read_bytes())!=check['transport_sha256']:raise RuntimeError('transport config changed')
    put('START.json',{'local_started_ns':time.time_ns(),'authorization_reference':request['authorization_reference'],
                      'single_attempt':True,'argv':check['remote_argv']})
    # Reuse the audited pure parser, not the validation launcher or payload.
    parser_file=WORK/'autobot_counterexample_diagnostic_v0_1/validation_entry.py'
    tree=ast.parse(parser_file.read_text(encoding='utf-8'))
    fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='pinned_ed25519_keys')
    env={'base64':base64,'hashlib':hashlib,'HOST_KEY':HOST_KEY}
    exec(compile(ast.Module(body=[fn],type_ignores=[]),str(parser_file),'exec'),env)
    found=subprocess.run([KEYGEN,'-F','10.4.42.243','-f',load(CONFIG)['known_hosts']],capture_output=True,timeout=5,check=False)
    if found.returncode:raise RuntimeError('public known_hosts lookup failed')
    host=env['pinned_ed25519_keys'](found.stdout.decode('utf-8'))
    put('HOST_KEY_CHECK.json',{'result':host,'lookup_exit':found.returncode,'lookup_stdout_sha256':sha(found.stdout),
        'lookup_stderr':found.stderr.decode('utf-8','replace'),'parser_source_sha256':sha(parser_file.read_bytes())})
    started=time.time_ns();mono=time.monotonic()
    child=subprocess.Popen(check['remote_argv'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    put('SSH_STARTED.json',{'pid':child.pid,'local_ns':time.time_ns()})
    timed_out=False
    try:
        out,err=child.communicate(payload,timeout=80) # connect<=15s; remote read alarm=60s
        code=child.returncode
    except subprocess.TimeoutExpired as exc:
        out,err=exc.output or b'',exc.stderr or b'';code=child.poll();timed_out=True
        # No new remote action, signal, reconnection, or retry.
    put('stdout.raw',out);put('stderr.raw',err)
    receipt={'local_started_ns':started,'local_finished_ns':time.time_ns(),'elapsed_seconds':time.monotonic()-mono,
             'exit_code':code,'timed_out':timed_out,'stdout_bytes':len(out),'stderr_bytes':len(err),
             'stdout_sha256':sha(out),'stderr_sha256':sha(err),'signals_sent':[],'ssh_attempts':1}
    put('SSH_EXIT.json',receipt)
    records=[];final=None;parse_error=None
    allowed={r['path']:r for r in request['remote_files']}
    allowed.update({r['path']:r for r in request['conditional_files'].values()})
    seen=set()
    try:
        for line in out.splitlines():
            row=json.loads(line)
            if row['kind']=='file':
                name=row['path']
                if name not in allowed or name in seen:raise RuntimeError('unexpected/duplicate returned file')
                seen.add(name)
                if 'data_b64' in row:
                    data=base64.b64decode(row.pop('data_b64'),validate=True)
                    if len(data)!=row['bytes'] or sha(data)!=row['sha256'] or len(data)>allowed[name]['max_bytes']:
                        raise RuntimeError('received bytes/hash/cap mismatch')
                    rel='originals/'+name[len(P)+1:]
                    put(rel,data);row['local_path']=rel
                records.append(row)
            elif row['kind']=='final':
                if final is not None:raise RuntimeError('duplicate final')
                final=row
            else:records.append(row)
    except BaseException as exc:
        parse_error={'type':type(exc).__name__,'error':str(exc)}
    put('READBACK.json',{'receipt':receipt,'records':records,'final':final,'parse_error':parse_error,'reuse':request['reuse'],
                         'missing_fixed_paths':request['missing_fixed_paths'],'four_gates':'NOT_RUN'})
    manifest={str(p.relative_to(HERE)).replace('\\','/'):{'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())}
              for p in sorted(HERE.rglob('*')) if p.is_file() and p.name!='FILES.json'}
    put('FILES.json',{'files':manifest})
    summary={'exit':code,'timeout':timed_out,'remote_final':final,'files_returned':len(seen),'parse_error':parse_error,
             'manifest_sha256':sha((HERE/'FILES.json').read_bytes())}
    print(json.dumps(summary,ensure_ascii=True))
    return 0 if code==0 and not timed_out and final and final['status']=='READ_ONLY_COMPLETE' and not parse_error else 1


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--prepare',action='store_true');parser.add_argument('--execute',action='store_true')
    args=parser.parse_args()
    if args.prepare==args.execute:parser.error('select exactly one action')
    if args.prepare:prepare()
    else:raise SystemExit(execute())
