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
r=proof(10159,'44082f6da066958cc9a5c5e0d8e27c35b964b0fb3a64de6b0d07828e449293df')
z=json.loads(r[1])
need((z['stage'],z['rows'],z['parent_exit'],z['codes'],z['state'])==('p06',36854,0,[0,0],'CLOSED'))
need(z['grant']=='2fc9dd4d3b915f236665a84913f0429d4474bd8e97553564acc5b15e52ccdebe')
g=json.loads(data(mt/'training/grant06.json',z['grant']))
need(g['run']=='MT-CL1308-a02' and g['seed']==20261006)
need(g['source']==H((mt/'review7/code/FILES.tsv').read_bytes()))
h='b56f0076a8c4c8f8e86552a2083986462def08220ec18e90e6c4185989514168'
s=proof(10156,h)
need(z['begin']<=int(datetime.datetime.fromisoformat(s[0]).timestamp())*10**9<z['end'])
need(json.loads(s[1])==dict(hold=False,stage='p06',started=True,state='PENDING'))
gpu='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
need(s[3]=='GPU '+gpu+', 610.57.04, 1059, 31091, 6 count 1')
need(s[4]=='p06_pane 2112428 worker 2114218 tick 32311146 used_mib 1034')
p=dict(run=g['run'],source=g['source'],gpu=gpu,driver='610.57.04',host='newslab-server-241',stage='p06',
 placement='single_row',rows=z['rows'],scope='process_device_samples',coverage='observed_only',
 start=z['start'],duration_ns=z['end']-z['begin'],pane=2112428,worker=2114218,tick=32311146,upper_bound=False,
 closed=z['closed'],grant=z['grant'],runtime=z['runtime'],peak_mib=1034,native_record=10156,native_sha=h)
raw=(json.dumps(p,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
with (d/'mtr06_sample.json').open('xb') as f:
    f.write(raw);f.flush();os.fsync(f.fileno())
print('reference only',H(raw),p['duration_ns'],p['peak_mib'],'MiB; upper_bound',p['upper_bound'])
