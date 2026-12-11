"""Generic read_readback13.py (night watch 2026-12-07): materialize the files returned by the attempt-N launch+readback
call into recovery<N>/observed/<call>/ and print the readback fields.
usage: python -B read_readback_next.py N CALL [OBSERVED_ROOT]   (OBSERVED_ROOT only for self-tests)
Output format equals read_readback13.py, so READBACK13_1.txt is reproducible.
"""
import base64, hashlib, json, sys
from pathlib import Path

N, CALL = int(sys.argv[1]), sys.argv[2]
assert CALL.isdecimal()
HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
STDOUT = T5 / ('cl131_post_seed2_tools/phase_b/ssh_log/%s_10.4.42.241/stdout.txt' % CALL)
OUT = (Path(sys.argv[3]) if len(sys.argv) > 3 else HERE / ('recovery%d/observed' % N)) / CALL
lines = STDOUT.read_text(encoding='utf-8').splitlines()
OUT.mkdir(parents=True, exist_ok=False)
index = []
for tag in ('CL829_CUDA_FILES', 'CL829_CUDA_RUNTIME_FILES'):
    line, = [l for l in lines if l.startswith(tag + ' ')]
    for item in json.loads(line.split(' ', 1)[1]):
        raw = base64.b64decode(item['base64'], validate=True)
        assert hashlib.sha256(raw).hexdigest() == item['sha256'] and len(raw) == item['bytes']
        (OUT / item['name']).write_bytes(raw)
        index.append({k: v for k, v in item.items() if k != 'base64'} | {'tag': tag})
        print('RETURNED', tag, item['name'], item['bytes'], item['sha256'])
(OUT / 'RETURNED_FILES.json').write_text(json.dumps(index, indent=2) + '\n', encoding='utf-8')
line, = [l for l in lines if l.startswith('CL829_CUDA_READBACK ')]
r = json.loads(line.split(' ', 1)[1])
for key in ('observed_utc', 'step_age_seconds', 'native_process_state', 'runtime_tmpdir', 'replica', 'serial_exit', 'native_end', 'later_seeds_launched'):
    print(key, json.dumps(r.get(key), sort_keys=True))
print('serial_launch', json.dumps({k: r['serial_launch'][k] for k in ('observed_utc', 'pid', 'script_sha256', 'parse_receipt_sha256', 'gpu_uuid')}, sort_keys=True))
print('first_step', json.dumps({k: r['first_step'][k] for k in ('epoch', 'batch_idx', 'global_step')}), 'last_step', json.dumps({k: r['last_step'][k] for k in ('epoch', 'batch_idx', 'global_step')}))
print('recovery_event_kinds', [e['kind'] for e in r['recovery_events']])
print('launch', json.dumps({k: r['launch'].get(k) for k in ('pid', 'observed_utc', 'config_sha256', 'gpu_uuid')}, sort_keys=True))
print('code_and_config', json.dumps({k: r.get(k) for k in ('all_entry_code_unchanged', 'config_and_canonical_binding_equal')}, sort_keys=True))
