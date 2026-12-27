set -eu -o pipefail
test "$(id -un)" = thsxw
/usr/bin/python3 -IB - <<'PY'
import os,stat,time
from pathlib import Path as P
root=P('/var/tmp')
a=root/'thsxw_mtr_womd07_139_20261210'
b=root/'thsxw_mtr_womd08_139_20261212'
n=root/'thsxw_mtr_womd07_139_noise_20261212'
uid=os.getuid()
dev=root.stat().st_dev
print('TIME_NS',time.time_ns())
for p in (a,b,n):
    assert p.resolve()==p and p.stat().st_uid==uid and p.stat().st_dev==dev
targets=[a/'environment.tar',a/'parity_inputs',b/'gate_a',b/'pf_a0004',b/'locks',b/'trig',n]
pidrefs=[0]*len(targets)
unknown=0
for proc in P('/proc').iterdir():
    if not proc.name.isdigit():continue
    try:
        if proc.stat().st_uid!=uid:continue
        for f in (proc/'cwd',proc/'exe',*(proc/'fd').iterdir()):
            try:
                dest=os.readlink(f)
            except FileNotFoundError:continue
            for j,x in enumerate(targets):
                if dest==str(x) or dest.startswith(str(x)+'/'):pidrefs[j]+=1
    except (PermissionError,FileNotFoundError,ProcessLookupError):unknown+=1
print('OWN_PROC_INCOMPLETE',unknown)
deadline=time.monotonic()+5
for j,x in enumerate(targets):
    stack=[x]
    files=links=shared=skip=allocated=logical=0
    while stack and files<30000 and time.monotonic()<deadline:
        p=stack.pop()
        try:
            st=p.lstat()
            if st.st_uid!=uid or st.st_dev!=dev:skip+=1
            elif stat.S_ISLNK(st.st_mode):links+=1
            elif stat.S_ISDIR(st.st_mode):stack.extend(p.iterdir())
            elif stat.S_ISREG(st.st_mode):
                files+=1
                logical+=st.st_size
                if st.st_nlink>1:shared+=1
                else:allocated+=512*st.st_blocks
            else:skip+=1
        except OSError:skip+=1
    print('COLD_META',x.name,'own_fd_cwd_exe',pidrefs[j],'files',files,'skipped',skip,'symlinks',links,'multilink',shared,'logical',logical,'single_alloc',allocated,'incomplete',bool(stack))
print('TIME_NS',time.time_ns())
PY
