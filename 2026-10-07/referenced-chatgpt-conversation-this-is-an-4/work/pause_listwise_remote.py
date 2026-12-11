from pathlib import Path
import os,signal,json,time
root=Path('/root/autodl-tmp/selector_listwise_v1');results=root/'results'
names=['setup_and_run.py','orchestrate.py','worker.py','preflight.py','choose.py','report.py','audit.py','write_report.py','hydrate.py','download_environment.py','resolve_environment.py']
owned={str(root/n).encode() for n in names};found=[]
for p in Path('/proc').iterdir():
    if not p.name.isdigit() or int(p.name)==os.getpid():continue
    try:
        argv=(p/'cmdline').read_bytes().split(b'\0');matched=[a for a in argv if a in owned]
        if matched:found.append((int(p.name),Path(matched[0].decode()).name))
        elif any(b'nvidia-smi' in a for a in argv) and os.readlink(p/'fd/1')==str((results/'gpu_usage.csv').resolve()):
            found.append((int(p.name),'own_gpu_monitor'))
    except (FileNotFoundError,PermissionError,OSError):pass
# Stop orchestrators first so they cannot create another worker during shutdown.
for pid,name in found:
    if name in ('setup_and_run.py','orchestrate.py'):
        try:os.kill(pid,signal.SIGSTOP)
        except ProcessLookupError:pass
for pid,name in found:
    try:os.kill(pid,signal.SIGTERM);os.kill(pid,signal.SIGCONT)
    except ProcessLookupError:pass
time.sleep(2)
remaining=[]
for pid,name in found:
    p=Path('/proc')/str(pid)
    if p.exists():
        try:
            if (p/'cmdline').read_bytes().strip(b'\0'):remaining.append((pid,name));os.kill(pid,signal.SIGKILL)
        except (FileNotFoundError,ProcessLookupError):pass
time.sleep(1)
inner=len(list((results/'inner').glob('*/*/*/*/*/complete.json')));refits=len(list((results/'refit').glob('*/*/*/*/*/complete.json')))
record=dict(phase='paused',user_requested=True,completed_inner=inner,total_inner=360,completed_refits=refits,total_refits=90,
    completed_artifacts_preserved=True,incomplete_trajectories_restart_from_original_seed=True,stopped_processes=found,
    resume_command='/root/autodl-tmp/selector_listwise_v1/env/bin/python -u /root/autodl-tmp/selector_listwise_v1/orchestrate.py')
results.mkdir(exist_ok=True);(results/'pause.json').write_text(json.dumps(record,indent=2));(results/'phase.json').write_text(json.dumps(record,indent=2))
print('EXPERIMENT_PAUSED',json.dumps(record),flush=True)
