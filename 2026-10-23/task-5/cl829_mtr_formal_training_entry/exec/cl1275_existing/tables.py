import csv,json
from pathlib import Path
data=list(map(json.loads,Path('original_139.out').read_bytes().splitlines()))
def table(name,header):
    writer=csv.writer(open(name+'.tsv','x',newline=''),delimiter='\t',lineterminator='\n')
    writer.writerow(header.split())
    return writer.writerow
gap=table('winner_gaps','seed group ordinal row F_id F_gap C_id C_gap')
for r in data:
    for a in r['flips']:gap([r['seed'],r['group'],r['k'],*a])
put=table('original','seed group windows actions changed_top changed_order changed_set shared_ID_pairs aligned_positions metric eligible_actions gt100um gt1000um peak_mm peak_seed ordinal row')
for s in ['07','08','both']:
    for g in ['fixed','random','all']:
        rows=[r for r in data if s in ('both',r['seed']) and g in ('all',r['group'])]
        for name in rows[0]['metrics']:
            eligible=[r for r in rows if r['metrics'][name][0]]
            p=max(eligible,key=lambda r:r['metrics'][name][3]) if eligible else None
            put([s,g,len(rows),*[sum(r[f] for r in rows) for f in ('n','changed','ordered','members','shared','aligned')],name,*[sum(r['metrics'][name][i] for r in rows) for i in range(3)],*([p['metrics'][name][3]*1000,p['seed'],p['k'],p['metrics'][name][4]] if p else [None]*4)])
bound=table('bounds','seed group contrast actions metric eligible gt100um_lower gt100um_upper gt1000um_lower gt1000um_upper peak_lower_mm peak_upper_mm')
for r in csv.DictReader(open('../cl1266_mtr139_highest/summary.tsv'),delimiter='\t'):
    n=int(r['actions'])
    for name,d in [('winner',int(r['flips'])),('six',int(r['kept']))]:
        for mode,m,unaligned in [('actual',n,d),('stable',n-d,0)]:
            bound([r['seed'],r['group'],r['pair'],n,mode+'_'+name,m,0,min(m,int(r['gt100um'])+unaligned),0,min(m,int(r['gt1000um'])+unaligned),0,'unidentified' if unaligned else float(r['peak_um'])/1000])
    bound([r['seed'],r['group'],r['pair'],n,'commonSix','%s..%s'%(n-int(r['kept']),n),0,r['gt100um'],0,r['gt1000um'],0,float(r['peak_um'])/1000])
