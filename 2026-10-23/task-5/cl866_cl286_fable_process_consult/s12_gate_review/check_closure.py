from pathlib import Path
import hashlib,json,ast,difflib
R=Path(__file__).resolve().parent;D=R.parents[1]/'cl286_noise_controls_execution/c849/s12_main_local_01'
load=lambda p:json.loads(p.read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
checks=[]
def eq(n,a,b):checks.append(dict(name=n,match=a==b,observed=a,expected=b))
scope=load(R/'scope_audit/RESULT.json')
for name,v in scope['streams'].items():
 raw=Path(v['source']).read_bytes().splitlines(keepends=True)
 eq(name+' prefix',sha(b''.join(raw[:v['last_line']])),v['prefix_sha256'])
 for c in load(R/('scope_audit/'+name+'_calls.json')).values():
  eq(name+' call '+str(c['line']),sha(raw[c['line']-1]),c['raw_sha256'])
  for ret in c['returns']:eq(name+' return '+str(ret['line']),sha(raw[ret['line']-1]),ret['raw_sha256'])
review=load(D/'CODE_REVIEW_COVERAGE.json')
for name,v in review['sources'].items():
 raw=Path(v['path']).read_bytes();tree=ast.parse(raw)
 eq(name+' AST ranges',{n.name:[n.lineno,n.end_lineno] for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.ClassDef))},v['functions'])
 for label,base in [('S11',D.parent/'s11_main_local_01'),('S7',D.parent/'s7_f4_01/payload')]:
  if label+'_diff' in v:eq(name+' '+label+' diff',list(difflib.unified_diff((base/name).read_text(encoding='utf8').splitlines(),raw.decode().splitlines(),n=1,lineterm='')),v[label+'_diff'])
pf=load(R/'primitives/records/PREFLIGHT_r2.json');old=load(D/'records/PREFLIGHT_r2.json')
eq('identical primitive comparisons',pf,old)
for n in ['preflight_r2.py','closeout_logic.py']:eq('primitive bytes '+n,sha((R/'primitives'/n).read_bytes()),sha((D/n).read_bytes()))
target=ast.parse((D/'TARGET_ENTRY_PROPOSAL.py').read_bytes());eq('inactive target entry',ast.unparse(target.body[-1]),"if __name__ == '__main__':\n    raise SystemExit('INACTIVE PROPOSAL: no target authority, target containment or destination binding')")
out=dict(passed=all(x['match'] for x in checks),count=len(checks),checks=checks)
with (R/'CLOSURE_CHECKS.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps(dict(passed=out['passed'],count=len(checks),failed=[x for x in checks if not x['match']])))
