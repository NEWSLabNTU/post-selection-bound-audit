set -eu
date -Is
/usr/bin/python3 -I -B - <<'PY'
from pathlib import Path
import os,socket,pwd,stat,json,hashlib,re
assert socket.gethostname()=='newslab-118-server' and os.getuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
J=Path('/mnt/renegade/thsxw/DenseTNT_CL1312_AB')
assert J.resolve(strict=True)==J and J.stat().st_uid==os.getuid() and stat.S_IMODE(J.stat().st_mode)==0o700
tag='DenseTNT-LAB-B3-source-'
reg='DenseTNT-CL1312-B3-source'
def show(p):
    try:s=p.lstat()
    except FileNotFoundError:
        print(p.name,'absent');return False
    assert s.st_uid==os.getuid() and not stat.S_ISLNK(s.st_mode)
    print(p.name,'type',stat.filemode(s.st_mode),'bytes',s.st_size,'mtime',s.st_mtime_ns)
    if p.name in ('hold24-seat','hold24-prepared','private24.log'):
        assert stat.S_ISREG(s.st_mode) and s.st_nlink==1 and s.st_size<=32768
        b=p.read_bytes()
        print('evidence_sha',hashlib.sha256(b).hexdigest())
        if p.name.startswith('hold24-'):
            o=json.loads(b)
            assert o['op'] in ('seat','prepared') and re.fullmatch('[a-zA-Z]+',o['kind'])
            print(o['kind'],[(f,n,i) for f,n,i in o['frames'] if re.fullmatch(r'[\w.]+\.py',f) and re.fullmatch(r'[\w<>]+',n) and isinstance(i,int)])
        else:
            for line in b.decode('utf-8','replace').splitlines():
                m=re.fullmatch(r'  File "(?:.*/)?([\w.]+\.py)", line (\d+), in ([\w<>]+)',line)
                if m:print('frame',*m.groups())
                m=re.match(r'^([A-Za-z]+(?:Error|Exception))(?::|$)',line)
                if m:print('exception',m.group(1))
                if line.startswith('HOLD24 '):print('normalized_hold')
                for k in ('command not found','No such file or directory','Permission denied','Syntax error','syntax error','not found','invalid option'):
                    if k in line:print('launch_category',k)
    return True
for n in ('tmux24','private24.log','draft24','summary24','prepared24','go24','authorized24','halt24','hold24-prepared','hold24-seat','hold24-issue','closed24'):
    show(J/n)
for n in ('dossier','outer-log','parent','start','public','ready','binding','published','failure','end','fault','exit','outer20'):show(J/(tag+n))
if show(J/reg):
    assert (J/reg).is_dir()
    for n in ('begin','20261006-open','20261006-producer-evidence-and-source-lease','20261006-export'):show(J/reg/n)
PY
date -Is
