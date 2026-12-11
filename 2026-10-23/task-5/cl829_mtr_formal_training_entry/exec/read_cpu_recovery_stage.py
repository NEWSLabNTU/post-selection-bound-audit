"""Verify one completed stage from the persisted local SSH receipt."""

import hashlib
import json
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
host, tag = sys.argv[1:]
if host not in ('241', '243') or not re.fullmatch('[a-z0-9_]+', tag):
    raise ValueError('Stage name is not in the current CPU task scope')
records = HERE / 'records' / ('cpu_job_' + host + '_' + tag)
log = records / 'ssh_log' / ('0001_10.4.42.' + host)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


meta = json.loads((log / 'meta.json').read_bytes())
for name in ('stdout', 'stderr'):
    if meta[name + '_sha256'] != sha(log / (name + '.txt')):
        raise ValueError('Wrapper output bytes differ')
request_sha = sha(records / 'request_source.sh')
if meta['request_sha256'] != request_sha or meta['rc'] != 0:
    raise ValueError('Remote request differs or did not end with wrapper status 0')
lines = (log / 'stdout.txt').read_text(encoding='utf-8').splitlines()


def one_json(prefix):
    matches = [json.loads(line[len(prefix):]) for line in lines if line.startswith(prefix)]
    if len(matches) != 1:
        raise ValueError('Missing or repeated record: ' + prefix)
    return matches[0]


durable = one_json('DURABLE_CPU_JOB_EXIT ')
if (durable['tag'] != tag or durable['host'] != host or durable['exit_code'] != 0
        or durable['program_sha256'] != sha(records / 'program.py')):
    raise ValueError('Durable record not bound to the actual submitted program')
if (log / 'stderr.txt').stat().st_size:
    stderr = (log / 'stderr.txt').read_text(encoding='utf-8')
    print('CPU_STAGE_STDERR', stderr)
result = {'host': host, 'stage': tag, 'program_sha256': durable['program_sha256'],
          'request_sha256': request_sha, 'stdout_sha256': meta['stdout_sha256'], 'date': meta['end'],
          'pid': durable['pid']}
if tag == 'womd_membership_full_v1':
    records_json = [json.loads(line) for line in lines if line.startswith('{')]
    progress = [row for row in records_json if 'root_id' in row]
    terminal = [row for row in records_json if 'membership' in row]
    if (len(progress) != 100 or len({row['root_id'] for row in progress}) != 100 or
            sum(row['reference'] for row in progress) != 486484 or sum(row['mtr'] for row in progress) != 486991 or
            sum(row['mtr_only'] for row in progress) != 507 or any(row['reference_only'] for row in progress)):
        raise ValueError('WOMD joined populations differ from the governing dispatch')
    if (len(terminal) != 1 or terminal[0]['dataset'] != 'womd' or terminal[0]['membership']['rows'] != 486484 or
            set(terminal[0]['orders']) != {'20261006', '20261007', '20261008'} or
            any(row['rows'] != 486484 for row in terminal[0]['orders'].values())):
        raise ValueError('WOMD membership/order production record otherwise incomplete')
    result['membership'] = terminal[0]
    (spec_sha,) = [line.split()[-1] for line in lines if line.startswith('MEMBERSHIP_SPEC_SHA256 ')]
    (complete_sha,) = [line.split()[-1] for line in lines if line.startswith('MEMBERSHIP_COMPLETE_FILE_SHA256 ')]
    result.update(spec_sha256=spec_sha, complete_sha256=complete_sha)
elif tag == 'cluster_prepare_v1':
    result['spec_sha256'] = sha(records / 'cluster_input_spec.json')
    if one_json('CLUSTER_INPUT_SPEC ')['sha256'] != result['spec_sha256']:
        raise ValueError('Prepared clustering spec receipt differs')
elif tag == 'cluster_extract_v1':
    endpoints = one_json('CLUSTER_ENDPOINTS_COMPLETE ')
    expected_rows = 486484 if host == '241' else 705832
    if endpoints['member_rows'] != expected_rows or endpoints['shape'] != [endpoints['vehicle_endpoints'], 2]:
        raise ValueError('Endpoint population or shape differs')
    result['endpoint'] = endpoints
    (endpoint_sha,) = [line.split()[-1] for line in lines if line.startswith('ENDPOINT_RECEIPT_SHA256 ')]
    result['endpoint_sha256'] = endpoint_sha
elif 'fit' in tag:
    result['fit'] = one_json('CLUSTER_FIT_COMPLETE ')
    if result['fit']['seed'] != 20261201 or result['fit']['random_state_explicit'] != ('explicit' in tag):
        raise ValueError('Fitting seed or fallback mode differs')
elif 'compare' in tag:
    result['comparison'] = one_json('CLUSTER_PAIR_COMPARISON ')
    if type(result['comparison']['bitwise_equal']) is not bool:
        raise ValueError('Comparison receipt has no clear equality result')
else:
    raise ValueError('Unknown stage for completed readback')
print('CPU_RECOVERY_STAGE', json.dumps(result, sort_keys=True))
