from pathlib import Path
import hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
p=B/'BINDINGS_CL286_TRUTH_v2.json';sha=hashlib.sha256(p.read_bytes()).hexdigest();assert sha=='a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f'
body='BINDING='+repr(json.loads(p.read_bytes()))+'\n'+(C/'p6_remote_counts_body.py').read_text(encoding='utf-8')
q=C/'p6_remote_query.py'
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
with (R/'P6_PREPARATION.json').open('x',encoding='utf-8') as f:json.dump(dict(binding_sha256=sha,query_sha256=hashlib.sha256(q.read_bytes()).hexdigest()),f,indent=2)
# Reuse the already-saved simple read-only driver with only names changed.
driver=(C/'run_p13_query.py').read_text(encoding='utf-8').replace('p13','p6').replace('P13','P6')
with (C/'run_p6_query.py').open('x',encoding='utf-8',newline='\n') as f:f.write(driver)
