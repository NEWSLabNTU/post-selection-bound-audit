"""Pin local binding/config and save the exact complete SSH-stdin script before execution."""
from pathlib import Path
import hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
cfg=B/'amendment04_revision09_candidate_r1/amendment04/config.json';binding=B/'BINDINGS_CL286_TRUTH_v2.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for p,want in ((cfg,'09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03'),(binding,'a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f')):
    got=sha(p);rows.append(dict(path=str(p),expected=want,actual=got));assert got==want,rows[-1]
prefix='import json\nCONFIG=json.loads('+repr(cfg.read_text(encoding='utf-8'))+')\nBINDING=json.loads('+repr(binding.read_text(encoding='utf-8'))+')\n'
target=C/'p12_p9_remote_query.py'
with target.open('x',encoding='utf-8',newline='\n') as f:f.write(prefix+(C/'p12_p9_remote_body.py').read_text(encoding='utf-8'))
with (R/'P12_P9_QUERY_PREPARATION.json').open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),inputs=rows,body_sha256=sha(C/'p12_p9_remote_body.py'),query=str(target),query_sha256=sha(target),script_sha256=sha(Path(__file__))),f,indent=2)
print(json.dumps(dict(query=str(target),sha256=sha(target))))
