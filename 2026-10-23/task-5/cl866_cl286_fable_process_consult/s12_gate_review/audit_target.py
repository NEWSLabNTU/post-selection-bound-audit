"""Static S12 target/coverage audit; never imports or runs a delivered script."""
from pathlib import Path
import ast,hashlib,json,difflib
OUT=Path(__file__).resolve().parent
T=OUT.parents[1]
R=T/'cl286_noise_controls_execution/c849/s12_main_local_01'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
d=json.loads((R/'CODE_REVIEW_COVERAGE.json').read_bytes())
checks=[]
def ck(n,a,e):checks.append(dict(name=n,observed=a,expected=e,match=a==e))
ck('review blocks',len(d['coverage']),28)
for name,v in d['sources'].items():
 p=Path(v['path']);raw=p.read_bytes();tr=ast.parse(raw)
 ck('source identity '+name,sha(p),v['sha256'])
 funcs={n.name:[n.lineno,n.end_lineno] for n in ast.walk(tr) if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
 ck('source function ranges '+name,funcs,v['functions'])
 for title,old in [('S11',R.parent/'s11_main_local_01'/name),('S7',R.parent/'s7_f4_01/payload'/name)]:
  if title+'_sha256' in v:
   ck('prior identity '+title+' '+name,sha(old),v[title+'_sha256'])
   ck('diff '+title+' '+name,list(difflib.unified_diff(old.read_text().splitlines(),raw.decode().splitlines(),n=1,lineterm='')),v[title+'_diff'])
for i,row in enumerate(d['coverage']):
 ck('block digest '+str(i),row['sha256'],d['sources'][row['file']]['sha256'])
 ck('block closure fields '+str(i),all(row.get(k) for k in ['block','property','normal','abnormal','evidence','failure','disposition_reason','closure']),True)
target=ast.parse((R/'TARGET_ENTRY_PROPOSAL.py').read_bytes())
ck('target top-level structure',[type(n).__name__ for n in target.body],['Expr','Import','FunctionDef','If'])
ck('target imports',[n.name for node in target.body if isinstance(node,ast.Import) for n in node.names],['os'])
fn=target.body[2]
ck('target function only returns declarative data',len(fn.body)==1 and isinstance(fn.body[0],ast.Return),True)
ck('target requires explicit bindings',len(fn.args.defaults),0)
entry=target.body[3]
ck('target main sole action raises',len(entry.body)==1 and isinstance(entry.body[0],ast.Raise),True)
ck('target terminal exception',entry.body[0].exc.func.id,'SystemExit')
logic=(R/'closeout_logic.py').read_text()
driver=(R/'f4_main_driver.py').read_text()
ck('original checker calls retained',all(x in driver for x in ['check_main.verify(root,answers[0])','check_main.negative(root,answers[0])']),True)
ck('driver strict outcome invoked','require_outcome(mode,closed,' in driver,True)
ck('preflight imports production closeout', 'from closeout_logic import close_owned,receive_terminal,require_outcome' in (R/'preflight_r2.py').read_text(),True)
result=dict(checks=checks,passed=all(x['match'] for x in checks),count=len(checks),
 verdict='No blocking local false-pass defect found in inspected code. Target material is an inactive parameterized design, not a send-ready implementation.',
 findings=[
  dict(id='L1',level='accepted_local_contract',detail='Transport EOF handling surrounds recv_bytes; decoding is outside it. Collected join/receipt/close/write errors force ok false. require_outcome rejects missing/wrong native cause, missing fields and bool-as-counter. Positive additionally requires child success/witness and original checker; empty transport alone cannot pass.'),
  dict(id='L2',level='accepted_review_scope',detail='28 block rows cover carried-forward fixture/hook/guard/Job and revised helper/closeout/driver, plus original checker and native authentication/role producer. Hashes, AST ranges and historical diffs are recomputed. Textual closure references are review rationale, not evidence that each conceivable failure was executed.'),
  dict(id='T1',level='blocks_target_send_not_local_acceptance',detail='Target entry is a declarative function with no operational defaults and an unconditional SystemExit at its main entry. Target lifetime containment, exact interpreter, destination, generated identities, wrapper and authority window are expressly pending. Windows Job code cannot be sent unchanged to Linux.'),
  dict(id='T2',level='proposal_scope',detail='Destination is proposed as append-only sibling under existing historical bundle; no basename selected. This is permitted inactive preparation, not a bound destination or current host observation. Further exact target construction/review is required before execution authorization.'),
  dict(id='L3',level='disclosed_limit',detail='Outer unexpected-timeout path was reviewed statically; integrated suite did not execute it. It refuses and labels descendant disposition UNKNOWN rather than treating Job closure as measured child exit. The five actual child exits do not prove every emergency path.'),
  dict(id='L4',level='nonblocking_boundary',detail='The preflight simulates Process lifecycle but exercises actual closeout functions with real local pipes; real OS lifetime is separately measured by integrated cases. No claim of a general proof of all scheduling/pipe failures is warranted.')],
 read_scope=['Full target entry/identity table, full CODE_REVIEW_S12 and coverage data, full closeout/helper/driver/preflight_r2/PLAN_r2/guard/hook, full S12 r2 dispatch; native run_role and authenticated call paths; coverage source hashes/AST/diffs'],
 limitations=['No delivered script or candidate was executed by this audit.','No server or protected data/private prior read.','Original lifecycle and transport outcomes require the parent saved-output audit; this file supplies independent static review.'],
 source_hashes={n:sha(R/n) for n in ['TARGET_ENTRY_PROPOSAL.py','TARGET_IDENTITY_AUTHORITY.md','CODE_REVIEW_COVERAGE.json','CODE_REVIEW_S12.md','closeout_logic.py','f4_main_auth.py','f4_main_driver.py','preflight_r2.py','PLAN_r2.md']})
with (OUT/'target_audit.json').open('x',encoding='utf8') as f:json.dump(result,f,indent=2)
print(json.dumps(dict(count=result['count'],passed=result['passed'],failed=[x['name'] for x in checks if not x['match']])))
