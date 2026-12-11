import hashlib, importlib.metadata, json, os, shutil, subprocess, sys
from pathlib import Path

cfg = json.loads(sys.stdin.read())
root = Path('/home/thsxw/cl131/cl286_rehearsal241_01')
rows = []
for name, expected in cfg['dependencies'].items():
    path = Path(name)
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    rows.append(dict(path=name, expected=expected, actual=actual, passed=actual == expected))
metadata = {}
for name in ('numpy', 'scipy', 'h5py', 'torch'):
    try:
        metadata[name] = importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        metadata[name] = None
data_paths = {key:dict(path=value,exists=Path(value).exists()) for key,value in cfg['paths'].items()}
print(json.dumps(dict(python=sys.version, executable=sys.executable, uid=os.getuid(),
    packages=metadata, dependencies=rows, all_dependencies_match=all(r['passed'] for r in rows),
    rehearsal_directory_exists=root.exists(), data_path_metadata_only=data_paths,
    nice=os.getpriority(os.PRIO_PROCESS,0), io_class=subprocess.check_output(['ionice','-p',str(os.getpid())],text=True).strip(),
    free_bytes=shutil.disk_usage(root.parent).free,
    CL308_processes=subprocess.check_output(['ps','-u',str(os.getuid()),'-o','pid,ppid,sid,lstart,ni,args'],text=True)),sort_keys=True))
