"""Execute only the new 29O local check or its audit. No old test in this wrapper."""
from pathlib import Path
from datetime import datetime
import hashlib,sys,subprocess,difflib,json
O=Path(__file__).resolve().parent
T=O.parents[4]
def now():return datetime.now().astimezone().isoformat()
def eq(k,x,v):
    print(k,'observed',x,'expected',v,flush=True)
    if x!=v: raise ValueError(k)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify():
    eq('manifest',sha(manifest),pin)
    for line in manifest.read_text('utf8').splitlines():
        name,h=line.split('\t')
        eq(name,sha(T/name),h)
def diff(old,new,fn):
    with (O/'records'/fn).open('x',encoding='utf8') as f:
        f.writelines(difflib.unified_diff(old.read_text('utf8').splitlines(True),
            new.read_text('utf8').splitlines(True),old.name,new.name))
if __name__=='__main__':
    task,pin=sys.argv[1:]
    if task!='audit_o_r2':raise ValueError('unexpected task')
    manifest=O/(task+'.tsv')
    print('start',now())
    verify()
    diff(O/'check_audit_o.py',O/'check_audit_o_r2.py','audit_script.diff')
    diff(O/'verify_and_run.py',O/'audit_runner_r2.py','audit_runner.diff')
    with (O/'records'/(task+'.txt')).open('xb') as f:
        rc=subprocess.run([sys.executable,'-IB','-X','utf8','-u',str(O/('check_'+task+'.py'))],
                 cwd=O,stdout=f,stderr=subprocess.STDOUT).returncode
    print('finish',now(),'rc',rc,flush=True)
    verify()
    raise SystemExit(rc)
