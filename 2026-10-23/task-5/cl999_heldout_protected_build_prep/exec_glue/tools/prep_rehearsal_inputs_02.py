"""CL999A supplement 01 rehearsal inputs on 241 (version 02 of prep_rehearsal_inputs.py, which is kept).

Writes under RUN/input only:
  safe_keys.json, protected_receipt.json, exposure.json  - byte-identical to the r1 stand-ins (same construction);
  window_attributes.csv - dev stand-in for the protected build's per-window rows: window_id, recording_id,
                          vehicle_day, city (city = the dev table's city_stratum); no fold column;
  config_loader.json    - mode (dev_heldout_loader, standin): the held-out loader on the dev cache and ledgers; the read
                          roots are the cache and ledger directories only (no feature table, no folds file);
  config_real_standin.json - mode (heldout, real) over the same stand-ins, the approval copies under input/approval
                          and authorized split 'heldout_rehearsal_split'; used only for configuration-stage checks.
Reads eval_windows.csv (dev stand-in only), the three staged bindings and the staged CL965 retry stand-ins.
usage: python -I -B RUN/tools/prep_rehearsal_inputs_02.py RUN
"""
import csv
import hashlib
import io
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
SPEC_FROM_BINDING = ('cache_dir', 'cache_header_sha256', 'cache_header_canonical_sha256', 'cache_windows_sha256',
                     'ledger_dir', 'ledger_header_sha256', 'ledger_index_sha256', 'ledger_batch_size', 'split',
                     'tools_sha256', 'checkpoint_sha256', 'checkpoint_filename')
FIELDS = {'safe_keys_sha256': 'safe_keys_sha256', 'coverage': 'coverage', 'source': 'source'}
REAL_SPLIT = 'heldout_rehearsal_split'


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
    with (Path(features.pop()) / 'eval_windows.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    # r1 stand-ins, same construction (expected byte-identical to r1/input)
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
    # per-window attribute stand-in (no fold column)
    buf = io.StringIO(newline='')
    out = csv.writer(buf, lineterminator='\n')
    out.writerow(['window_id', 'recording_id', 'vehicle_day', 'city'])
    for row in sorted(rows, key=lambda r: r['window_id'].encode('utf-8')):
        out.writerow([row['window_id'], row['recording_id'], row['vehicle_day'], row['city_stratum']])
    attributes_entry = write('window_attributes.csv', buf.getvalue().encode('utf-8'))
    specs = {}
    for s in SYSTEMS:
        spec = {k: bindings[s]['inputs'][k] for k in SPEC_FROM_BINDING}
        spec['window_attributes_sha256'] = attributes_entry['sha256']
        specs[s] = spec
    roots = sorted({specs[s][k] for s in SYSTEMS for k in ('cache_dir', 'ledger_dir')})
    systems = {s: {'binding': entry(RETRY / f'binding_{s}.json'), 'handoff': entry(RETRY / f'handoff_{s}.bin'),
                   'receipt': entry(RETRY / 'receipts.json', select=s), 'heldout_inputs': specs[s]} for s in SYSTEMS}
    config = {
        'schema': 'cl999a-apply-config-v2', 'input_mode': 'dev_heldout_loader', 'handoff_mode': 'standin',
        'systems': systems, 'references': entry(RETRY / 'references.json'), 'reference_assets_dir': FINAL,
        'safe_keys': safe_entry, 'protected_receipt': receipt_entry, 'protected_receipt_fields': FIELDS,
        'exposure': exposure_entry, 'window_attributes': attributes_entry,
        'read_roots': roots, 'denied_probe': str(RUN / 'denied_probe.txt'),
    }
    raw = json.dumps(config, indent=1, sort_keys=True).encode('utf-8')
    config_entry = write('config_loader.json', raw)
    (RUN / 'input' / 'config_loader.sha256').write_text(config_entry['sha256'] + '\n', encoding='ascii')
    # real-mode configuration over the same stand-ins (configuration-stage checks only)
    real = json.loads(raw)
    real['input_mode'], real['handoff_mode'], real['authorized_split'] = 'heldout', 'real', REAL_SPLIT
    for s in SYSTEMS:
        real['systems'][s]['heldout_inputs']['split'] = REAL_SPLIT
    real['approval'] = {'draft': entry(RUN / 'input/approval/APPROVAL_RECORD_7B_DRAFT_v3.md'),
                        'signed': entry(RUN / 'input/approval/APPROVAL_RECORD_7B_SIGNED.md')}
    real_raw = json.dumps(real, indent=1, sort_keys=True).encode('utf-8')
    real_entry = write('config_real_standin.json', real_raw)
    print(json.dumps({'windows': len(rows), 'safe_keys': len(safe), 'days': len(days), 'read_roots': roots,
                      'config_loader_sha256': config_entry['sha256'], 'config_real_standin_sha256': real_entry['sha256'],
                      'safe_keys_sha256': safe_entry['sha256'], 'protected_receipt_sha256': receipt_entry['sha256'],
                      'exposure_sha256': exposure_entry['sha256'],
                      'window_attributes_sha256': attributes_entry['sha256']}, sort_keys=True))


if __name__ == '__main__':
    main()
