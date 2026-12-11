"""Raw builder-template diagnostic; no candidate writes and no verdict."""
from pathlib import Path
import ast,hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
p=C/'build_candidate_r1.py';text=p.read_text();tree=ast.parse(text);values={}
for node in tree.body:
    if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('needle','replacement'):values[node.targets[0].id]=ast.literal_eval(node.value)
source=(B/'amendment04_revision09_candidate/amendment04/cl286_controller.py').read_text(encoding='utf-8');line=source.splitlines()[207];draft=line.replace(values['needle'],values['replacement'])
out=dict(at=time.time(),builder=str(p),builder_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),old_line=line,draft_line=draft,needle=values['needle'],replacement=values['replacement'],
         parenthesis_counts=dict(old_open=line.count('('),old_close=line.count(')'),draft_open=draft.count('('),draft_close=draft.count(')')),
         new_candidate_exists=(B/'amendment04_revision09_candidate_r1').exists(),diagnostic_script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
with (R/'builder_parenthesis.diagnostic.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=True,indent=2)
print(json.dumps(out,ensure_ascii=True))
