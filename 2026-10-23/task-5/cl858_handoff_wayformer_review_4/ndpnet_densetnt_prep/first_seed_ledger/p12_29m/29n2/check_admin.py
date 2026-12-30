from pathlib import Path
import sys,hashlib
D=Path(__file__).resolve().parent
T=D.parents[4]
N=D.parent/'29n'
P=D.parents[1]/'cl1169_export'
R=T/'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
def ck(name,got,want):
    print(name,'observed',got,'expected',want,flush=True)
    if got!=want:raise ValueError(name)
def verify(path,h):
    raw=path.read_bytes()
    ck(path.name+' pinned',hashlib.sha256(raw).hexdigest()==h,True)
    return raw
src=Path(__file__).resolve()
verify(src,sys.argv[1])
verify(D/'pair_n2.py','5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0')
verify(D/'PLAN_ADMIN.md','7a7685669df3fd048ef3c411b8a1711ade55c92530cf17628eea4afbfa080269')
verify(N/'reference_n.py','a17fc007a8871ec9b896c715abce386b74396f8e6d984fee74f545ffdd6fafa0')
text=verify(P/'DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md','c1e5a89059c07c86f26923a18c92eb8d27461552defc9b004f4993d9e39da786').decode('utf-8-sig')
pin,=[s.split(' | ')[3] for s in text.splitlines() if s.startswith('C01 | sha | ') and s.split(' | ')[2].endswith('\\LANDED_CL1169.json')]
sys.path[:0]=[str(D),str(N)]
from reference_n import REFERENCE as ref
from pair_n2 import pair
a=verify(R/'ledger_refs.json',ref['REF_SHA'])
b=verify(P/'LANDED_CL1169.json',pin)
refs,files=pair(a,b,pin,ref)
ck('CL1268 to CL1169: original manifests / payloads / R9 checkpoints / sizes',len(files),3)
ck('distinct filenames',len(set(name for t in files for name in (t['manifest'],t['file']))),6)
err='accepted'
try:pair(a,b[:-1]+bytes([b[-1]^1]),pin,ref)
except ValueError as e:err=str(e)
ck('bit change memory only',err,'landing-pin')
verify(src,sys.argv[1])
with (D/'landing_pin.py').open('x',encoding='ascii') as f:print('PIN =',repr(pin),file=f)
print('RESULT: PASS')
