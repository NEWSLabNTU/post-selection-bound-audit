"""Report lstat metadata of synthetic role outputs. Never open any experiment file."""
import datetime
import json
import os
import re
import stat
from pathlib import Path

root=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01')
assert root.is_dir() and not root.is_symlink()
rows=[]
dirs=[]
role=re.compile(r'^[ABC][1-6]\.(?:result\.json|actual\.json|npz|opened\.json|draft\.json|acknowledged\.json)$')
for directory, names, files in os.walk(root,followlinks=False):
    folder=Path(directory)
    rel=folder.relative_to(root)
    names[:]=sorted(n for n in names if not (folder/n).is_symlink())
    # Keep official sizes only; path shape and role are resolved on the desktop.
    if folder.name in ('scoring','desc','truth_run_01','continuation','raw_gains','N2') or len(rel.parts)<=2:
        dirs.append(rel.as_posix())
    for name in sorted(files):
        p=folder/name
        if not (role.fullmatch(name) or name=='scoring.sha256' or 'scoring' in rel.parts or 'desc' in rel.parts):continue
        s=p.lstat()
        if not stat.S_ISREG(s.st_mode):continue
        rows.append([p.relative_to(root).as_posix(),s.st_size])
print(json.dumps(dict(root=str(root),at=datetime.datetime.now().astimezone().isoformat(),nice=os.getpriority(os.PRIO_PROCESS,0),directories=dirs,files=rows,method='os.walk followlinks=False and lstat only; symlink directories excluded')))
