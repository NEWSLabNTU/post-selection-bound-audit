from context5 import *
buf=[('product','shard','source_log_line','YS18_line','windows','actions','equal_counter','max30_mm','max60_mm','peak_scores','over_0.1mm','over_1mm','over_1mm_30','top_switch','failed_windows','keys_failed','identity_failures','values_failures')]
for n,line in enumerate(doc('YS18'),1):
 m=re.match(r'(\d+):.*? SHARD_CHECK (N[12])_20261006_s(\d\d)_[^ ]+ rc=0 CHECK_ZERO (.+)',line)
 if not m:continue
 l,p,i,v=m.groups()
 # Only the intact, named fields before negatives. No extrapolation to truncated fields.
 a=json.loads(v.split(', "negatives":',1)[0]+'}')
 assert a['seed']==20261006 and a['product']==p and a['run'].endswith(line.split(' SHARD_CHECK ')[1].split()[0])
 g=a['gate']
 buf.append((p,int(i),int(l),n,a['windows'],a['rows'],a['bitwise_equal'],g['max_m_first30']*1000,g['max_m']*1000,g['max_score'],g['over_1e4_rows'],g['over_1e3_rows'],g['over_1e3_rows_first30'],g['top_differs_rows'],g['failing_windows'],a['keys_failed'],len(a['identity_failed']),len(a['values_failed'])))
for name,N in [('N1',40),('N2',8)]:
 b=[r for r in buf if r[0]==name]
 assert [r[1] for r in b]==list(range(N))
 agg=[(max if j in (7,8,9) else sum)(r[j] for r in b) for j in range(4,len(buf[0]))]
 print(name,agg)
 buf.append((name,'partial','job_'+name+('_06' if name=='N2' else '')+'.log',str(b[0][3])+'-'+str(b[-1][3]),*agg))
a=json.loads(row('SS04',31).split(' CHECK_ZERO ')[1])
assert a['gate']==json.loads(row('SS04',32).split('_a1 ')[1]) and a['gate']==json.loads(row('YS18',75).split('_a1 ')[1])
tab('site/NDP_0236.tsv',buf)
