"""Offline independent reconciliation of the approved 241 installation. No server calls."""
from pathlib import Path
from hashlib import sha256
import json,sys,datetime
base=Path(__file__).resolve().parents[2]
d=base/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc'
def ck(name,observed,expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    if observed!=expected: raise SystemExit(2)
def sha(b): return sha256(b).hexdigest()
def pinned(p,h):
    b=p.read_bytes()
    ck(p.name,sha(b),h)
    return b
num,mpin,outpin=sys.argv[1:]
if not num.isdecimal():raise SystemExit('need a numbered receipt')
ssh=base/r'cl131_post_seed2_tools\phase_b\ssh_log.py'
pinned(ssh,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
pins=json.loads(pinned(d/'contents.json','94a234927aef49aa4ca6a43de484ddb6b3e8a1a4fd95a837a33158d04bdbcb20'))
pinned(d/'install_once_r2.py','9560dd73555a186935e6c5a1e8c55b098dc6cf7cc895229863a97bdd52ce522a')
release='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
corr='b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0'
pinned(d/'RELEASE.json',release)
pinned(base/r'cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md',corr)
ck('payload entries',len(pins),88)
ck('RELEASE in payload',pins['RELEASE.json'],release)
p=ssh.parent/'ssh_log'/(num+'_10.4.42.241')
m=json.loads(pinned(p/'meta.json',mpin))
ck('number-host-rc',[m['n'],m['host'],m['rc']],[int(num),'10.4.42.241',0])
t1,t2=[datetime.datetime.fromisoformat(m[k]) for k in ('start','end')]
ck('ordered times',(t2>=t1 and t1.tzinfo is not None),True)
print('start/end',m['start'],m['end'])
script=pinned(d/'deploy.sh','c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e')
ck('script length',len(script),789565)
ck('request normalized',(p/'request.txt').read_bytes().replace(b'\r\n',b'\n')==script,True)
ck('sent',m['request_sha256'],sha(script))
ck('stderr',pinned(p/'stderr.txt',m['stderr_sha256']),b'')
ck('stdout',m['stdout_sha256'],outpin)
lines=pinned(p/'stdout.txt',outpin).decode().splitlines()
ck('lines',len(lines),91)
ck('identity',lines[0].startswith('241 '),True)
for n,row in zip(sorted(pins),lines[1:89]):
    ck('readback '+n,row,n+' observed '+pins[n]+' expected '+pins[n])
ck('unchanged',lines[-2],'correction observed '+corr+' expected '+corr)
ck('terminal',lines[-1],'read back 88 new, 1 retained; spare empty; no study process started '+release)
print('administrative only, 88 readbacks, one retained, no launch')
