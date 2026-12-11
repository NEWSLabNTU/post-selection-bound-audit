"""Local analysis of the read-only localisation output: patterns, values, scenes, recordings."""
import collections
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CB = Path(r'D:\Codex\2026-10-23\task-5\readonly_h5_inputs_and_filelock_20261026\originals\runtime'
          r'\task_D_batch6_recovery_v0_5_attempt1\train-s02-batch-0006\scenes\index\conversion_binding.json')
R = {}
for line in (HERE / 'stdout.jsonl').read_text(encoding='utf-8').splitlines():
    row = json.loads(line)
    R[row['kind']] = row
REF = json.loads((HERE.parent / 'final/files/product/verification.json').read_text(encoding='utf-8'))['reference_signature']
cb_raw = CB.read_bytes()
assert hashlib.sha256(cb_raw).hexdigest() == '2bb4283af70336f675e4cdbbb2664a17f63fd62275c22bc16cc323c5a5720869'
by_start = {r['start_token']: r for r in json.loads(cb_raw)['rows']}
rows = R['mismatches']['rows']
per_scene = R['full']['per_scene']
patterns = collections.Counter(json.dumps([[d['key'], d['reference'], d['actual']] for d in r['diffs']]) for r in rows)
values = collections.Counter(json.dumps(d['actual_value']) for r in rows for d in r['diffs'])
scenes = collections.Counter(r['scenario_id'] for r in rows)
scene_rows = []
for sid, n in sorted(scenes.items(), key=lambda x: (-x[1], x[0])):
    c = by_start.get(sid)
    scene_rows.append({'scenario_id': sid, 'mismatched_records': n, 'records_in_scene': per_scene[sid],
                       'all_records_in_scene': n == per_scene[sid], 'recording_id': c['recording_id'] if c else None,
                       'actual_anchor_timestamp_us': c['actual_anchor_timestamp_us'] if c else None})
recordings = collections.Counter(s['recording_id'] for s in scene_rows)
rec_records = collections.Counter()
for r in rows:
    rec_records[by_start[r['scenario_id']]['recording_id']] += 1
all_recordings = collections.Counter(r['recording_id'] for r in by_start.values())
out = {
    'mismatch_records': len(rows), 'patterns': [{'pattern': json.loads(k), 'records': v} for k, v in patterns.items()],
    'actual_values': {k: v for k, v in values.items()},
    'provenance_pair_matches': sum(bool(r['provenance'] and r['provenance']['pair_matches']) for r in rows),
    'scenes_with_mismatch': len(scenes), 'scenes_total': len(per_scene),
    'scenes_all_records_mismatch': sum(s['all_records_in_scene'] for s in scene_rows),
    'scenes_partial_mismatch': sum(not s['all_records_in_scene'] for s in scene_rows),
    'recordings_with_mismatch': len(recordings), 'recordings_total': len(all_recordings),
    'per_recording': [{'recording_id': k, 'scenes_with_mismatch': recordings[k], 'mismatched_records': rec_records[k],
                       'scenes_in_batch': all_recordings[k]} for k in sorted(recordings)],
    'per_scene': scene_rows,
    'records': [{'group': r['group'], 'scenario_id': r['scenario_id'], 'center_objects_id': r['center_objects_id'],
                 'recording_id': by_start[r['scenario_id']]['recording_id'],
                 'diffs': r['diffs'], 'n_valid_slots': (r['provenance'] or {}).get('n_valid_slots')} for r in rows],
    'sample': {'groups': R['sample']['groups'], 'signature_equals_reference': R['sample']['signature_equals_reference'],
               'differing_groups': [{'group': o['group'], 'kalman_difficulty': o['signature']['kalman_difficulty'],
                                     'other_keys_equal_reference': {k: v for k, v in o['signature'].items() if k != 'kalman_difficulty'}
                                     == {k: v for k, v in REF.items() if k != 'kalman_difficulty'}}
                                    for o in R['sample']['first_others']]},
    'files_unchanged_during_read': R['file_stat_unchanged']['unchanged'],
}
raw = json.dumps(out, indent=1).encode('utf-8')
(HERE / 'LOCATE_RESULT.json').write_bytes(raw)
print(json.dumps({k: out[k] for k in ('mismatch_records', 'patterns', 'actual_values', 'provenance_pair_matches', 'scenes_with_mismatch',
                                      'scenes_total', 'scenes_all_records_mismatch', 'scenes_partial_mismatch',
                                      'recordings_with_mismatch', 'recordings_total')}, indent=0))
print([(s['scenario_id'], s['mismatched_records'], s['records_in_scene']) for s in scene_rows[:12]])
print('per_recording', [(p['recording_id'], p['scenes_with_mismatch'], p['mismatched_records'], p['scenes_in_batch']) for p in out['per_recording']])
print('sample', out['sample']['groups'], out['sample']['signature_equals_reference'], [g['group'] for g in out['sample']['differing_groups']])
print('LOCATE_RESULT.json', hashlib.sha256(raw).hexdigest())
