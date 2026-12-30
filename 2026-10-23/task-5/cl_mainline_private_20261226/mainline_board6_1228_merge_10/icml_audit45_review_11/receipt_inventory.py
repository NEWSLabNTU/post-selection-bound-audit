"""Print only identifiers, receipt version, flags, and recorded result of the three named sources and their own receipts."""
from pathlib import Path
from hashlib import sha256
for name,expected in [["cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md","44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"],["cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md","7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"],["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md","2bd514b205fd58b1e97e754ad6a9d6a0b3c1f0a2fe8e4729f69c0564bc1a29c5"]]:
    q=Path(name)
    print("document",q,"requested",expected,"current",sha256(q.read_bytes()).hexdigest(),flush=True)
    for r in sorted(q.parent.glob("CLAIMS_"+q.stem+"*.txt")):
        a=r.read_bytes()
        print(r.name,sha256(a).hexdigest())
        x=a.decode("utf-8-sig").splitlines()
        print([z for z in x if z.startswith(('draft sha256 after fill','flags:','RESULT:'))])
        print("last",x[-1])