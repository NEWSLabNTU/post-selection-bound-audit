"""Format the coordinator's reviewed CPU-pair overlap only. No host access."""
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
need(n.isdigit() and int(n)>10219)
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
pkg='f32486de1240ae9e1eed0727a20c1edcdb877ad42bc130424184ac1e146ff1a0'
exact(mt/'trace241r4/FILES',pkg)
review='4e5744537ab48093e82d3b0f1c53dd0eadf5b57067a112317300f812c4905be0'
exact(d/'REVIEW_TRACE241_r4.md',review)
schedule='26721788fdd340de0a22f3f48a265f41dfd369f89fc65feb87ecd57fc39f1e07'
sharing='078a92eb40468cede1318855dbf75a6d752f25d52586754dd71891079aee3561'
exact(d/'PRIORITY_FOLLOW30_r2.md',schedule)
exact(d.parent/'q6/PRIORITY_Q6.txt',sharing)
exact(d.parent/'q6/station/Q6-CL1330-a01-resume/complete.json','8f37e49e8cfce16caaacd8ef2d8706680941802f5a01c588dfea0a9911480953')
sample='8a55322ba2474842c2bfdd894bcdbf2559602e12ab06fc4217541bd79cb75c16'
exact(L.parent/'9454_10.4.42.241/stdout.txt',sample)
_,grant,start,begin,end=row('c07').split()
need(grant=='58513d13abcbe0995cb686b2d72ab74beee01c4732a4590fe15d8536c1614641' and start=='fc772be04368e61217f76710d5a5ebc6ced24b219f42df3386a5e8e9604b1eac')
g=json.loads(exact(mt/'training/c07.grant.json',grant))
need(g['schedule']==schedule and g['sharing']==sharing and g['expires_ns']==int(end)>=until_ns and int(begin)<when)
need(not (mt/'training/p08.grant.json').exists())
pane,leaves=row('pane')[5:].split(' leaves ')
leaves=ast.literal_eval(leaves)
need(int(pane)==575483 and leaves==[[575492,33804212]])
ram,k6,actual,net=map(int,re.fullmatch(r'after .* ram (\d+) k6 (\d+) own (\d+) net (-?\d+)',row('after')).groups())
need(0<=k6<=70*G and 0<=actual<=8*G and ram+k6+actual-118*G==net>=0)
gpu=next(r for r in rows if r.startswith('GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 610.57.04, '))
need(int(gpu.split(',')[2].split()[0])>=12288)
slot=dict(tag='c07',run='MT-CL1308-a02',schedule=schedule,sharing=sharing,package=pkg,
          k6_t1_clear=True,q6_priority_clear=True,cpu_io_ok=True,throughput_ok=True,continuous_window=True,
          training_bytes=8*G,trace_bytes=16*G,from_ns=when,until_ns=until_ns,reserve_ns=reserve_ns,
          start=start,grant=grant,budget_sha=review,resource_sha=digest,pane=int(pane),leaves=leaves,
          sample_sha=sample,sample_mib=6710,margin_mib=5578,upper_bound=False,stage_serial=True,
          q6_reserved=False,predict_mib=0,trace_mib=12288,other_unfunded_bytes=0)
data=pack(slot)
target=d/('slot_trace06_'+n+'.json')
with target.open('xb') as f:
    f.write(data);f.flush();os.fsync(f.fileno())
exact(target,sha(data))
print(target.name,sha(data),when,until_ns,seconds,net)
