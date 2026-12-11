"""Before running P3, derive original assertion tail, save fresh upload/runner."""
from pathlib import Path
import ast,base64,hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,s):
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
source=B/'amendment04_revision08_checks/test_sources/acceptance.py';raw=source.read_text(encoding='utf-8');tree=ast.parse(raw)
whole=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='whole')
index=next(i for i,n in enumerate(whole.body) if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and n.value.args and isinstance(n.value.args[0],ast.Constant) and n.value.args[0].value=='actual role counts')
tail=whole.body[index:]
fn=ast.FunctionDef(name='assert_success',args=ast.arguments(posonlyargs=[],args=[ast.arg(arg=n) for n in ('C','base','report','receipts','run','HERE')],kwonlyargs=[],kw_defaults=[],defaults=[]),body=tail,decorator_list=[])
body='from collections import Counter\nimport numpy as np\nfrom fixture import A\n'+ast.unparse(ast.fix_missing_locations(fn))+'\n'
put(C/'p3_original_assertions.py',body)
parsed=ast.parse(body);newfn=next(n for n in parsed.body if isinstance(n,ast.FunctionDef))
assert ast.dump(ast.Module(body=tail,type_ignores=[]),include_attributes=False)==ast.dump(ast.Module(body=newfn.body,type_ignores=[]),include_attributes=False)
members={};code=B/'amendment04_revision08_candidate/amendment04'
for p in sorted(code.rglob('*')):
    if p.is_file() and '__pycache__' not in p.parts:members['source08/'+p.relative_to(code).as_posix()]=p.read_bytes()
for name in ('fixture_distinct_scorers.py','acceptance.py','test_support.py'):members['test_sources/'+name]=(source.parent/name).read_bytes()
for name in ('p2_remote_builder.py','p2_fixture_bootstrap.py','p2_remote_entry.py','p3_remote_entry.py','p3_original_assertions.py'):members[name]=(C/name).read_bytes()
members['production_config.json']=(code/'config.json').read_bytes()
# Constructed assertion collector is imported from the unchanged candidate source.
remote='/home/thsxw/cl131/cl286_noise_controls_execution/cl540_p3_01'
upload='from pathlib import Path\nimport base64,hashlib,json,os,subprocess,sys\nROOT=Path('+repr(remote)+')\nROOT.mkdir(exist_ok=False)\nMEMBERS='+repr({n:dict(sha256=hashlib.sha256(v).hexdigest(),body=base64.b64encode(v).decode()) for n,v in members.items()})+'\n'
upload+='''for name,item in MEMBERS.items():
    p=ROOT/name;assert p.resolve().is_relative_to(ROOT) and not p.exists()
    raw=base64.b64decode(item['body']);assert hashlib.sha256(raw).hexdigest()==item['sha256']
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(raw)
done=subprocess.run([sys.executable,'-B',str(ROOT/'p2_remote_builder.py')])
raise SystemExit(done.returncode)
'''
put(C/'p3_upload_and_build.py',upload)
runner=(C/'run_p2.py').read_text(encoding='utf-8').replace('p2','p3').replace('P2','P3')
put(C/'run_p3.py',runner)
with (R/'P3_PREPARATION.json').open('x',encoding='utf-8') as f:json.dump(dict(original_acceptance=str(source),original_sha256=sha(source),original_tail_ast_unchanged=True,assertion_source_sha256=sha(C/'p3_original_assertions.py'),members={n:hashlib.sha256(v).hexdigest() for n,v in members.items()},scripts={str(p):sha(p) for p in C.glob('*p3*.py')}),f,indent=2)
print(json.dumps(dict(remote_root=remote,files=len(members),original_assertion_ast_unchanged=True)))
