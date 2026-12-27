"""Pure synthetic branch of the external client. Does not call launch, connect or open input."""
from pathlib import Path
import sys
from types import SimpleNamespace as N
D=Path(__file__).resolve().parent
sys.path[:0]=[str(D/'parent30'),str(D/'ac2')]
import custody30,site_entry as S
def check(k,v,valid=False):
    t=N(identity='invented',plan=N(run='toy'),before=b'a',after=b'b',start='synthetic',bundle='mock')
    proof=N(quota=S.QUOTA,identity=t.identity,run='toy',first_closed=True,only_this_start=True,
        slot_exclusive=True,line=S.digest(t.start.encode()),evaluations=0,operations=0,unknown=0,other_issuances=0)
    setattr(proof,k,v)
    service=N(authenticate_order=lambda t:True,admit_original_slot=lambda *a:proof)
    client=custody30.Client(t,service,None)
    assert client.authorized_order() is t
    try:client.claim_unused_once(S.QUOTA,t)
    except RuntimeError:assert not valid
    else:assert valid
    try:client.claim_unused_once(S.QUOTA,t)
    except RuntimeError:return
    raise AssertionError('reissued')
check('evaluations',0,True)
for k in ('evaluations','operations','unknown','other_issuances'):check(k,1)
for k in ('first_closed','only_this_start','slot_exclusive'):check(k,False)
check('line','other')
print('synthetic admission 1 allowed, 8 conflicts and 9 repeats refused; no real claim')
