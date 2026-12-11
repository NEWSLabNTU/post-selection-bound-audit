"""Dry test of make_recovery_next.py one step later (T=13 -> a0014) with synthetic a0013 failure facts (epoch 33).
Writes only under SCRATCH; checks that every template key exists in the recovery13 files, that the changed prepare
lines are the lines changed from 12 to 13, and prints the generated PREPARE_DIFF for reading.
usage: python -B drytest_recovery_next14.py SCRATCH
"""
import hashlib, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
GEN = HERE / 'make_recovery_next.py'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    scratch = Path(sys.argv[1])
    scratch.mkdir(parents=True, exist_ok=False)
    E = 33
    S = 57030 + 3 * 1901
    facts = {'attempt': 13, 'root_id': 'cl829-mtr-womd-s20261006-a0013', 'run_id': sha(b'synthetic a0013 run')[:32],
             'completed_epochs': E, 'global_step': S, 'checkpoint_sha256': sha(b'synthetic a0013 epoch 33')}
    (scratch / 'FACTS14.json').write_text(json.dumps(facts), encoding='utf-8')
    config = scratch / 'config14'
    config.write_bytes(b'synthetic config 14')
    receipt = scratch / 'receipt14'
    receipt.write_text(json.dumps([{'config': {'sha256': sha(config.read_bytes())},
                                    'resume': {'epoch': E, 'global_step': S, 'sha256': facts['checkpoint_sha256']}}]), encoding='utf-8')
    dest = scratch / 'recovery14'
    a = subprocess.run([sys.executable, '-B', str(GEN), 'prepare', '13', '6214', str(scratch / 'FACTS14.json'), str(dest)], capture_output=True, text=True)
    print('prepare rc', a.returncode, a.stdout.strip().replace('\n', ' | '), a.stderr.strip().splitlines()[-1:])
    if a.returncode == 0:
        b = subprocess.run([sys.executable, '-B', str(GEN), 'launch', '13', '6214', str(receipt), str(config), str(dest)], capture_output=True, text=True)
        print('launch rc', b.returncode, b.stdout.strip().replace('\n', ' | '), b.stderr.strip().splitlines()[-1:])
        print((dest / 'PREPARE_DIFF.txt').read_text(encoding='utf-8'))
        print((dest / 'DRIVER_DIFF.txt').read_text(encoding='utf-8'))
        print('RESULT', 'PASS' if b.returncode == 0 else 'FAIL')
    else:
        print('RESULT FAIL')


if __name__ == '__main__':
    main()
