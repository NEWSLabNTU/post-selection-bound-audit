from pathlib import Path
import ast,copy,hashlib,json,re
T=Path(__file__).resolve().parent.parent
D=T/'cl286_noise_controls_execution/c849/s4_local_01'
O=Path(__file__).resolve().parent
def load(n): return json.loads((D/n).read_bytes())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
scope=load('SCOPE.json');permission=load('PERMISSION.json');pin=load('PIN.json')
# Match actual execution syntax, not words embedded in an apply_patch payload.
requests=[r for r in scope['direct_calls'] if r['arguments'].strip().startswith('text(await tools.exec_command({cmd:') and '"sandbox_permissions":"require_escalated"' in r['arguments']]
assert len(requests)==1,requests
request=requests[0]
cmd=json.loads(re.search(r'cmd:("(?:\\.|[^"\\])*")',request['arguments']).group(1))
assert 'run_approved.py' in cmd and str(D) in cmd
raw_calls=[];matching_returns=[]
with Path(scope['source']).open('rb') as f:
    for number,raw in enumerate(f,1):
        if number>scope['cutoff_line']: break
        if number<scope['direct_calls'][0]['line']: continue
        e=json.loads(raw);p=e.get('payload',{})
        if e.get('type')!='response_item':continue
        typ=p.get('type')
        if typ in ('function_call','custom_tool_call'):
            raw_calls.append(dict(line=number,time=e.get('timestamp'),name=p.get('name'),call_id=p.get('call_id'),arguments=p.get('arguments',p.get('input',''))))
        elif typ in ('function_call_output','custom_tool_call_output') and p.get('call_id')==request['call_id']:
            matching_returns.append(dict(line=number,payload=p))
assert raw_calls==scope['direct_calls']
assert len(matching_returns)==1
returned=json.dumps(matching_returns,ensure_ascii=False)
assert 'local_unit_returncode 0' in returned and 'exit_code' in returned
reconstructed=dict(request=request,exact_command=cmd,tool_returns=matching_returns,entry=load('APPROVED_ENTRY.json'),original_request_line=permission['request']['line'],original_request_mispaired=permission['request']['call_id']!=request['call_id'],method='Exact execution syntax and call_id matching, independently checked against original bounded session records. No execution or permission request made by reviewer.')
(O/'PERMISSION_RECONSTRUCTED.json').write_text(json.dumps(reconstructed,ensure_ascii=False,indent=2),encoding='utf-8')
original=T/'cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04/tests/test_capacity_revision12.py'
old=ast.parse(original.read_text(encoding='utf-8'));new=ast.parse((D/'observe_full.py').read_text(encoding='utf-8'))
def functions(tree):
    result={}
    for node in tree.body:
        if not isinstance(node,(ast.FunctionDef,ast.ClassDef)):continue
        n=copy.deepcopy(node)
        if n.name=='exercise_child':n.body=[x for x in n.body if not(isinstance(x,ast.Expr) and isinstance(x.value,ast.Call) and isinstance(x.value.func,ast.Name) and x.value.func.id=='record_receipt')]
        result[n.name]=ast.dump(n,include_attributes=False)
    return result
old_main=[n for n in old.body if isinstance(n,ast.If)][-1].body
new_main=[n for n in new.body if isinstance(n,ast.If)][-1].body[-1].body
same_main=ast.dump(ast.Module(body=old_main,type_ignores=[]))==ast.dump(ast.Module(body=new_main,type_ignores=[]))
raw=(D/'stdout.txt').read_bytes().splitlines()
checks=[json.loads(line) for line in raw if line.startswith(b'{"case":')]
receipts={c:load('ipc_'+c+'.json') for c in ('C_low','C_over_budget','C_ENOSPC','C_dual_failure')}
orders={}
for c,r in receipts.items():
    marker=next(i for i,l in enumerate(raw) if l.startswith(b'COMPLETE_IPC_RECEIPT ') and c.encode() in l)
    assertion=next(i for i,l in enumerate(raw) if l.startswith(b'{"case": "'+c.encode()+b' final status"'))
    orders[c]=marker<assertion
pins={n:sha(D/n)==v for n,v in pin['files'].items()}
before=load('before.json');after=load('after.json')
identities=[dict(path=m['path'],observed=m['sha256'],before=before[m['path']],current=sha(Path(m['path']))) for m in load('loaded.json')['modules']]
ops=load('operations.json')
artifact=load('ARTIFACTS.json')['files'];artifact_matches={}
for row in artifact:
    p=(D/row['path']).resolve()
    assert p.is_relative_to(D.resolve())
    artifact_matches[row['path']]=sha(p)==row['sha256'] and p.stat().st_size==row['bytes']
claims={}
for line in (D/'REPORT_CL849_S4_LOCAL_UNIT.md').read_text(encoding='utf-8').splitlines():
    parts=[x.strip() for x in line.split('|')]
    if len(parts)==4 and parts[1]=='sha':claims[parts[0]]=sha(T/parts[2].removeprefix('T5\\'))==parts[3]
v=load('VERIFICATION.json')
result=dict(report_claim_hashes=claims,functions_identical=functions(old)==functions(new),main_identical=same_main,checks=checks,comparisons=len(checks),mismatches=[r for r in checks if r['observed']!=r['expected']],checks_equal_saved=checks==v['checks'],returncode=load('RETURN.json')['returncode'],stderr_bytes=(D/'stderr.txt').stat().st_size,receipt_before_assertion=orders,statuses={c:r['status'] for c,r in receipts.items()},hard_links=sum(x['operation']=='os.link' and x['outcome']=='returned' for x in ops),identities=identities,pins=pins,artifact_count=len(artifact),artifacts_match=artifact_matches,preservation=dict(before_entries=len(before),saved_after=after,limit='Independent count and saved comparison, not a rehash of every historical file or proof of no transient writes.'),scope_calls=len(raw_calls),scope_cutoff=scope['cutoff_line'],permission_request_line=request['line'],permission_return_line=matching_returns[0]['line'],permission_original_request_line=permission['request']['line'],permission_original_pairing_valid=not reconstructed['original_request_mispaired'],pin_before_request=pin['at']<'2026-12-01T17:23:49.650+08:00')
assert result['functions_identical'] and same_main and not result['mismatches'] and result['checks_equal_saved']
assert all(pins.values()) and all(claims.values()) and all(artifact_matches.values()) and all(orders.values())
assert all(x['current']==x['before']==x['observed'] for x in identities)
assert result['returncode']==0 and result['stderr_bytes']==0
(O/'AUDIT_S4.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ('checks','artifacts_match','identities')},ensure_ascii=False,indent=2))
for name in ('audit_s4.py','AUDIT_S4.json','PERMISSION_RECONSTRUCTED.json'): print(name,sha(O/name))
