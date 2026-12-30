"""Only software and the administrative documents listed here. Never dereference a member."""
import ast,re
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
P=D.parents[3]/'post_checkpoint_executor'
T=D.parents[5]
W=P/'work'
K=T/'cl_mainline_coord_resume_20261226/takeover/aux_np_28k/HANDOFF_NDP_28K.md'
A=P/'REVIEW_WOMD_AB_R5.md'
B=W/'DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_PARTIAL_r2.md'
C=W/'DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_COMPLETE_r5.md'
G=W/'build_stream.py'
H=D.parent/'HANDOFF_NDP_P12_29N.md'
J=T/'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py'
F=D.parent/'reference_n.py'
def same(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y: raise ValueError(k)
def read(p):return p.read_text(encoding='utf-8-sig')
def claim(p,c,leaf):
    rows=[line.split(' | ') for line in read(p).splitlines() if line.startswith(c+' | sha | ')]
    same(c+' unique',len(rows),1)
    row=rows[0]
    same(c+' role',row[2].endswith(leaf) and bool(re.fullmatch('[a-f0-9]{64}',row[3])),True)
    return row[3]
def digest(p):return sha256(p.read_bytes()).hexdigest()
def verify():
    same('prior',digest(K)=='3e6518aeab82c72d78bbc7c5d23ede69f234134a68f10f2250de365ca5a568b5',True)
    same('local reference',digest(H)=='70a122f51cf79af64e27f4e28a25a269f7a2c58d186db0d33813393ceaf10096',True)
    for src,c,f in [(K,'C12',A),(K,'C13',P/'DISPATCH_WOMD_NATIVE_INPUTS_AND_SHARED_ACTIONS_r2.md'),(K,'C14',C),(A,'C01',C),(A,'C10',B),(B,'C31',G),(C,'C11',W/'registered_pool.py'),(H,'C223',J),(H,'C209',F)]:
        same(c+' '+f.name,digest(f)==claim(src,c,f.name),True)
def constant(p,k):
    v,=[ast.literal_eval(n.value) for n in ast.parse(read(p)).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id==k]
    return v
def hits(x,y,z):return x==y==z
def whole(txt):
    lines=txt.splitlines()
    ordered=[i for i,s in enumerate(lines,1) if any(tag in s for tag in ('del track.states[21:]','del scene.dynamic_map_states[21:]','scene.ClearField','native=scene.SerializeToString()','found[sid]=dict(', "put('windows.jsonl',"))]
    if ordered!=[46,47,48,58,63,67]:return False
    n,=[n for n in ast.walk(ast.parse(txt)) if isinstance(n,ast.Assign) and ast.unparse(n.targets[0])=='found[sid]']
    if not isinstance(n.value,ast.Call) or ast.unparse(n.value.func)!='dict' or n.value.args:return False
    keys=tuple(v.arg for v in n.value.keywords)
    return keys==tuple('window_id scenario_id sdc_id anchor roster outside payload payload_sha256 source_shard tracks map_features signal_steps pose actions'.split()) and all(s in txt for s in (
      'del scene.timestamps_seconds[21:]',"scene.ClearField('tracks_to_predict')","scene.ClearField('objects_of_interest')",
      "row['context']+row['outside']", 'anchor=20,roster=expected[:32],outside=expected[32:]',
      'pose=scene.tracks[scene.sdc_track_index].states[20]', 'pose=[pose.center_x,pose.center_y,pose.heading]',
      'actions=1+2*n+n*L','for sid in wanted','json.dumps(found[sid]'))
verify()
src=read(G)
same('whole projection',whole(src),True)
same('extra key',whole(src.replace('dict(window_id=sid,','dict(extra=1,window_id=sid,',1)),False)
same('wrong cutoff',whole(src.replace('track.states[21:]','track.states[22:]',1)),False)
same('same',hits('a','a','a'),True)
same('other',hits('a','b','a'),False)
x=claim(B,'C04',r'\source_delivery\windows.jsonl')
y=claim(A,'C05',r'\native\windows.jsonl')
p=constant(J,'INPUTS')
q=constant(F,'REFERENCE')['INPUTS']
same('independent input reference',p['roster']==q['roster'],True)
print('ADMIN ONLY issued=reviewed',x==y,'issued=requested',x==p['roster'],'reviewed=requested',y==p['roster'],'all',hits(x,y,q['roster']))
print('CACHE ONLY issued=requested',claim(B,'C28',r'\cache\WINDOWS.jsonl')==p['cache_sha'])
verify()
print('RESULT: PASS')
