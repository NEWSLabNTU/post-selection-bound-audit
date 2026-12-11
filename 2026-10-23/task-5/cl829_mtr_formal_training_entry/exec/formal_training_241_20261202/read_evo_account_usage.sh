set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_EVO_USAGE'
import json,os,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/mnt/evo/thsxw')
usage=subprocess.run(['du','-x','-B1','--max-depth=2',str(root)],capture_output=True,text=True,timeout=200)
rows=[]
for line in usage.stdout.splitlines():
    amount,path=line.split('\t',1)
    rows.append({'allocated_bytes':int(amount),'path':path})
processes=[]
for proc in Path('/proc').iterdir():
    if not proc.name.isdecimal() or int(proc.name)==os.getpid(): continue
    try:
        if proc.stat().st_uid!=os.getuid(): continue
        args=(proc/'cmdline').read_bytes().split(b'\0')
        cwd=os.readlink(proc/'cwd')
        executable=os.readlink(proc/'exe')
        paths={p.decode('utf-8','replace') for p in args if p.startswith((str(root)+'/').encode())}
        if cwd.startswith(str(root)+'/'): paths.add(cwd)
        if executable.startswith(str(root)+'/'): paths.add(executable)
        fd_paths=set()
        for fd in (proc/'fd').iterdir():
            try:
                path=os.readlink(fd)
                if path.startswith(str(root)+'/'): fd_paths.add(path)
            except (OSError,PermissionError): pass
        mapped=set()
        try:
            for line in (proc/'maps').read_text().splitlines():
                bits=line.split(None,5)
                if len(bits)==6 and bits[5].startswith(str(root)+'/'): mapped.add(bits[5])
        except (OSError,PermissionError): pass
        if paths or fd_paths or mapped:
            processes.append({'pid':int(proc.name),'comm':(proc/'comm').read_text().strip(),
                              'cwd':cwd,'executable':executable,'argument_paths':sorted(paths),
                              'open_evo_paths':sorted(fd_paths),'mapped_evo_paths':sorted(mapped)})
    except (FileNotFoundError,PermissionError,ProcessLookupError,OSError): continue
print('CL829_EVO_ACCOUNT_USAGE',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),
      'root':str(root),'du_returncode':usage.returncode,'du_stderr':usage.stderr,
      'usage':sorted(rows,key=lambda row:row['allocated_bytes'],reverse=True),
      'live_process_references':processes},sort_keys=True))
CL829_EVO_USAGE
