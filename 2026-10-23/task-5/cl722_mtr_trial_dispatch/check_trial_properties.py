"""Run the Phase A synthetic checks without opening any research data or GPU."""
import ast
import hashlib
import json
from pathlib import Path

from memory_envelope import memory_envelope
from timing_windows import paired, snapshot
from trial_stats import (NATIVE_STEP, check_mig, check_native_step, check_trial_dimensions,
                         elapsed_seconds, rate, summary)


def equal(label, expected, actual):
    print(f'{label} expected={expected!r} observed={actual!r}')
    if actual != expected:
        raise AssertionError(label)


def reject(label, operation):
    try:
        operation()
    except ValueError as error:
        print(f'{label} expected=refusal observed={error}')
        return
    raise AssertionError(f'{label} accepted a failing example')


def fake_event_timing(use_barrier=True):
    seconds = [0.0]
    pending = [0.0]

    def wait():
        seconds[0] += pending[0]
        pending[0] = 0.0

    def operate():
        pending[0] += 2.0

    barrier = wait if use_barrier else lambda: None
    return elapsed_seconds(operate, barrier, lambda: seconds[0])[1]


def write_rows(path, mode, pairs):
    with path.open(mode, encoding='utf-8', newline='\n') as stream:
        for wait, batch in pairs:
            stream.write(json.dumps({'before_batch_s': wait, 'batch_s': batch}) + '\n')


def timing_window_case(root):
    source = root / 'timing_stand_in.jsonl'
    write_rows(source, 'x', [(1, 3), (3, 5)])
    before = snapshot(source)
    write_rows(source, 'a', [(2, 6), (6, 10)])
    after = snapshot(source)
    windows = paired(source, before, after)
    equal('R7 preceding wait', {'mean': 2, 'median': 2}, windows['preceding']['before_batch_s'])
    equal('R7 preceding step', {'mean': 4, 'median': 4}, windows['preceding']['batch_s'])
    equal('R7 during wait', {'mean': 4, 'median': 4}, windows['during']['before_batch_s'])
    equal('R7 during step', {'mean': 8, 'median': 8}, windows['during']['batch_s'])
    reject('R7 reversed chronological boundaries', lambda: paired(source, after, before))
    swapped = root / 'timing_swapped_stand_in.jsonl'
    write_rows(swapped, 'x', [(2, 6), (6, 10)])
    start = snapshot(swapped)
    write_rows(swapped, 'a', [(1, 3), (3, 5)])
    end = snapshot(swapped)
    reversed_windows = paired(swapped, start, end)
    equal('R7 swapped data yields swapped preceding', windows['during'], reversed_windows['preceding'])
    equal('R7 swapped data yields swapped during', windows['preceding'], reversed_windows['during'])


def test_all(root):
    root.mkdir(mode=0o700)
    for name in ('timing_windows.py', 'trial_data.py', 'trial_eval.py', 'trial_guard.py', 'trial_run.py',
                 'trial_stats.py', 'trial_train.py', 'finalize_trial_bindings.py', 'prepare_trial_upload.py'):
        ast.parse((root.parent / name).read_text(encoding='utf-8'), filename=name)
        print(f'PYTHON_PARSE {name} expected=valid observed=valid')
    equal('R1 synthetic wait mean', 3.0, summary([1.0, 3.0, 5.0])['mean'])
    equal('R1 synthetic compute p90', 5.6, summary([2.0, 4.0, 6.0])['p90'])
    reject('R1 invalid step clock', lambda: summary([1.0, -3.0, 5.0]))
    envelope = memory_envelope(10, 20, 2, workers=2, prefetch=2)
    equal('R1 synthetic tensor queue bytes', 80, envelope['shared_tensor_bound_bytes'])
    equal('R1 synthetic resident tensor bytes', 240, envelope['ram_tensor_bound_bytes'])
    check_trial_dimensions((256, 768), 256, 768)
    check_trial_dimensions((128, 768), 128, 768)
    reject('R2 repeated full batch', lambda: check_trial_dimensions((256, 768), 128, 768))
    check_trial_dimensions((256, 256), 256, 256)
    reject('R3 wrong model map shape', lambda: check_trial_dimensions((256, 768), 256, 256))
    for model in ('R4', 'R5'):
        equal(f'{model} known count and time', 20.0, rate(40, 2.0))
        equal(f'{model} synchronized synthetic delay', 2.0, fake_event_timing(True))
        reject(f'{model} invalid timing without barrier', lambda: rate(40, fake_event_timing(False)))
    check_mig('MIG-stand-in', 'MIG-stand-in')
    reject('R6 wrong UUID', lambda: check_mig('MIG-other', 'MIG-stand-in'))
    timing_window_case(root)
    check_native_step(NATIVE_STEP)
    for operation in NATIVE_STEP:
        reject(f'Native step lacks {operation}', lambda: check_native_step(set(NATIVE_STEP) - {operation}))
    digest = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(f'TRIAL_PHASE_A_SYNTHETIC_PASS checker_sha256={digest}')


if __name__ == '__main__':
    test_all(Path(__file__).resolve().parent / 'trial_acceptance_fixture_20261128')
