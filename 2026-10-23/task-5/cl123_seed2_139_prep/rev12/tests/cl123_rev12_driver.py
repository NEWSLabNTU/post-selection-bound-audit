"""CL123 test use only: one fixture train run (2 epochs, stand-ins, real torch on cpu) in a fresh process, with the tests directory named by
argv[1] (its own fixture_factory and entry source: rev11's or rev12's); argv[2] a fresh work directory; argv[3] 'absent' to write no
cpu_numerics_env (rev11), or the JSON value to write (null or a map).  The process environment is the caller's: a test sets
ATEN_CPU_CAPABILITY / MKL_CBWR there, so torch is imported under them.  Prints one JSON line."""
import json
import os
import sys

sys.path.insert(0, sys.argv[1])
import numpy as np  # noqa: E402

import fixture_factory as ff  # noqa: E402
from test_flow_standin import lines, run  # noqa: E402

calls = []
real_seed = np.random.seed


def counted(*args, **kwargs):
    calls.append([int(a) for a in args if a is not None])
    return real_seed(*args, **kwargs)


np.random.seed = counted
fx = ff.Fixture(os.path.join(sys.argv[2], 'fx'), roots=2, samples=6)
overrides = {} if sys.argv[3] == 'absent' else {'cpu_numerics_env': json.loads(sys.argv[3])}
path, sha = fx.write_config(overrides=overrides)
code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '2'})
out = {'exit': code, 'payload_status': payload.get('status') if payload else None, 'output_exists': os.path.lexists(os.path.join(fx.base, 'out'))}
if code == 0:
    run_dir = payload['run_dir']
    with open(os.path.join(run_dir, 'sample_manifest.jsonl'), 'rb') as handle:
        out['manifest_hex'] = handle.read().hex()
    events = lines(run_dir, 'run_events.jsonl')
    out['shuffle_calls'] = [{k: c[k] for k in ('length', 'state_before', 'state_after')} for e in events if e['kind'] == 'shuffle_trace' for c in e['calls']]
    out['event_kinds'] = [e['kind'] for e in events]
    out['step_rows'] = [{k: r[k] for k in ('epoch', 'batch_idx', 'loss_hex', 'lr_hex')} for r in lines(run_dir, 'step_log_rank0.jsonl')]
    out['exposure'] = [r['indices'] for r in lines(run_dir, 'exposure_rank0.jsonl')]
    with open(os.path.join(run_dir, 'run_record.json'), encoding='utf-8') as handle:
        record = json.load(handle)
    out['record_keys'] = sorted(record)
    out['import_report_keys'] = sorted(record['import_report'])
    out['cpu_numerics_record'] = record['import_report'].get('cpu_numerics_env')
    out['values_keys'] = sorted(record['values'])
    out['env_whitelist'] = record['env_whitelist']
else:
    out['payload'] = payload
out['np_random_seed_calls'] = calls
import torch  # noqa: E402  (already imported by the run, or now: only to report what this process dispatches to)
out['process_cpu_capability'] = torch.backends.cpu.get_cpu_capability()
print(json.dumps(out, sort_keys=True))
