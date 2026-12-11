"""Re-evaluate exact S9 pure predicates on every saved generation, without a remote operation."""
from pathlib import Path
import ast,types,re,hashlib,json
R=Path(__file__).resolve().parent;T=R.parents[1];P=T/'cl286_noise_controls_execution';S=P/'c849/s9_ack_contract_01'
def load(p):return json.loads(p.read_bytes())
def marked(p):return json.loads(next(x[len('F4_WITNESS '):] for x in p.read_text(encoding='utf8').splitlines() if x.startswith('F4_WITNESS ')))
path=P/'amendment04_revision12_candidate/amendment04/cl286_controller.py';tree=ast.parse(path.read_bytes());names={'last_number','receipt_entry','existing_receipt','receipt_text'}
ns=dict(re=re,hashlib=hashlib,json=json);exec(compile(ast.Module(body=[x for x in tree.body if getattr(x,'name',None) in names],type_ignores=[]),str(path),'exec'),ns);ct=types.SimpleNamespace(**{k:ns[k] for k in names})
pred={};exec(compile((S/'f4_predicates.py').read_bytes(),str(S/'f4_predicates.py'),'exec'),pred)
audit=load(R.parent/'s10_dispatch/local_records/POSTRUN_EVIDENCE.json');out=[]
for case in ('F4a','F4b','F4c','F4d','F4e','F4old'):
 local=P/('c849F4aS8' if case=='F4a' else 'c849'+case); info=load(local/'PREPARED.json');initial=load((local/'records' if case=='F4a' else S/'future_records'/case)/'initial_copy.json')['number'];prev=None
 for g in audit['cases'][case]['generations']:
  n=g['generation'];rec=local/'records' if case=='F4a' and n==1 else S/'future_records'/case
  row=marked(rec/('witness_g%d.stdout.txt'%n));log=(rec/('synthetic_log_g%d.md'%n)).read_bytes()
  args=(ct,case,row,prev,row['terminal']['status'],len(row['spawns']),n,log,initial,info)
  pred['check'](*args);controls=pred['controls'](*args)
  expected=None if case=='F4a' and n==1 else load(rec/('saved_controls_g%d.json'%n))['negative']
  out.append(dict(case=case,generation=n,positive='accepted',negative=controls,saved_controls_match=expected is None or expected==controls,inherited=expected is None));prev=row
result=dict(rows=out,passed=all(x['saved_controls_match'] for x in out),generations=len(out),negative_cases=sum(len(x['negative']) for x in out))
with (R/'PREDICATE_REPLAY.json').open('x',encoding='utf8') as f:json.dump(result,f,indent=2)
print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
