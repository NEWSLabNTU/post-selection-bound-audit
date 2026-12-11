"""CL1001 P5: write the seed's F3 and scoring request drafts from seed 06's accepted scoring request draft
(cl812 .../scoring_preparation/SCORING_REQUEST_DRAFT.json e55e0f7d), changing only seed-bound references, and adding
'decision' to the scoring draft (required by packing_gate.access_gate when the compare status is not 'ready'; owner
ruling 2026-12-07: read through the bwrap view at its original /tmp3 path). Release fields stay null.
The F3 draft is the scoring draft without the scoring-only keys (certificate, packing, decision, receipts F3 and
disposition, unlocks.scoring), i.e. the key set the F3 entry reads (as the P4 fixture's F3 request).
Also writes P5_REQUESTS_DIFF_vs_06.txt (every changed key with the 06 and seed values).
usage: python -B make_p5_requests.py SEED"""
import hashlib
import json
import sys
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
seed = int(sys.argv[1])
nn = str(seed)[-2:]
src = T5 / 'cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/scoring_preparation/SCORING_REQUEST_DRAFT.json'
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'e55e0f7d2d2b00919f291c5fe827f3cf41318d631d2ff66ed72c2e395e53c224'
base = json.loads(raw)
DELIVERY = {20261007: ('cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json', 'cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84'),
            20261008: ('cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json', 'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4')}[seed]
d = (T5 / DELIVERY[0]).read_bytes()
assert hashlib.sha256(d).hexdigest() == DELIVERY[1]
D = json.loads(d)
art, term = D['artefacts'], D['terminal']
root = f'/home/thsxw/cl812_s{nn}_rehearsal_01'
manifest = {row.split()[1]: row.split()[0] for row in (TASK / f'records/RELAY_s{nn}_receipts_MANIFEST.txt').read_text().splitlines()} \
    if (TASK / f'records/RELAY_s{nn}_receipts_MANIFEST.txt').exists() else {}
A1 = '5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9'      # this seed's production A1 (check_seed_241 a1)
s = json.loads(raw)
s['seed'] = seed
s['formal'] = dict(path=root + '/ledgers/formal', sha256=art['formal_index']['sha256'])
s['a1'] = dict(path=root + '/production_a1_01/A1.primary/A1.json', sha256=A1)
s['f3_inputs'] = dict(path=root + '/candidate_01/S03_INPUTS.json', sha256=base['f3_inputs']['sha256'])
s['unlocks'] = dict(minimum_usability_gate=None, scoring=None)
s['receipts'] = dict(RANK=dict(path=root + '/pair_01/production_RANK.json', sha256=manifest.get('production_RANK.json')),
                     B10=dict(path=root + '/pair_01/production_B10.json', sha256=manifest.get('production_B10.json')),
                     F3=None, disposition=dict(path=root + '/pair_01/access_check.json', sha256=art['access_check']['sha256']))
s['certificate'] = dict(path=root + '/pair_01/ledger', sha256=art['certificate_index']['sha256'])
s['packing'] = dict(path=root + '/pair_01/compare/RECEIPT.json', sha256=art['compare']['sha256'])
s['decision'] = dict(path=term['decision']['path'], sha256=term['decision']['sha256'])
f3 = {k: v for k, v in s.items() if k not in ('certificate', 'packing', 'decision')}
f3['unlocks'] = dict(minimum_usability_gate=None)
f3['receipts'] = dict(RANK=s['receipts']['RANK'], B10=s['receipts']['B10'])
out = TASK / f'p5_s{nn}'
lines = []


def walk(a, b, prefix=''):
    keys = list(dict.fromkeys(list(a) + list(b))) if isinstance(a, dict) and isinstance(b, dict) else None
    if keys is None:
        if a != b:
            lines.append(f'{prefix}: 06={json.dumps(a)} | s{nn}={json.dumps(b)}')
        return
    for k in keys:
        walk(a.get(k, '<absent>'), b.get(k, '<absent>'), f'{prefix}.{k}' if prefix else k)


walk(base, s)
lines.append('-- F3 draft = scoring draft minus keys: certificate, packing, decision, receipts.F3, receipts.disposition, unlocks.scoring')
for name, value in (('SCORING_REQUEST_DRAFT.json', s), ('F3_REQUEST_DRAFT.json', f3)):
    with (out / name).open('x', encoding='utf-8') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
with (out / 'P5_REQUESTS_DIFF_vs_06.txt').open('x', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')
for name in ('SCORING_REQUEST_DRAFT.json', 'F3_REQUEST_DRAFT.json', 'P5_REQUESTS_DIFF_vs_06.txt'):
    print(name, hashlib.sha256((out / name).read_bytes()).hexdigest())
print('\n'.join(lines))
