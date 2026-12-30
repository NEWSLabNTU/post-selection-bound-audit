"""Local build from pinned ordinary software. No T1 config or manifest access."""
from pathlib import Path
import ast,hashlib
D=Path(__file__).resolve().parent
S=D.parents[4]/'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
def get(file,digest,names):
    b=(S/file).read_bytes()
    h=hashlib.sha256(b).hexdigest()
    print(file,'observed',h,'expected',digest)
    if h!=digest: raise ValueError('source')
    values={t.targets[0].id:ast.literal_eval(t.value) for t in ast.parse(b).body
            if isinstance(t,ast.Assign) and isinstance(t.targets[0],ast.Name) and t.targets[0].id in names}
    print('keys observed',sorted(values),'expected',sorted(names))
    if set(values)!=set(names): raise ValueError('names')
    return values
v=get('parent30.py','25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4',('INPUTS','REF_SHA'))

v.update(get('r9_input.py','421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb',('CP',)))
v.update(rows=3299254,windows=5858,live=3247)
with (D/'reference_n.py').open('x',encoding='utf8') as f:
    print('REFERENCE =',repr(v),file=f)
print('ordinary reference generated')
