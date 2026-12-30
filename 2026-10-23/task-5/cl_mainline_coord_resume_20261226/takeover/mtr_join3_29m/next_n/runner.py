from pathlib import Path
from datetime import datetime
import sys, subprocess, hashlib
D=Path(__file__).resolve().parent
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def now():
    return datetime.now().astimezone().isoformat()
def verify(path,pin):
    if digest(path)!=pin:raise ValueError("manifest")
    for line in path.read_text('utf8').splitlines():
        n,h=line.split('\t')
        if digest(D/n)!=h:raise ValueError(n)
        print(n,h)
if __name__=='__main__':
    name,pin=sys.argv[1:]
    assert name in ('n','cg','pair','audit','extras')
    print('START',now(),sys.version,flush=True)
    manifest=D/(name+'.tsv')
    verify(manifest,pin)
    with (D/'records'/(name+'.txt')).open('xb') as f:
        rc=subprocess.run([sys.executable,'-IB','-X','utf8','-u',str(D/('check_'+name+'.py'))],
            stdout=f,stderr=subprocess.STDOUT,cwd=D).returncode
    print('EXIT',rc,now(),flush=True)
    verify(manifest,pin)
    raise SystemExit(rc)
