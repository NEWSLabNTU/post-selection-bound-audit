"""§1.3 (user-revised rule, 2026-10-27): first-batch association, local join of read-only server data.

Rule: cbound SHA == batch_index.bound_list_sha256; per file metadata.scenario_id == cbound.start_token;
metadata.log_name startswith recording_id + '_'; the cbound row's (recording_id, actual_anchor_timestamp_us,
actual_anchor_token) equals the A row; 1,416 one-to-one, no duplicates; consistent with the 8 known links."""
import base64
import csv
import gzip
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PASS = HERE.parent / 'readonly_pass' / 'stdout.jsonl'
INDEX = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_7_first_batch_limited_plan'
             r'\morning_readback_v0_1\results\batch_index.json')
A = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\outputs\full_v1_0_2_final'
         r'\train_anchors_stride_02s_cap500.csv.gz')
KNOWN = Path(r'D:\Codex\2026-10-23\task-5\h5_native_baseline_inputs_draft_v0_3\MAPPING_SOURCE_BINDINGS.json')


def sha(b): return hashlib.sha256(b).hexdigest()


rows = [json.loads(l) for l in PASS.read_text(encoding='utf-8').splitlines()]
index_raw = INDEX.read_bytes()
index = json.loads(index_raw)
checks, problems = {}, []

cb_row = next(r for r in rows if r['kind'] == 'cbound')
cb_raw = base64.b64decode(cb_row['b64'])
(HERE / 'train-s02-batch-0001.cbound.json').write_bytes(cb_raw)
checks['cbound_sha256'] = sha(cb_raw)
checks['cbound_sha_equals_bound_list_sha256'] = sha(cb_raw) == index['bound_list_sha256'] == cb_row['sha256']
cb = json.loads(cb_raw)
cb_rows = cb['rows']
checks['cbound_rows'] = len(cb_rows)
by_start = {}
for r in cb_rows:
    if r['start_token'] in by_start:
        problems.append(['duplicate cbound start_token', r['start_token']])
    by_start[r['start_token']] = r

scenes = [r for r in rows if r['kind'] == 'first_batch_scene']
checks['scene_files'] = len(scenes)
checks['scene_sha_matches_batch_index'] = sum(r['sha256'] == r['expected_sha256'] for r in scenes)
checks['scene_reads_stable'] = sum(bool(r.get('stable')) for r in scenes)

wanted = {(r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in cb_rows}
a_rows = {}
with gzip.open(A, 'rt', encoding='utf-8-sig', newline='') as handle:
    for line, x in enumerate(csv.DictReader(handle), 2):
        key = (x['recording_id'], int(x['actual_anchor_timestamp_us']))
        if key in wanted:
            if key in a_rows:
                problems.append(['duplicate A identity', list(key)])
            a_rows[key] = {'line': line, 'actual_anchor_token': x['actual_anchor_token'],
                           'eligible_vehicle_target_count': int(x['eligible_vehicle_target_count'])}
checks['a_sha256'] = sha(A.read_bytes())

association, used = [], set()
for r in scenes:
    sid = r['scenario_id']
    c = by_start.get(sid)
    if c is None:
        problems.append(['scenario_id has no cbound start_token', r['path'], sid]); continue
    key = (c['recording_id'], int(c['actual_anchor_timestamp_us']))
    a = a_rows.get(key)
    ok_log = str(r['log_name']).startswith(c['recording_id'] + '_')
    ok_a = a is not None and a['actual_anchor_token'] == c['actual_anchor_token']
    ok_name = Path(r['path']).name == 'sd_nuplan_v1.1_%s.pkl' % sid
    if not (ok_log and ok_a and ok_name):
        problems.append(['row mismatch', r['path'], sid, ok_log, ok_a, ok_name])
    if key in used:
        problems.append(['duplicate identity', list(key)])
    used.add(key)
    association.append({'path': r['path'], 'sha256': r['sha256'], 'scenario_id': sid, 'log_name': r['log_name'],
                        'sdc_id': r['sdc_id'], 'recording_id': c['recording_id'],
                        'actual_anchor_timestamp_us': int(c['actual_anchor_timestamp_us']),
                        'actual_anchor_token': c['actual_anchor_token'], 'a_csv_line': a['line'] if a else None,
                        'a_eligible_vehicle_target_count': a['eligible_vehicle_target_count'] if a else None})
checks['associated_rows'] = len(association)
checks['unique_identities'] = len(used)
checks['cbound_rows_all_used'] = used == wanted
checks['unique_paths'] = len({x['path'] for x in association})

known = json.loads(KNOWN.read_text(encoding='utf-8'))['existing_anchor_confirmations']
by_path = {x['path']: x for x in association}
known_rows = []
for k in known:
    got = by_path.get(k['source']['path'])
    same = got is not None and [got['recording_id'], got['actual_anchor_timestamp_us']] == [k['identity'][0], int(k['identity'][1])] \
        and got['sha256'] == k['source']['sha256'] and got['a_csv_line'] == k['existing_A_csv_row']
    known_rows.append({'identity': k['identity'], 'path': k['source']['path'], 'consistent': same})
checks['known_links'] = len(known_rows)
checks['known_links_consistent'] = sum(x['consistent'] for x in known_rows)
checks['a_registered_targets_first_batch'] = sum(x['a_eligible_vehicle_target_count'] or 0 for x in association)
closed = (checks['cbound_sha_equals_bound_list_sha256'] and checks['scene_files'] == 1416
          and checks['scene_sha_matches_batch_index'] == 1416 and checks['scene_reads_stable'] == 1416
          and checks['associated_rows'] == checks['unique_identities'] == checks['unique_paths'] == 1416
          and checks['cbound_rows'] == 1416 and checks['cbound_rows_all_used']
          and checks['known_links_consistent'] == checks['known_links'] == 8 and not problems)
out = {'rule': 'user-revised 2026-10-27 (start_token bridge)', 'status': 'CLOSED' if closed else 'NOT_CLOSED',
       'checks': checks, 'problems': problems, 'known_links': known_rows, 'association': association}
raw = json.dumps(out, ensure_ascii=False, indent=1).encode('utf-8')
(HERE / 'FIRST_BATCH_ASSOCIATION.json').write_bytes(raw)
print(json.dumps({'status': out['status'], 'checks': checks, 'problems': problems[:5]}, ensure_ascii=False, indent=1))
print('FIRST_BATCH_ASSOCIATION.json', sha(raw))
