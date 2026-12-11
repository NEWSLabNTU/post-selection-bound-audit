"""CL417 step 4 (registry part): from the train-pool and dev-full recording lists only, build the two deletion unions of design §5.3
(all training vehicle-days of the block's IDs, plus every training vehicle-day on any of the block's dev dates, any ID, any city) and
compare every count with the registered numbers.  Reads no truth, labels or results."""
import csv, hashlib, json, sys
SPL = r'D:/Codex/NewsLab RTX5090/数据集/split_registration_v2/splits/'
FILES = {'train': (SPL + 'train_pool_v2_recordings.csv', 'ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b'),
         'dev_full': (SPL + 'development_v2_full_recordings.csv', '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df')}
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
for k, (p, want) in FILES.items():
    got = sha(p)
    if got != want: sys.exit('STOP: %s SHA %s != %s' % (k, got, want))
train = list(csv.DictReader(open(FILES['train'][0], encoding='utf-8')))
dev = list(csv.DictReader(open(FILES['dev_full'][0], encoding='utf-8')))
vid = lambda vd: int(vd.split('_veh-')[1])
date = lambda vd: vd.split('_veh-')[0]
BLOCKS = {'X': [12, 16, 17, 26, 38], 'Y': [35, 47]}
REG = {'M_X': {'del': (22, 69, 1006), 'keep': (117, 495, 4309), 'by_id': 21, 'extra': ['2021.06.14_veh-35']},
       'M_Y': {'del': (23, 81, 1184), 'keep': (116, 483, 4131), 'by_id': 21, 'extra': ['2021.06.28_veh-26', '2021.06.28_veh-38']}}
out = {'inputs': {k: {'path': p, 'sha256': w} for k, (p, w) in FILES.items()}, 'arms': {}}
assert len(train) == 564 and len({r['recording_id'] for r in train}) == 564
allvd = sorted({r['vehicle_day'] for r in train})
ok = True
for arm, blk in (('M_X', 'X'), ('M_Y', 'Y')):
    ids = BLOCKS[blk]
    dev_dates = sorted({date(r['vehicle_day']) for r in dev if vid(r['vehicle_day']) in ids})
    by_id = sorted({r['vehicle_day'] for r in train if vid(r['vehicle_day']) in ids})
    by_date = sorted({r['vehicle_day'] for r in train if date(r['vehicle_day']) in dev_dates})
    deleted = sorted(set(by_id) | set(by_date))
    extra = sorted(set(deleted) - set(by_id))
    drec = [r for r in train if r['vehicle_day'] in set(deleted)]
    krec = [r for r in train if r['vehicle_day'] not in set(deleted)]
    d = (len(deleted), len(drec), sum(int(r['db_shards']) for r in drec))
    k = (len(allvd) - len(deleted), len(krec), sum(int(r['db_shards']) for r in krec))
    reg = REG[arm]
    checks = {'deleted_vd_rec_shards': [d, reg['del'], d == reg['del']], 'kept_vd_rec_shards': [k, reg['keep'], k == reg['keep']],
              'by_id_vehicle_days': [len(by_id), reg['by_id'], len(by_id) == reg['by_id']], 'extra_by_date': [extra, reg['extra'], extra == reg['extra']]}
    ok &= all(c[2] for c in checks.values())
    out['arms'][arm] = {'block': blk, 'ids': ids, 'block_dev_dates': dev_dates, 'deleted_vehicle_days': deleted,
                        'deleted_recordings': sorted(r['recording_id'] for r in drec), 'checks': checks}
    print(arm, json.dumps(checks))
out['all_equal'] = ok
data = json.dumps(out, indent=1, sort_keys=True).encode() + b'\n'
open('lists/DELETION_SETS.json', 'wb').write(data)
print('ALL_EQUAL', ok, 'DELETION_SETS.json', hashlib.sha256(data).hexdigest())
