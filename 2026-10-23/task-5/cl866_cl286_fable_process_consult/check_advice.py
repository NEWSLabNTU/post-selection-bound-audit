"""Independent offline reasoning checks, not S9 acceptance or remote authorization.
Executes only extracted pure controller functions and the saved pure predicate.
One in-memory diagnostic variant narrows durable identity keys to producer schema.
No candidate mutation, network, guard installation or process creation.
"""
from pathlib import Path
import ast,copy,datetime,hashlib,json,re,types
T=Path(__file__).resolve().parent.parent;O=Path(__file__).resolve().parent
rows=[];sources={}
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
    p=Path(p);p=p if p.is_absolute() else T/p
    b=p.read_bytes();sources[str(p)]=sha(b);return b
def record(name,observed,expected):
    rows.append(dict(name=name,observed=observed,expected=expected,match=observed==expected))
def capture(fn):
    try:fn();return 'accepted'
    except Exception as e:return type(e).__name__+': '+str(e)
manifest=json.loads(read('cl866_cl286_fable_process_consult/SOURCE_MANIFEST.json'))
for item in manifest:record('source '+item['id'],sha(read(item['path'])),item['sha256'])
record('private prior unchanged',sha(read('cl866s_cl286_process_prior/PRIOR.md')),'03bca66ad19b9bd1ab337e8b3d75018d3210b06de06a96415e980f849401cced')
raw=json.loads(read('cl866_cl286_fable_process_consult/api_01/RESPONSE.raw.json'))
record('first returned model',raw['model'],'claude-fable-5-2')
record('first truncation',raw['stop_reason'],'max_tokens')
ctpath='cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04/cl286_controller.py'
cttree=ast.parse(read(ctpath));names={'last_number','receipt_entry','existing_receipt','receipt_text'}
ns={'re':re,'hashlib':hashlib,'json':json}
exec(compile(ast.Module(body=[n for n in cttree.body if getattr(n,'name',None) in names],type_ignores=[]),ctpath,'exec'),ns)
CT=types.SimpleNamespace(**{k:ns[k] for k in names})
record('numbered list rejected',capture(lambda:CT.last_number(b'1. first\n2. second\n')),'ValueError: access log has no numbered entries')
base=read('cl286_noise_controls_execution/c849/s8_f4_01/SYNTHETIC_BASELINE.md')
log=read('cl286_noise_controls_execution/c849F4aS8/records/synthetic_log_g1.md')
initial=json.loads(read('cl286_noise_controls_execution/c849F4aS8/records/initial_copy.json'))
record('original baseline digest',sha(base),initial['sha256'])
record('original baseline number',CT.last_number(base),initial['number'])
record('saved log extension',CT.last_number(log)-initial['number'],2)
w=read('cl286_noise_controls_execution/c849F4aS8/records/witness_g1.stdout.txt').decode()
row=json.loads(next(x.removeprefix('F4_WITNESS ') for x in w.splitlines() if x.startswith('F4_WITNESS ')))
info=json.loads(read('cl286_noise_controls_execution/c849F4aS8/PREPARED.json'))
predpath='cl286_noise_controls_execution/c849/s8_f4_01/f4_predicates.py'
pred=read(predpath).decode();old={};exec(compile(pred,predpath,'exec'),old)
args=(CT,'F4a',row,None,'capacity_refused',2,1,log,initial['number'],info)
record('old complete predicate known failure',capture(lambda:old['check'](*args)),"KeyError: 'run_id'")
before="all(dur[k]==t[k] for k in ID)";after="all(dur[k]==t[k] for k in ('freeze_sha256','bindings_sha256'))"
record('diagnostic expression uniqueness',pred.count(before),1)
fixed={};exec(compile(pred.replace(before,after),'<in-memory diagnostic predicate>','exec'),fixed)
record('diagnostic complete saved g1 predicate',capture(lambda:fixed['check'](*args)),'accepted')
inherited=fixed['controls'](*args);record('inherited g1 controls',len(inherited),3)
changes=[('durable freeze','acknowledged_record','freeze_sha256','bad','acknowledgement identity'),('durable bindings','acknowledged_record','bindings_sha256','bad','acknowledgement identity'),('durable role','acknowledged_record','role','A9','acknowledgement identity'),('durable acknowledgement','acknowledged_record','acknowledgement',{},'desktop and durable acknowledgement'),('envelope run','envelope_record','run_id','bad','envelope identity'),('envelope mode','envelope_record','mode','bad','envelope identity'),('response run','ack_record','run_id','bad','response binding'),('response mode','ack_record','mode','bad','response binding'),('payload hash','envelope_record','payload_sha256','bad','original payload binding')]
for label,doc,key,value,reason in changes:
    changed=copy.deepcopy(row);changed['roles']['A1'][doc][key]=value
    record('negative '+label,capture(lambda:fixed['check'](CT,'F4a',changed,None,'capacity_refused',2,1,log,initial['number'],info)),'ValueError: '+reason)
changed=copy.deepcopy(row);changed['roles']['A1']['acknowledged']='0'*64
record('negative record digest',capture(lambda:fixed['check'](CT,'F4a',changed,None,'capacity_refused',2,1,log,initial['number'],info)),'ValueError: data hashes')
record('negative wrong original baseline',capture(lambda:fixed['check'](CT,'F4a',row,None,'capacity_refused',2,1,log,CT.last_number(log),info)),'ValueError: desktop log prefix')
state=dict(terminal=row['terminal'],spawns=row['spawns'],durable_keys=sorted(row['roles']['A1']['acknowledged_record']),first_saved_exit=row['exit_checks'],initial=initial,post_log_number=CT.last_number(log))
authority=json.loads(read('cl286_noise_controls_execution/c849/s7_f4_01/APPROVAL.json'))
start=datetime.datetime.fromisoformat(authority['not_before_utc']);end=datetime.datetime.fromisoformat(authority['expires_at_utc'])
record('window minutes',(end-start).total_seconds()/60,480)
elapsed=(datetime.datetime(2026,12,1,23,19)-datetime.datetime(2026,12,1,20,53)).total_seconds()/60
record('report-to-dispatch wallclock minutes',elapsed,146)
calls=json.loads(read('cl286_noise_controls_execution/c849F4aS8/records/native_calls.json'))
launch=next(x['at'] for x in calls if x['label']=='launch');terminal=datetime.datetime.fromisoformat(row['terminal']['ended']).timestamp()
durations=dict(launch_call_to_terminal_seconds=terminal-launch,warning='First two-role generation, excludes later cases, not a runtime upper bound',report_to_dispatch_fraction_of_window=elapsed/480)
extra=['cl286_noise_controls_execution/c849/s7_f4_01/payload/p14_common.py','cl286_noise_controls_execution/c849/s7_f4_01/payload/p14_runtime.py','cl849_cl286_revision12_capacity_resume/DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md']
for p in extra:read(p)
out=dict(purpose=__doc__,checks=rows,total=len(rows),matched=sum(r['match'] for r in rows),inherited_controls=inherited,saved_state=state,durations=durations,expiry_taipei=end.astimezone(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),sources=sources)
dest=O/'records';dest.mkdir(exist_ok=True)
with (dest/'ADVICE_CHECKS.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=2));raise SystemExit(0 if all(x['match'] for x in rows) else 1)
