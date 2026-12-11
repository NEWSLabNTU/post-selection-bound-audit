"""CL674 build_expected r2 (added comparison; build_expected.py 282926ce and its first V1 result stay as they are).

Reason and ruling: the frozen builder took each training shard's expected one-level name under converted_v2 from the CL213 running
config's train_data_path ('training-00008'); the 241 listing (#117) shows 100 directories named by shard number ('00008'), and
records/diag_v1_names_run1.txt shows they equal CL211's per-shard table exactly. User ruling RULING_2026-11-27_cl674_v1_rerun.md
item 1: keep the first V1 result as a finding; run an added comparison whose expected source - chosen AFTER seeing the result - is
the shard number in CL211's per-shard table; run once on the saved output, nothing sent to 241 again.

Only change against build_expected.py: expected_converted_v2_name = the CL211 table's shard number (for rows without a CL211 row,
None). Every other field, source and check is identical (it reuses the r1 JSON and rewrites only that field).
usage: python -I -B build_expected_r2.py <r1 expected json> <new output json>
"""
import json
import pathlib
import sys

src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
data = json.loads(src.read_text(encoding='utf-8'))
changed = 0
for shard, row in data['training']['rows'].items():
    new = shard if 'cl211' in row else None
    if row.get('expected_converted_v2_name') != new:
        changed += 1
    row['expected_converted_v2_name_r1'] = row.get('expected_converted_v2_name')
    row['expected_converted_v2_name'] = new
data['r2'] = dict(source_of_expected_name='CL211 per-shard table shard number (REPORT_CL211.md lines 99-198)',
                  chosen_after_seeing_result=True, ruling='RULING_2026-11-27_cl674_v1_rerun.md item 1', rows_changed=changed,
                  r1_json=str(src))
out.write_text(json.dumps(data, indent=1, sort_keys=True) + '\n', encoding='utf-8')
print('rows %d, expected names changed %d' % (len(data['training']['rows']), changed))
