import base64,collections,hashlib,json,os,subprocess,sys,time
from pathlib import Path
ROOT=Path('/home/thsxw/cl131/cl286_rehearsal241_02')
sys.path.insert(0,str(ROOT/'amendment04'))
import cl286_truth as truth
rows=[]
for entry in truth.process_paths():
    row=truth.process_identity(int(entry.name),include_command=False)
    if row is not None:rows.append(row)
observed=dict(at=time.time(),uid=os.getuid(),process_count=len(rows),
              process_counts_by_uid=dict(collections.Counter(str(r.get('uid')) for r in rows)),
              unreadable_basic_metadata=[r for r in rows if r['state']=='unknown'],runs={})
gpu=subprocess.run(['nvidia-smi','--query-compute-apps=pid,used_gpu_memory','--format=csv,noheader'],capture_output=True,text=True)
observed['gpu_compute_processes']=dict(rc=gpu.returncode,stdout=gpu.stdout,stderr=gpu.stderr)
for directory in sorted((ROOT/'preflight_runs').glob('*')):
    if not directory.is_dir() or directory.name.startswith('.'):continue
    files={}
    selected=[directory/n for n in ('launch.json','heartbeat.json','terminal.json','PREFLIGHT.json','PREFLIGHT_REPORT_CL286.md')]
    selected += [directory/(k+'.json') for k in 'abcdefghij']
    selected += list((directory/'journal').glob('*.json'))+list((directory/'launches').glob('*.json'))
    for path in selected:
        if path.is_file():
            data=path.read_bytes()
            files[path.relative_to(directory).as_posix()]=dict(sha256=hashlib.sha256(data).hexdigest(),body_base64=base64.b64encode(data).decode())
    run=dict(files=files,ownership={})
    if (directory/'launch.json').exists():
        launch=json.loads((directory/'launch.json').read_bytes())
        for name in ('same_process','group_present'):
            try:run['ownership'][name]=getattr(truth,name)(launch)
            except Exception as exc:run['ownership'][name]=dict(error=type(exc).__name__+': '+str(exc))
        try:run['ownership']['starter_present']=truth.starter_present(directory,launch)
        except Exception as exc:run['ownership']['starter_present']=dict(error=type(exc).__name__+': '+str(exc))
        run['ownership']['launch_identity']=launch
        run['ownership']['actual_identity']=truth.process_identity(launch['pid'],include_command=False)
        run['ownership']['same_session_members']=[r for r in rows if r.get('session')==launch.get('session')]
        if run['ownership']['actual_identity'] is not None:
            run['ownership']['io_priority']=subprocess.run(['ionice','-p',str(launch['pid'])],capture_output=True,text=True).stdout.strip()
            try:run['ownership']['nice']=os.getpriority(os.PRIO_PROCESS,launch['pid'])
            except ProcessLookupError:pass
            try:
                run['ownership']['io_counters']=Path('/proc',str(launch['pid']),'io').read_text()
            except (FileNotFoundError,PermissionError):pass
    if (directory/'run.log').exists():
        with (directory/'run.log').open('rb') as stream:
            stream.seek(max(0,(directory/'run.log').stat().st_size-16000))
            run['run_log_tail']=stream.read().decode('utf-8',errors='replace')
    observed['runs'][directory.name]=run
print(json.dumps(observed,sort_keys=True))
