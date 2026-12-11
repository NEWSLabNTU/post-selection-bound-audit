"""Check exact prepared metadata and bind the already prepared execution."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent;P=D/'records/prepared_01'
def read(p):return json.loads(p.read_bytes())
def sha(p):return sha256(p.read_bytes()).hexdigest()
assert sha(P/'BINDING.json')=='8e6770ca1291c46091c3b886ade9093937628a258345b64c22d3e45a43501e7d','prepared binding differs'
b=read(P/'BINDING.json')
for name,row in b['ordered'].items():assert sha(P/name)==row['sha256'],name
assert sha(P/'POSITIVE_SELECTION.json')==b['positive_selection']['sha256'],'positive record differs'
A=read(P/'A_INPUTS.json');B=read(P/'B_INPUTS.json');Ab=read(P/'A_BATCHES.json');Bb=read(P/'B_BATCHES.json')
assert len(A)==959 and len(B)==3100 and len(Ab)==8 and len(Bb)==100,'support differs'
assert [len(x) for x in Ab]==[128]*7+[63] and all(len(x)==31 for x in Bb),'packing differs'
assert [x['rng_index'] for x in A]==list(range(959)) and [x['rng_index'] for x in B]==list(range(100000,103100)),'RNG ordinals differ'
assert [x['window_id'] for x in A]==sorted(x['window_id'] for x in A),'A order differs'
pos=read(P/'POSITIVE_SELECTION.json')['selection'];x=A[pos['arm_ordinal']]
assert (pos['window_id'],pos['object_id'])==(x['window_id'],x['slot_ids'][pos['slot']]),'positive identity differs'
assert pos['slot']>0 and pos['slot'] not in x['fully_invalid_slots'],'positive is invalid'
cfg=read(D/'PREPARE_REQUEST.json');cfg.update(preparation_config_sha256=sha(D/'PREPARE_REQUEST.json'),prepared_binding_sha256=sha(P/'BINDING.json'))
with (D/'EXECUTION_REQUEST.json').open('x',encoding='utf-8') as f:json.dump(cfg,f,sort_keys=True,indent=2,ensure_ascii=False);f.write('\n')
result=dict(expected_counts=[959,3100],observed_counts=[len(A),len(B)],A_batches=[len(x) for x in Ab],B_batches=len(Bb),positive=pos,
    execution_request_sha256=sha(D/'EXECUTION_REQUEST.json'),binding_sha256=sha(P/'BINDING.json'),result='PASS')
with (D/'records/PREPARED_VERIFICATION.json').open('x',encoding='utf-8') as f:json.dump(result,f,sort_keys=True,indent=2);f.write('\n')
print(json.dumps(result,sort_keys=True))
