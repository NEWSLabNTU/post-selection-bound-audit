"""Item 4(1): freeze the cross-machine verification samples (names / ids only). Written BEFORE any comparison."""
import sys
sys.dont_write_bytecode = True
import hashlib, json
from pathlib import Path
P = Path('/root/autodl-tmp/autobot_prep_v1'); I = P / 'item4'; M = I / 'prod_manifests'; L = P / 'smoke/lists'
H = lambda k: hashlib.sha256(('autobot-crossmachine-v1|' + k).encode()).hexdigest()
unit = lambda d: 'mini_' + d.replace('|', '_').replace('.', '')
ledger = {(u['phase'], u['unit']): u for u in json.loads((M / 'unit_ledger.json').read_text())['units']}; ledger_utc = json.loads((M / 'unit_ledger.json').read_text())['utc']
cand = json.loads((M / 'TRAIN_CANDIDATES.json').read_text())['windows']; val = json.loads((M / 'VALIDATION_WINDOWS.json').read_text())['windows']
tkey = lambda w: f"{w['recording']}|{w['grid_timestamp_us']}"; vkey = lambda w: w['anchor_token']
selected_cache = {}
def final_selected(u, phase):
    if (phase, u) not in selected_cache: selected_cache[(phase, u)] = {w['anchor_token']: w for w in json.loads((L / f'{phase}__{u}__selected_windows.json').read_text())['windows']}
    return selected_cache[(phase, u)]
train = []; log = []; deferred = {}
for city in sorted({w['city'] for w in cand}):
    order = sorted([w for w in cand if w['city'] == city], key=lambda w: H(tkey(w))); got = 0
    for rank, w in enumerate(order):
        u = unit(w['vehicle_day']); st = ledger.get(('train', u))
        if not (st and st['complete']):
            log.append(dict(city=city, rank=rank + 1, key=tkey(w), sha256=H(tkey(w)), unit=u, decision='unit not complete (constraint 11) -> remaining slots of this city deferred')); deferred[city] = 2 - got; break
        fs = final_selected(u, 'train')
        if w['anchor_token'] not in fs:
            log.append(dict(city=city, rank=rank + 1, key=tkey(w), sha256=H(tkey(w)), unit=u, decision='skipped: not in the final selection (conversion failed or excluded by the daily cap)')); continue
        x = fs[w['anchor_token']]; got += 1
        train.append(dict(role='train', city=city, key=tkey(w), sha256=H(tkey(w)), rank_in_city=rank + 1, unit=u, vehicle_day=w['vehicle_day'], recording=w['recording'], db=w['db'], anchor_token=w['anchor_token'], sn_id=x['sn_id'], export_file=x['export_file']))
        log.append(dict(city=city, rank=rank + 1, key=tkey(w), sha256=H(tkey(w)), unit=u, decision='TAKEN'))
        if got == 2: break
vorder = sorted(val, key=lambda w: H(vkey(w))); vsel = [vorder[0]]; second = next(w for w in vorder[1:] if w['city'] != vorder[0]['city']); vsel.append(second); vout = []
for w in vsel:
    u = unit(w['vehicle_day']); assert ledger[('validation', u)]['complete']; x = final_selected(u, 'validation')[w['anchor_token']]
    vout.append(dict(role='validation', city=w['city'], key=vkey(w), sha256=H(vkey(w)), rank=vorder.index(w) + 1, unit=u, vehicle_day=w['vehicle_day'], recording=w['recording'], db=w['db'], anchor_token=w['anchor_token'], sn_id=x['sn_id'], export_file=x['export_file']))
res = dict(rule=dict(salt='autobot-crossmachine-v1', order='ascending SHA-256("autobot-crossmachine-v1|" + key)', train_key='"<recording>|<grid_timestamp_us>" (grid time of the anchor from TRAIN_CANDIDATES.json)',
                     validation_key='anchor_token (the window identifier; the manifests carry no separate window-id field)', train='per city: walk the order, skip candidates not in the final selection, take the first 2 finally selected; stop and defer when a candidate sits in an incomplete unit',
                     validation='first 2 in the order from different cities (second one moved on to the first window of another city if needed)'),
           ledger_utc=ledger_utc, train_candidates=len(cand), validation_windows=len(val), samples=train + vout, train_taken=len(train), train_deferred_slots=deferred, validation_taken=len(vout), validation_second_was_shifted=(vorder.index(second) != 1), walk_log=log,
           dbs=sorted({s['db'] for s in train + vout}))
(I / 'crossmachine_samples.json').write_text(json.dumps(res, indent=1)); sha = hashlib.sha256((I / 'crossmachine_samples.json').read_bytes()).hexdigest(); (I / 'crossmachine_samples.sha256').write_text(sha + '\n')
print('train taken', len(train), 'deferred', deferred, 'val', [(v['city'], v['rank']) for v in vout]); [print(s['role'], s['city'], s['unit'], s['db'], s['rank_in_city'] if 'rank_in_city' in s else s['rank']) for s in train + vout]; print('dbs', res['dbs']); print('sha256', sha)
for l in log: print(l['city'], l['rank'], l['unit'], l['decision'][:40])
