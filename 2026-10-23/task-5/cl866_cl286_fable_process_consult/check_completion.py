"""Check consultation completion, generation arithmetic and source serialization; offline only."""
from pathlib import Path
import ast,hashlib,json
T=Path(__file__).resolve().parent.parent;O=Path(__file__).resolve().parent
checks=[];sources={};excerpts={}
def read(rel):
    p=T/rel;b=p.read_bytes();sources[rel]=hashlib.sha256(b).hexdigest();return b.decode('utf-8-sig')
def check(label,observed,expected):checks.append(dict(label=label,observed=observed,expected=expected,match=observed==expected))
response=json.loads(read('cl866_cl286_fable_process_consult/api_03_completion/RESPONSE.raw.json'))
check('model',response['model'],'claude-fable-5-2');check('finished',response['stop_reason'],'end_turn')
tree=ast.parse(read('cl286_noise_controls_execution/c849/s8_f4_01/f4_check.py'))
expected=ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='EXPECTED' for t in n.targets)))
generations={k:len(v)+(k!='F4old') for k,v in expected.items()}
check('all F4a-old generations',sum(generations.values()),13)
check('remaining after F4a generation1',sum(generations.values())-1,12)
source=read('cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04/cl286_truth.py');tree=ast.parse(source)
selected=['document_bytes','atomic_record','validate_ack','run_identity']
ns={'json':json}
node=next(n for n in tree.body if getattr(n,'name',None)=='document_bytes');exec(compile(ast.Module(body=[node],type_ignores=[]),'<pure document_bytes>','exec'),ns)
w=read('cl286_noise_controls_execution/c849F4aS8/records/witness_g1.stdout.txt');row=json.loads(next(l[len('F4_WITNESS '):] for l in w.splitlines() if l.startswith('F4_WITNESS ')))
for role in row['spawns']:
    for digest_key,doc_key in [('actual','payload'),('envelope','envelope_record'),('ack','ack_record'),('acknowledged','acknowledged_record')]:
        check(role+' '+digest_key+' native serialization',hashlib.sha256(ns['document_bytes'](row['roles'][role][doc_key])).hexdigest(),row['roles'][role][digest_key])
for n in tree.body:
    if getattr(n,'name',None) in selected:excerpts[n.name]=dict(path='cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04/cl286_truth.py',lines=[n.lineno,n.end_lineno],text='\n'.join(source.splitlines()[n.lineno-1:n.end_lineno]))
for path,terms in [
 ('cl286_noise_controls_execution/c849/s7_f4_01/payload/p14_common.py',['if starting and','outside approved time window']),
 ('cl286_noise_controls_execution/c849/s7_f4_01/payload/p14_runtime.py',["launching=",'approval(starting=launching)']),
 ('cl286_noise_controls_execution/c849/s7_f4_01/payload/f4_witness.py',['row={k:','acknowledged_record']),
 ('cl286_noise_controls_execution/c849/s8_f4_01/f4_check.py',['len(sessions)==len(stages)','previous=None','CT.main(args']),
 ('cl286_noise_controls_execution/c849/s8_f4_01/native_driver.py',['rec.mkdir()','def save','def validate_time']),
 ('cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04/cl286_controller.py',['def bounded_evidence','controller_sessions','evidence.mkdir'])]:
    text=read(path);excerpts[path]=[dict(line=i,text=l) for i,l in enumerate(text.splitlines(),1) if any(t in l for t in terms)]
scope=json.loads(read('cl286_noise_controls_execution/c849/s7_f4_01/scope_audit/presend_01/tables.json'))
origin=[]
def walk(v):
    if isinstance(v,dict):
        for x in v.values():walk(x)
    elif isinstance(v,list):
        for x in v:walk(x)
    elif isinstance(v,str) and ('expires_at_utc' in v or 'timedelta(hours=8)' in v):
        origin.append(v)
walk(scope)
out=dict(checks=checks,total=len(checks),matched=sum(x['match'] for x in checks),generation_counts=generations,notes='Remaining count excludes F4old denied continuation attempt and separate F4main witness. No future runtime bound is established.',sources=sources,source_excerpts=excerpts,window_origin_scope_matches=origin)
with (O/'records/COMPLETION_CHECKS.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2)
print(json.dumps(dict(total=out['total'],matched=out['matched'],generation_counts=generations,window_origin_matches=len(origin))))
raise SystemExit(0 if out['total']==out['matched'] else 1)
