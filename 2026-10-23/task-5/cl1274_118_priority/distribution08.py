"""CL1274. Read the captured over.csv and the original window menu counts. No predictions recomputed."""
import hashlib,json,csv,collections
from decimal import Decimal
from pathlib import Path
q=Path(__file__).resolve().parent
c=q.parent/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
def get(p,h):
    b=(c/p).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h,p
    return b
def write(name,rows):
    with (q/name).open('x',encoding='utf8',newline='') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
meta=json.loads(get('dense_after06/outputs/result_08.json','74c8208bf18555368ea7ab9887622e4f84d973de9b0138f3cb5ac22e811c3f0e'))
b=get('n0_entry/records/cl1255_over01','815f958bac0b8a5cebc4689bafef307fcbcc02aaf37163aa6cb0807bc5d4bc81').split(b'--- remote output ---\n',1)[1].split(b'--- end ---',1)[0]
assert hashlib.sha256(b).hexdigest()==meta['over_csv_sha256'] and meta['exit']==0 and meta['seed']==20261008
src=json.loads(get('dense_n1zero118/shards/SHARDS.json','bd51dc9e67737369abb52b117e4651ea409620d6bc4e89cbee1e36b67ef409ae'))
arm=get('dense_main118/scripts/arm118_main_03.sh','83cd370299138542890c71e04d4efdafe15709463d7eba2101102ec709167c42').decode()
pins={};sh={}
for x in src['shards']:
    a=x['name'];h=x['sha256']
    assert h+'  /home/thsxw/dense_n1zero118_20261213/shards/'+a+'.txt' in arm
    f=get('dense_n1zero118/shards/'+a+'.txt',h).decode().split()
    assert len(f)==x['windows']
    pins[a]=h
    for w in f:
        assert w not in sh
        sh[w]=a
assert len(sh)==5858 and len(pins)==12
kinds=('S0','D','R','O')
n={};ord0={}
for i,line in enumerate(get('cl1147_118_abd/data/windows.jsonl',src['table_sha256']).splitlines()):
    r=json.loads(line);w=r['window_id']; k=len(r['roster'])-1
    n[w]=(1,k,k*len(r['outside']),k);ord0[w]=i
assert n.keys()==sh.keys()
counts={w:collections.Counter() for w in n};seen=set();big=[]
for w,k,x,y,t,u,z in csv.reader(b.decode().splitlines()[1:]):
    assert (w,k) not in seen and t==u and Decimal(z)!=1
    seen.add((w,k)); a=k.split(':')[0]; assert a in kinds
    counts[w][a]+=1
    if Decimal(z)>1:
        big.append((w,ord0[w],sh[w],k,z))
assert len(seen)==meta['over_rows']==11416 and len(big)==18
def group(rows):
    m=[sum(n[w][j] for w in rows) for j in range(4)]
    a=[sum(counts[w][k] for w in rows) for k in kinds]
    u=sum(a)
    return [len(rows),sum(bool(counts[w]) for w in rows),sum(m),u,round(u/sum(m)*100,6),*a,sum(w in rows for w,*_ in big)]
head=['windows','affected_windows','actions','over','over_pct',*kinds,'top_mean_gt1m']
tab=[['shard',*head,'membership_sha256']]
for h in sorted(pins):
    tab.append([h,*group({w for w in n if sh[w]==h}),pins[h]])
tab.append(['ALL',*group(n),''])
types=[['type','eligible_windows','affected_windows','actions','over','over_pct','top_mean_gt1m']]
for j,k in enumerate(kinds):
    d=meta['types'][k];m=sum(r[j] for r in n.values());u=sum(a[k] for a in counts.values())
    assert m==d['rows'] and u==d['over_1e3_rows']
    types.append([k,sum(r[j]>0 for r in n.values()),sum(a[k]>0 for a in counts.values()),m,u,round(100*u/m,6),sum(x[3].split(':')[0]==k for x in big)])
wins=sorted(n,key=lambda w:(-sum(counts[w].values()),ord0[w]))
tot=[sum(counts[w].values()) for w in wins if counts[w]]
assert len(tot)==1395
write('BY_SHARD_CL1274.tsv',tab)
write('BY_ACTION_CL1274.tsv',types)
write('BY_WINDOW_CL1274.tsv',[['window','ordinal0','shard',*head]]+[[w,ord0[w],sh[w],*group([w])] for w in wins])
write('GT1M_CL1274.tsv',[['window','ordinal0','shard','action','mean30_m_from_csv']]+sorted(big,key=lambda r:-Decimal(r[-1])))
out=['csv '+hashlib.sha256(b).hexdigest(),'18 rows in %s windows and %s shards'%(len(set(r[0] for r in big)),len(set(r[2] for r in big)))]
for j in [1,5,10,20,50,70,100,140]:
    out.append('top %d windows: %d/%d = %.3f%%, action exposure %.3f%%'%(j,sum(tot[:j]),sum(tot),100*sum(tot[:j])/sum(tot),100*sum(sum(n[w]) for w in wins[:j])/3299254))
for v in [1,2,5,10,20,50,100]:
    out.append('at least %d: windows %s rows %s'%(v,sum(x>=v for x in tot),sum(x for x in tot if x>=v)))
for f in [.5,.9,.95,.99,1]:
    import math
    out.append('affected nearest rank %.2f %s'%(f,sorted(tot)[math.ceil(len(tot)*f)-1]))
with (q/'CONCENTRATION_CL1274.txt').open('x',encoding='utf8') as f:f.write('\n'.join(out)+'\n')
print('\n'.join(out))
