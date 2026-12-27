"""Format the coordinator's reviewed 08 prediction overlap only. No host access."""
import ast,sys,os,hashlib,time,json,re
from pathlib import Path
from datetime import datetime
d=Path(__file__).resolve().parent
t=d.parents[1]
mt=t/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
G=1<<30
def need(b):
    if not b:raise ValueError('handoff not established')
def sha(b):return hashlib.sha256(b).hexdigest()
def exact(p,h):
    b=p.read_bytes()
    need(sha(b)==h)
    return b
def pack(o):return (json.dumps(o,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n').encode()
n,digest,until,seconds=sys.argv[1:]
need(n.isdigit() and int(n)>10220)
L=t/'cl131_post_seed2_tools/phase_b/ssh_log'/(n+'_10.4.42.241')
meta=json.loads((L/'meta.json').read_bytes())
need((meta['n'],meta['host'],meta['rc'],meta['stdout_sha256'])==(int(n),'10.4.42.241',0,digest))
rows=exact(L/'stdout.txt',digest).decode().splitlines()
def row(name): 
    x,=[line for line in rows if line.startswith(name+' ')]
    return x
need('unused no_hold original_admin_ok' in rows)
when=int(row('epoch').split()[1])
need(0<=time.time_ns()-when<=240*10**9)
until_ns=int(datetime.fromisoformat(until).timestamp())*10**9
reserve_ns=int(seconds)*10**9
need(reserve_ns>0 and time.time_ns()+reserve_ns<until_ns)
pkg='df8e0bee32c389257a79f50dd28128ed2dfa4edf076446e56d50eb80ebc67dad'
exact(mt/'trace241r6/FILES',pkg)
review='b64a5745f100a63d2898760633a18911e97fe3d116407ef5f07a83ddffe44081'
exact(d/'REVIEW_TRACE241_r6.md',review)
schedule='26721788fdd340de0a22f3f48a265f41dfd369f89fc65feb87ecd57fc39f1e07'
sharing='078a92eb40468cede1318855dbf75a6d752f25d52586754dd71891079aee3561'
exact(d/'PRIORITY_FOLLOW30_r2.md',schedule)
exact(d.parent/'q6/PRIORITY_Q6.txt',sharing)
exact(d.parent/'q6/station/Q6-CL1330-a01-resume/complete.json','8f37e49e8cfce16caaacd8ef2d8706680941802f5a01c588dfea0a9911480953')
sample='8a55322ba2474842c2bfdd894bcdbf2559602e12ab06fc4217541bd79cb75c16'
exact(L.parent/'9454_10.4.42.241/stdout.txt',sample)
_,grant,start,begin,end=row('p08').split()
need(re.fullmatch(r'[a-f0-9]{64}',start))
g=json.loads(exact(mt/'training/p08.grant.json',grant))
need(g['schedule']==schedule and g['sharing']==sharing and g['expires_ns']==int(end)>=until_ns and int(begin)<when)
need(g['run']=='MT-CL1308-a02' and g['role']=='predict' and g['seed']==20261008)
need(g['previous_stage']=='c07' and g['previous_close']==row('c07').split()[1])
need(g['source']=='49b326e92f26eac1f89745b1a117ce8c0f844988b774b79fd9bdf82bc614189a')
need(g['memory_bytes']==8*G and not (mt/'training/c08.grant.json').exists())
priority=json.loads(exact(mt/'training/p08.priority.json',g['priority_sha']))
need(priority['exclusive'] is False and priority['host_bytes']==8*G)
need(priority['priority_proof']==schedule and priority['sharing']==sharing)
need(priority['mode']=='group_idle' or (priority['mode']=='shared' and priority['peak_mib']+priority['margin_mib']<=4096))
pane,leaves=row('pane')[5:].split(' leaves ')
leaves=ast.literal_eval(leaves)
need(int(pane)>0 and len(leaves)==2 and len({a for a,b in leaves})==2)
need(all(type(x)==int and x>0 for pair in leaves for x in pair))
before=ast.literal_eval(row('before')[7:])
r,amount=row('after')[6:].split(' ram ')
after=ast.literal_eval(r)
ram,k6,actual,net=map(int,re.fullmatch(r'(\d+) k6 (\d+) own (\d+) net (-?\d+)',amount).groups())
need(0<=k6<=70*G and 0<=actual<=8*G and ram+k6+actual-112*G==net>=0)
need(actual==min(8*G,sum(min(before.get(pid,0),after.get(pid,0)) for pid,tick in leaves)))
samples=[x for x in rows if x.startswith('device ')]
need(len(samples)==2)
identity=None
for line in samples:
    q,own=line[7:].split(' owned ')
    gpu,driver,free,util=map(str.strip,q.split(','))
    need(gpu==priority['gpu']=='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f' and driver=='610.57.04')
    ((worker,tick,used),)=ast.literal_eval(own)
    need([worker,tick] in leaves and 0<used<=4096 and int(free.split()[0])+used>=16384)
    need(identity is None or identity==(worker,tick))
    identity=worker,tick
cpu=ast.literal_eval(row('cpu')[4:])
need(cpu['capacity']*cpu['interval_sums']['id']>=600)
slot=dict(tag='p08',worker=worker,tick=tick,run='MT-CL1308-a02',schedule=schedule,sharing=sharing,package=pkg,
          k6_t1_clear=True,q6_priority_clear=True,cpu_io_ok=True,throughput_ok=True,continuous_window=True,
          training_bytes=8*G,trace_bytes=10*G,from_ns=when,until_ns=until_ns,reserve_ns=reserve_ns,
          start=start,grant=grant,budget_sha=review,resource_sha=digest,pane=int(pane),leaves=leaves,
          sample_sha=sample,sample_mib=6710,margin_mib=5578,upper_bound=False,stage_serial=True,
          q6_reserved=False,predict_mib=4096,trace_mib=12288,other_unfunded_bytes=0)
data=pack(slot)
target=d/('slot_trace06_p08_'+n+'.json')
with target.open('xb') as f:
    f.write(data);f.flush();os.fsync(f.fileno())
exact(target,sha(data))
print(target.name,sha(data),when,until_ns,seconds,net)
