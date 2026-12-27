"""Acceptance rows 1 and 2: compare the new configuration key by key with seed 08's candidate and with seed 07's two device fields.
Prints every differing key with both raw values, then one line per property; exit 0 only when all hold.  Reads only.
usage: python -B check_config.py --base 08_CANDIDATE --ref07 07_CANDIDATE --new NEW --application A --registration REG --base-application A1 --base-registration REG1 [--site READ_state.txt]"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
for k in ('base', 'ref07', 'new', 'application', 'registration', 'base-application', 'base-registration'):
    ap.add_argument('--' + k, type=Path, required=True)
ap.add_argument('--site', type=Path)
a = ap.parse_args()
DEVICE = {'fields.gpu_bus_id.value', 'fields.required_process_env.value.CUDA_VISIBLE_DEVICES'}
OWN = {'fields.controlled_stop.value.control_path', 'fields.formal_run_application.value.path', 'fields.formal_run_application.value.sha256', 'fields.output_dir.value',
       'fields.run_identity.value', 'mtr.mount_status_path', 'mtr.registration.path', 'mtr.registration.sha256', 'mtr.replica.path'}
R, ID = '/tmp3/thsxw_mtr_formal', 'cl829-mtr-nuplan-s20261008'
NEW, CTRL = ID + '-a0002', R + '/control/' + ID + '-gpu1/'


def flat(x, at=''):
    if isinstance(x, dict) and x:
        return {k: v for n, y in x.items() for k, v in flat(y, at + '.' + n if at else n).items()}
    if isinstance(x, list) and x:
        return {k: v for n, y in enumerate(x) for k, v in flat(y, '%s[%d]' % (at, n)).items()}
    return {at: x}


load = lambda p: json.loads(p.read_bytes())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
base, ref, new = flat(load(a.base)), flat(load(a.ref07)), flat(load(a.new))
gone = object()
diff = sorted(k for k in set(base) | set(new) if base.get(k, gone) != new.get(k, gone) or type(base.get(k, gone)) is not type(new.get(k, gone)))
print('KEYS base %d new %d differ %d' % (len(base), len(new), len(diff)))
for k in diff:
    print('DIFF %s\n   old %s\n   new %s' % (k, json.dumps(base.get(k, '(absent)')), json.dumps(new.get(k, '(absent)'))))
rows = []


def prop(name, ok, note=''):
    rows.append(bool(ok))
    print('%s %s %s' % ('HOLDS' if ok else 'VIOLATED', name, note))


prop('C1 only the two device fields and the nine path/identity fields differ', set(diff) == DEVICE | OWN,
     'unexpected %s, missing %s' % (sorted(set(diff) - DEVICE - OWN), sorted((DEVICE | OWN) - set(diff))))
prop('C2 both device fields equal seed 07, character for character', all(new.get(k) == ref.get(k) and isinstance(ref.get(k), str) for k in DEVICE),
     json.dumps({k: new.get(k) for k in sorted(DEVICE)}))
own = {'fields.controlled_stop.value.control_path': CTRL + 'controlled_stop.json', 'fields.formal_run_application.value.path': CTRL + a.application.name,
       'fields.formal_run_application.value.sha256': sha(a.application), 'fields.output_dir.value': R + '/runs/' + NEW, 'fields.run_identity.value': NEW,
       'mtr.mount_status_path': CTRL + 'mount_lost_a0002.json', 'mtr.registration.path': CTRL + a.registration.name, 'mtr.registration.sha256': sha(a.registration),
       'mtr.replica.path': '/home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/a0002'}
prop('C3 the nine fields name the new attempt and the delivered files', all(new.get(k) == v for k, v in own.items()), 'wrong %s' % sorted(k for k, v in own.items() if new.get(k) != v))
prop('C4 seed and data-order seed 20261008, no restart record, order and samples of seed 08',
     new.get('fields.seed.value') == new.get('fields.data_order_seed.value') == 20261008 and new.get('fields.required_process_env.value.PYTHONHASHSEED') == '20261008'
     and new.get('mtr.restart', gone) is None and all(new.get(k) == base[k] for k in ('mtr.order.sha256', 'mtr.order.path', 'fields.frozen_h_manifest.value.sha256', 'fields.frozen_h_manifest.value.path')))
d1, d2 = flat(load(a.base_application)), flat(load(a.application))
moved = sorted(k for k in set(d1) | set(d2) if d1.get(k, gone) != d2.get(k, gone))
row, = load(a.application)['runs']
doc = load(a.new)['fields']
prop('C5 application: only identity, output and stop path changed, and its row equals the configuration',
     moved == ['runs[0].controlled_stop.control_path', 'runs[0].output_dir', 'runs[0].run_identity'] and all(doc[k]['value'] == v for k, v in row.items()), str(moved))
g1, g2 = load(a.base_registration), load(a.registration)
prop('C6 attempt list: the new attempt appended, everything else equal', g2['attempt_ids'] == g1['attempt_ids'] + [NEW] and {k: v for k, v in g1.items() if k != 'attempt_ids'}
     == {k: v for k, v in g2.items() if k != 'attempt_ids'}, json.dumps(g2['attempt_ids']))
if a.site:
    seen = [[x.strip() for x in y.split(',')] for y in a.site.read_text(encoding='utf-8').splitlines() if y.startswith('1, GPU-')]
    prop('C7 GPU1 read on 142 carries these two values', len(seen) == 1 and seen[0][1] == new.get('fields.required_process_env.value.CUDA_VISIBLE_DEVICES')
         and seen[0][2] == new.get('fields.gpu_bus_id.value'), json.dumps(seen))
print('CONFIG_CHECK %s %d/%d' % ('PASS' if all(rows) else 'FAIL', sum(rows), len(rows)))
sys.exit(0 if all(rows) else 1)
