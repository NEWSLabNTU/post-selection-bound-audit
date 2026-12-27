from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import os,difflib
doc=root/r'cl_mainline_coord_resume_20261226\takeover\MTR_MAIN_HELD_LINK_CHECK_20261227.md'
d=doc.read_bytes()
ck('dispatch',sha(d),'7f30e752bdd202250d540bbb9ac0e94e369cd2a5644eeb298685fd88adb50d6f')
lines=d.decode('utf-8-sig').splitlines()
refs={}
for line in lines[42:72]:
    k,kind,name,pin=line.split(' | ')
    p=root/name[3:]
    b=p.read_bytes()
    ck(k,sha(b),pin)
    refs[k]=b
ck('bound count',len(refs),30)
for a,b in [('C967','C968'),('C998','C999')]:
    t=refs[b].decode('utf-8-sig').splitlines()
    ck(b+' last',t[-1],'RESULT: PASS')
    ck(b+' reference',[x for x in t if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(refs[a])])
m=json.loads(refs['C975'])
ck('previous actual exit',(m['n'],m['host'],m['rc'],m['request_sha256']),(12742,'10.4.42.241',255,sha(refs['C952'])))
ck('previous child output hashes',(m['stdout_sha256'],m['stderr_sha256']),(sha(refs['C973']),sha(refs['C974'])))
ck('previous stdout empty',len(refs['C973']),0)
ck('prior exact connection error, no raw line returned',refs['C974'].strip()==b'ssh: connect to host 10.4.42.241 port 22: Connection timed out',True)
ck('normalized request matches',refs['C976'].replace(b'\r\n',b'\n')==refs['C952'],True)
ck('outer exit',json.loads(refs['C1004'])['exit_code'],1)
ck('new ticket command',lines[15],r'python -IB -X utf8 cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --cmd "nvidia-smi --help >/dev/null 2>&1" --timeout 60')
ck('unoccupied handoff02',os.path.lexists(root/'cl_mainline_private_20261226/mtr_womd_main_held_1227/handoff02'),False)
old=refs['C959']
say('reason: preserve once containing first timed-out attempt. Only the three literal direct locations change. No command switch change.')
ck('location tokens',old.count(b"TARGET/'once'"),3)
new=old.replace(b"TARGET/'once'",b"TARGET/'handoff02'")
t=home/'receive_after_timeout.py'
with t.open('xb') as f:f.write(new)
diff=''.join(difflib.unified_diff(old.decode('utf8').splitlines(True),new.decode('utf8').splitlines(True),fromfile='receive_held.py',tofile=t.name,n=1))
with (rec/'handoff02.diff').open('xb') as f:f.write(diff.encode('utf8'))
say('new source sha256',sha(new))
say('source diff sha256',sha(diff.encode('utf8')))
say(diff)
ck('original after',sha((home/'receive_held.py').read_bytes()),sha(old))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
