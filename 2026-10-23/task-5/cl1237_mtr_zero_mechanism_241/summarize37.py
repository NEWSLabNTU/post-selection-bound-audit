"""Read only the returned comparison lines, delivery digests and pre-launch inventories."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
B=D.parent/'cl131_post_seed2_tools/phase_b/ssh_log'
def lines(n):
    return (B/(str(n)+'_10.4.42.241')/'stdout.txt').read_bytes().decode('utf-8-sig').splitlines()
def sha(b):return hashlib.sha256(b).hexdigest()
def emit(name,rows):
    with (D/name).open('xb') as f:f.write(('\n'.join(rows)+'\n').encode())
sample=json.loads((D/'SAMPLE_CL1237.json').read_bytes())
log=lines(9111)
ends=[x for x in log if x.startswith('CL1237_END')]
assert [x.split()[-1] for x in ends]==['1','0']
assert [x.split()[1:4] for x in log if x.startswith('SEED_END')]==[['08','rc','0'],['06','rc','0']]
inv=lines(9089)[1:-1]
assert inv==lines(9102)[1:-1]
h=sha(('\n'.join(inv)+'\n').encode())
assert log.count(h+'  inventory.txt')==2
rec=['Host 241 | CL1237 | comparison of inventory lines by path, before placement and in tmux','PC prechecks 9089 and 9102, runtime inventories recovered through 9111', 'inventory SHA256 '+h]
checked=[a for a in inv if not a.startswith('INVENTORY_OK')]
assert len(checked)==326
for a in checked:
    p,e,r,status=a.rsplit(' ',3)
    assert status=='OK' and r==e and len(e)==64
for i,z in enumerate(log):
    if z.startswith('SOURCE '):
        d=z.split()[1]
        assert sha(('\n'.join(log[i+5:i+8])+'\n').encode())==log[i+1].split()[0]
        rec.append(d+' '+log[i+8])
        for line in log[i+5:i+8]:
            digest,n=line.split()
            assert sha((D/n).read_bytes())==digest
            rec.append(n+' '+digest+' '+digest+' OK')
rec+=['path expected observed status']+inv
events=[json.loads(x[7:]) for x in log if x.startswith('MECH37 ')]
rows=[x for x in events if x['event']=='RESTORE']
ctrl=[x for x in events if x['event']=='CONTROL']
ready=[x for x in events if x['event']=='READY']
done=[x for x in events if x['event']=='DONE']
assert [x['seed'] for x in ready]==['08','08','06']
assert [x['seed'] for x in done]==['08','06']
assert all(x['flags']==ready[0]['flags'] for x in ready+done)
assert [x['kind'] for x in ctrl]==['other_equal','other_changed']
assert all(x['k']==5660 and x['rows']==128 and x['donor']==5304 for x in ctrl)
def case(x):return (x['seed'],x['k'])
cases=[('08',k) for k in sample['fixed08']+sample['random08']]+[('06',1162)]
assert [case(x) for x in rows if x['part']=='tail']==cases
assert [case(x) for x in rows if x['part']=='full']==[('08',5660)]
assert sum(x['batches'] for x in done)==sum(x['rows'] for x in rows[2:])+len(ctrl)
assert all(x['hi']-x['lo']==x['rows'] and x['original_size']==min(x['n1']+32,128) for x in rows)
assert all(x['hi']==x['n1'] and x['rows']==(x['n1']%128 or 128) for x in rows if x['part']=='tail')
out=['CL1237 | host 241 GPU1 | ordinal | diagnostic only | millimetres | no scoring',*ends,json.dumps(ready[0]['flags'],sort_keys=True),'seed ordinal original_batch n1_full_checked n1_tail_checked previous_window_max_mm restored_six_max_mm top1_flips bitwise_equal probes']
for seed,k in cases:
    part=[x for x in rows if case(x)==(seed,k)]
    n=sum(x['rows'] for x in part)
    x=part[-1]
    out.append(' '.join(map(str,[seed,k,x['original_size'],n-x['rows'],x['rows'],x['old_window_max']*1000,max(y['max_six_m'] for y in part)*1000,sum(y['top1_flips'] for y in part),sum(y['bitwise_rows'] for y in part),n])))
out+=['TOTAL rows=%d bitwise=%d top1_flips=%d'%(sum(x['rows'] for x in rows),sum(x['bitwise_rows'] for x in rows),sum(x['top1_flips'] for x in rows)), 'Controls reported separately. Effective objects = sum over rows and slots of any valid history frame.']
out+=[json.dumps(x,sort_keys=True) for x in ctrl]
emit('DEPLOYMENT_CL1237.txt',rec)
emit('RESULTS_CL1237.txt',out)
print('\n'.join(out[4:-3]))
