ROOTS=['/home/thsxw/cl131/cl286_noise_controls_execution', '/home/thsxw/cl131/cl286_rehearsal241_01', '/home/thsxw/cl131/cl286_rehearsal241_02', '/home/thsxw/cl131/cl286_rehearsal241_03']
"""P13 raw existing launch metadata and current load only; no launches or writes."""
from pathlib import Path
import datetime,hashlib,json,os,sys
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5'):raise RuntimeError('HDF5 forbidden')
        if args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise RuntimeError('remote writes forbidden')
sys.addaudithook(guard)
def file_record(p):
    raw=p.read_bytes();s=p.stat()
    return dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),mtime_ns=s.st_mtime_ns,value=json.loads(raw))
result=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),load_average=list(os.getloadavg()),proc_loadavg=Path('/proc/loadavg').read_text().strip(),roots=[])
for name in ROOTS:
    root=Path(name)/'preflight_runs';group=dict(path=str(root),exists=root.is_dir(),runs=[])
    if root.is_dir():
        for run in sorted(root.iterdir()):
            if not run.is_dir() or run.is_symlink():continue
            paths=[]
            for sub in ('launch_requests','launches'):
                folder=run/sub
                if folder.is_dir():paths.extend(sorted(folder.glob('*.json')))
            for leaf in ('launch.json','terminal.json','heartbeat.json'):
                p=run/leaf
                if p.is_file():paths.append(p)
            group['runs'].append(dict(path=str(run),records=[file_record(p) for p in paths]))
    result['roots'].append(group)
print(json.dumps(result,ensure_ascii=True))
