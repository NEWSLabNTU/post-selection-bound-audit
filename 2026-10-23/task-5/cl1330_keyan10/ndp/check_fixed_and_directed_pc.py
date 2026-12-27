"""Only the PC delta: two invented directed table shapes and a static identity predicate.
Never initializes a runtime, fit or model. Does not inspect a source ledger or issue a grant.
"""
import json
from copy import deepcopy
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import check_projection_r2 as f
import k6_directed_pc as d
import fixed_history_pc as h


def test():
    for subset in (d.SEEDS[:1], d.SEEDS[:2]):
        p,j=f.make(subset)
        obs=d.inspect_directed(p,j,subset)
        assert obs["rows"]==8*(1 if len(subset)==1 else 3)
        assert obs["W2_fault"]=="rejected" and obs["last_member"]==subset
        f.rejected(lambda:d.inspect_directed(p,j,d.SEEDS))
        print("fixture CV passers",len(subset),"rows",obs["rows"],"last W2",obs["W2_fault"])
    raw=(here.parent/"records/fixed_output_scope.json").read_bytes()
    inventory=json.loads(raw)
    refs=json.loads((f.src/"ledger_refs.json").read_bytes())
    # This struct tests recognition of the archival identities only. No signoff flags.
    records={}
    for row in inventory["history"]:
        s=row["seed"]
        records[s]=dict(row,checkpoint=refs[s]["checkpoint"],payload=refs[s]["payload"],
                        build=row["producer_build"],precision=row["effective_precision"])
    support=inventory["matched_support"]
    h.history_only(raw,refs,support,records)
    rejected=0
    for s in h.SEEDS:
        other=next(k for k in h.SEEDS if k!=s)
        for key in refs[s]:
            altered=deepcopy(refs)
            altered[s][key]=refs[other][key]
            f.rejected(lambda:h.history_only(raw,altered,support,records))
            rejected+=1
        for field,value in (("build","resolved"),("precision","default"),
                            ("producer_record_verified",True),("paired_environment_resolved",True),
                            ("adapter_sha256","0"*64)):
            bad=deepcopy(records)
            bad[s][field]=value
            f.rejected(lambda:h.history_only(raw,refs,support,bad))
            rejected+=1
    f.rejected(lambda:h.history_only(raw+b" ",refs,support,records))
    f.rejected(lambda:h.history_only(raw,refs,dict(support,folds=""),records))
    print("PC history metadata only, 3 fixed identities; rejected mutations",rejected+2)
    print("no historical verification, K6, T1 or arrival claim")

if __name__=="__main__":test()
