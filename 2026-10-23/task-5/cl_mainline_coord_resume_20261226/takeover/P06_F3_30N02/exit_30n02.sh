nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
ulimit -c 0
umask 077
export CUDA_VISIBLE_DEVICES=
cd /home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/01_s06_f3
python3 -IB - <<'PY'
import os,stat,json,re,hashlib,fcntl
from pathlib import Path
def regular(n):
    try:s=os.lstat(n)
    except FileNotFoundError:return False
    assert stat.S_ISREG(s.st_mode) and s.st_uid==os.geteuid() and s.st_nlink==1
    return True
def raw(n):
    assert regular(n)
    return Path(n).read_bytes()
step,pin,rc=raw('attempt/EXIT').decode('ascii').split()
r=raw('request.json')
match=hashlib.sha256(r).hexdigest()==pin
assert step=='01_s06_f3' and match
q=json.loads(r)
staff={k:regular('attempt/'+k+'.json') for k in ('START','KEEPER_CLAIM','ENTRY','KEEPER_RECORD','KEEPER_CONTEXT','KEEPER_CONFIRM')}
assert q['log']=='/home/thsxw/cl829_mtr_scoring/desk_f3_30k_01/ACCESS_LOG.md' and regular(q['log'])
with open(q['log'],'rb') as f:
    fcntl.flock(f,fcntl.LOCK_SH)
    s=os.fstat(f.fileno())
    meta=[s.st_dev,s.st_ino,s.st_size]
    log=f.read()
report=dict(step=step,matching=match,actual_exit=int(rc),observed=staff,log_same=meta==[2065, 46150717, 423903] and hashlib.sha256(log).hexdigest()=='289539aed40228ce9f5b0964569e57f3ab227811a4d91a49c021e85ef76eb610')
report['outputs']=[[regular(Path(q[k])/name) for name in ('ACCESS.json','READ_COUNTS.json','F3.json')] for k in ('destination','backup')]
if regular('attempt/private.err'):
    frames=[]
    known={'link06_b.py','before_06_b.py','keeper06.py','witness.py','admin_link.py','host_q2.py','cl149_gate.py','scoring_entries.py','route_7.py','runtime_706.py','software_706.py','release_706.py','current_706.py','common.py','<module>','reading.py','gate.py','models.py','score.py','cache_build.py','native_rows.py','scoring.py','ledger.py','semantics.py','scoring_706.py','model_adapter.py','gate_706.py','release.py','before.py','assemble.py','route.py','sources.py'}
    kind=None
    with open('attempt/private.err','rb') as f:
        for l in f:
            a=re.match(rb'^  File "([^"]+)", line ([0-9]+)',l)
            if a and os.path.basename(a[1]).decode('ascii','ignore') in known:
                frames.append([os.path.basename(a[1]).decode('ascii','ignore'),int(a[2])])
            z=re.match(rb'^(AssertionError|KeyError|ValueError|OSError|PermissionError|NameError|IndexError|RuntimeError|AttributeError|ModuleNotFoundError|ImportError|FileNotFoundError|TypeError|Stop|Hold|SyntaxError)(?:$|:)',l)
            if z:kind=z[1].decode('ascii')
    report.update(frames=frames[-12:],error_type=kind)
print(json.dumps(report,separators=(',',':')))
PY
