"""§1.4 dev allow-list (file, path, SHA, scenario_id) from the read-only server pass.
Also joins scenario_id to the local dev cbound copy (start_token) for reference; no data definition changes."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PASS = HERE.parent / 'readonly_pass' / 'stdout.jsonl'
CBOUND = Path(r'D:\Codex\2026-10-23\task-5\readonly_h5_inputs_and_filelock_20261026\originals\runtime'
              r'\task_D_dev_conversion_2026-10-23_v1\lists\dev2915.cbound.json')


def sha(b): return hashlib.sha256(b).hexdigest()


rows = [json.loads(l) for l in PASS.read_text(encoding='utf-8').splitlines()]
dev = [r for r in rows if r['kind'] == 'dev_scene']
cb_raw = CBOUND.read_bytes()
assert sha(cb_raw) == '7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d'
by_start = {r['start_token']: r for r in json.loads(cb_raw)['rows']}
allow, problems = [], []
for r in dev:
    if 'error' in r or 'load_error' in r or not r.get('stable'):
        problems.append(['read problem', r.get('path'), r.get('error') or r.get('load_error')])
        continue
    if r['name'] != 'sd_nuplan_v1.1_%s.pkl' % r['scenario_id']:
        problems.append(['file name differs from scenario_id', r['path']])
    c = by_start.get(r['scenario_id'])
    allow.append({'file': r['name'], 'path': r['path'], 'sha256': r['sha256'], 'bytes': r['bytes'],
                  'scenario_id': r['scenario_id'],
                  'reference_only': {'cbound_recording_id': c['recording_id'] if c else None,
                                     'cbound_actual_anchor_timestamp_us': c['actual_anchor_timestamp_us'] if c else None,
                                     'log_name_starts_with_recording_id': bool(c) and str(r['log_name']).startswith(c['recording_id'] + '_'),
                                     'sdc_id': r['sdc_id']}})
summary = {
    'files': len(dev), 'allowlist_rows': len(allow), 'unique_paths': len({a['path'] for a in allow}),
    'unique_sha256': len({a['sha256'] for a in allow}), 'unique_scenario_id': len({a['scenario_id'] for a in allow}),
    'total_bytes': sum(a['bytes'] for a in allow),
    'cbound_sha256': sha(cb_raw), 'cbound_start_token_matches': sum(a['reference_only']['cbound_recording_id'] is not None for a in allow),
    'log_name_prefix_matches': sum(a['reference_only']['log_name_starts_with_recording_id'] for a in allow),
    'sdc_id_values': sorted({a['reference_only']['sdc_id'] for a in allow}),
    'problems': problems,
}
doc = {'schema': 'cl61-dev-allowlist-v1', 'root': '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1',
       'summary': summary, 'rows': allow}
raw = json.dumps(doc, ensure_ascii=False, indent=1).encode('utf-8')
(HERE / 'DEV_ALLOWLIST.json').write_bytes(raw)
print(json.dumps(summary, indent=1)[:1500])
print('DEV_ALLOWLIST.json', sha(raw))
