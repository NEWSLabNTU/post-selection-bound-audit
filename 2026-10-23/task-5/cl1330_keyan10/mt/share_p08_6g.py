"""Research10 only. Format the already reviewed 08 placement after checking
live capacity, load, throughput and all other outstanding commitments.
No issuance or remote access. For use after Q6 closure, when no other incremental resources are promised.
"""
from pathlib import Path
from datetime import datetime
import hashlib,json,os,sys,time
def need(v):
    if not v:raise ValueError('handoff does not match')
def h(raw):return hashlib.sha256(raw).hexdigest()
def exact(p,pin):
    b=p.read_bytes()
    need(h(b)==pin)
    return b
D=Path(__file__).resolve().parent
T=D.parents[1]
M=T/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
n,pin=sys.argv[1:]
need(n.isdecimal() and int(n)>10216)
L=T/'cl131_post_seed2_tools/phase_b/ssh_log'/(n+'_10.4.42.241')
meta=json.loads((L/'meta.json').read_bytes())
need(meta['n']==int(n) and meta['rc']==0 and meta['host']=='10.4.42.241' and meta['stdout_sha256']==pin)
rows=exact(L/'stdout.txt',pin).decode().splitlines()
z=json.loads(rows[1])
need(z['stage']=='c07' and z['state']=='CLOSED' and z['rows']==36854 and z['parent_exit']==0 and z['codes']==[0])
need(z['grant']=='58513d13abcbe0995cb686b2d72ab74beee01c4732a4590fe15d8536c1614641')
exact(M/'training/c07.grant.json',z['grant'])
need(not (M/'training/p08.grant.json').exists())
exact(D.parent/'q6/station/Q6-CL1330-a01-resume/complete.json','8f37e49e8cfce16caaacd8ef2d8706680941802f5a01c588dfea0a9911480953')
pksha='217faf7210d5d0fcaf24eb62863afb2732c828dae36f9bfa26937beae433bfc0'
pk=json.loads(exact(D/'mtr07_sample.json',pksha))
need(pk['peak_mib']==1034 and pk['upper_bound'] is False and pk['stage']=='p07')
exact(M/'review7/code/FILES.tsv',pk['source'])
schedule='26721788fdd340de0a22f3f48a265f41dfd369f89fc65feb87ecd57fc39f1e07'
sharing='078a92eb40468cede1318855dbf75a6d752f25d52586754dd71891079aee3561'
exact(D/'PRIORITY_FOLLOW30_r2.md',schedule)
exact(D.parent/'q6/PRIORITY_Q6.txt',sharing)
a,=[s.split() for s in rows if s.startswith('admit ')]
need(a[::2]==['admit','ram','credit','net','room_after_8'])
ram,credit,net,spare=map(int,a[3::2])
need(0<=credit<=70*2**30 and net==ram+credit-94*2**30 and spare==net-8*2**30 and 6*2**30<=net<8*2**30)
exact(M/'training/p08_6g.py','acfe988d1180e33095e3d7a0466a2aae0a5c4e9c79d4377a6255b6d9fc086145')
spare=net-6*2**30
gpu,=[s for s in rows if s.startswith(pk['gpu']+',')]
need(gpu.split(',')[1].strip()==pk['driver'] and int(gpu.split(',')[2].split()[0])>=4096)
ns=60*10**9
duration=((pk['duration_ns']+ns-1)//ns+5)*ns
deadline=int(datetime.fromisoformat('2026-12-20T23:59:00+08:00').timestamp())*10**9
need(time.time_ns()+duration<deadline and 0<=time.time()-float(a[1])<=240)
decision=dict(decision='SHARED_VERIFIED',stage='p08',run=pk['run'],capacity=pin,
 source=pk['source'],peak_sha=pksha,margin_mib=4096-pk['peak_mib'],sharing=sharing,schedule=schedule,
 duration_ns=duration,expires_ns=deadline,cpu_io_ok=True,throughput_ok=True,k6_t1_clear=True,remaining_host_bytes=0)
b=(json.dumps(decision,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
path=D/('shared_p08_6g_'+n+'.json')
with path.open('xb') as f:
    f.write(b);f.flush();os.fsync(f.fileno())
need(path.read_bytes()==b)
print(path.name,h(b),duration,spare)
