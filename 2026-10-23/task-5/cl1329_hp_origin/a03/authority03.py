from pathlib import Path
import json,hashlib,zipfile,ast
D=Path(__file__).resolve().parent
A=D.parent/'a02'
T=A.parent.parent
J=T/'cl1329_keyan10'
H=lambda b:hashlib.sha256(b).hexdigest()
def put(name,v):
 if not isinstance(v,bytes):v=json.dumps(v,sort_keys=True,separators=(',',':')).encode()
 with (D/name).open('xb') as f:f.write(v)
 print(name,H(v))
 return H(v)
def check(p,h):
 assert H(p.read_bytes())==h
 return h
owner=check(J/'a03/OWNER.txt','44e0f4332cb846279ab2f1fbd63cfe89f9bbbf0f3def79365bfbf892c60cf3da')
ruling=check(J/'HP07_RECOVERY29_r2.md','8bd4ff08abfe401317041dfeaae37e09fd894fded067753b81a742c33e86241e')
failure=check(T/'cl131_post_seed2_tools/phase_b/ssh_log/9852_10.4.42.241/stdout.txt','15c0e421f59143e79c404468cd646ceea4c6b7dfa6f12e5b48176a09aaf2aaf4')
check(D/'prior_locks.json','b840a138537447a8aa9cb53590025ff4f03376e4ddcdd3592bc594d51431d3d9')
locks=json.loads((D/'prior_locks.json').read_bytes())
locks.update(status='CONDITIONAL_APPROVAL_NO_ORDER',approval=owner,terms=ruling)
assert locks['prior_receipts']['9852']==failure
check(D/'bindings.json','b4e64586da66f27edc3b7bc93713cfb764b83939348ebf27a935430c0eedb19b')
pins=json.loads((D/'bindings.json').read_bytes())
check(D/'bound24_r2.zip',pins['BUNDLE24'])
with zipfile.ZipFile(D/'bound24_r2.zip') as z:files=json.loads(z.read('cl1312_hp_origin/files.json'))
scope=dict(run='HP07-a03',successor_approval=owner,predecessor_failure=failure,successor_terms=ruling,
           prior_lock_chain=put('lock_chain03.json',locks),historical_observations='Same boot required. Original a01 and a02 locks remain. New independent order only. Maximum two H reads and one weight read per member across all three runs. Refresh live observations before commitment.')
def read(n):
 x=json.loads((A/n).read_bytes())
 x.update(scope)
 return x
common={}
for k,n in [('device','device29_r2.json'),('environment','environment29_r2.json'),('inputs','inputs_evidence29_r2.json')]:
 x=read(n)
 if k=='environment':
  x.update(program={path:files[path] for path in x['program']},empty_admin9841='a9a3e2e9d7e1729fa77b1138bd3eb593ba4bcd0f9af485eb2f0d85e155a5bd22',finding='Same pinned runtime and private propagation. a02 reached bound and first.fd but failed before cpu.closed, cause unresolved. No new live clearance inferred.')
 if k=='inputs':
  x.update(bound=pins['BUNDLE24'],plan=pins['PLAN'],objects=pins['OBJECTS'],scope='a01 no business read. a02 all 24104 H members CONSUME and OK, no CLOSED, no lease. No known source conflict. a03 one further H pass only. All three CPU checks required before weights.')
 common[k]=put(n,x)
offer=read('offer29.json')
offer.update(common_sha256=common)
offer['site_identity'].update(run=scope['run'],manifest=pins['MANIFEST'])
offer['holder_commitment']='Retain a01 and a02 locks and continuous exclusion through HP07-a03 Registry.close or authorized failure handback. No other incremental work, no replacement or automatic retry.'
offer['observed']['administrative_conflicts_only']={'historical_scope':'9833 only. Not evidence of current slot status.'}
holder=read('holder29.json')
holder.update(offer=put('offer29.json',offer),common=common,commitment=offer['holder_commitment'],scope='HP07 original holder only. No inherited order, no self-assigned lease. Actual project commitments belong to original scheduling parent.')
hp=put('holder29.json',holder)
for n in ('origin29.py','inputs29.py'):
 raw=(A/n).read_bytes().replace(b'HP07-a02',b'HP07-a03').replace(H((A/'holder29.json').read_bytes()).encode(),hp.encode())
 ast.parse(raw,feature_version=(3,10))
 put(n,raw)
