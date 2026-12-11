"""Syntax-only check of the saved CL540 tools; never import or run their code."""
from pathlib import Path
import hashlib,json,time,traceback
C=Path(__file__).resolve().parent;R=C/'records'
paths=sorted(C.glob('*.py'));before={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
with (R/'prepared_compile.before.json').open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),scripts=before),f,indent=2)
done=[];error=None
try:
    for p in paths:compile(p.read_text(encoding='utf-8'),str(p),'exec');done.append(str(p))
except BaseException as e:error=dict(type=type(e).__name__,message=str(e),traceback=traceback.format_exc());raise
finally:
    after={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    with (R/'prepared_compile.after.json').open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),scripts=after,unchanged=before==after,compiled=done,error=error),f,indent=2)
    assert before==after
print(json.dumps(dict(compiled=len(done),executed=0)))
