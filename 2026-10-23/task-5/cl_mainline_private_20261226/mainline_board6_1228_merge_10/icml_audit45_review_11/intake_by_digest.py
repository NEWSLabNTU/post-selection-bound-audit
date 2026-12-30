from pathlib import Path
from hashlib import sha256
import sys
print(sys.version)
items=[["cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md","44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"],["cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md","7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"],["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md","2bd514b205fd58b1e97e754ad6a9d6a0b3c1f0a2fe8e4729f69c0564bc1a29c5"]]
for p,h in items:
    q=Path(p)
    # Select only the uniquely bound receipt by the immutable document digest, before examining pass/fail.
    same=[s for s in q.parent.glob('CLAIMS_'+q.stem+'*.txt') if 'draft sha256 after fill: '+h in s.read_text('utf-8-sig').splitlines()]
    print('receipt count by given digest',q.stem,'expected 1 observed',len(same))
    assert len(same)==1
    r=same[0]
    a=r.read_bytes()
    lines=a.decode('utf-8-sig').splitlines()
    print(r,sha256(a).hexdigest(), 'expected RESULT: PASS observed',lines[-1], 'expected',h,'observed',[l for l in lines if l.startswith('draft sha256 after fill:')])
    assert lines[-1]=='RESULT: PASS' and 'draft sha256 after fill: '+h in lines
    real=sha256(q.read_bytes()).hexdigest()
    print(q,'expected',h,'observed',real)
    assert real==h
print('three original documents + three receipts checked')