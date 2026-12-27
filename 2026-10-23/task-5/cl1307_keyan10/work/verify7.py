from context7 import *
import json,ast
z=readtsv(identify('ZB00'));records=readtsv(identify('ZB09'))
t=[('member','actual_old_sha','candidate_sha','origin','scope')]
assert len(z)==43
for x in z:
 path=x['component'];old=Path(x['source']);assert sha(old)==x['old_sha256']
 observed=[r for r in records if r['path'].endswith('/code/'+path)]
 assert {r['seed']for r in observed}=={'20261006','20261007','20261008'}
 assert all(v['observed_sha256']==v['pinned_sha256']==sha(old)for v in observed)
 p=npb/'b'/path
 if not p.exists():p=old
 assert sha(p)==x['draft_sha256']
 t.append((path,sha(old),sha(p),str(p),x['status']))
assert len([v for v in t[1:]if v[1]!=v[2]])==3
assert sha(identify('ZB02')) in '\n'.join(doc('OB72'))
assert sha(identify('ZB08')) not in '\n'.join(doc('OB72'))
assert 'UNBOUND' in row('OB72',17)
tab('nuplan/RECHECK.tsv',t)
a=json.loads(identify('ZW21').read_bytes())
assert sha(identify('ZW21'))=='463e3ba79620dfe20f9e2ab27cb0b92d1a0f7afaf5bf4dbc7554ae225854af1a'
assert a['submit_count']==1 and a['pid']==989278 and a['visible'] in row('ZW10',16)
assert str(a['pid']) in row('ZV01',11) and a['gpu_uuid'] in row('ZV01',11)
assert all(sha(Path(p))==v for p,v in a['evidence'].items())
assert sha(identify('ZH13')) in '\n'.join(doc('ZH08'))
hp=readtsv(identify('ZH11'))
assert len(hp)==50 and len(doc('ZH12'))==19
for q in hp:assert sha(T/q['local'])==q['sha256']==json.loads(identify('ZH13').read_bytes())[q['member']]
assert sum(int(x['members'])for x in readtsv(identify('ZH12')) if x['phase']=='H')==24104
assert all(x['state']=='NOT_SPENT'for x in readtsv(identify('ZH12')))
for k in ['DD01','DD09']:assert sha(identify(k)) in '\n'.join(doc('OB87'))
assert sha(identify('DD10')) in '\n'.join(doc('ZM22'))
out('CHECKS.txt','\n'.join(['WF-T STARTED: 17 evidence pins and GPU process joined to same UUID; no terminal inferred.',
 'HP: reviewed manifest, 50 source bytes, 18 NOT_SPENT including 24104 H members and three single model opens.',
 'WF241: historical actual 3 x 43 vs candidate; changed 3. Prior arguments rejected. No authority.',
 'Dense: actual DD01 DD09 DD10 source pins checked; site unproven.'])+'\n')
