"""Local evidence accounting only; requires the real read gate already closed."""
import json
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parent
BASE = OUT.parent
sys.path.insert(0, str(BASE))
import k_read1_common_v4 as c
import k_read1_runner_v4 as runner

policy_path = c.HANDOFF / 'config' / 'execution_policy.json'
policy = json.loads(policy_path.read_bytes())
entry = policy['k_read1_fv2rd']
assert entry['execution_forbidden'] is True
assert entry['status'] == 'CLOSED_PENDING_RESULT'
assert all(entry[key] is False for key in c.AUTH)
assert policy['k_read1_fv2up']['status'] == 'PASS'
plan, spec = c.load_plan({'path': str(BASE/'FULL_V2_V4/full_v2_read_plan_v4.json'),
                        'sha256': '4ab39c64044045e25b9d47237cca0f948f97ea3ef73c5946c01a9e2132829bcc'})
record = c.record_path(plan)
summary = json.loads((record/'SUMMARY.json').read_bytes())
raw = (record/'stdout.bin').read_bytes()
envelope = json.loads(raw)
assert summary['stdout_sha256'] == c.digest(raw)
assert (record/'stderr.bin').stat().st_size == 0
status, report_bytes = runner.validate_result(raw, plan)
assert status == summary['status']
assert (record/'report.json').read_bytes() == report_bytes
assert c.digest(report_bytes) == envelope['report_sha256']
report = json.loads(report_bytes)
acceptance = json.loads((record/'D2_CERTIFICATE_ACCEPTANCE.json').read_bytes())
from verify_read1_d2_certificate_v2 import compare, read_certificate
assert c.canon(compare(report, spec, read_certificate(plan['timeline_certificate']))) == (record/'D2_CERTIFICATE_ACCEPTANCE.json').read_bytes()
frames = sum(row['timeline_row_count'] for row in report['timeline_counts'])
unique_shards = len(spec['db_files'])
d2_visits = sum(row['role'] in spec['d2_roles'] for row in spec['db_files'])
visits = unique_shards + d2_visits
seconds = envelope['reader_seconds']
findings = [row for row in report['d4_missing_ego_pose'] if row['missing_count']]
assert len(report['d4_missing_ego_pose']) == len(spec['parents'])
metrics = {
    'status': status, 'reader_exit': envelope['reader_exit'],
    'reader_seconds': seconds, 'reader_limit_seconds': plan['reader_seconds'],
    'parent_count': len(spec['parents']), 'roles': dict(Counter(x['role'] for x in spec['parents'])),
    'unique_shards': unique_shards, 'D2_shard_visits': d2_visits, 'D4_shard_visits': unique_shards,
    'total_shard_visits': visits, 'D2_timeline_frames': frames,
    'D2_grid_count': len(report['d2_anchor_rows']),
    'D2_certificate_status': acceptance['status'], 'D2_parent_count': acceptance['parent_count'],
    'D2_mismatch_parent_count': len(acceptance['mismatches']),
    'D4_parent_count': len(report['d4_missing_ego_pose']),
    'D4_missing_parent_count': len(findings),
    'D4_missing_row_count': sum(x['missing_count'] for x in findings),
    'amortized_seconds_per_unique_shard': seconds/unique_shards,
    'amortized_seconds_per_shard_visit': seconds/visits,
    'amortized_microseconds_per_D2_frame': seconds/frames*1e6,
    'individual_shard_or_frame_timing_available': False,
    'timing_denominators_note': 'Reader wall includes both D2 and D4, imports and output; these are amortized ratios, not individual shard measurements.',
    'report_bytes': len(report_bytes), 'report_sha256': c.digest(report_bytes),
    'report_cap_bytes': c.REPORT_CAP, 'stdout_bytes': len(raw), 'stdout_sha256': c.digest(raw),
    'stderr_bytes': 0, 'summary_sha256': c.sha(record/'SUMMARY.json'),
    'acceptance_sha256': c.sha(record/'D2_CERTIFICATE_ACCEPTANCE.json'),
    'local_started_at': summary['local_started_at'], 'local_finished_at': summary['local_finished_at'],
    'server_started_at': summary['server_started_at'], 'server_finished_at': summary['server_finished_at'],
    'closed_before_evidence_inspection': True, 'at_utc': c.utc()
}
c.new_json(OUT/'READ_ACCEPTANCE_AND_METRICS_V1.json', metrics)
c.new_json(OUT/'D4_PARENT_COUNTS_V1.json', {'rows': report['d4_missing_ego_pose']})
c.new_json(OUT/'D2_PARENT_ACCEPTANCE_V1.json', {k:v for k,v in acceptance.items() if k != 'mapping_records'})
print(json.dumps(metrics, indent=2))
