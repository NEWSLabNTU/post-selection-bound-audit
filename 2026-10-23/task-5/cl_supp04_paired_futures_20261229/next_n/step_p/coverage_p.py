"""Summarize the single completed local skew run. No new simulation or acceptance tests."""
from pathlib import Path
import sys,hashlib
import numpy as np
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
from check_scope import sha,check,rec
def raw(p):
    print('file',p.name,sha(p))
    return p.read_text('utf8').splitlines()
check('process status',raw(rec/'status.txt'),['EXIT 0'])
lines=raw(rec/'skew.txt')
print(lines[-1])
matrix=[];rows=[];totals=np.zeros(10,dtype=np.int64)
for s in (20261006,20261007,20261008):
    path=rec/f'seed_{s}.npz'
    print('file',path.name,sha(path))
    with np.load(path,allow_pickle=False) as a:
        D=a['choices']
        print('seed',s,'J201',list(map(int,D[:,1])),'J101',list(map(int,D[:,2])))
        matrix.append(D)
        eligible=a['eligible'];k=a['kappa'];A,P=a['gates'].T
        selected=k==1
        Q,S,N,L=a['ordinals'].T
        x=a['actual']
        for j in range(5):
            sel=selected & (a['fold']==j)
            print('row',s,j,'eligible',int((eligible & (a['fold']==j)).sum()),'selected',int(sel.sum()),'U1-U0',float(D[j,4]-D[j,3]),'tau',float(D[j,9]))
        masks=[eligible,selected,selected&A,selected&P,selected&(A!=P),selected&(Q!=S),selected&(Q!=N),selected&(Q!=L),selected&(x[:,6]>0),selected&(x[:,7]>0)]
        counts=[int(m.sum()) for m in masks]
        totals+=counts
        print('eligible Q1 Q1-active pool flag-diff Q-vs-shared Q-vs-near Q-vs-pool positive-limits',counts)
        print('nonzero Q1 per component',dict(zip(a['cols'].tolist(),(abs(x[selected])>1e-8).sum(axis=0).tolist())))
        if selected.any():rows.append(a['cost'][selected])
        print('window ref max absolute mm',float(np.max(abs(a['actual']-a['reference']))))
print('totals',totals.tolist())
m=np.concatenate(matrix)
print('Q1 views',m[:,1:3].sum(0).astype(int).tolist(),'of',len(m))
if rows:
    cost=np.concatenate(rows)
    print('selected menu cost range mm',float(cost.min()),float(cost.max()),'negative',int((cost<0).sum()))
    gap=[float(l.split(' observed ')[1].split()[0]) for l in lines if l.startswith('47 direct loss observed ')]
    print('direct comparisons',len(gap),'max error mm',max(gap))
    for label in ['47 bound mm observed','47 negative cost plus 1 mm','48 common error identity','48 negative one common entry','48 common menu and center','48 pool own flag','48 selection flag','NONZERO BEGIN','NONZERO END']:
        print('trace count',label,sum(l.startswith(label) for l in lines))
    path=rec/'paired.npz'
    print('file',path.name,sha(path))
    with np.load(path,allow_pickle=False) as a:
        for label in ('eligible','all'):
            x=a[label]
            print(label,'point and draw rows',len(x),'worst reference error mm',float(abs(x-a[label+'_reference']).max()))
            print(label,'sum errors mm',float(abs(x[:,0]+x[:,1]-x[:,2]).max()),float(abs(x[:,3]+x[:,4]-x[:,5]).max()))
            print(label,'bounds minus magnitudes minima mm',float((x[:,6]-abs(x[:,1])).min()),float((x[:,7]-abs(x[:,5])).min()))
            print(label,'positive draw limits',(x[1:,6:]>0).sum(axis=0).tolist(),'nonzero draw totals',(abs(x[1:,[2,5]])>1e-8).sum(axis=0).tolist())
for ln in lines:
    if 'negative one altered total' in ln:print(ln)
print('summary source',sha(Path(__file__)))
