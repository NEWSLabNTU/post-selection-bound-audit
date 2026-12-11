import os,pwd,json
from pathlib import Path
uid=pwd.getpwnam('thsxw').pw_uid;matches=[]
for p in Path('/proc').iterdir():
 if not p.name.isdigit():continue
 try:
  if p.stat().st_uid!=uid:continue
  command=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode('utf-8','replace')
 except FileNotFoundError:continue
 if 'cl308' in command:matches.append(dict(pid=int(p.name),command=command))
root=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01')
print(json.dumps(dict(cl308_processes=matches,root_exists=root.exists())),flush=True)
