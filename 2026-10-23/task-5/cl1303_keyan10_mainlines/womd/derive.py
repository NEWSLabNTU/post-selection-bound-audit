from context3 import *
rows=[('model','seed','checkpoint_sha256','existing_adapter','ledger','generation_receipt','source','new_environment','readback','use')]
for tag,model in [('D20','DenseTNT'),('N08','NDPNet')]:
    src=readtsv(identify(tag))
    assert [x['seed'] for x in src]==['2026100'+n for n in '678']
    for i,r in enumerate(src,2):
        s=r['seed']
        a=next(x for x in readtsv(identify('W03')) if x['seed']==s and x['host']==('133' if model=='DenseTNT' else '243'))
        assert a['production_receipt_checked']==r['receipt_sha256'] and a['ledger_digest']==r.get('sha256',r.get('ledger_sha256'))
        assert a['adapter_digest']==r['adapter_sha256'] and int(r['rows'])==3299254
        assert a['runtime_build']==a['actual_precision']=='unproven'
        rows.append([model,s,r['checkpoint_sha256'],r['adapter_sha256'],a['ledger_digest'],r['receipt_sha256'],tag+' L'+str(i),'not established','historical only','old identity only. Future process must attest original weights independently'])
tab('womd/PROVENANCE.tsv',rows)
codes=[('tag','path','sha256','CL1268 code reference','purpose')]
for k in ['J'+str(i) for i in (81,82,83,84,85,86,87,91,92,93,94)]:
    p=identify(k)
    assert sha(p)==data('W15')['code'][p.relative_to(T).as_posix()]
    codes.append([k,str(p),sha(p),'exact match','static review only'])
tab('womd/FORMULAS.tsv',codes)
raw=readtsv(identify('W04'))
cost=[('item','rows','gpu_hours','lower_scenario','upper_scenario','wall_h','scope')]
for j,q in enumerate(('folds','S0','increment R','S0+R','increment D+O','complete')):
    s=raw[j::7]
    assert len(s)==3
    sums=[sum(float(v[l]) for v in s) for l in ('hours_old_rate_proxy','strict_sensitivity_lo','strict_sensitivity_hi')]
    cost.append(['NDP '+q,sum(int(v['minimum_model_rows']) for v in s),*[round(x,5) for x in sums],'unknown','W04 L2–22. Historical proxies, mutually overlapping'])
assert abs(cost[-1][2]-158.73528)<.00001
for i in (6,7,8,9,10):
    a=row('N33',i).split('\t')
    cost.append(['NDP '+a[0],*a[1:5],'unknown','N33 L'+str(i)+' exposure only'])
main=50416*2/3600
train=1399/3600
assert abs(main+train-28.3975)<1e-10
for name,n,h,wall,ref in [('main',9897762,main,main/2,'D48 L4'),('train',110562,train,train,'G09 L3–4'),('non-noise',10008324,main+train,main/2+train,'inclusive'),('R9',9897762,0,.841,'D48 L6 CPU+transfer proxy')]:
    cost.append(['Dense '+name,n,round(h,6),'NA','NA',round(wall,6),ref])
for i in (8,9,10,11,13,14):
    a=row('D48',i).split('\t')
    cost.append(['Dense '+a[0],a[1],a[2],'NA','NA',a[3],'D48 L'+str(i)+' prior rounded scenario'])
tab('womd/COST.tsv',cost)
print(len(rows),len(codes),len(cost),cost[6])
