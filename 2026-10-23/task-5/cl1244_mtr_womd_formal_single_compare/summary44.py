"""CL1244 counts and linear quantiles of per-action 30-frame distances, no cohort mixing by default."""
import numpy as np,json,sys,csv
from pathlib import Path as P
s=sys.argv[1]
d=np.dtype([tuple(pair) for pair in json.loads(P('schema'+s+'.json').read_bytes())])
a=np.fromfile('action'+s+'.bin',dtype=d)
removed=sum(1 for _ in open('unmatched'+s+'.jsonl'))
assert len(a)+removed==3150786
allrows=np.ones(len(a),bool)
ft=a['formal_top']!=a['single_top']
keep=a['kept_changed'];sets=a['kept_set_changed']
src=sorted(set(a['single_host'].tolist()))
Ls=[('all',allrows),('0',a['L']==0),('1-3',(a['L']>=1)&(a['L']<=3)),('4+',a['L']>=4)]
kinds=[('all',allrows),('S0',a['action']==0),('D',a['action']==1),('R',a['action']==2),('R_first',(a['action']==2)&(a['row']<128)),('R_later',(a['action']==2)&(a['row']>=128))]
def stats(field,mask):
    x=a[field][mask]
    return np.percentile(x,[50,90,95,99,100]).tolist() if len(x) else ['NA']*5
def nwin(mask):
    x=a['ordinal'][mask]
    return int(1+(x[1:]!=x[:-1]).sum()) if len(x) else 0
def nh(mask):return int(mask.sum())
with open('summary'+s+'.tsv','x',newline='') as fp:
    out=csv.writer(fp,delimiter='\t',lineterminator='\n')
    out.writerow(['seed','formal_host','single_host','L','class','windows','actions','top_change','kept_change','kept_set_change','nonzero','top_windows','kept_windows']+[m+'_'+q+'_mm' for m in ('max30','mean30') for q in ('p50','p90','p95','p99','max')])
    for label,srcmask in [(str(p),a['single_host']==p) for p in src]+[('all',allrows)]:
        for lg,lmask in Ls:
            for kind,kmask in kinds:
                mask=srcmask & lmask & kmask
                out.writerow([s,int(a['formal_host'][0]),label,lg,kind,nwin(mask),nh(mask),nh(mask & ft),nh(keep[mask]),nh(sets[mask]),nh(mask & (a['max_mm']>0)),nwin(mask & ft),nwin(mask & (keep>0))]+stats('max_mm',mask)+stats('mean_mm',mask))
print('SUMMARY_OK',s,len(a),removed,flush=True)
