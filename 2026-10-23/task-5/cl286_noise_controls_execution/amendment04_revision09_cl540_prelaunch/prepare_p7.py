"""Extract the original production tail with identical AST before execution."""
from pathlib import Path
import ast,base64,hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
p=B/'amendment04_revision08_candidate/amendment04/cl286_truth.py';tree=ast.parse(p.read_text(encoding='utf-8'));fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='run_truth_stage')
block=next(n for n in fn.body if isinstance(n,ast.Try)).body
start=next(i for i,n in enumerate(block) if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant) and n.value.value=='authenticated scalar reporting')
tail=block[start:];names=('roles','binding','provenance','search','shares','extras','db','V_ok','receipts','run_dir')
derived=ast.FunctionDef(name='p7_tail',args=ast.arguments(posonlyargs=[],args=[ast.arg(arg=n) for n in names],kwonlyargs=[],kw_defaults=[],defaults=[]),body=tail,decorator_list=[])
source=ast.unparse(ast.fix_missing_locations(derived))+'\n';target=C/'p7_production_tail.py'
with target.open('x',encoding='utf-8',newline='\n') as f:f.write(source)
derived_ast=ast.parse(source).body[0]
assert ast.dump(ast.Module(body=tail,type_ignores=[]),include_attributes=False)==ast.dump(ast.Module(body=derived_ast.body,type_ignores=[]),include_attributes=False)
members={n:(C/n).read_bytes() for n in ('p7_production_tail.py','p7_remote_case.py')};root='/home/thsxw/cl131/cl286_noise_controls_execution/cl540_p7_01'
script='from pathlib import Path\nimport base64,hashlib,json,subprocess,sys\nROOT=Path('+repr(root)+')\nROOT.mkdir(exist_ok=False)\nMEMBERS='+repr({n:dict(sha256=hashlib.sha256(v).hexdigest(),body=base64.b64encode(v).decode()) for n,v in members.items()})+'\n'
script+='''for name,item in MEMBERS.items():
    p=ROOT/name;raw=base64.b64decode(item['body']);assert hashlib.sha256(raw).hexdigest()==item['sha256']
    with p.open('xb') as f:f.write(raw)
run=subprocess.run([sys.executable,'-B',str(ROOT/'p7_remote_case.py')])
raise SystemExit(run.returncode)
'''
with (C/'p7_upload_and_run.py').open('x',encoding='utf-8',newline='\n') as f:f.write(script)
with (R/'P7_PREPARATION.json').open('x',encoding='utf-8') as f:json.dump(dict(source=str(p),source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),source_lines=[tail[0].lineno,tail[-1].end_lineno],body_ast_identical=True,tail_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),members={n:hashlib.sha256(v).hexdigest() for n,v in members.items()}),f,indent=2)
driver=(C/'run_p5.py').read_text(encoding='utf-8').replace('p5','p7').replace('P5','P7')
with (C/'run_p7.py').open('x',encoding='utf-8',newline='\n') as f:f.write(driver)
