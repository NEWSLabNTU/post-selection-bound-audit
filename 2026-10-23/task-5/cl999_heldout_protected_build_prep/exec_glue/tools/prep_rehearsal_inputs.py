"""CL999A rehearsal inputs on 241: stand-in safe keys, protected receipt and exposure, and the driver config.

The stand-ins reproduce what the CL965 rehearsal entry used in place of the protected builder and the exposure
pipeline: every one of the 2,915 dev label-free windows qualified, and the synthetic exposure record that entry built
(pipeline digest = apply_dev_retry.py). Reads only eval_windows.csv, the three staged bindings and the staged
stand-in inputs of the CL965 retry. Writes only under RUN/input.

usage: python -I -B RUN/tools/prep_rehearsal_inputs.py RUN
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

RUN = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(RUN / 'code'))
from anchor_keys_v1 import key as anchor_key  # noqa: E402  (bound stage-2 serializer, staged and digest-checked)

RETRY = Path('/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/input')
FINAL = '/home/thsxw/cl131/policy_real_cl231/runs/own/final'
SYSTEMS = ('20261006', '20261007', '20261008')
REHEARSED_ENTRY_SHA = 'c66dd89c2e9a207be691789e35ac3a054e0f7b6a505c312189870fa148c0d009'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write(name, data):
    path = RUN / 'input' / name
    with path.open('xb') as handle:
        handle.write(data)
    return {'path': str(path), 'sha256': sha(data)}


def entry(path, select=None):
    out = {'path': str(path), 'sha256': sha(Path(path).read_bytes())}
    if select is not None:
        out['select'] = select
    return out


def main():
    bindings = {s: json.loads((RETRY / f'binding_{s}.json').read_bytes()) for s in SYSTEMS}
    features = {b['inputs']['features_dir'] for b in bindings.values()}
    if len(features) != 1:
        raise SystemExit('bindings name different feature tables')
    features_dir = features.pop()
    with (Path(features_dir) / 'eval_windows.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    safe = []
    for row in rows:
        recording, timestamp, track = row['window_id'].split('|')
        safe.append({'key': anchor_key(recording, int(timestamp), track), 'qualified': True})
    safe.sort(key=lambda item: item['key'].encode('utf-8'))
    safe_raw = json.dumps(safe, ensure_ascii=False).encode('utf-8')
    safe_entry = write('safe_keys.json', safe_raw)
    receipt = {'source': 'dev-standin: all CL965 dev label-free windows qualified', 'safe_keys_sha256': sha(safe_raw),
               'coverage': {'expected': len(safe), 'observed': len(safe), 'partial_excluded': 0, 'qualified': len(safe)}}
    receipt_entry = write('protected_receipt.json', json.dumps(receipt, sort_keys=True).encode('utf-8'))
    days = sorted(set((row['city_stratum'], row['vehicle_day']) for row in rows))
    exposure = {'pipeline_sha256': REHEARSED_ENTRY_SHA, 'source': 'synthetic', 'tight_hit_keys': [], 'wide_hit_keys': [],
                'daily_flags': [{'day': list(day), 'vehicle_seen_dev': None, 'vehicle_seen_training': None,
                                 'date_seen_dev': None, 'same_city_date_seen_training': None} for day in days]}
    exposure_entry = write('exposure.json', json.dumps(exposure, sort_keys=True).encode('utf-8'))
    roots = sorted({b['inputs'][k] for b in bindings.values() for k in ('features_dir', 'cache_dir', 'ledger_dir', 'folds_csv')})
    config = {
        'schema': 'cl999a-apply-config-v1', 'input_mode': 'dev_rehearsal', 'handoff_mode': 'standin',
        'systems': {s: {'binding': entry(RETRY / f'binding_{s}.json'), 'handoff': entry(RETRY / f'handoff_{s}.bin'),
                        'receipt': entry(RETRY / 'receipts.json', select=s)} for s in SYSTEMS},
        'references': entry(RETRY / 'references.json'), 'reference_assets_dir': FINAL,
        'safe_keys': safe_entry, 'protected_receipt': receipt_entry, 'exposure': exposure_entry,
        'read_roots': roots, 'denied_probe': str(RUN / 'denied_probe.txt'),
    }
    raw = json.dumps(config, indent=1, sort_keys=True).encode('utf-8')
    config_entry = write('config.json', raw)
    (RUN / 'input' / 'config.sha256').write_text(config_entry['sha256'] + '\n', encoding='ascii')
    print(json.dumps({'windows': len(rows), 'safe_keys': len(safe), 'days': len(days), 'read_roots': roots,
                      'config_sha256': config_entry['sha256'], 'safe_keys_sha256': safe_entry['sha256'],
                      'protected_receipt_sha256': receipt_entry['sha256'],
                      'exposure_sha256': exposure_entry['sha256']}, sort_keys=True))


if __name__ == '__main__':
    main()
