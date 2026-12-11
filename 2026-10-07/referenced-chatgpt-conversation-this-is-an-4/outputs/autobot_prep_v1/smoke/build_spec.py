"""Item 10(1)(2): choose smoke units and subsets (names / ids only; the cache is not modified)."""
import sys
sys.dont_write_bytecode = True
import csv, hashlib, json
from pathlib import Path
P = Path('/root/autodl-tmp/autobot_prep_v1'); S = P / 'smoke'; H = lambda k: hashlib.sha256(('autobot-smoke-v1|' + k).encode()).hexdigest()
ledger = {(u['phase'], u['unit']): u for u in json.loads((P / 'item4/prod_manifests/unit_ledger.json').read_text())['units']}
split = list(csv.DictReader(open('/root/autodl-tmp/autobot_cert_v1/frozen_lists/mini_split.csv', encoding='utf-8')))
unit = lambda d: 'mini_' + d.replace('|', '_').replace('.', '')                      # prepare_mini.py:152
sel = lambda phase, u: json.loads((S / 'lists' / f'{phase}__{u}__selected_windows.json').read_text())['windows']
train_units = []; total = 0; skipped = []
for r in split:
    if r['role'] != 'train': continue
    u = unit(r['vehicle_day']); st = ledger.get(('train', u))
    if not (st and st['complete']): skipped.append(u); continue
    train_units.append(u); total += st['selected']
    if total >= 256: break
assert total >= 256, 'not enough completed training units: do not run the smoke test'
val_units = [unit(r['vehicle_day']) for r in split if r['role'] == 'validation']; assert len(val_units) == 8 and all(ledger[('validation', u)]['complete'] for u in val_units)
tw = [w for u in train_units for w in sel('train', u)]; tkey = lambda w: f"{w['recording']}|{w['grid_timestamp_us']}"
tsub = sorted(tw, key=lambda w: H(tkey(w)))[:256]
vsub = []; vmeta = {}; vall = 0
for u in val_units:
    ws = sel('validation', u); vall += len(ws)
    for w in ws: vmeta[w['sn_id']] = dict(recording=w['recording'], vehicle_day=w['vehicle_day'], city=w['city'], key=w['anchor_token'])
    vsub += sorted(ws, key=lambda w: H(w['anchor_token']))[:2]
assert len(vsub) == 16 and len({w['sn_id'] for w in tsub}) == 256
spec = dict(production_root='/root/autodl-tmp/autobot_prepare_v1', train_units=train_units, val_units=val_units, expected_train_samples=total, expected_val_samples=vall,
            train_subset_ids=[w['sn_id'] for w in tsub], val_subset_ids=[w['sn_id'] for w in vsub], val_meta=vmeta)
(S / 'smoke_spec.json').write_text(json.dumps(spec, indent=1))
rec = dict(rule=dict(train='units in mini_split.csv train order, incomplete units skipped, until >= 256 samples; subset = first 256 by ascending SHA-256("autobot-smoke-v1|" + "<recording>|<grid_timestamp_us>")',
                     validation='for each of the 8 validation vehicle-days: first 2 by ascending SHA-256("autobot-smoke-v1|" + <anchor_token>) (window identifier = anchor_token)'),
           train_units=train_units, skipped_incomplete_train_units_before_reaching_256=skipped, train_unit_samples=total, val_units=val_units, val_windows_total=vall,
           train_subset=[dict(key=tkey(w), sha256=H(tkey(w)), sn_id=w['sn_id']) for w in tsub], val_subset=[dict(key=w['anchor_token'], sha256=H(w['anchor_token']), sn_id=w['sn_id'], vehicle_day=w['vehicle_day'], city=w['city']) for w in vsub])
(S / 'smoke_subset_record.json').write_text(json.dumps(rec, indent=1)); print(train_units, total, val_units, vall, len(tsub), len(vsub), 'spec sha', hashlib.sha256((S / 'smoke_spec.json').read_bytes()).hexdigest())
