"""Single local administrative receipt read, only the just returned 241 number."""
from pathlib import Path
from hashlib import sha256
import json
d=Path(__file__).resolve().parent
t=d.parents[3]
log=t/'cl131_post_seed2_tools/phase_b/ssh_log/12901_10.4.42.241'
def sha(x):return sha256(x).hexdigest()
def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y or type(x) is not type(y):raise ValueError(k)
def raw(name):
    a=(log/name).read_bytes()
    print('file',name,'sha256',sha(a),'lines',len(a.splitlines()),flush=True)
    return a
receipt=(d/'records/shell_l.txt').read_text('utf8').splitlines()
check('local',receipt[1:-1],['W06_K_CODE_READY','','[ssh_log] #12901 host=10.4.42.241 rc=0','local=0'])
meta=json.loads(raw('meta.json'))
check('number',meta['n'],12901)
check('host',meta['host'],'10.4.42.241')
check('remote',meta['rc'],0)
print('local interval',receipt[0],receipt[-1],'remote wrapper interval',meta['start'],meta['end'])
expected='11e269ae9c3bc05f7546464448e6c486cfeb55828440a068df9e798ff5e3cb3a'
check('request recorded',meta['request_sha256'],expected)
check('request normalized',sha(raw('request.txt').replace(b'\r\n',b'\n')),expected)
check('approved request',sha((d.parent/'cold_only/install_only.sh').read_bytes()),expected)
for name,want in [('stdout',b'W06_K_CODE_READY\n'),('stderr',b'')]:
    b=raw(name+'.txt')
    check(name+' exact',b==want,True)
    check(name+' recorded',meta[name+'_sha256'],sha(b))
print('ACCEPT INSTALL ONLY',flush=True)
