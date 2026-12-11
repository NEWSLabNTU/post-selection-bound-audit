"""Read saved S6 evidence and exercise only isolated journal-format functions."""
from pathlib import Path
import ast,hashlib,json,re,difflib
T=Path(__file__).resolve().parent.parent
D=T/'cl286_noise_controls_execution/c849/s6_f4_01'
O=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
report=D/'REPORT_CL849_S6_PRE_SEND_STOP.md'
claims=[]
for cid,typ,path,want in re.findall(r'^(C\d+) \| (sha|exec) \| ([^|\n]+) \| ([0-9a-f]{64})$',report.read_text(encoding='utf-8'),re.M):
 p=T/path.strip().replace('T5\\','').replace('\\','/')
 claims.append(dict(id=cid,match=sha(p)==want))
step=read(D/'records/STEP0.json');after=read(D/'records/CANDIDATE_AFTER.json');diag=read(D/'records/STOP_DIAGNOSIS.json')
members=[]
for row,post in zip(step['candidate_members'],after['rows']):
 p=Path(row['path']);members.append(dict(path=str(p),match=post['path']==str(p) and row['expected']==row['observed']==post['before']==post['after']==sha(p)))
inventory=[]
for row in diag['files']:
 p=D/row['path'];inventory.append(dict(path=row['path'],match=p.stat().st_size==row['bytes'] and sha(p)==row['sha256']))
bindings=[dict(id=r['id'],match=sha(Path(r['path']))==r['expected']==r['observed']) for r in step['bindings']]
baseline=(D/'SYNTHETIC_BASELINE.md').read_bytes();fmt=[]
for rev in (11,12):
 p=T/f'cl286_noise_controls_execution/amendment04_revision{rev}_candidate/amendment04/cl286_controller.py'
 source=p.read_text(encoding='utf-8');tree=ast.parse(source);f=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='last_number')
 ns={'re':re};exec(compile(ast.Module(body=[f],type_ignores=[]),str(p),'exec'),ns)
 try:ns['last_number'](baseline)
 except ValueError as exc:bad=str(exc)
 else:bad='unexpected acceptance'
 positive='# isolated reviewer format control\n\n## 第 1 条\none\n\n## 第 2 条\ntwo\n\n## Pending\n## Notes\n'.encode()
 fmt.append(dict(revision=rev,source_sha256=sha(p),first_line=f.lineno,last_line=f.end_lineno,bad_observed=bad,bad_expected='access log has no numbered entries',positive_observed=ns['last_number'](positive),positive_expected=2,diagnosis_source_match=diag['parsers'][rev-11]['sha256']==sha(p)))
scope=read(D/'records/MAIN_TOOL_SCOPE.json');byline={}
with Path(scope['source']).open(encoding='utf-8') as stream:
 for n,line in enumerate(stream,1):
  if scope['start_line']<=n<=scope['end_line']:byline[n]=json.loads(line)
matches=[byline[r['line']]['payload']==r['payload'] for r in scope['tool_calls']]
projection=[]
for r in scope['tool_calls']:
 p=r['payload'];body=p.get('arguments',p.get('input',''))
 projection.append(f"LINE {r['line']} {p.get('name')}\n{body}\n")
(O/'MAIN_CALLS.txt').write_text('\n'.join(projection),encoding='utf-8')
events=[]
for n,v in byline.items():
 p=v.get('payload',{});body=str(p)
 if any(x in body for x in ['DESKTOP_CONTROLS.stdout','e358da642ec270460aa065cca5ce6c2afdf78738c9b3fbc8aca3d58de946df0a','d99c6f1f54781e6153115c5cc7a6c69f7b50ee5f348e5fa8de4bfa012a941047','access log has no numbered entries']):
  events.append(dict(line=n,payload=p))
(O/'FAILURE_TIMELINE.json').write_text(json.dumps(events,ensure_ascii=False,indent=2),encoding='utf-8')
candidate_source=Path(diag['parsers'][0]['path']).read_text(encoding='utf-8').splitlines()
failure=(D/'records/DESKTOP_CONTROLS.stdout.txt').read_text(encoding='utf-8-sig')
ctx=[D/'main_draft/MAIN_PLAN_PROPOSAL.md',D/'checker_draft/GENERATION_PLAN.md']
inc=[D/'local_preconditions.py',D/'step0.py',D/'preserve_and_scope.py',D/'stop_inventory.py']
result=dict(report_sha256=sha(report),report_claims=claims,bindings=bindings,candidate_members=members,inventory=inventory,
 format=fmt,baseline_repr=repr(baseline),failure_matches=('desktop_controls.py", line 26' in failure and 'cl286_controller.py", line 47' in failure and 'access log has no numbered entries' in failure),
 result_file_absent=not (D/'records/DESKTOP_CONTROLS.json').exists(),main_scope=dict(calls=len(matches),all_payloads_match=all(matches),start=scope['start_line'],end=scope['end_line']),
 diagnosis_inventory_count=len(inventory),context_selection=sorted((sha(p),str(p)) for p in ctx),incidental_selection=sorted((sha(p),str(p)) for p in inc),
 limitations=['No remote invocation, candidate retry or executor fixture mutation by this audit.','Scope validates main saved calls only; full agent-call classification remains pending.','Unexecuted agent drafts are not a validated integrated package.'])
(O/'AUDIT_S6.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ('candidate_members','inventory','bindings')},ensure_ascii=False,indent=2))
print('COUNTS',json.dumps(dict(candidates=len(members),candidate_mismatches=[r for r in members if not r['match']],inventory_mismatches=[r for r in inventory if not r['match']],binding_mismatches=[r for r in bindings if not r['match']]),ensure_ascii=False))
