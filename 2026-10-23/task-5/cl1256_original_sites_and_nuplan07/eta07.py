from datetime import datetime,timedelta
from pathlib import Path
import json,statistics
base=Path(r'cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json')
a=json.loads(base.read_text(encoding='utf-8-sig'))['fields']
b=json.loads((base.parent/'MTR_NUPLAN_S20261008_CANDIDATE.json').read_text(encoding='utf-8-sig'))['fields']
assert [r['h5_dir'] for r in a['train_roots']['value']]==[r['h5_dir'] for r in b['train_roots']['value']]
assert (a['devices']['value'],a['max_epochs']['value'],a['train_batch_size']['value'],a['accumulate_grad_batches']['value'])==([0],40,64,4)
print('07 and 08 same ordered training roots',len(a['train_roots']['value']))
e=[l.split() for l in Path(r'cl471_wayformer_training\remote\ssh142_log\3033_10.2.15.142\stdout.txt').read_text().splitlines() if l.startswith('EPOCH 6 ')]
assert len(e)==40 and all(int(v[3])==11029 and v[-1]=='True' for v in e)
t=Path(r'cl471_wayformer_training\remote\ssh142_log\3036_10.2.15.142\stdout.txt').read_text().splitlines()
j=t.index('07 timing epoch, batch index, monotonic end (first then penultimate)')
f,g=t[j+1].split(),t[j+2].split()
assert f[:2]==['1','0'] and g[0]=='1'
s7=(float(g[-1])-float(f[-1]))/int(g[1])
s6=statistics.mean((float(v[7])-float(v[6]))/11028 for v in e)
gap=statistics.mean(float(w[6])-float(v[7]) for v,w in zip(e,e[1:]))
start=datetime.fromisoformat(t[0])-timedelta(seconds=float(t[j+3].split()[1]))
turn=start+timedelta(seconds=s7*(11028-int(g[1])))
print('First epoch estimate',turn.isoformat(timespec='minutes'),'gap_s',round(gap,2))
for name,rate in [('06 historical',s6),('07 current',s7)]:
    span=39*(11028*rate+gap)
    print(name,'seconds_per_step',round(rate,6),'ETA', (turn+timedelta(seconds=span)).isoformat(timespec='minutes'))
    for delay in (6,12,24):
        print('after epoch 1, delay hours',delay,'minimum end-to-end speed factor to break even',round(span/(span-delay*3600),4))
