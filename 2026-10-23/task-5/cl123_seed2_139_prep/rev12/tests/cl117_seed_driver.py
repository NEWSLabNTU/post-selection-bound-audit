"""CL117 test use only: one fixture train run (2 epochs, stand-ins) with the tests directory named by argv[1], so its own fixture_factory and
entry source; argv[2] a fresh work directory; argv[3] the data_order_seed to write, or 'none' to write no new field (rev10).
Prints one JSON line: exit code, sample manifest bytes (hex), step rows, exposure, shuffle trace and how often np.random.seed was called."""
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
overrides = {} if sys.argv[3] == 'none' else {'data_order_seed': int(sys.argv[3])}
path, sha = fx.write_config(overrides=overrides)
code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '2'})
out = {'exit': code, 'payload_status': payload.get('status') if payload else None}
if code == 0:
    with open(os.path.join(payload['run_dir'], 'sample_manifest.jsonl'), 'rb') as handle:
        out['manifest_hex'] = handle.read().hex()
    events = lines(payload['run_dir'], 'run_events.jsonl')
    out['shuffle_calls'] = [{k: c[k] for k in ('length', 'state_before', 'state_after')} for e in events if e['kind'] == 'shuffle_trace' for c in e['calls']]
    out['event_kinds'] = [e['kind'] for e in events]
    out['step_rows'] = [{k: r[k] for k in ('epoch', 'batch_idx', 'loss_hex', 'lr_hex')} for r in lines(payload['run_dir'], 'step_log_rank0.jsonl')]
    out['exposure'] = [r['indices'] for r in lines(payload['run_dir'], 'exposure_rank0.jsonl')]
else:
    out['payload'] = payload
out['np_random_seed_calls'] = calls
print(json.dumps(out, sort_keys=True))
