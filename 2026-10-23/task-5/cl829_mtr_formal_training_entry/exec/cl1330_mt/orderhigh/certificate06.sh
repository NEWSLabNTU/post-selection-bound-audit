set -eu
date -Is
/usr/bin/python3 -IBS - 06 b9c9e065cca9ec70590a87c25f50188fe09a0e1837cd0c98755dbc7af991d17e dbe7da191127313cb89d0f983e21ce6c597f503bc71c02c43c5a8b8c658fd253 <<'END'
"""Administrative only. No ledger or reference reads."""
import sys,os,json,hashlib,socket
from pathlib import Path
s,pkg,pin=sys.argv[1:]
def need(x):
    if not x:raise ValueError('hold')
need(s in ('06','07','08') and os.getuid()==1000090 and socket.gethostname()==('newslab-server-241' if s=='06' else 'newslab-server139'))
b=Path('/home/thsxw')/('MT_CL1330_ORDER_HIGH_'+s)
d=b.with_name(b.name+'_code')
def read(p):
    need(p.resolve(strict=True)==p and p.stat().st_uid==os.getuid() and p.is_file() and p.stat().st_size<1048576)
    return p.read_bytes()
def sha(raw):return hashlib.sha256(raw).hexdigest()
need(sha(read(d/'FILES'))==pkg and sha(read(d/'grant.json'))==pin)
ex=int(read(d/'EXIT')) if (d/'EXIT').exists() else None
print('EXIT',ex,'controller_bytes',(d/'controller.log').stat().st_size)
for name in ['HOLD','DEFERRED']:
    if (b/name).exists():print(name,read(b/name).decode())
if (b/'resource_wait').exists():print('WAIT',read(b/'resource_wait').splitlines()[-1].decode())
arms={}
for role in ('formal','certificate'):
    a=b/role
    if not (a/'START').exists():continue
    raw=read(a/'START');need(json.loads(raw)['grant']==pin)
    print(role,'START',sha(raw),raw.decode())
    for n in ['HOST_CHECK_RECEIPT.json','PRODUCED','produce.exit','verify.exit']:
        if (a/n).exists():
            data=read(a/n)
            print(n,sha(data),data.decode() if n!='HOST_CHECK_RECEIPT.json' else json.loads(data)['verdict'])
    if (a/'CLOSED').exists():
        data=read(a/'CLOSED');z=json.loads(data)
        need(z['start']==sha(raw) and z['role']==role and z['release'] is False)
        need(z['stages']==[json.loads(read(a/(n+'.exit'))) for n in ('produce','verify')])
        need([v['rc'] for v in z['stages']]==[0,0] and z['totals']['actions']==148468)
        arms[role]=z
        print(role,'CLOSED',sha(data),data.decode())
if ex==0:
    raw=read(b/'CLOSED')
    need(len(arms)==2 and json.loads(raw)==dict(seed=s,grant=pin,arms=arms,release=False))
    need(not (b/'HOLD').exists())
    print('PAIR_CLOSED',sha(raw))
elif ex is not None:sys.exit(1)

END
date -Is
cd /home/thsxw/MT_CL1330_ORDER_HIGH_06/certificate
if test -f produce.log; then
 LC_ALL=C awk '/^COMMITTED [0-9]+ [0-9]+ [0-9]+$/{if(!x)first=$0;x=$0}END{if(first)print first;if(x && x!=first)print x}' produce.log
fi
