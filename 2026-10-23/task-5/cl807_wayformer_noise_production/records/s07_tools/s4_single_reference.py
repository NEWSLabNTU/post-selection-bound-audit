"""S4 single-process reference (dispatch 46d78c38 s3 S4): the unchanged cpu() loop of the seed-bound revision, in one
process, on the same inputs as the shards, stopped after the rehearsal scope's nine receipts.

Changes to the run, all outside the loop statements: receipts go to ROOT/single/records instead of ROOT/records (the
receipt writer refuses an existing file and the merge writes ROOT/records); the CPU guard writes its baseline under
ROOT/single; after the receipt ('RECON', 'rehearsal') a sentinel stops the run before the production scope.
usage: python -B s4_single_reference.py ROOT WAVE_SHA
"""
import argparse
import importlib.util
from pathlib import Path
import sys

root = Path(sys.argv[1])
wave_sha = sys.argv[2]
bundle = root / 'bundle'
code = bundle / 'cl807_wayformer_noise_production/code'
sys.path[:0] = [str(code), str(bundle / 'cl471_wayformer_training/cl787_stage_a'),
                str(bundle / 'cl788_wayformer_ledger_stage_b/code')]

spec = importlib.util.spec_from_file_location('run_cl807_s07', code / 'run_cl807_s07.py')
entry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(entry)

import cl807_gpu_admission  # noqa: E402
from cl807_fixtures import fixture_window  # noqa: E402

single = root / 'single'
(single / 'records').mkdir(parents=True)
Original = cl807_gpu_admission.CPUFloor


class SingleFloor(Original):
    def __init__(self, _work):
        super().__init__(single)


cl807_gpu_admission.CPUFloor = SingleFloor


class RehearsalDone(Exception):
    pass


run = entry.Run(argparse.Namespace(work=root, wave_sha=wave_sha, op='cpu'))
run.records = single / 'records'
written = []
gate = run.gate


def gate_then_stop(name, info, scope='production'):
    gate(name, info, scope)
    written.append((scope, name))
    if (name, scope) == ('RECON', 'rehearsal'):
        raise RehearsalDone


run.gate = gate_then_stop
entry.event('S4_SINGLE_BEGIN', dict(root=str(root), wave_sha256=wave_sha, records=str(run.records)))
try:
    run.cpu(fixture_window())
except RehearsalDone:
    entry.event('S4_SINGLE_REHEARSAL_DONE', dict(receipts=[f'{s}_{n}' for s, n in written]))
else:
    raise SystemExit('the run ended without reaching the rehearsal RECON receipt')
