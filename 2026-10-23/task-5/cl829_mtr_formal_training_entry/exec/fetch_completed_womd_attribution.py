"""Retrieve the exact completed attribution and its full durable logs without rerunning it."""

import base64
import contextlib
import csv
import hashlib
import io
import json

from run_durable_cpu_job import DiscardConsole, HERE
from run_womd_attribution_241 import invoke


def main():
    records = HERE / 'records/womd_attribution_completed_241'
    records.mkdir()
    code = '''import base64, hashlib, json
from pathlib import Path
control = Path('/home/thsxw/mtr_formal_241/cpu_transport_retry_control_v1')
exit_path = control / 'exit.json'
status = json.loads(exit_path.read_bytes())
if status['exit_code'] != 0 or status['bindings']['source_sha256'] != 'd62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3':
    raise ValueError('The exact attribution did not complete successfully')
for name in ('stdout.txt', 'stderr.txt'):
    if hashlib.sha256((control / name).read_bytes()).hexdigest() != status[name]:
        raise ValueError('A durable source log changed')
root = Path('/home/thsxw/cl722_supp06_20261129/training_identity_disclosure')
files = {'summary.json': root / 'summary.json', 'womd_extra_mtr_training_keys.tsv': root / 'womd_extra_mtr_training_keys.tsv',
         'full_stdout.txt': control / 'stdout.txt', 'full_stderr.txt': control / 'stderr.txt', 'source_exit.json': exit_path}
for name, path in files.items():
    raw = path.read_bytes()
    print('COMPLETED_ATTRIBUTION_FILE', json.dumps({'file': name, 'sha256': hashlib.sha256(raw).hexdigest(),
          'base64': base64.b64encode(raw).decode()}, sort_keys=True), flush=True)
'''
    with contextlib.redirect_stdout(DiscardConsole()), contextlib.redirect_stderr(DiscardConsole()):
        raw_output = invoke(records, 'fetch_completed', code, 180)
    payloads = [json.loads(row[len('COMPLETED_ATTRIBUTION_FILE '):]) for row in raw_output.decode().splitlines()
                if row.startswith('COMPLETED_ATTRIBUTION_FILE ')]
    names = {'summary.json', 'womd_extra_mtr_training_keys.tsv', 'full_stdout.txt', 'full_stderr.txt', 'source_exit.json'}
    if {row['file'] for row in payloads} != names or len(payloads) != len(names):
        raise ValueError('Completed attribution retrieval is incomplete')
    for row in payloads:
        raw = base64.b64decode(row['base64'], validate=True)
        if hashlib.sha256(raw).hexdigest() != row['sha256']:
            raise ValueError('A received attribution file differs from its source digest')
        with (records / row['file']).open('xb') as handle:
            handle.write(raw)
    summary = json.loads((records / 'summary.json').read_bytes())
    output_lines = (records / 'full_stdout.txt').read_text(encoding='utf-8').splitlines()
    progress = [json.loads(line[len('SUPP06_EXTRA_KEYS_PROGRESS '):]) for line in output_lines
                if line.startswith('SUPP06_EXTRA_KEYS_PROGRESS ')]
    terminal = [json.loads(line[len('SUPP06_EXTRA_KEYS_COMPLETE '):]) for line in output_lines
                if line.startswith('SUPP06_EXTRA_KEYS_COMPLETE ')]
    if progress != summary['shards'] or terminal != [{key: value for key, value in summary.items() if key != 'shards'}]:
        raise ValueError('The summary differs from the complete, hash-bound original stdout')
    table = (records / 'womd_extra_mtr_training_keys.tsv').read_bytes()
    rows = list(csv.DictReader(io.StringIO(table.decode()), delimiter='\t'))
    observed = {'shards': len(summary['shards']), 'cl211_records': sum(row['cl211_records'] for row in summary['shards']),
                'mtr_records': sum(row['mtr_records'] for row in summary['shards']),
                'cl211_only_keys': sum(row['cl211_only_keys'] for row in summary['shards']),
                'extra_mtr_keys': sum(row['extra_mtr_keys'] for row in summary['shards']),
                'table_rows': len(rows), 'classification_counts': summary['classification_counts'],
                'summary_sha256': hashlib.sha256((records / 'summary.json').read_bytes()).hexdigest(),
                'table_sha256': hashlib.sha256(table).hexdigest()}
    print('WOMD_COMPLETED_ATTRIBUTION', json.dumps(observed, sort_keys=True), flush=True)
    if (summary['join'] != ['scenario_id', 'center_objects_id']
            or observed['shards'] != 100 or observed['cl211_records'] != 486484 or observed['mtr_records'] != 486991
            or observed['cl211_only_keys'] != 0 or observed['table_rows'] != summary['records']
            or observed['extra_mtr_keys'] != summary['records'] or observed['table_sha256'] != summary['table_sha256']):
        raise ValueError('The complete WOMD attribution violates the governed member counts or missing-member criterion')


if __name__ == '__main__':
    main()
