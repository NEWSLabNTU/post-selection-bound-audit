"""CL1234. Extract original diagnostic lines, never open predictions. Input #9075."""
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parent
S=P.parent/'cl131_post_seed2_tools/phase_b/ssh_log/9075_10.4.42.241'
def sha(b):return hashlib.sha256(b).hexdigest()
def put(name,b):
    with (P/name).open('xb') as f:f.write(b)
    assert (P/name).read_bytes()==b
    print(name,sha(b))
src=(S/'stdout.txt').read_bytes()
assert sha(src)==json.loads((S/'meta.json').read_bytes())['stdout_sha256']=='900ad4bebb461f47873f37c8736b9e41ad2b3bf5c8bfcb8208f765d1d035e43b'
d=[json.loads(x) for x in src.splitlines()]
a=[z for z in d[1:] if not z.get('missing')]
index=[]
summary=[]
for z in a:
    b=z['b']
    code=f"s{z['seed']}_{z['a']:04}_{b:04}"
    r=z['R']
    tot=z['totals']
    summary.append({k:z[k] for k in ('seed','a','b','hosts','totals','R','over3','only_top','both','peak_at','full','last128','ckpt','receipt_sha','list_sha','r_sha')})
    if z['seed']!='08':continue
    raw=z['receipt'].encode()
    assert sha(raw)==z['receipt_sha']
    assert not any(x in raw.lower() for x in (b'label',b'truth',b'seal',b'password',b'api_key'))
    put('SEG_VERIFIED_'+code+'.json',raw)
    index.extend([z['receipt_sha']+'  '+code+'/SEG_VERIFIED.json',z['list_sha']+'  '+code+'/SHA256SUMS.txt',z['r_sha']+'  '+code+'/R_WINDOWS.jsonl'])
    for group in ('failed','diag'):
        data=z[group].encode()
        rows=[json.loads(t) for t in data.splitlines()]
        assert all(set(t)==set('above_1e-3 above_1e-4 full_batches_max_64_m full_batches_max_six_m full_batches_top1_differs kept_ids_or_order_differ last_batch_rows last_batch_top1_differs max_64_m max_prob max_six_m ordinal pass rows s0_gap_first_second top1_same window_id'.split()) for t in rows)
        assert len(rows)==(r['windows_not_passed'] if group=='failed' else r['windows_above_1e-4']-r['windows_not_passed'])
        assert all(t['pass']==(group=='diag') and t['above_1e-4'] for t in rows)
        put(('R_FAILED_' if group=='failed' else 'R_DIAGNOSTIC_ONLY_')+code+'.jsonl',data)
put('SHA256_SOURCE_CL1234.txt',('\n'.join(index)+'\n').encode())
for k in ('06','08'):
    L=sorted((z for z in a if z['seed']==k),key=lambda z:z['a'])
    assert len({z['ckpt'] for z in L})==1
    assert [i for z in L for i in range(z['a'],z['b'])]==list(range(0 if k=='06' else 4500,5858))
    totals={key:sum(z['totals'][key] for z in L) for key in L[0]['totals']}
    t={key:sum(z['R'][key] for z in L) for key in ['windows_not_passed','windows_above_1e-4','last_batch_rows_not_passed','windows_top1_differs_in_last_batch']}
    m={key:max(z['R'][key] for z in L) for key in ['max_six_m','max_full_batches_six_m','max_prob']}
    f={key:sum(z[key] for z in L) for key in ['over3','only_top','both','last128']}
    assert t['windows_not_passed']==f['over3']+f['only_top']
    rec=dict(seed=k,segments=len(L),**totals,**t,**m,**f)
    print(rec)
    summary.append(rec)
put('R_SEGMENT_TOTALS_CL1234.json',(json.dumps(summary,indent=2,sort_keys=True)+'\n').encode())
