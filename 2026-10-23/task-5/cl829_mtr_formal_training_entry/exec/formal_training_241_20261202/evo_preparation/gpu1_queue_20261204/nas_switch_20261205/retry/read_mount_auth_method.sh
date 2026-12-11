set -euo pipefail
/usr/bin/python3 -I -S -B - <<'PY'
import json,os
from pathlib import Path
rows=[]
for p in Path('/proc').iterdir():
    if not p.name.isdecimal():continue
    try:
        if p.stat().st_uid!=os.getuid():continue
        name=(p/'comm').read_text().strip()
        if name not in ('ssh','sshfs'):continue
        args=[v.decode('utf8','replace') for v in (p/'cmdline').read_bytes().split(b'\0') if v]
        if not any('140.112.28.100' in v for v in args):continue
        paths=[];password_stdin=False
        for i,a in enumerate(args):
            if a in ('-i','-F') and i+1<len(args):paths.append([a,args[i+1]])
            option=args[i+1] if a=='-o' and i+1<len(args) else a[2:] if a.startswith('-o') else ''
            for value in option.split(','):
                if value=='password_stdin':password_stdin=True
                if value.lower().startswith(('identityfile=','userknownhostsfile=')):paths.append(value)
        rows.append({'pid':int(p.name),'name':name,'credential_paths':paths,'password_stdin':password_stdin})
    except (OSError,ProcessLookupError,PermissionError):continue
print('CL829_MOUNT_AUTH_METHOD',json.dumps(rows,sort_keys=True))
PY
