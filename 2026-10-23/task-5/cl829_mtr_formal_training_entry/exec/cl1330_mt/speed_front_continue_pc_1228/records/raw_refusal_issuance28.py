from pathlib import Path
import sys,hashlib
p=Path(__file__).resolve()
d=p.parent
h=lambda b:hashlib.sha256(b).hexdigest()
with (d/'raw_refusal_issuance28.txt').open('x',encoding='utf-8') as f:
    def raw(*x):print(*x,file=f,flush=True)
    raw('script observed',h(p.read_bytes()),'expected',sys.argv[1])
    for fname,pin in [('ISSUANCE_CHECKPOINT_HANDOFF_28.md','9a118142615d9c6c84d70e914ca7b0b9b24c1e38051f278acc7c59c2d3f51f43'),('CLAIMS_ISSUANCE_CHECKPOINT_HANDOFF_28.txt','first receipt only'),('records/document28_ISSUANCE_CHECKPOINT_HANDOFF_28.txt','first output only'),('records/confirmation_roles28.py','9429dbdee7d297ebdfd2075227807d99314b4757705cdbd966fe92edcfbb93e9'),('records/confirmation_roles28.txt','ad440d9d8d02f20229ad26c778de1909002f8e6225d9154029197c8ad119230e')]:
        a=d.parent/fname
        raw('file observed',a.name,a.is_file(),'expected original')
        if not a.is_file():continue
        b=a.read_bytes()
        raw('digest observed',h(b),'expected',pin)
        if a.name.startswith('confirmation_roles'):continue
        for i,line in enumerate(b.decode('utf-8-sig').splitlines(),1):
            if any(t in line for t in ['C3437','C3438','REFUSE','gate observed','flags:','confirmation_roles','Draft sha256']):raw(a.name,i,line)
    raw('after observed',h(p.read_bytes()),'expected',sys.argv[1])
