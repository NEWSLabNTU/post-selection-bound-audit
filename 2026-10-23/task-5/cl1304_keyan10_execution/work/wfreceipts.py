from context4 import *
receipts=[('seed','segment','held_log','taipei','rc','sealed','wall_s')]
pairs=[('seed','epoch','windows','actions','reference_seal','F_seal','model_record','checkpoint','config','source','physical_host','precision','deterministic','torch','reference_batch','F_batch_source','zero','positives','F_seconds','O_h_linear_proxy')]
for s,ref,f,z,p,last in [(6,52,34,35,36,45),(7,58,80,64,65,74),(8,86,103,92,93,101)]:
    n=(s-5)*4
    a,b=[json.loads(row('WW18',i).split(' ',1)[1]) for i in (n,n+1)]
    x,y=a['values'],b['values']
    m=x['model']
    assert a['seed']==b['seed']==20261000+s and a['stage']=='reference_xy30' and b['stage']=='full_actions'
    assert m==y['model'] and y['reference_seal_sha256']==a['receipt_sha256']
    assert x['windows']==y['windows']==5858 and y['actions']==3150786 and x['batch']==128
    assert m['epoch']==150 and m['deterministic'] and m['model']=='Wayformer'
    assert m['torch']=='2.11.0+cu128' and m['precision']=='float32/highest'
    for i,t in [(ref,'reference'),(f,'actions'),(z,'zero_gates')]+[(k,'positive')for k in range(p,last+1)]:
        e=json.loads(row('SS18',i))
        assert e['kind']=='segment_end' and e['segment']==t and e['rc']==0 and e['sealed'] is True
        if t=='actions':sec=e['wall_seconds']
        receipts.append((s,t,'SS18 L%d'%i,e['time'],e['rc'],e['sealed'],e.get('wall_seconds','NA')))
    for i in {6:[48,55],7:[61,77,83],8:[89,106]}[s]:
        assert json.loads(row('SS18',i))['status']=='completed'
    pairs.append((s,m['epoch'],x['windows'],y['actions'],a['receipt_sha256'],b['receipt_sha256'],'WW18 L%d–%d'%(n,n+1),*[m[k+'_sha256']for k in ('checkpoint','config','source')],'241',m['precision'],m['deterministic'],m['torch'],128,'128 within window WW25 WW49','rc0',last-p+1,sec,round(148468*sec/3150786/3600,6)))
assert len(set(a[7]for a in pairs[1:]))==3
tab('wayformer/PAIRS.tsv',pairs)
tab('wayformer/SEGMENTS_0104.tsv',receipts)
print(len(receipts)-1,sum(a[-1]for a in pairs[1:]))
