"""Read-only S9 delivery audit and exact offline-check replay with output interception.
This does not authorize or invoke a candidate, controller, SSH, or future entry.
"""
from pathlib import Path
import ast,contextlib,datetime,hashlib,io,json,os,re,runpy,stat,sys
sys.dont_write_bytecode=True
T=Path(__file__).resolve().parent.parent;O=Path(__file__).resolve().parent
S=T/'cl286_noise_controls_execution/c849/s9_ack_contract_01'
checks=[];sources={};buffers={}
def sha(p):
    v=hashlib.sha256(p.read_bytes()).hexdigest();sources[str(p)]=v;return v
def obj(p):return json.loads(p.read_bytes())
def check(label,got,want):checks.append(dict(label=label,observed=got,expected=want,match=got==want))
report=S/'REPORT_CL849_S9_OFFLINE_ACK_CONTRACT_r2.md'
check('delivered report digest',sha(report),'873cef502019642323405a319ce6127e26ca36626d7f93899943449f85562523')
for report_name in ['REPORT_CL849_S9_OFFLINE_ACK_CONTRACT_r2','REPORT_CL849_S8_GUARD_PASS_F4_ACK_STOP_r3']:
    receipt=S/('CLAIMS_'+report_name+'.txt');text=receipt.read_text(encoding='utf-8');sha(receipt)
    check(report_name+' receipt',text.rstrip().endswith('RESULT: PASS') and sha(S/(report_name+'.md')) in text,True)
for item in obj(S/'DELIVERY_SHA256SUMS.json'):
    check('delivery member '+item['path'],sha(S/item['path']),item['sha256'])
pins=obj(S/'ACCEPTANCE_PINS.json');check('source/plan pins count',len(pins),17)
for name,value in pins.items():check('acceptance pin '+name,sha(S/name),value)
for name,value in obj(S/'LOCAL_CONTINUATION_S9.json')['local_pins'].items():check('future local pin '+name,sha(S/name),value)
close=obj(S/'records/CLOSEOUT.json');check('closeout result',close['preservation_ok'],True);check('closeout rows',len(close['checks']),62)
before=obj(S/'records/STEP0.json');check('step0 result',before['passed'],True);check('step0 rows',len(before['checks']),61)
inventory_node=next(n for n in ast.parse((S/'step0.py').read_bytes()).body if getattr(n,'name',None)=='inventory')
ns=dict(stat=stat,sha=sha);exec(compile(ast.Module(body=[inventory_node],type_ignores=[]),'<inventory only>','exec'),ns)
for name,want in before['snapshots'].items():
    root=S.parent/name if name.startswith('s') else S.parents[1]/name
    check('preserved tree '+name,ns['inventory'](root),want)
for r in before['candidate_members']:check('candidate member '+r['path'],sha(Path(r['path'])),r['expected'])
original_open=Path.open
class KeepBuffer(io.StringIO):
    def close(self):pass
targets={S/'records/ACK_CONTRACT_RESULT.json',S/'records/CONTINUATION_CONTROLS.json'}
def intercepted(self,mode='r',*args,**kwargs):
    if self in targets and mode=='x':
        assert self not in buffers;buffers[self]=KeepBuffer();return buffers[self]
    if any(x in mode for x in 'wax+'):raise RuntimeError('unapproved audit write: '+str(self))
    return original_open(self,mode,*args,**kwargs)
def guard(event,args):
    if event.startswith('socket.') or event in ('subprocess.Popen','os.system','os.posix_spawn','os.fork','os.exec'):
        raise PermissionError('review offline only')
sys.addaudithook(guard)
sys.path.insert(0,str(S));stdout=io.StringIO()
try:
    Path.open=intercepted
    with contextlib.redirect_stdout(stdout):
        for script in ('run_saved_ack_contract.py','continuation_controls.py'):
            runpy.run_path(str(S/script),run_name='__main__')
