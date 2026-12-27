"""Recompute the Tuesday morning administrative snapshot. No connection or access to research data."""
from pathlib import Path
import hashlib, json, datetime as dt
root=Path(__file__).resolve().parent.parent
T=dt.timezone(dt.timedelta(hours=8))
stamp=lambda ns: dt.datetime.fromtimestamp(ns/1e9,T).isoformat(timespec="seconds")
def sha(b):return hashlib.sha256(b).hexdigest()
def out(n):
    p=root/'cl131_post_seed2_tools/phase_b/ssh_log'/f"{n}_10.4.42.241"
    b=(p/'stdout.txt').read_bytes()
    m=json.loads((p/'meta.json').read_bytes())
    assert m['rc']==0 and m['stdout_sha256']==sha(b)
    return b
g=2**30
workers=('1','2','3')
previous=None
B={}
for n in [10411,10413,10418,10421,10423,10425,10427,10429]:
    d,v=map(json.loads,out(n).splitlines())
    assert d['context']==v['context'] and not d['exits']
    z=d['last_capacity']
    assert len(z['workers'])==3 and len(d['latest'])==3 and z['io_clear'] and not z['swap_active']
    pr=v['processes']
    assert set(pr)==set(workers+('T1','a02'))
    fixed={x['role']:x for x in z['commitments'] if x['status']!='released'}
    assert fixed['T1']['cap']==70*g and fixed['management']['cap']==2*g and len(fixed)==3
    planned={k:max(0,r['cap']-sum(t for a,t in r['reflected'])) for k,r in fixed.items()}
    est=max(d['p0']['peak_bytes']+6*5858*(650*8+8*480),max(a['peak_bytes'] for a in d['latest'].values()))
    need=sum(max(0,est-x[1]) for x in z['workers'].values())
    room=z['available']-sum(planned.values())-need
    B[n]=v
    cpu={k:pr[k]['cpu_ticks']/v['hz'] for k in pr}
    if previous:
        assert previous['context']==v['context'] and v['hz']==previous['hz']
        assert all(tuple(pr[k][t] for t in ('pid','ppid','tick'))==tuple(previous['processes'][k][t] for t in ('pid','ppid','tick')) for k in pr)
    print(n,stamp(v['at_ns']),'avail / T1 / timing / mgmt / S5 / net (GiB)',*[f'{x/g:.4f}' for x in [z['available'],planned['T1'],planned['a02'],planned['management'],need,room]],'S5 CPU s',*[round(cpu[k],2) for k in workers])
    previous=v
for a,b in [(10411,10423),(10423,10425),(10427,10429)]:
    elapsed=(B[b]['at_ns']-B[a]['at_ns'])/1e9
    delta=[(B[b]['processes'][k]['cpu_ticks']-B[a]['processes'][k]['cpu_ticks'])/B[b]['hz'] for k in workers+('T1','a02')]
    assert all(t>=0 for t in delta)
    print(a,b,'dt',round(elapsed,3),'CPU s j1/j2/j3/T1/a02',delta,'cores',[round(x/elapsed,4) for x in delta])
for n in (10424,10426,10428):
    t=json.loads(out(n).decode().split(' ',1)[1])
    assert (t['pid'],t['tick'],t['state'])==(2704514,44988465,'active')
    print(n,stamp(t['at_ns']),t['state'],'reserve,closed',[[t['done'][k+'-2026100'+s] for s in '678'] for k in ['reserve','closed']])
m=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod'
for seed in ('07','08'):
    rows=(m/('order139s'+seed+'_collect'+seed+'_handover_0704.out')).read_text().splitlines()
    entry=next(x for x in rows if x.startswith("formal CLOSED "))
    h,payload=entry.split(' ',3)[2:]
    assert h in {sha(payload.encode()),sha((payload+'\n').encode())}
    z=json.loads(payload)
    assert [s['rc'] for s in z['stages']]==[0,0] and z['release'] is False and z['totals']['windows']==5858 and z['totals']['actions']==148468
    assert any(x.startswith("HOST_CHECK_RECEIPT.json "+z['host']) and x.endswith("pass") for x in rows)
    print('O',seed,stamp(z['stages'][1]['end']),h,'batch sample',z['tail']['all'])
p=[]
for time in ['0358','0530','0704']:
    rows=(m/f'phaseC08_{time}.out').read_text().splitlines()
    ns=int(next(x for x in rows if x.startswith('TIME ')).split()[1])
    windows,actions=map(int,next(x for x in rows if x.startswith('COUNT certificate ')).split()[2:])
    if p:
        diff=(actions-p[-1][1])/((ns-p[-1][0])/1e9)
        print('C08 clock',stamp(ns),windows,actions,'fraction',round(actions/3150786,6),'actions/s',round(diff,4))
    p.append((ns,actions))
wait=json.loads(next(x[5:] for x in (m/'order139s07_collect07_handover_0530.out').read_text().splitlines() if x.startswith('WAIT ')))['proof']
print('Early admission target MiB, free, difference',12288+wait['growth'],wait['free'],12288+wait['growth']-wait['free'])
print('PASS. Only administrative statuses and existing control measurements.')
