"""CL1282: PC read of the one completed diagnostic. See decision plan section 4."""
from pathlib import Path
from math import comb,fsum
import sys,json,hashlib,csv,re
from datetime import datetime,timedelta,timezone
work=Path(__file__).resolve().parent
def read(p,h):
    data=p.read_bytes()
    if hashlib.sha256(data).hexdigest()!=h:raise ValueError(p.name)
    return data.decode('utf-8-sig')
read(work/'PLAN_CL1282_MTR06_DECISION_r2.md','06bf7e5d5002c327b9d724ca5ad72d91cbbb5d9b25de7442a3f61a7872e57c97')
draw=json.loads(read(work/'sample82.json','c00ca27faca5b4fa18b989736a1bb7a3ba56a56fcc98894123c83be26fa2fd02'))['draw']
text=read(Path(sys.argv[1]),sys.argv[2]).splitlines()
assert text[0].startswith('EXIT 0 ') and text[2].startswith('START ') and text[-1].startswith('FINISHED ')
def stamp(s):return datetime.fromisoformat(s).astimezone(timezone(timedelta(hours=8)))
def blocks(k):return [(i,json.loads(x.split(' ',1)[1])) for i,x in enumerate(text,1) if x.startswith(k+' ')]
cells=blocks('CELL')
end=blocks('FINISHED')[0][1]
ready=blocks('READY')
assert len(ready)==1 and ready[0][1]['model']['seed']==20261006 and ready[0][1]['model']['matmul_precision']=='medium'
assert end['windows']==len(cells)==32 and end['actions']==sum(r['n'] for _,r in cells)==21357
assert [r['k'] for _,r in cells]==draw and len(set(draw))==32
layouts=blocks('LAYOUT')
expected=[(r['k'],size,r['n']) for _,r in cells for size in (128,1)]
assert [(v['k'],v['batch'],v['actions']) for _,v in layouts]==expected
assert all(v['settings']==['highest',False,False,True,False] for _,v in layouts)
assert [(v['k'],v['batch'],v['n']) for _,v in blocks('TIMED') if v['mode']=='highest']==expected
def write(name,rows):
    with (work/name).open('x',encoding='utf8',newline='') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
labels=('MC','HC','FF','CC')
scope=('all64','winner','ordered','shared')
gaps=[['pair','window_zero_based','action_zero_based','left_id','right_id','left_probability_gap','right_probability_gap','receipt_line']]
per=[['window','actions','pair','event','winner_changes','order_changes','set_changes','mean_winner_mm','max_winner_mm','receipt_line']]
count=0
for j,(ln,r) in enumerate(cells,1):
    count+=r['n']
    assert j==r['num'] and r['actions']==count and r['of']==21357
    for key in labels:
        c=r['comparisons'][key]
        assert all(c[f][0]==r['n'] for f in scope[:3])
        assert c['shared'][0]<=r['n'] and c['sets']<=c['order']<=r['n']
        assert c['event']==int(bool(c['flips'] or c['order'] or c['winner'][3] or c['ordered'][3]))
        for a in c['flips']:
            assert a[0]<r['n'] and a[1]!=a[2] and min(a[3:])>=0
            gaps.append([key,r['k'],*a,ln])
        per.append([r['k'],r['n'],key,c['event'],len(c['flips']),c['order'],c['sets'],c['Asum']/r['n'],c['Wmax'],ln])
vals={}
table=[['pair','events','actions','winner_changes','order_changes','set_changes','A_mm','W_mm','effect_mm']+[x+'_'+y for x in scope for y in ('n','peak_mm','above_0.1mm','above_1mm','peak_window')]]
for key in labels:
    group=[r['comparisons'][key] for _,r in cells]
    v=dict(events=sum(a['event'] for a in group),actions=count,winner_changes=sum(len(a['flips']) for a in group),
        order_changes=sum(a['order'] for a in group),set_changes=sum(a['sets'] for a in group),
        A_mm=fsum(a['Asum'] for a in group)/count,W_mm=fsum(a['Wmax'] for a in group)/len(group),effect_mm='NA pre-T1')
    for f in scope:
        a=[x[f] for x in group]
        idx=max((i for i in range(len(a)) if a[i][0]),key=lambda i:a[i][1],default=None)
        for name,val in zip(('n','peak_mm','above_0.1mm','above_1mm','peak_window'),
            [sum(t[0] for t in a),a[idx][1] if idx is not None else 'NA',sum(t[2] for t in a),sum(t[3] for t in a),draw[idx] if idx is not None else 'NA']):
            v[f+'_'+name]=val
    table.append([key]+[v[f] for f in table[0][1:]])
    vals[key]=v
m,h=vals['MC'],vals['HC']
events=[(r['comparisons']['MC']['event'],r['comparisons']['HC']['event']) for _,r in cells]
a,b=events.count((1,0)),events.count((0,1))
def tail(i,j):return sum(comb(i+j,k) for k in range(i,i+j+1))/2**(i+j)
checks=['winner_changes','set_changes','winner_above_1mm','ordered_above_1mm','all64_above_1mm']
def prefer(x,y,i,j):
    return i>j and tail(i,j)<=.05 and x['W_mm']<y['W_mm'] and all(x[f]<=y[f] for f in checks)
B=prefer(h,m,a,b)
A=prefer(m,h,b,a) or (m['events']==0 and m['W_mm']<=h['W_mm'] and m['all64_above_1mm']<=h['all64_above_1mm'])
assert not (A and B)
begin=stamp(text[2].split()[1])
stop=stamp(text[0].split()[2])
result=dict(receipt_sha256=sys.argv[2],run_log_sha256=text[1].split()[0],started=begin.isoformat(),ended=stop.isoformat(),
    first=stamp(cells[0][1]['utc']).isoformat(),elapsed_seconds=(stop-begin).total_seconds(),loop_seconds=end['seconds'],
    ms_per_action={key:sum(r['ns'][key] for _,r in cells)/1e6/count for key in ('highest128','highest1')},
    windows=len(cells),actions=count,medium_only=a,highest_only=b,both=events.count((1,1)),neither=events.count((0,0)),
    tail_for_B=tail(a,b),tail_for_A=tail(b,a),counts_highest_le_medium={k:h[k]<=m[k] for k in checks},
    recommendation='B' if B else 'A' if A else 'insufficient',
    endpoint='placement stability only, no assessment of predictive accuracy or new inference authority')
write('SUMMARY_CL1282.tsv',table)
write('DIAGNOSTIC_CL1282.tsv',per)
write('TOP2_GAPS_CL1282.tsv',gaps)
with (work/'DECISION_CL1282.json').open('x',encoding='utf8') as f:json.dump(result,f,indent=2,allow_nan=False)
print(json.dumps(result))
