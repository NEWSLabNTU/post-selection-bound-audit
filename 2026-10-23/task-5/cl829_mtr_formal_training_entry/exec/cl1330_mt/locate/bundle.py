from pathlib import Path
import hashlib,sys,shlex
w=Path(__file__).resolve().parent
mt=w.parents[3]/'cl1330_keyan10/mt'
def sha(b):return hashlib.sha256(b).hexdigest()
def get(p,h):
 b=p.read_bytes()
 if sha(b)!=h:raise ValueError(p)
 return b
def write(name,b):
 with (w/name).open('xb') as f:f.write(b)
 print(name,sha(b))
program=get(w/'selection.py','c3612c45f1476913547b963e6e5080b1276af350d72028c1bd8e0e0a56299a85')+b'\n'+(w/'collect.py').read_bytes()
compile(program,'collect.py','exec')
if len(sys.argv)==1:write('bound.py',program);sys.exit(0)
code,review=sys.argv[1:]
assert get(w/'bound.py',code)==program
records={'request':get(mt/'DECISION_07B.md','bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb'),
 'owner':get(mt/'OWNER08P_r2.txt','aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2'),
 'review':get(mt/'REVIEW_DIAG.txt',review),'collect.py':program}
for seed,host in [('06','newslab-server-241'),('07','newslab-server139')]:
 root='MT_CL1330_DIAG_'+seed
 cmd=f"""set -euC
umask 077
test "$(id -u)" = 1000090
test "$(hostname)" = {host}
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
date -Is
mkdir -m700 {root}
cd {root}
/usr/bin/python3 -IBS - <<'SETUP'
import os
for k,b in {records!r}.items():
 with open(k,'xb') as f:
  f.write(b);f.flush();os.fchmod(f.fileno(),0o400);os.fsync(f.fileno())
SETUP
sha256sum --quiet -c - <<'PINS'
"""+''.join(sha(v)+'  '+k+'\n' for k,v in records.items())+f"""PINS
trap 'rc=$?; echo "$rc" >EXIT' EXIT
nice -n 15 /usr/bin/python3 -IBS collect.py {seed} {code} {review}
sha256sum START CLOSED
date -Is
"""
 write(seed+'.sh',cmd.encode())

