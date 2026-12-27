"""Administrative only. No ledger or reference reads."""
import sys,os,json,hashlib,socket
from pathlib import Path
s,pkg,pin=sys.argv[1:]
def need(x):
    if not x:raise ValueError('hold')
need(s=='07' and os.getuid()==1000090 and socket.gethostname()==('newslab-server-241' if s=='06' else 'newslab-server139'))
b=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1c/h')/('MT_CL1330_ORDER_CERT_'+s)
d=b.with_name('MT_CL1330_ORDER_CERT_07_code')
formal=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1c/h/MT_CL1330_ORDER_HIGH_S07_07/formal/CLOSED')
def read(p):
    need(p.resolve(strict=True)==p and p.stat().st_uid==os.getuid() and p.is_file() and p.stat().st_size<1048576)
    return p.read_bytes()
def sha(raw):return hashlib.sha256(raw).hexdigest()
need(sha(read(d/'FILES'))==pkg and sha(read(d/'grant.json'))==pin)
ex=int(read(b/'EXIT')) if (b/'EXIT').exists() else None
print('CHAIN',read(d/'EXIT').decode().strip() if (d/'EXIT').exists() else None,'EXIT',ex,'controller_bytes',(d/'controller.log').stat().st_size)
for name in ['HOLD','DEFERRED']:
    if (b/name).exists():print(name,read(b/name).decode())
if (b/'resource_wait').exists():
    f=b/'resource_wait'
    need(f.resolve(strict=True)==f and f.stat().st_uid==os.getuid())
    with f.open('rb') as stream:
        stream.seek(max(0,f.stat().st_size-8192))
        lines=stream.read().splitlines(keepends=True)
        done=[line for line in lines if line.endswith(b'\n')]
        if done:print('WAIT',done[-1].decode())
arms={}
for role in ('certificate',):
    a=b/role
    if not (a/'START').exists():continue
    raw=read(a/'START');need(json.loads(raw)['grant']==pin)
    print(role,'START',sha(raw),raw.decode())
    for n in ['HOST_CHECK_RECEIPT.json','PRODUCED','produce.exit','verify.exit']:
        if (a/n).exists():
            data=read(a/n)
            print(n,sha(data),data.decode() if n!='HOST_CHECK_RECEIPT.json' else json.loads(data)['verdict'])
    if ex==1 and (b/'HOLD').exists() and (a/'LIB_STOP').exists():
        need(json.loads(read(a/'produce.exit'))['rc']!=0)
        v=json.loads(read(a/'LIB_STOP'))
        need(v['reason'] in ('loaded_digest','absent_unlisted','absent_pin','absent_kind','absent_digest','unexpected'))
        need(type(v['line']) is int and 0<=v['line']<=100000)
        keys=('expected','actual','common_same','common_different','absent_unlisted','absent_pin',
              'absent_kind','absent_stdlib','extra_stdlib','extra_other')
        u=v['counts']
        need(set(u)==set(keys) and all(type(u[k]) is int and 0<=u[k]<=100000 for k in keys))
        need(u['expected']==sum(u[k] for k in keys[2:8]))
        need(u['actual']==sum(u[k] for k in keys[2:4]+keys[8:]))
        print(role,'LIB_STOP',v['reason'],v['line'],json.dumps(u,sort_keys=True))
    if (a/'CLOSED').exists():
        data=read(a/'CLOSED');z=json.loads(data)
        need(z['start']==sha(raw) and z['role']==role and z['release'] is False)
        need(z['stages']==[json.loads(read(a/(n+'.exit'))) for n in ('produce','verify')])
        need([v['rc'] for v in z['stages']]==[0,0] and z['totals']['actions']==273)
        proof=read(a/'NSS')
        need(sha(proof)==z['nss'])
        n=json.loads(proof)
        need(n['changed'] is True and n['category'] in ('mapped_validated','unmapped_source_validated'))
        print(role,'NSS',n['category'],z['nss'])
        arms[role]=z
        print(role,'CLOSED',sha(data),data.decode())
if ex==0:
    raw=read(b/'CLOSED')
    need(len(arms)==1 and json.loads(raw)==dict(seed=s,grant=pin,formal_closed=sha(read(formal)),arms=arms,release=False))
    print('CERT',raw.decode())
    need(not (b/'HOLD').exists())
    print('PAIR_CLOSED',sha(raw))
elif ex is not None:sys.exit(1)
