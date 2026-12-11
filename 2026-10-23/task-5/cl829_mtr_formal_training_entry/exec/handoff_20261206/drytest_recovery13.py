"""Dry test of make_recovery13.py and make_launch13.py against the auto-resume package's forward render R3
(cl829_auto_resume_prelaunch/rehearsal/out_r1/render/forward_a0013, synthetic a0012 failure at epoch 33).
Writes only under SCRATCH. usage: python -B drytest_recovery13.py SCRATCH
Cases: same synthetic facts give byte-equal files; a facts file at epoch 34 must give different files; a facts file
without progress (epoch 27) must be refused by make_recovery13.py.
"""
import hashlib, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
R3 = T5 / 'cl829_auto_resume_prelaunch/rehearsal/out_r1/render/forward_a0013'
NAMES = ['prepare_resume13.py', 'run_three_seeds_nas.py', 'read_current.sh', 'stage_and_prepare13.sh',
         'launch_resume13.sh', 'verify_progress13.sh', 'launch_verify13.sh']


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def build(scratch, tag, epoch):
    root = scratch / tag
    root.mkdir()
    facts = {'attempt': 12, 'root_id': 'cl829-mtr-womd-s20261006-a0012', 'run_id': sha(b'rehearsal synthetic a0012 run')[:32],
             'completed_epochs': epoch, 'global_step': 51327 + 6 * 1901,
             'checkpoint_sha256': sha(b'rehearsal synthetic a0012 epoch 33')}
    (root / 'FACTS13.json').write_text(json.dumps(facts), encoding='utf-8')
    (root / 'receipt13').write_bytes(b'rehearsal synthetic receipt 13')
    (root / 'config13').write_bytes(b'rehearsal synthetic config 13')
    dest = root / 'recovery13'
    a = subprocess.run([sys.executable, '-B', str(HERE / 'make_recovery13.py'), str(root / 'FACTS13.json'), str(dest)],
                       capture_output=True, text=True)
    if a.returncode != 0:
        return dest, a.returncode, a.stderr.strip().splitlines()[-1:]
    b = subprocess.run([sys.executable, '-B', str(HERE / 'make_launch13.py'), str(root / 'receipt13'), str(root / 'config13'), str(dest)],
                       capture_output=True, text=True)
    return dest, b.returncode, b.stderr.strip().splitlines()[-1:]


def main():
    scratch = Path(sys.argv[1])
    scratch.mkdir(parents=True, exist_ok=False)
    ok = []
    dest, rc, err = build(scratch, 'same', 33)
    eq = {n: rc == 0 and (dest / n).is_file() and (dest / n).read_bytes() == (R3 / n).read_bytes() for n in NAMES}
    eq['PREPARE_DIFF'] = rc == 0 and (dest / 'PREPARE_DIFF.txt').read_bytes() == (R3 / 'PREPARE_DIFF_12_13.txt').read_bytes()
    print('CASE same_facts_equal_R3 %s rc=%s %s' % ('PASS' if all(eq.values()) else 'FAIL', rc, json.dumps(eq)))
    ok.append(all(eq.values()))
    dest, rc, err = build(scratch, 'epoch34', 34)
    differ = rc == 0 and (dest / 'prepare_resume13.py').read_bytes() != (R3 / 'prepare_resume13.py').read_bytes() \
        and (dest / 'launch_verify13.sh').read_bytes() != (R3 / 'launch_verify13.sh').read_bytes()
    print('CASE epoch34_differs_from_R3 %s rc=%s' % ('PASS' if differ else 'FAIL', rc))
    ok.append(differ)
    dest, rc, err = build(scratch, 'epoch27', 27)
    refused = rc != 0 and not (dest / 'prepare_resume13.py').exists()
    print('CASE epoch27_refused %s rc=%s %s' % ('PASS' if refused else 'FAIL', rc, err))
    ok.append(refused)
    print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))


if __name__ == '__main__':
    main()
