"""Original administrative projections only, no target keys or data access."""
from pathlib import Path
import json,hashlib
d=Path(__file__).resolve().parents[2]
def load(rel,pin):
    b=(d/rel).read_bytes()
    assert hashlib.sha256(b).hexdigest()==pin
    return b.decode().splitlines()
a=load('cl131_post_seed2_tools/phase_b/ssh_log/10131_10.4.42.241/stdout.txt','ba41de394863622c61671b1dc30d2e302cc7c91cea5682023a5a960298c0ab3c')
b=load('cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/diag07receipt.out','6fd820b8facb7e40cb71a96cdb24849b721dbfa31758d1d77c8e9ab6785394fa')
x=json.loads(a[1])
assert x.pop('state')=='CLOSED' and x.pop('receipt')==a[3].split()[0]
y=json.loads(b[8].removeprefix('closed_aggregate '))
assert b[6:8]==['rc 120','hold BrokenPipeError 5857']
for z,h,start,prev,counts in [
(x,a[3].split()[0],a[2].split()[0],'c2619323bacfac3f697c637ffc86673c16ad6bc3177e6cc6605f3a3447568908',(1615,9,97,9)),
(y,b[4].split()[1],b[1].split()[1],'654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46',(1442,11,104,11))]:
    raw=(json.dumps(z,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
    assert hashlib.sha256(raw).hexdigest()==h and z['previous']==prev and z['start']==start
    assert z['scientific_release'] is False and z['windows']==5858
    c=z['counts']; n=c['over'];f=c['peak_frame'];m=c['peak_mode']
    assert (n,c['touches_top'],c['touches_six'],c['touches_both'])==counts
    assert len(f)==30 and len(m)==64 and sum(f)==sum(m)==n
    assert c['actions']==3150786 and c['groups']==c['targets']==3
    print(z['seed'],h,'last and last two',f[-1],sum(f[-2:]),100*f[-1]/n,100*sum(f[-2:])/n,'percent; outside six',n-c['touches_six'],'mode bins',sum(i>0 for i in m))
print('07 EXIT 120, HOLD intact. Administrative projections only. No issue or scientific clearance.')
