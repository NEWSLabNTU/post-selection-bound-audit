"""Brings INTERFACE.md up to the state after the two rounds of review."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'INTERFACE.md'
t = p.read_text('utf-8')
for a, b in (
        ("source: ATTACHED = {} for now, so real mode always ends in", "source: ATTACHED = {} for now (kind -> function(entry, seeds) that checks the form of the entry), so real mode always ends in"),
        ("      5. valid_from_ns <= now < expires_ns; status", "      5. valid_from_ns <= now < expires_ns, asked only until admin/ACCESS_20261006.jsonl exists under a root of this release; status"),
        ('"20261008": {"exception": "08B", "original_exit": 1}} exactly.', '"20261008": {"exception": "08B", "original_exit": 1, "original_failure_mark": true}} exactly.'),
        ("may exist only if it carries this release's own digest file admin/RELEASE.json)", "may exist only if it carries this release's own digest file admin/RELEASE.json; its parent and the spare\n    folder are private, 0700; <root>.USED beside it is written when the root is made, and a release whose root was made once cannot make it again)"),
        ("    labels: an object with  scan(rows)", "    labels: an object with  ready() -> refuses unless all it will open is there; opens nothing; asked for the three seeds in the label-free pass and once more\n    right before the access record;  scan(rows)"),
        ('annotations(ids) -> {sid: {"selected": set, "unresolved": int}} once.', 'annotations(ids) -> {sid: {"selected": set of text ids,\n    "unresolved": int}}, asked again only if it raised.')):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t += """
## After the reviews (2026-12-23)

    common41.stage(src, doc, seed, table, draws, truth, sink, tolerance) is the one way into staged_r10.seed_stage: the label-free pass and the read both call it.
    prelabel41 runs it whole on a stand-in truth made from the forecasts (a tenth of the mm tolerance, a constant velocity 100 m away so that the usability gate passes and C
      is reached), writes to Nowhere, and keeps 'through' and no number.
    root/admin: ACCESS_<seed>.jsonl before the labels are opened; STATE_<seed>.json when all records are written; HANDED_<seed>.json when the seed is accepted;
      HOLD_<seed>_<k>.json and root/orders/ORDER_<seed>_<k>.json, words finish, stage, check, accept, end; ALIVE_<seed> locked while the process lives.
      STATE without HANDED: the parent starts `seed41 ... close`, which accepts and hands over and has no label source.
    The parent holds LOCK; a second parent ends with another_parent_is_running.
"""
p.write_text(t, 'utf-8', newline='\n')
print('ok')
