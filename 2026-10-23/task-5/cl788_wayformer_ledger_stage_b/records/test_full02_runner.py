"""Fixture tests for the released control branch and the runner's launch identities."""

import json
from pathlib import Path
import tempfile
from unittest.mock import patch

import run_full_ledger02 as run


def check(label, observed, expected):
    print(f'{label}: observed={observed!r}, expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(label)


def test_controls():
    approved_exception = 'Traceback\nValueError: ' + run.EXPECTED_CONTROL_ERROR + '\n'
    rows = [
        ('repeat and permutation pass', 0, '', 'pass', False, 'pass', True, True),
        ('sole fixed permutation hold', 1, approved_exception, 'hold', True, 'failed', True, True),
        ('hold inference unavailable', 1, approved_exception, 'hold', False, 'failed', True, False),
        ('unexpected exception', 1, 'ValueError: unexpected', 'hold', True, 'failed', True, False),
        ('training guard exceeded', 1, approved_exception, 'hold', True, 'failed', False, False),
        ('trainer watcher exited', 75, approved_exception, 'hold', True, 'failed', True, False),
    ]
    for label, *args, expects in rows:
        check(label, run.outcome_is_control_completed(*args), expects)


def test_binding(root):
    seed = 20261008
    rid = f'formal-s{seed}-v1'
    run_id = 'ab' * 16
    branch = f'b{run_id[:16]}'
    result = dict(status='finished', exit_code=0, completed_epochs=150)
    daemon = root / 'daemon_state.json'
    model = root / rid / 'checkpoints' / f'epoch=150-{branch}.ckpt'
    model.parent.mkdir(parents=True)
    model.write_bytes(b'fixture checkpoint, never deserialized')
    checkpoint = run.bind(model)
    terminal = root / rid / 'runs' / run_id / 'run_end_record.json'
    terminal.parent.mkdir(parents=True)
    current = dict(seed=seed, state='finished', result=result)
    daemon.write_text(json.dumps({'runs': {rid: current}}), encoding='utf-8')
    lineage = root / rid / 'RUN_LINEAGE.jsonl'
    lineage.write_text(json.dumps(dict(kind='checkpoint_complete', root_id=rid, epoch=150, run_id=run_id,
                       checkpoint_path=checkpoint['path'], checkpoint_sha256=checkpoint['sha256'], branch_id=branch,
                       publication={'sha_readback': True})) + '\n', encoding='utf-8')
    terminal.write_text(json.dumps(dict(terminal_state='finished', completed_epochs=150,
                        last_complete_checkpoint=dict(epoch=150, checkpoint_path=checkpoint['path'],
                                                      checkpoint_sha256=checkpoint['sha256']))), encoding='utf-8')
    with patch.object(run, 'DAEMON', daemon), patch.object(run, 'TRAIN', root):
        final = run.final_checkpoint(seed, dict(epoch=150, **checkpoint))
        check('finished 150-epoch terminal + lineage + bytes', (final['epoch'], final['sha256']), (150, checkpoint['sha256']))
        current['state'] = 'running'
        daemon.write_text(json.dumps({'runs': {rid: current}}), encoding='utf-8')
        observed = None
        try:
            run.final_checkpoint(seed, dict(epoch=150, **checkpoint))
        except ValueError as exc:
            observed = 'finished 150-epoch' in str(exc)
        check('one changed daemon state refuses the seed', observed, True)


def main():
    test_controls()
    check('registered r6 initial and serial order', run.PHASES['initial'] + run.PHASES['serial'],
          ('model_check', 'formal', 'certificate', 'compare', 'access_check'))
    check('registered packing action count', run.COUNT, 2915 + 75574 + 2484681)
    # The fixture directory is beneath this task and does not contain production inputs.
    root = Path(tempfile.mkdtemp(prefix='full02_fixture_', dir=Path(__file__).resolve().parent))
    test_binding(root)
    print('FULL02_FIXTURE_PASS', flush=True)


if __name__ == '__main__':
    main()
