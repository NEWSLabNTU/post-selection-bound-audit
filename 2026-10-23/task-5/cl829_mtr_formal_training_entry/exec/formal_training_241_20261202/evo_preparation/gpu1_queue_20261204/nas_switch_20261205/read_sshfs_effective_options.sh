set -euo pipefail
/usr/bin/python3 -I -S -B - <<'CL829_SSHFS_CONFIG'
import json,os,subprocess
from pathlib import Path
from datetime import datetime,timezone
options=[];override=False
for p in Path('/proc').iterdir():
    if not p.name.isdecimal():continue
    try:
        if p.stat().st_uid!=os.getuid() or (p/'comm').read_text().strip()!='ssh':continue
        args=[x.decode('utf8','replace') for x in (p/'cmdline').read_bytes().split(b'\0') if x]
        if 'thsxw@140.112.28.100' not in args:continue
        for i,a in enumerate(args):
            if a=='-F' and i+1<len(args):options+=['-F',args[i+1]];override=True
            if a=='-p' and i+1<len(args):options+=['-p',args[i+1]]
            value=args[i+1] if a=='-o' and i+1<len(args) else a[2:] if a.startswith('-o') else ''
            if value.split('=',1)[0].lower() in ('serveraliveinterval','serveralivecountmax','connecttimeout','connectionattempts','tcpkeepalive'):
                options+=['-o',value]
        break
    except (OSError,PermissionError,ProcessLookupError):continue
result=subprocess.run(['/usr/bin/ssh','-G',*options,'thsxw@140.112.28.100'],capture_output=True,text=True,timeout=15)
keys={'serveraliveinterval','serveralivecountmax','connecttimeout','connectionattempts','tcpkeepalive','batchmode'}
effective={}
for line in result.stdout.splitlines():
    parts=line.split(None,1)
    if len(parts)==2 and parts[0] in keys:effective[parts[0]]=parts[1]
version=subprocess.run(['/usr/bin/sshfs','--version'],capture_output=True,text=True,timeout=10)
print('CL829_SSHFS_EFFECTIVE',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'ssh_g_exit':result.returncode,'alternate_config_present':override,'connection_options':effective,'sshfs_version':(version.stdout+version.stderr).strip()},sort_keys=True))
CL829_SSHFS_CONFIG
