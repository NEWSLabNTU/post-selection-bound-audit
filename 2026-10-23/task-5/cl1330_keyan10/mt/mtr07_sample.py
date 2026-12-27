"""Independent administrative sample for the 241 single-row configuration. No grant."""
from pathlib import Path
import json,hashlib,datetime,os
d=Path(__file__).resolve().parent
t=d.parents[1]
mt=t/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
def need(x):
    if not x:raise ValueError('identity or chronology')
def H(x):return hashlib.sha256(x).hexdigest()
def data(p,h):
    b=p.read_bytes()
    need(H(b)==h)
    return b
def proof(n,h):
    return data(t/'cl131_post_seed2_tools/phase_b/ssh_log'/(str(n)+'_10.4.42.241')/'stdout.txt',h).decode().splitlines()
r=proof(10214,'21678a6b09bd6055eb708be5e1afe6d4fc1051c51eb3f23ea09604360e5532a3')
z=json.loads(r[1])
need((z['stage'],z['rows'],z['parent_exit'],z['codes'],z['state'])==('p07',36854,0,[0,0],'CLOSED'))
need(z['grant']=='823ba9a82713c38d488862f57eec0d0a9c46802e1f652050811e076b82e0bd74')
g=json.loads(data(mt/'training/p07.grant.json',z['grant']))
need(g['run']=='MT-CL1308-a02' and g['seed']==20261007)
need(g['source']==H((mt/'review7/code/FILES.tsv').read_bytes()))
h='67433550367677afb7ea3efd91d6d0868d008d604f4e4afb95f500b33f5a9b0d'
s=proof(10204,h)
need(z['begin']<=int(datetime.datetime.fromisoformat(s[0]).timestamp())*10**9<z['end'])
need(json.loads(s[1])==dict(hold=False,stage='p07',started=True,state='PENDING'))
gpu='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
need(s[3]=='GPU '+gpu+', 610.57.04, 1060, 31091, 8 count 1')
need(s[4]=='p07_pane 183909 worker 261389 tick 32998822 used_mib 1034')
p=dict(run=g['run'],source=g['source'],gpu=gpu,driver='610.57.04',host='newslab-server-241',stage='p07',
 placement='single_row',rows=z['rows'],scope='process_device_samples',coverage='observed_only',
 start=z['start'],duration_ns=z['end']-z['begin'],pane=183909,worker=261389,tick=32998822,upper_bound=False,
 closed=z['closed'],grant=z['grant'],runtime=z['runtime'],peak_mib=1034,native_record=10204,native_sha=h)
raw=(json.dumps(p,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
with (d/'mtr07_sample.json').open('xb') as f:
    f.write(raw);f.flush();os.fsync(f.fileno())
print('reference only',H(raw),p['duration_ns'],p['peak_mib'],'MiB; upper_bound',p['upper_bound'])
