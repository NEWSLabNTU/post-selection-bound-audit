"""PC fake process tree only. No SSH or local process inspection."""
from pathlib import Path
import hashlib,types,json,re,ast
T=Path.cwd()
H=lambda b:hashlib.sha256(b).hexdigest()
def check(p,pin):
    b=p.read_bytes()
    assert H(b)==pin and b'\r' not in b
    return b
a=check(Path(__file__).with_name('alive.sh'),'e93b6cb85ed2e472f31ed567d59d0c45483454c05cc683b7f2b8016d582e7c9f')
wrap=(T/'cl131_post_seed2_tools/phase_b/ssh_log.py').read_bytes()
assert H(wrap)=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
w=ast.parse(wrap)
for n in ('RM','DENY'):
    pat=next(q.value.args[0].value for q in w.body if isinstance(q,ast.Assign) and getattr(q.targets[0],'id','')==n)
    assert not re.search(pat,a.decode())
root=T/'cl131_post_seed2_tools/phase_b/ssh_log'
orig=json.loads((root/'10448_10.4.42.241/stdout.txt').read_bytes())
assert H((root/'10448_10.4.42.241/stdout.txt').read_bytes())=='55abf5c9cb1c2813cd92fb9b71f13c6ec9b9461de310d4bbe0907f88347d2ad0'
x={'__name__':'fixture'}
exec(compile(a.split(b"<<'WF_LIVE_ONLY'\n")[1].split(b'\nWF_LIVE_ONLY')[0],'alive.sh','exec'),x)
assert (x['PID'],x['TX'],x['ISSUE'],x['ORDER'],x['START'],x['SPENT'],x['ACCESS'])==(
    orig['began']['pid'],orig['placement'],orig['issue'],orig['order'],orig['began']['began_ns'],orig['spent'],orig['access'])
pid=x['PID']
fake=(str(pid)+' (py ) name) S 30 2 '+str(pid)+' 0 0 0 0 0 0 0 11 7 0 0 0 0 1 0 10000 0').encode()
assert x['unpack'](fake,pid)==(30,pid,10000,'S',18)
def fixture(fault):
    f=[0]
    x['admin']=lambda:None
    x['time']=types.SimpleNamespace(CLOCK_BOOTTIME=7,clock_gettime_ns=lambda k:110*10**9+f[0]*2*10**9,
        time_ns=lambda:x['START']+9*10**9+f[0]*2*10**9,sleep=lambda k:f.__setitem__(0,1))
    x['os']=types.SimpleNamespace(sysconf=lambda k:100)
    def children(q):
        assert q in (pid,10,11,12)
        if f[0] and fault=='vanish' and q==12:return ()
        if fault=='extra' and q==pid:return (10,14)
        if fault=='ambiguous' and q==11:return (17,)
        return {pid:(10,),10:(11,12),11:(),12:(13,)}[q]
    x['children']=children
    def one(p,parent,minimum,stage=False):
        assert parent=={pid:None,10:pid,11:10,12:10,13:12}[p]
        assert stage==(p==13)
        tick=(10000 if p==pid else 10010)
        if fault=='reused' and f[0] and p==12:tick+=1
        if fault=='sampler' and f[0] and p==11:tick+=1
        if fault=='new watch' and p==pid:tick+=600
        if fault=='old watch' and p==pid:tick-=9200
        return (parent,pid,tick,'R' if p==13 else 'S',200+f[0]*(-1 if fault=='cpu' else 125 if stage else 0))
    x['children'],x['one']=children,one
    return x['run']()
z=fixture(None)
assert z['same_chain'] and len(z['roles'])==4 and z['roles']['S14']['cpu_delta_ns']==1250000000
assert z['roles']['meter_parent']['cpu_delta_ns']==0
faults=['vanish','extra','ambiguous','reused','sampler','new watch','old watch','cpu']
for k in faults:
    try:fixture(k)
    except ValueError:pass
    else:raise AssertionError(k)
print('PC only. 10448, wrapper patterns, stat parser, tree, wait vs child CPU. Refused',len(faults))
