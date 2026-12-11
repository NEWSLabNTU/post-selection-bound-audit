"""Exercise the new Phase C arithmetic, overlap and offset checks on fixtures."""

import ast
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import phase_c_run as driver
from memory_envelope import memory_envelope
from phase_c_eval import score_windows
from phase_c_windows import clean_pair, snapshot


HERE = Path(__file__).resolve().parent


def expect_refusal(check, message):
    try:
        check()
    except ValueError as exc:
        if message not in str(exc):
            raise
        return
    raise AssertionError('Expected refusal: ' + message)


def check_train():
    plan = json.loads((HERE / 'trial_input_plan_142_r3_20261128.json').read_bytes())
    expected = {'C1': (123, 28), 'C2': (61, 156), 'C3': (246, 28)}
    for label, (batch, cap) in driver.TRAIN.items():
        assert divmod(15772, batch) == expected[label]
        with patch.object(driver, 'resource_free', return_value={'shm_free_bytes': 10**12, 'ram_available_bytes': 10**12}):
            actual = driver.envelope(plan, label)
        bound = memory_envelope(plan['mtr_row_bytes'][str(cap)], plan['mtr_row_bytes']['768'], batch)
        assert all(actual[key] == value for key, value in bound.items())
        with patch.object(driver, 'resource_free', return_value={
                'shm_free_bytes': 2 * bound['shared_tensor_bound_bytes'] - 1, 'ram_available_bytes': 10**12}):
            expect_refusal(lambda: driver.envelope(plan, label), 'memory bound refused')
    original = ast.parse((HERE / 'phase_c_train.py').read_bytes())
    observed_class = next(node for node in original.body if isinstance(node, ast.ClassDef))
    base = type('FixtureObserver', (), {'__init__': lambda self, *args: None})
    cuda = SimpleNamespace(max_memory_allocated=lambda: 16, max_memory_reserved=lambda: 24)
    symbols = {'TrainingObservation': base, 'torch': SimpleNamespace(cuda=cuda)}
    exec(compile(ast.Module(body=[observed_class], type_ignores=[]), '<fixture>', 'exec'), symbols)
    observed = symbols['FullPassObservation'](128, 768, 4)
    observed.observe_peaks(0)
    cuda.max_memory_reserved = lambda: 32
    observed.observe_peaks(1)
    assert observed.peaks == {'allocated': {'bytes': 16, 'step': 0}, 'reserved': {'bytes': 32, 'step': 1}}
    print('FULL_PASS_SETTINGS', expected, 'and allocated/reserved tie behavior PASS')


def check_r7():
    path = HERE / 'records/phase_c_20261129/candidate_timing_fixture.jsonl'
    path.touch(exist_ok=False)

    def append(value):
        with path.open('a', encoding='utf-8', newline='\n') as stream:
            stream.write(json.dumps({'before_batch_s': value, 'batch_s': value * 2}) + '\n')
        return snapshot(path)

    previous = append(100)
    before = append(2)
    append(3)
    after = append(4)
    result = clean_pair(path, previous, before, after, include_median=True)
    assert result['preceding_first_offset'] == previous['offset']
    assert result['baseline_offset_check'] == 'pass'
    assert result['preceding']['steps'] == 1 and result['during']['steps'] == 2
    assert result['preceding']['batch_s']['mean'] == 4 and result['during']['batch_s']['mean'] == 7
    empty = clean_pair(path, before, before, after, include_median=True)
    assert empty['preceding']['steps'] == 0 and empty['preceding_first_offset'] is None
    expect_refusal(lambda: clean_pair(path, {**previous, 'offset': previous['offset'] - 1}, before, after,
                                      include_median=True), 'does not follow a complete row')
    expect_refusal(lambda: clean_pair(path, {**previous, 'inode': previous['inode'] + 1}, before, after,
                                      include_median=True), 'identity changed')
    print('CLEAN_R7 fixed floor, shortened/empty baseline, invalid row and inode PASS')


def check_overlap():
    rows = [{'loop_enter_ns': 11, 'loop_exit_ns': 90, 'events': [(11, 16), (17, 21), (22, 81)]},
            {'loop_enter_ns': 15, 'loop_exit_ns': 85, 'events': [(15, 17), (18, 29), (40, 70)]}]
    schedule = {'start_ns': 10, 'stop_ns': 80}
    result = score_windows(rows, schedule)
    assert (result['common_window_start_ns'], result['common_window_end_ns'], result['common_window_samples']) == (15, 80, 4)
    expect_refusal(lambda: score_windows(rows, {**schedule, 'stop_ns': 15}), 'No positive all-process timing overlap')
    print('COMMON_OVERLAP first=15 last=80 samples=4, empty overlap refusal PASS')


if __name__ == '__main__':
    check_train()
    check_r7()
    check_overlap()
    print('CL722_PHASE_C_LOCAL_CHECK_PASS')