finally:Path.open=original_open
replayed={p.name:json.loads(b.getvalue()) for p,b in buffers.items()}
for name,value in replayed.items():check('exact offline replay '+name,value,obj(S/'records'/name))
ack=replayed['ACK_CONTRACT_RESULT.json'];ctrl=replayed['CONTINUATION_CONTROLS.json']
check('ACK outcomes',len(ack['results']),37)
check('18 intended negatives',sum(str(r['expected']).startswith('ValueError:') or r['property'].startswith('inherited ') for r in ack['results']),18)
check('entry controls',len(ctrl['checks']),17)
check('7 entry refusals',sum(r['disposition']=='rejected' for r in ctrl['checks']),7)
probe=ast.parse((S/'fresh_probe.py').read_bytes())
literal=ast.literal_eval(next(n.value for n in probe.body if isinstance(n,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='EXPECTED_PREPARED' for x in n.targets)))
expected=obj(S.parent/'s8_f4_01/PREPARED_EXPECTED.json');check('embedded prepared identities',literal,expected)
scopes={};significant=[]
for branch in ('hq','remote','matrix','tables'):
    scope=obj(S/'scope_records/final_01'/(branch+'.json'));calls=scope['tool_calls'];scopes[branch]=len(calls)
    for key,call in calls.items():
        s=json.dumps(call,ensure_ascii=False)
        if re.search(r'ACCEPTANCE_PINS|acceptance_runner.py|commit_gate|unmatched|ssh.exe|continuation_entry.py',s):significant.append(dict(branch=branch,id=key,call=call))
check('recorded scope calls',sum(scopes.values()),121)
# Positive future authority path, without creating an executable authorization file.
import driver_contract as dc
orig_sha,orig_obj=dc.sha,dc.obj
fake=S/'NOT_CREATED_DIAGNOSTIC_AUTHORITY.json'
f=dict(approved=True,action='CL849_F4A_G2_THEN_REMAINING',s9_sha256=dc.AUTH,local_sha256=sha(S/'LOCAL_CONTINUATION_S9.json'),ack_result_sha256=sha(S/'records/ACK_CONTRACT_RESULT.json'),entry_controls_sha256=sha(S/'records/CONTINUATION_CONTROLS.json'),remote_approval_sha256=dc.REMOTE_SHA,not_before_utc='2026-12-01T12:42:11+00:00',expires_at_utc='2026-12-01T20:42:11+00:00')
class FakeAuthority:
    def is_file(self):return True
dc.sha=lambda p:'f'*64 if isinstance(p,FakeAuthority) else orig_sha(p)
dc.obj=lambda p:f if isinstance(p,FakeAuthority) else orig_obj(p)
try:
    got=dc.authority(FakeAuthority(),'f'*64,S/'LOCAL_CONTINUATION_S9.json',datetime.datetime.fromisoformat('2026-12-01T16:00:00+00:00'))
    check('full authority logic with in-memory authorized fixture',got,orig_obj(dc.S7/'APPROVAL.json'))
finally:dc.sha,dc.obj=orig_sha,orig_obj
out=dict(purpose=__doc__,checks=checks,total=len(checks),matched=sum(r['match'] for r in checks),replayed=replayed,scope_counts=scopes,significant_scope_calls=significant,sources=sources,scope_limits='Call snapshots cover designated branches through reported cutoff; not an OS audit. No live server observation. No real future authorization created.')
with (O/'records/S9_AUDIT.json').open('x',encoding='utf8') as file:json.dump(out,file,ensure_ascii=False,indent=2)
with (O/'records/S9_REPLAY.stdout.txt').open('x',encoding='utf8') as file:file.write(stdout.getvalue())
print(json.dumps(dict(total=out['total'],matched=out['matched'],scope_counts=scopes,failures=[r['label'] for r in checks if not r['match']])))
raise SystemExit(0 if out['total']==out['matched'] else 1)
