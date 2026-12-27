"""PC report tables from the one diagnostic log. No model or ledger access."""
import json,sys,csv,hashlib
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
lines=raw.split(b'\n',3)
print('terminal',lines[:3],hashlib.sha256(lines[3]).hexdigest())
draw=json.loads(Path('draw.json').read_bytes())
def events(tag):
    return [json.loads(line.split(' ',1)[1]) for line in lines[3].decode().splitlines() if line.startswith(tag+' ')]
comparisons=events('COMPARED')
timings=events('TIMED')
def group(x):
    return 'random' if x['k'] in draw[x['seed']]['random'] else 'fixed'
def table(path,cols,rows):
    with open(path,'x',newline='',encoding='utf8') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)
details=[];cases=[];peaks=[];summary=[];times=[]
for x in comparisons:
    s=x['seed'];k=x['k']
    target=next((a for a in draw['fixed'][s] if a[0]==k),None)
    for name,r in x['results'].items():
        base=[s,group(x),k,x['window'],x['n'],name]
        def unpack(row):
            j,m,a,b,kept=row
            return [j,m,*a,*b,int(kept)]
        details.extend(base+unpack(row) for row in r['flips'])
        peaks.append(base+[r['over100'],r['over1000'],len(r['flips']),r['kept']]+unpack(r['peak']))
        if target:cases.append(base+target[3:6]+[target[8]]+unpack(r['target']))
cols='seed group ordinal window_id actions pair '
suffix='row max_m top_left gap_left top_right gap_right kept_changed'
table('winners.tsv',cols+suffix,details)
table('windows.tsv',cols+'gt100um gt1000um flips kept '+suffix,peaks)
table('targets.tsv',cols+'type slot candidate original_FC_m '+suffix,cases)
for s in ['07','08','both']:
    for g in ['fixed','random','all']:
        def include(x):return (s=='both' or x['seed']==s) and (g=='all' or group(x)==g)
        xs=list(filter(include,comparisons))
        if xs:
            for name in ('FC','FF','CC'):
                peak=max(xs,key=lambda x:x['results'][name]['peak'][1])
                stats=[x['results'][name] for x in xs]
                row=[s,g,len(xs),sum(x['n'] for x in xs),name,peak['results'][name]['peak'][1]*1e6,sum(x['over100'] for x in stats),sum(x['over1000'] for x in stats),sum(len(x['flips']) for x in stats),sum(x['kept'] for x in stats),peak['seed'],peak['k'],peak['results'][name]['peak'][0]]
                summary.append(row)
                if (s=='both' or g!='all'):print(*row)
        for mode in ('highest','medium'):
            for b in (128,1):
                ts=[t for t in timings if include(t) and t['mode']==mode and t['batch']==b]
                n=sum(t['n'] for t in ts)
                if n:
                    ns=sum(t['ns'] for t in ts)
                    times.append([s,g,mode,b,len(ts),n,ns,ns/n/1e6])
                    if g=='all':print(*times[-1])
table('summary.tsv','seed group windows actions pair peak_um gt100um gt1000um flips kept peak_seed ordinal row',summary)
table('times.tsv','seed group precision batch windows actions nanoseconds ms_per_action',times)
for s in ('07','08'):
    print('missing comparisons',s,sorted(set(map(int,draw[s]['pins']))-{x['k'] for x in comparisons if x['seed']==s}))
    print('missing complete timings',s,sorted(set(map(int,draw[s]['pins']))-{x['k'] for x in events('DONE') if x['seed']==s}))
