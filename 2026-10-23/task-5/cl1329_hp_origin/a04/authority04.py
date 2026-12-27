from pathlib import Path
import json,hashlib,zipfile,ast
D=Path(__file__).resolve().parent
A=D.parent/'a03'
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
owner=check(J/'a04/OWNER.txt','991d8671a299e1e1d0a03f401bf7e345974ff99fd41930f84a95004d946d8ada')
priority=check(J/'a04/PRIORITY.txt','e3bb6ddf80112d2e70c24d79c10854616808652fa5e2a5ea7943845faff2aaef')
ruling=check(J/'HP07_A03_DIAGNOSIS29_r4.md','05b5461ea03e77c19e94e57bfa2b7239bd95e9930611972792b6fd3f5b2408b6')
z=T/'cl131_post_seed2_tools/phase_b/ssh_log'
count=z/'9861_10.4.42.241/stdout.txt'
failure=check(count,'d0398d02d12951516e60a25f0c583ea8608729d283b5cbfb89c6ed885a987abe')
x=json.loads(count.read_bytes())
assert x['complete_pairs'] and x['invalid']==0 and x['counts']==dict(START=1,CONSUME=24104,OK=24104,STOP=0,CLOSED=0)
back=z/'9862_10.4.42.241/stdout.txt'
hb=check(back,'27bfd9ec36871867331cd8f060bc64a4d9b0bcd718802da18d053769ea4585cc')
_,order,slot,p,a=back.read_text().splitlines()[1].split()
assert order==slot and 'home_lock_count 0' in back.read_text()
previous=check(A/'lock_chain03.json','a085199da438f78553417e5d9bc4af5a0aadb891a2cf0d08e63fcbee35cae8fa')
locks=json.loads((A/'lock_chain03.json').read_bytes())
assert locks['prior']['HP07-a02']['counts']==x['counts']
locks['prior']['HP07-a03']=dict(P=p,PA=a,slot=slot,receipt=hb,failure=failure,approval=locks['approval'],terms=locks['terms'],**{k:x[k] for k in ('journal_sha','head_sha','tail_sha','counts','plan')})
locks['prior_receipts'].update({'9861':failure,'9862':hb})
locks.update(run='HP07-a04',order=None,previous=previous,approval=owner,terms=ruling,priority=priority,status='CONDITIONAL_APPROVAL_NO_ORDER',limits=dict(H_already_each=2,H_this_run_each=1,H_total_each=3,weights_already_each=0,weights_total_each=1))
check(D/'bindings.json','0327a96a6a67e79e336a54c8833dd39ba43b9d6bb98babf97514459aa5a282c6')
pins=json.loads((D/'bindings.json').read_bytes())
check(D/'bound24_r2.zip',pins['BUNDLE24'])
with zipfile.ZipFile(D/'bound24_r2.zip') as z:files=json.loads(z.read('cl1312_hp_origin/files.json'))
scope=dict(run='HP07-a04',successor_approval=owner,predecessor_failure=failure,successor_terms=ruling,
           prior_lock_chain=put('lock_chain04.json',locks),historical_observations='Same boot required. Original a01, a02 and a03 locks remain. New independent order only. Maximum three H reads and one weight read per member across all four runs. Refresh live observations before commitment.')
def read(n):
 x=json.loads((A/n).read_bytes())
 x.update(scope)
 return x
common={}
for k,n in [('device','device29_r2.json'),('environment','environment29_r2.json'),('inputs','inputs_evidence29_r2.json')]:
 x=read(n)
 if k=='environment':
  x.update(program={path:files[path] for path in x['program']},empty_admin9841='a9a3e2e9d7e1729fa77b1138bd3eb593ba4bcd0f9af485eb2f0d85e155a5bd22',finding='Same pinned runtime and private propagation. a03 child1 and child2 failed the historical anchor check. Scoped child regression only, pinned OpenBLAS 4 then 1. No new live clearance inferred.')
 if k=='inputs':
  x.update(bound=pins['BUNDLE24'],plan=pins['PLAN'],objects=pins['OBJECTS'],scope='a01 no business read. a02 and a03 each all 24104 H members CONSUME and OK, no CLOSED, no lease. Historical anchor mismatch unresolved on actual inputs. a04 one further H pass only. All three CPU checks required before weights.')
 common[k]=put(n,x)
offer=read('offer29.json')
offer.update(common_sha256=common)
offer['site_identity'].update(run=scope['run'],manifest=pins['MANIFEST'])
offer['holder_commitment']='Retain a01, a02 and a03 locks. No preemption. On accepted allocation maintain exclusion through HP07-a04 Registry.close or authorized failure handback. No other incremental work, no replacement or automatic retry.'
offer['observed']['administrative_conflicts_only']={'historical_scope':'9833 only. Not evidence of current slot status.'}
holder=read('holder29.json')
holder.update(offer=put('offer29.json',offer),common=common,commitment=offer['holder_commitment'],scope='HP07 original holder only. No inherited order, no self-assigned lease. Actual project commitments belong to original scheduling parent.')
hp=put('holder29.json',holder)
for n in ('origin29.py','inputs29.py'):
 raw=(A/n).read_bytes().replace(b'HP07-a03',b'HP07-a04').replace(H((A/'holder29.json').read_bytes()).encode(),hp.encode())
 ast.parse(raw,feature_version=(3,10))
 put(n,raw)
