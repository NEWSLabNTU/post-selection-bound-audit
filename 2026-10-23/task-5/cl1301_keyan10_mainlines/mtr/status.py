"""Review only the existing CL1286 administrative status and registered summary."""
from pathlib import Path
import sys,ast,math
from datetime import datetime,timedelta
sys.path[:0]=[str(Path(__file__).resolve().parents[1]),str(Path(__file__).resolve().parents[1]/'work')]
from more import *
s=doc('T06')
at=datetime.fromisoformat(s[0])
entered=datetime.fromisoformat(s[14].split()[1])
assert s[5]=='READBACK_PASS formal 5858 3150786'
assert s[10].startswith('F_VERIFIED ') and s[11]=='EXIT 0 '+s[10].split()[1]
pins={Path(l.split()[1]).name:l.split()[0] for l in s[6:10]}
assert len(pins)==4 and pins==ast.literal_eval(s[15].split(' ',2)[2])
assert s[16].split()[2:4]==['0','931'] and s[16].endswith(' 1')
assert not any(l.startswith(('STOP ','C_END ','C_VERIFIED ')) for l in s)
out=[['line','at_local','recorded','windows','target','actions','target','cumulative_ms_action','projected_compute_finish','basis']]
seen=set()
obs={}
for i,l in enumerate(s,1):
    if l.startswith('ORIGINAL_SAMPLE_COMPARISON '):
        x=json.loads(l.split(' ',1)[1])
        assert obs.setdefault(x['k'],x)==x
    if not l.startswith('C_PROGRESS ') or l in seen:continue
    seen.add(l)
    _,w,n,a,m,_,_,t=l.split()
    dt=datetime.fromisoformat(t)
    secs=(dt-entered).total_seconds()/int(a)
    out.append([i,at.isoformat(),dt.astimezone(at.tzinfo).isoformat(),w,n,a,m,round(1000*secs,6),(entered+timedelta(seconds=int(m)*secs)).isoformat(),'T06 from ENTER_C. Not readback, no interruption allowance'])
print(out[-1])
old={int(k):v for k,v in json.loads(identify('M31').read_bytes()).items()}
draw=json.loads(identify('T07').read_bytes())['draw']
assert len(old)==len(draw)==32 and set(old)==set(draw)
tot=lambda f:math.fsum(f(c) for c in old.values())
h=list(csv.DictReader(doc('U08'),delimiter='\t'))[1]
for key in ('winner','ordered','all64','shared'):
    for j,col in enumerate(('n','peak_mm','above_0.1mm','above_1mm')):
        actual=tot(lambda c:c[key][j]) if j!=1 else max(c[key][j] for c in old.values())
        assert actual==float(h[key+'_'+col])
assert abs(tot(lambda c:c['Asum'])/int(h['actions'])-float(h['A_mm']))<1e-15
assert abs(tot(lambda c:c['Wmax'])/len(old)-float(h['W_mm']))<1e-15
print('32 receipts, CL1282 matched. Current sample diagnostics emitted',list(obs))
details=[['draw_1based','k0','historical_actions','historical_all64_gt1','current_record','comparisons','mismatches','classification','source']]
for k in draw:
    c=old[k]
    cols=('Asum','Wmax','all64','event','flips','order','ordered','sets','shared','winner')
    assert set(c)==set(cols)
    diff=','.join(col for col in cols if k in obs and obs[k]['counts'][col]!=c[col])
    if k in obs:
        assert obs[k]['same_CL1282']==(not diff) and len(obs[k]['above1'])==obs[k]['counts']['all64'][3]
    details.append([draw.index(k)+1,k,c['all64'][0],c['all64'][3],'present' if k in obs else 'pending',len(cols) if k in obs else 0,diff,('same' if not diff else 'different') if k in obs else 'not inferred','M31:1 T07:1 T06:19,28'])
tim=[['seed','role','actions_sample','ms_action','hours_at_3150786','source']]
for i in [10,11,22,23]:
    seed,_,p,b,w,n,ns,t=row('T08',i).split()
    assert p=='highest' and w=='34'
    tim.append([seed,'F' if b=='128' else 'C',n,t,int(ns)/int(n)*3150786/3.6e12,'T08:'+str(i)])
print('07 and 08 compute proxy',sum(r[4] for r in tim[1:]))
write_table('mtr/COST.tsv',tim)
write_table('mtr/SAMPLE_REVIEW.tsv',details)
write_table('mtr/F_BOUND.tsv',[['F','sha256','checked_against','time','exit']]+[[k,v,'T06:7–10 vs 16',s[10],s[11]] for k,v in pins.items()])
write_table('mtr/STATUS.tsv',out)
write_table('mtr/PAIRS.tsv',[r for i,r in enumerate(csv.reader(doc('U24'),delimiter='\t'),1) if i!=6])
