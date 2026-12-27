from pathlib import Path
import ast,io,json,zipfile,hashlib
D=Path(__file__).resolve().parent
O=D/'a02'
J=D.parent/'cl1329_keyan10'
H=lambda b:hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def save(n,b):
 with (O/n).open('xb') as f:f.write(b)
 print(n,H(b))
 return H(b)
def src(n):return (D/n).read_bytes().replace(b'HP07-a01',b'HP07-a02')
def load(n):return json.loads(src(n))
owner=H((J/'a02/OWNER.txt').read_bytes())
assert owner=='9f5e73d2ebd198fa44fd2928f441e83c505556c04e8905869730ae65604497a3'
assert H((J/'HP07_LOCK29_r2.md').read_bytes())=='3b3e9ef18872d5a1a6007800f0e6ec310ba06e0998d675428cbaa7359a5297ab'
b=json.loads((O/'bindings.json').read_bytes())
assert b['BUNDLE24']==H((O/'bound24_r2.zip').read_bytes())
with zipfile.ZipFile(O/'bound24_r2.zip') as z: files=json.loads(z.read('cl1312_hp_origin/files.json'))
facts=dict(successor_approval=owner,predecessor_failure='b8db54d437ef4e79db9d78c86e878a411e8bb19313313b2cd6f901b5f76e9ed8',historical_observations='Same boot required. a01 remains locked. Recheck live conditions for a02. Combined business access <=1 per member.')
common={}
for k,n in [('device','device29_r2.json'),('environment','environment29_r2.json'),('inputs','inputs_evidence29_r2.json')]:
 x=load(n)
 x.update(facts)
 if k=='environment':
  x.update(program={path:files[path] for path in x['program']},private_prefix_sha256='9f41a192393e7a05b843ae51bd187a76e09482392d37275d796f8881db97dde6',empty_admin9839='637075809ad6db431edacee82e1a9e5af306bc65b6ae382012305e6c147cd188',finding='Original three binary pins retained. Private propagation validated with empty fixtures. Keep original guest and supervisor checks. No assertion of live device access or full isolation from this record.')
 if k=='inputs':
  x.update(bound=b['BUNDLE24'],plan=b['PLAN'],objects=b['OBJECTS'],scope='Known reported source conflicts in original custody only. Possible prior resolution and read-only mount. No prior business read or weight opening. Original byte checks mandatory.')
 common[k]=save(n,wire(x))
offer=load('offer29.json')
offer.update(facts,common_sha256=common)
offer['site_identity'].update(manifest=b['MANIFEST'])
offer['observed']['administrative_conflicts_only']={'historical_scope':'9833 predecessor only, not a live check'}
offer['holder_commitment']='Continuous exclusion from HP07-a01 lock through HP07-a02 Registry.close or authorized failure handback. No other incremental reservations from this holder. No competing issue, replacement or retry.'
h=load('holder29.json')
h.update(facts,offer=save('offer29.json',wire(offer)),common=common,commitment=offer['holder_commitment'])
held=save('holder29.json',wire(h))
for n in ['origin29.py','inputs29.py']:
 raw=src(n).replace(H((D/'holder29.json').read_bytes()).encode(),held.encode())
 ast.parse(raw,feature_version=(3,10))
 save(n,raw)
