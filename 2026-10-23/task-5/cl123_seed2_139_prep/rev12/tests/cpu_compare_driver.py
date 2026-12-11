"""Test use only: one fixture run on cpu with the tests directory named by argv[1], so its own fixture_factory and entry source; the recorded numbers as one JSON line.  Paths and generated ids are left out: they differ by construction."""
import json
import os
import sys

sys.path.insert(0, sys.argv[1])
import fixture_factory as ff  # noqa: E402
from test_flow_standin import lines, run  # noqa: E402

fx = ff.Fixture(os.path.join(sys.argv[2], 'fx'))
path, sha = fx.write_config()
code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '2'})
events = lines(payload['run_dir'], 'run_events.jsonl')
steps = lines(payload['run_dir'], 'step_log_rank0.jsonl')
kwargs = next(e for e in events if e['kind'] == 'trainer_kwargs')['kwargs']
kwargs.pop('default_root_dir', None)
seeded = {k: v for k, v in next(e for e in events if e['kind'] == 'seeded').items()}
print(json.dumps({'exit': code, 'step_rows': steps, 'exposure': lines(payload['run_dir'], 'exposure_rank0.jsonl'), 'event_kinds': [e['kind'] for e in events], 'checkpoint_epochs': sorted(e['epoch'] for e in events if e['kind'] == 'checkpoint_published'), 'trainer_kwargs': kwargs, 'seeded': seeded}, sort_keys=True))
