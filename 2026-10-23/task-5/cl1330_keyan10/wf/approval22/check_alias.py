"""PC-only denial of evidence reused as a credential."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check22 import a, desk, h, check, reject
for seed in a.SEEDS:
    row=a.inspect(desk,seed)
    e=dict(desk=a.PIN,kind=row['evidence'],scope='Wayformer-nuPlan-7b-apply-only',
           item13=h('13'),attestation=h(str(seed)),**{k:row[k] for k in ('closed','first','terminal')})
    q=dict(grant_receipt=h('token'),confirmation=e['attestation'],
           **{k:row[k] for k in ('system','launch_id','receipt','handoff','binding','manifest')})
    def probe(stamp):
        return a.matches(desk,query=dict(q,confirmation=stamp),verified_token=h('token'),
                         verified_item13=h('13'),authenticated_evidence=dict(e,attestation=stamp))
    check(probe(e['attestation']))
    aliases=[row[k][1] for k in ('first_log','exit_log')]
    aliases.extend(v for v in row.values() if a.valid(v))
    print(seed,'first_log/exit_log and administrative digests refused',sum(reject(lambda:probe(s)) for s in aliases))
