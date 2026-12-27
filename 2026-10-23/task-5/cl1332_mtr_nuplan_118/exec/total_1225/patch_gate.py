# -*- coding: utf-8 -*-
"""Two wording points the commit gate refused."""
from pathlib import Path
H = Path(__file__).resolve().parent
X = H.parent


def patch(p, pairs):
    t = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (p.name, t.count(a), a[:90])
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))
    print('OK', p.name, len(pairs))


patch(H / 'make_fill.py', [("放行件写于 12 月 25 日 21:40", "放行件 12 月 25 日 21:40 出")])
for p, old, n in ((H / 'DRAFT_WALK_r2.md', 'WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225.md', 1), (H / 'DRAFT_EVIDENCE_r2.md', 'EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225.md', 1), (X / 'heldout_prep/DRAFT_WALK_HELDOUT_r2.md', 'WALK_MTR_NUPLAN_HELDOUT_20261225.md', 1)):
    t = p.read_text(encoding='utf-8')
    assert 'SUPERSEDED-OK' not in t and t.count(old) == n and 'claims' not in t.split('\n')[-2], p.name
    p.write_bytes((t.rstrip('\n') + '\n\nSUPERSEDED-OK %s 绑它的摘要，只为说明本件代替的是哪一份；内容以本件为准 [N01]\n' % old).encode('utf-8'))
    print('OK', p.name)
