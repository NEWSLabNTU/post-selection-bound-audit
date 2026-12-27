"""Original custodian. Build offline; use only through original logged transport."""
from pathlib import Path
import sys,hashlib,json,re
D=Path(__file__).resolve().parent
def need(x):
    if not x:raise ValueError('package')
def sha(b):return hashlib.sha256(b).hexdigest()
def sums(files):
    return ''.join(sha(files[n])+'  '+n+'\n' for n in sorted(files)).encode()
def make(s,approved,raw,pin,ruling):
    need(s=='07' and sha(raw)==pin)
    g=json.loads(raw)
    need(g['seed']==s and g['verdict']=='PASS' and g['package']==approved)
    need(isinstance(g['k6_active'],bool) and g['from_ns']<g['until_ns'])
    names=(D/'FILES').read_bytes()
    need(sha(names)==approved)
    files={}
    for line in names.decode().splitlines():
        h,n=line.split('  ')
        need(re.fullmatch('[A-Za-z0-9_.]+',n) and n not in files and n not in ('.','..'))
        files[n]=(D/n).read_bytes()
        need(sha(files[n])==h)
    need(names==sums(files))
    need((s=='06')==('concurrent139.py' not in files))
    host='newslab-server-241' if s=='06' else 'newslab-server139'
    root='MT_CL1330_ORDER_CERT_07'
    need(ruling.strip() and g['ruling']==sha(ruling))
    files['RULING']=ruling
    need(g['attempt']=='ORDERCERT139_07')
    files['grant.json']=raw;files['FILES']=names
    files['job.sh']=f"""set -eCu
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1g/h/{root}_code
finish(){{
 rc=$?
 trap - EXIT
 printf '%s\\n' "$rc" > .pending_EXIT
 ln .pending_EXIT EXIT
 exit "$rc"
}}
trap finish EXIT
sha256sum --quiet -c checksums
exec </dev/null
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1g/h USER=thsxw LOGNAME=thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1g/bin/ionice -c 3 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1g/bin/python3 -IBS "$PWD/supervisor.py" {pin} > controller.log 2>&1
""".encode()
    files['checksums']=sums(files)
    return f"""set -eCu
umask 077
test "$(hostname)" = {host}
test "$(id -u)" = 1000090
test "$(id -un)" = thsxw
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1g/h
test "$(pwd -P)" = /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1g/h
test ! -e {root}_code
test ! -L {root}_code
test -f MT139-CL1311-08-a01/EXIT
test "$(cat MT_CL1330_ORDER_HIGH_S07_07/EXIT)" = 1
test "$(cat MT_CL1330_ORDER_HIGH_S07_07_code/EXIT)" = 1
test ! -e MT_CL1330_ORDER_HIGH_S07_07/certificate
test ! -L MT_CL1330_ORDER_HIGH_S07_07/certificate
test "$(cat MT_CL1330_ORDER_HIGH_S08_08/EXIT)" = 1
test "$(cat MT_CL1330_ORDER_HIGH_S08_08_code/EXIT)" = 1
test ! -e MT_CL1330_ORDER_HIGH_S08_08/certificate
test ! -L MT_CL1330_ORDER_HIGH_S08_08/certificate
test ! -e {root}
test ! -L {root}
if tmux has-session -t '={root}' 2>/dev/null;then exit 46;fi
mkdir -m 700 {root}_code
cd {root}_code
/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1g/bin/python3 -IBS - <<'INSTALL'
import os
from pathlib import Path
for n,b in {files!r}.items():
 with Path(n).open('xb') as f:
  f.write(b);f.flush();os.fchmod(f.fileno(),0o400);os.fsync(f.fileno())
fd=os.open('.',os.O_DIRECTORY|os.O_RDONLY);os.fsync(fd);os.close(fd)
INSTALL
test "$(sha256sum checksums|cut -c1-64)" = {sha(files['checksums'])}
sha256sum --quiet -c checksums
sha256sum FILES grant.json job.sh
tmux new-session -d -s {root} -c "$PWD" /bin/bash --noprofile --norc "$PWD/job.sh"
echo SUBMITTED
date -Is
""".encode()
