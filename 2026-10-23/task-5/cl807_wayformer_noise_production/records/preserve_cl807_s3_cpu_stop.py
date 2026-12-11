"""Verify and extract the unchanged stdout, stderr and exit receipt of the stopped CPU run."""

import ast
import csv
from hashlib import sha256
import json
from pathlib import Path
import re


RECORDS = Path(__file__).resolve().parent
TASK = RECORDS.parents[1]
WRAPPER = TASK / 'cl471_wayformer_training/remote/ssh142_log/1522_10.2.15.142'
GUARD = RECORDS / 'CL807_S3_TRAIN_GUARD_119_RAW.txt'
RATES = TASK / 'cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_BY_WINDOW.csv'
OUT = RECORDS / 'cl807_s3_cpu_stop_original'
EXPECTED = {
    'stdout.txt': (196285, 'baba897a1233c49d60e64ad9473cbee943c2a501ec53a4e7071870ded409552f'),
    'stderr.txt': (1727, '79757bb8513cd62d3a8d8013e9282d3937b77240a7ee95579d5f1ed8113dc661'),
    'exit.txt': (2, '4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865'),
}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return sha256(data).hexdigest()


def raw_rows(text, name):
    prefix = name + ' '
    return [json.loads(line[len(prefix):]) for line in text.splitlines() if line.startswith(prefix)]


meta = json.loads((WRAPPER / 'meta.json').read_bytes())
raw_out = (WRAPPER / 'stdout.txt').read_bytes()
raw_err = (WRAPPER / 'stderr.txt').read_bytes()
require((meta['n'], meta['host'], meta['rc']) == (1522, '10.2.15.142', 0), 'wrapper identity differs')
require((digest(raw_out), digest(raw_err)) == (meta['stdout_sha256'], meta['stderr_sha256']),
        'stored wrapper stdout or stderr differs from recorded bytes')
head, framing, original = raw_out.partition(b'CL807_S3_ORIGINAL_STDOUT_BEGIN\n')
require(bool(framing), 'wrapper output lacks its original-byte marker')
metadata, = raw_rows(head.decode('utf-8'), 'CL807_S3_STOP_SOURCE')
files = {'stdout.txt': original, 'stderr.txt': raw_err, 'exit.txt': b'1\n'}
for name, data in files.items():
    match = len(data), digest(data)
    remote = metadata['files'][name]['bytes'], metadata['files'][name]['sha256']
    require(match == EXPECTED[name] == remote, f'{name} differs from original; observed {match} expected {EXPECTED[name]}')
    print('CL807_S3_STOP_VERIFIED_FILE', json.dumps(dict(name=name, bytes=match[0], sha256=match[1],
          mtime=metadata['files'][name]['mtime']), sort_keys=True))

need_rates = 'b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c'
require(digest(RATES.read_bytes()) == need_rates, 'registered rate table digest differs')
with RATES.open(encoding='utf-8', newline='') as stream:
    wanted = sorted({row['window_id'] for row in csv.DictReader(stream)}, key=lambda wid: wid.encode('utf-8'))
text = original.decode('utf-8')
events = raw_rows(text, 'CL807_CPU_WINDOW')
full = [row for row in events if row['scope'] == 'production']
rehearsal = [row for row in events if row['scope'] == 'rehearsal']
require(len(wanted) == 2915 and len(full) == 1112 and len(rehearsal) == 5, 'unexpected CPU stage coverage')
require([row['window_id'] for row in full] == wanted[:len(full)] and
        all((row['position'], row['groups']) == (i, i*10) for i,row in enumerate(full,1)),
        'production CPU progress differs from the registered window prefix')
require(not raw_rows(text, 'CL807_END'), 'failed CPU run reported completion')
require(metadata['receipts']['rehearsal'] == metadata['expected_rehearsal_gates'] and
        metadata['receipts']['production'] == [] and not metadata['original_shell_live'] and
        not metadata['original_worker_live'] and not metadata['zero_stage_path_exists'] and
        not metadata['positive_stage_path_exists'], 'old stop, receipt or GPU state changed before capture')

trigger = re.search(r'CPU 10% training guard failed: ratio=([0-9.]+), baseline=(\{[^\n]+\}), live=(\{[^\n]+\})',
                    raw_err.decode('utf-8'))
require(trigger is not None, 'first original exception lacks its guard trigger')
old_base, live = ast.literal_eval(trigger[2]), ast.literal_eval(trigger[3])
old_ratio = live['median_batch_s']/old_base['median_batch_s']
require(abs(old_ratio-float(trigger[1])) < 1e-12 and old_ratio > 1.10, 'original trigger ratio differs')
guard = GUARD.read_text(encoding='utf-8-sig')
strict_base, = raw_rows(guard, 'CL807_S3_GUARD_BASELINE')
peak, = raw_rows(guard, 'CL807_S3_GUARD_PEAK')
latest, = raw_rows(guard, 'CL807_S3_GUARD_LATEST')
strict_ratio = live['median_batch_s']/strict_base['median_batch_s']
require(strict_base['rows'] == live['rows'] == 60 and strict_ratio > 1.10,
        'same trigger does not exceed the supplement baseline')

OUT.mkdir()
for name, raw in files.items():
    with (OUT / name).open('xb') as handle:
        handle.write(raw)
    require(digest((OUT / name).read_bytes()) == EXPECTED[name][1], f'local original {name} readback differs')
result = dict(windows=len(full), expected_windows=len(wanted), groups=full[-1]['groups'],
              last_window_seconds=full[-1]['seconds'], stop_time=metadata['files']['exit.txt']['mtime'],
              old_base_s=old_base['median_batch_s'], strict_base_s=strict_base['median_batch_s'],
              trigger_s=live['median_batch_s'], original_ratio=old_ratio, corrected_trigger_ratio=strict_ratio,
              late_peak_ratio=peak['ratio'], latest_ratio=latest['ratio'], original_trace_verified=True,
              rehearsal_receipts=len(metadata['receipts']['rehearsal']), production_receipts=0)
print('CL807_S3_CPU_STOP_VERIFIED', json.dumps(result, sort_keys=True))
