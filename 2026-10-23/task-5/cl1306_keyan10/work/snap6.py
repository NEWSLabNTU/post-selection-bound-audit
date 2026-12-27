from context6 import *
import statistics as st,datetime as dt
def d(z):return dt.datetime.fromisoformat(z.replace('+0800','+08:00'))
span=dt.timedelta
zone=dt.timezone(span(hours=8))
def fmt(t):return t.astimezone(zone).isoformat(timespec='seconds')
def first(k,l):return d(row(k,l).split()[0])
def tailtime(k,l):return d(next(s for s in row(k,l).split() if s.startswith("2026-")))
etas=[('line','seconds_per_unit','units_to_go','assumption','end_scenario_Taipei','excludes')]
def scenario(task,seconds,units,basis,base,extra):
 etas.append((task,round(seconds,3),units,basis,fmt(base+span(seconds=seconds*units)),extra))
def nth(k,l):return d(row(k,l).split(':',1)[1].split()[0])
assert all(row('SV11',i).split()[0] in row('SV21',2) for i in range(13,17))
z=tailtime('SV11',68)
for i,u in [(19,2100),(67,50)]:
 scenario('241 06 C/windows',(z-tailtime('SV11',i)).total_seconds()/u,5858-2100,'last %d windows'%u,z,'readback, review, release')
for i,u in [(19,1190617),(67,26308)]:
 scenario('241 06 C/actions',(z-tailtime('SV11',i)).total_seconds()/u,3150786-1190617,'last %d actions'%u,z,'readback, review, release')
assert row('SV11',69)=='2136'
z=json.loads(row('SV17',26).split('TOTAL_SUBSET ')[1].split(' sha256')[0])
assert z['exit']==0 and z['files']==384 and not z['bad'] and not z['files_that_differ']
assert all(z['expected'][k]==[v['rows'],v['landed']] for k,v in z['arms'].items())
print('118',z['read_seconds'],z['files'],z['bytes'])
ts=[nth('SV17',n) for n in range(31,43)]
for b in [4,8]:
 per=(st.mean((hi-lo).total_seconds() for hi,lo in zip(ts[-4:],ts[-4-b:-b])))/b
 scenario('118 subset/shards',per,288-123,'last four vs four %s completions earlier'%b,ts[-1],'seed totals and queue waits')
for n,b in [(39,1),(30,4)]:
 per=(float(row('SV18',42).split(':')[1])-float(row('SV18',n).split(':')[1]))/b
 used=float(row('SV18',73).split(':')[1])-float(row('SV18',42).split(':')[1])
 scenario('142 MTR07/epoch',per,41-9,'last %d, adjusted elapsed %.2fs'%(b,used),first('SV18',75)-span(seconds=used),'last packaging & check')
d243=d(json.loads(identify('SV16').read_bytes())['start'])-first('SV14',1)
rows={}
for i,s in enumerate(doc('SV14'),1):
 m=re.match(r'(\d+):.*? SHARD_CHECK (N[12])_(2026100[678])_s(\d\d)_[^ ]+ rc=0 CHECK_ZERO (.+)',s)
 if not m:continue
 _,p,se,q,v=m.groups()
 t=json.loads(v.split(', "negatives":',1)[0]+'}')
 assert not any(t[key] for key in ['identity_failed','values_failed','keys_failed']) and t['product']==p and str(t['seed'])==se
 b=rows.setdefault((p,se),{});assert int(q) not in b
 b[int(q)]=dict(rows=t['rows'],equal=t['bitwise_equal'],windows=t['windows'],**t['gate'])
res=[]
for (prod,seed),y in rows.items():
 assert set(y)==set(range(len(y)))
 a={k:(max if k.startswith('max') else sum)(r[k] for r in y.values()) for k in y[0]}
 if (prod,seed)==('N1','20261006'):
    official=json.loads(row('SV14',13).split('TOTAL_ZERO ')[1])
    assert not official['bad'] and official['exit']==0 and official['shards']==len(y)==48
    assert all(a[k]==official[k] for k in a.keys() & official.keys() if k!='failing_windows')
 if not res:res.append(('product','seed','shards',*a,'top_shards','matches_seed_receipt'))
 res.append((prod,seed,len(y),*a.values(),','.join(str(j) for j,r in y.items() if r['top_differs_rows']),len(y)==48))
if (R/'ZERO.tsv').exists():
 assert [l.split('\t') for l in doc('OB78')]==[list(map(str,a)) for a in res]
else:tab('ZERO.tsv',res)
for r in res:print(r)
for n,nxt,rem in [(20,21,95),(80,101,32)]:
 t=[float(re.search('minutes ([0-9.]+)',row('SV14',j))[1])*60 for j in range(n-5,n+1)]
 for b in [4,1]:
    scenario('243 '+('N1' if n==20 else 'N2')+'/shard',st.mean(t[-b:]),rem,'last %s durations + %s s clock offset'%(b,d243.total_seconds()),nth('SV14',nxt) + d243 if n==20 else first('SV14',nxt)+d243,'gaps, seed totals, verification')
tab('ETA.tsv',etas)
for r in etas[1:]:print(r[:5])
