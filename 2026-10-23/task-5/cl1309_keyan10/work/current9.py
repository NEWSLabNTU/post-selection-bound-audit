from ops9 import *
import re
for i in range(4): verify('YT0'+str(i),'YT0'+str(i+4))
route('YT08','YT09','YT10')
route('YT12','YT13','YT14')
for i,k in enumerate(('241','243')):
    assert (W/('check'+k+'.sh')).read_text('utf8')==identify(['YT09','YT13'][i]).read_text('utf8')
mtr('YT08');dense('YT00');nu('YT01')
delta=dt.fromisoformat(json.loads(identify('YT14').read_bytes())['start'])-stamp('YT12',1)
for name,remain,i,j in [('N1',92,14,15),('N2',29,22,23)]:
    end=stamp('YT12',j)+delta
    sec=[float(re.search('minutes ([0-9.]+)',row('YT12',ix))[1])*60 for ix in [j,i]]
    for b in (1,2):add('YT12',name+' last '+str(b),finish(end,mean(sec[:b])*remain))
for i in (17,25):
    s=row('YT12',i);assert 'rc=0 CHECK_ZERO ' in s
    x=json.loads(s.split('CHECK_ZERO ')[1].split(', "negatives":')[0]+'}')
    assert not any(x[k] for k in ('keys_failed','identity_failed','values_failed'))
    add('YT12',x['product']+' new shard full peak mm',x['gate']['max_m']*1000,'mm, original zero-amplitude job only')
    assert x['gate']['over_1e3_rows']==x['gate']['over_1e4_rows']==x['gate']['top_differs_rows']==0
tab('ETA_CL1309.tsv',rows)
