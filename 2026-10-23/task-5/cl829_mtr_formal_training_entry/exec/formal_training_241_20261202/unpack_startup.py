import base64
import hashlib
import json
from pathlib import Path

T5 = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
source = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/5470_10.4.42.241/stdout.txt'
raw = source.read_bytes()
row = next(line for line in raw.splitlines() if line.startswith(b'CL829_STARTUP_BUNDLE '))
bundle = json.loads(row.split(b' ', 1)[1])
target = HERE / 'startup_s20261006'
target.mkdir()
for name, item in bundle['files'].items():
    data = base64.b64decode(item.pop('base64'), validate=True)
    assert len(data) == item['bytes']
    assert hashlib.sha256(data).hexdigest() == item['sha256']
    (target / name).write_bytes(data)
bundle['source_output'] = str(source)
bundle['source_output_sha256'] = hashlib.sha256(raw).hexdigest()
(target / 'STARTUP_READBACK.json').write_bytes(json.dumps(bundle, indent=2, sort_keys=True).encode() + b'\n')
run = json.loads((target / 'run_record.json').read_bytes())
print(json.dumps({'observed_utc': bundle['observed_utc'], 'training_pid': bundle['training_pid'],
                  'mode': run['mode'], 'config_file_sha256': run['config_file_sha256'],
                  'binding_config_sha256': run['binding_config_sha256'],
                  'run_identity': run['run_identity'], 'seed': run['seed'],
                  'first_microbatch': bundle['step_samples']['step_log_rank0.jsonl']['first_four'][0],
                  'first_optimizer_update': bundle['step_samples']['step_log_rank0.jsonl']['first_four'][3],
                  'last_step': bundle['step_samples']['step_log_rank0.jsonl']['last_at_read'],
                  'launch_record': run['launch_record'],
                  'packages': run['packages'],
                  'files': {name: hashlib.sha256(path.read_bytes()).hexdigest()
                            for path in sorted(target.iterdir()) if path.is_file()
                            for name in [path.name]}}, indent=2, sort_keys=True))
