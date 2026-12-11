"""Self-test of make_s0708_facts.py 'facts' on synthetic probe lines (r1, 2026-12-07 21:2x). Writes only under SCRATCH.

usage: python -B selftest_s0708_facts.py SCRATCH
Cases: CUDA timeout with an archived checkpoint -> advance/resume; first-attempt OOM with no checkpoint -> zero/train;
OOM after a resume -> zero/resume from the previous origin; a ValueError -> refused; timeout whose last checkpoint is not
archived -> refused; message without the expected text -> refused.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ID1 = 'cl829-mtr-womd-s20261007-a0001'
CKPT = '/home/thsxw/mtr_formal_241/runs/%s/checkpoints/epoch=003-bxyz.ckpt' % ID1
ROW = {'epoch': 3, 'global_step': 5703, 'checkpoint_path': CKPT, 'checkpoint_sha256': 'c' * 64, 'run_id': 'r1', 'root_id': ID1, 'branch_id': 'bxyz'}
PREV = {'root_id': 'cl829-mtr-womd-s20261007-a0002', 'checkpoint': '/x/epoch=010-b.ckpt', 'sha256': 'd' * 64, 'epoch': 10, 'global_step': 19010, 'run_id': 'r2'}


def probe(kind, message, last, lineage, archived, attempt=ID1):
    return {'attempt': attempt, 'seed': 20261007, 'exit.json': {'exit_code': 1}, 'native_runs': ['r1'],
            'run_failed': [{'kind': 'run_failed', 'type': kind, 'message': message, 'last_complete_checkpoint': last}],
            'lineage_checkpoints': lineage, 'nas_archive_complete': [{'checkpoint': CKPT}] if archived else [],
            'stderr_tail': message, 'last_step': {'epoch': 4, 'batch_idx': 10, 'global_step': 5705}}


def run(scratch, name, p, receipt_jobs, failed_attempt, new_attempt, want):
    d = scratch / name
    d.mkdir()
    (d / 'stdout.txt').write_text('x\nCL829_S0708_PROBE ' + json.dumps(p) + '\n', encoding='utf-8')
    receipt = json.dumps(receipt_jobs).encode()
    (d / 'receipt.json').write_bytes(receipt)
    base = {'tag': 't', 'seed': 20261007, 'later_seeds': [20261008], 'failed_attempt': failed_attempt, 'new_attempt': new_attempt,
            'old_package': 'p', 'old_config_sha256': 'x', 'old_receipt_sha256': hashlib.sha256(receipt).hexdigest(),
            'old_receipt_local': str(d / 'receipt.json'), 'old_work': 'w', 'old_control': 'c', 'old_driver': 'r.py',
            'package': 'q', 'control': 'k', 'work': 'f702'}
    (d / 'base.json').write_text(json.dumps(base), encoding='utf-8')
    rc = subprocess.run([sys.executable, '-B', str(HERE / 'make_s0708_facts.py'), 'facts', str(d / 'stdout.txt'), str(d / 'base.json'),
                         str(d / 'facts.json')], capture_output=True, text=True)
    got = json.loads((d / 'facts.json').read_text(encoding='utf-8'))['expect'] if rc.returncode == 0 else 'refused'
    ok = got == want
    print('CASE %s %s got=%s' % (name, 'PASS' if ok else 'FAIL', json.dumps(got, sort_keys=True)))
    return ok


def main():
    scratch = Path(sys.argv[1])
    scratch.mkdir(parents=True, exist_ok=False)
    train_job = [{'seed': 20261007, 'mode': 'train'}, {'seed': 20261008, 'mode': 'train'}]
    resume_job = [{'seed': 20261007, 'mode': 'resume', 'resume': PREV}, {'seed': 20261008, 'mode': 'train'}]
    origin = {'root_id': ID1, 'checkpoint': CKPT, 'sha256': 'c' * 64, 'epoch': 3, 'global_step': 5703, 'run_id': 'r1'}
    tl = 'CUDA error: the launch timed out and was terminated'
    oom = 'CUDA out of memory. Tried to allocate 50.00 MiB.'
    a3 = 'cl829-mtr-womd-s20261007-a0003'
    ok = [
        run(scratch, 'advance', probe('AcceleratorError', tl, ROW, [ROW], True), train_job, 1, 2, {'case': 'advance', 'mode': 'resume', 'origin': origin}),
        run(scratch, 'zero_first', probe('OutOfMemoryError', oom, None, [], False), train_job, 1, 2, {'case': 'zero', 'mode': 'train', 'origin': None}),
        run(scratch, 'zero_after_resume', probe('OutOfMemoryError', oom, None, [], False, attempt=a3), resume_job, 3, 4, {'case': 'zero', 'mode': 'resume', 'origin': PREV}),
        run(scratch, 'other_error', probe('ValueError', 'bad', None, [], False), train_job, 1, 2, 'refused'),
        run(scratch, 'not_archived', probe('AcceleratorError', tl, ROW, [ROW], False), train_job, 1, 2, 'refused'),
        run(scratch, 'wrong_text', probe('AcceleratorError', 'something else', ROW, [ROW], True), train_job, 1, 2, 'refused'),
    ]
    print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))


if __name__ == '__main__':
    main()
