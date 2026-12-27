from c11 import *
from datetime import datetime
verify()
run='WF-T-CL1307-a01'
s=j(wf/(run+'.STARTED.json'))
assert (s['run'],s['submit_count'],s['outer_pid'],s['pid'])==(run,1,989273,989278)
assert sorted(x.name for x in wf.glob('collection*.HOLD'))==['collection.HOLD','collection_after_3143.HOLD']
for i,n in [(13,3142),(14,3203)]:
 r=j(p(i))
 assert r['action']=='PC_RECEIVER_ONLY' and r['run']==run and r['production_submissions_added']==r['matching_processes_before']==0
 assert not r['prior_process_present'] and r['previous_ssh_timeout']==n and r['prior_live_observation']==n+1
 for path,d in r['sha256_relative_to_T5'].items():assert h(T/path)==d,path
 assert int(t(wf/r['new_pid_file']))==r['pc_collector_pid']
logs=p(11).parents[1]
q=h(wf/'collect.sh')
ok=[]
for a in sorted(logs.glob('3???_10.2.15.142')):
 n=int(a.name[:4])
 if not 3051<=n<=3228:continue
 m=j(a/'meta.json')
 if m['request_sha256']!=q:continue
 assert m['host']=='10.2.15.142' and n==m['n']
 assert (a/'request.txt').read_text('utf8').encode()==(wf/'collect.sh').read_bytes()
 for k in ('stdout','stderr'):assert h(a/(k+'.txt'))==m[k+'_sha256'],(n,k)
 rec=wf/f'receipt_{n}.json'
 if n in (3142,3203):
  assert not rec.exists() and m['rc']==255 and not t(a/'stdout.txt') and 'tim' in t(a/'stderr.txt').lower()
  continue
 assert m['rc']==0 and rec.read_bytes()==(a/'meta.json').read_bytes()
 l=t(a/'stdout.txt').splitlines()
 assert l[1].split()[0]==s['intent_sha256'] and (l[2]=='989273 dead=0 rc=' if n<3228 else l[2]=='989273 dead=1 rc=0')
 if n in [3143,3204]:assert any('989278' in x for x in l)
 ok.append(n)
assert len(ok)==len(list(wf.glob('receipt_*.json'))) and ok[-1]==3228 and {3143,3204}<=set(ok)
# Replace only the legacy unconditional absence predicate with the verified exact two-interruption history.
src=t(p(15));predicate="    need(not (local/'collection.HOLD').exists())"
assert src.count(predicate)==1
space={'__name__':'validated_resume'}
exec(compile(src.replace(predicate,"    need(local == wf and verified is True)"),str(p(15)),'exec'),dictspace:=dict(space,wf=wf,verified=True))
z=dictspace['run'](wf,p(23))
assert z['counts']['included']==36854
dur=(datetime.fromisoformat(z['exit'].split()[-1])-datetime.fromisoformat(s['start'])).total_seconds()
for x,d in claims(p(16)).values():assert h(x)==d
assert h(p(19)) in t(claims(p(16))['C008'][0])
print('receipt_count',len(ok),'observed',ok[0],ok[-1], 'timeouts',3142,3203,'sole parent/child',s['outer_pid'],s['pid'])
print('run',run,'seconds',dur,'roots',100,z['counts'])
print('PASS',z['exit'],z['outer'],z['public'],z['administrative'],'no reopening')
