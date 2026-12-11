"""Self-test of make_recovery_next.py (night watch 2026-12-07). Writes only under SCRATCH.
Case 1: T=12 with the real #6213 facts and the real #6214 returned receipt/config must reproduce the production
recovery13 files byte for byte. Case 2: facts without progress (completed epoch equal to the template resume epoch)
must be refused before any file is written.
usage: python -B selftest_recovery_next.py SCRATCH
"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
GEN = HERE / 'make_recovery_next.py'
PROD = HERE / 'recovery13'
NAMES = ['prepare_resume13.py', 'run_three_seeds_nas.py', 'read_current.sh', 'stage_and_prepare13.sh', 'PREPARE_DIFF.txt',
         'DRIVER_DIFF.txt', 'FACTS13_USED.json', 'launch_resume13.sh', 'verify_progress13.sh', 'launch_verify13.sh']


def run(*args):
    return subprocess.run([sys.executable, '-B', str(GEN), *map(str, args)], capture_output=True, text=True)


def main():
    scratch = Path(sys.argv[1])
    scratch.mkdir(parents=True, exist_ok=False)
    ok = []
    dest = scratch / 'recovery13'
    a = run('prepare', 12, 6181, HERE / 'night_watch_20261207/FACTS13_6213.json', dest)
    b = run('launch', 12, 6181, PROD / 'observed/6214/TARGET_NAS_PARSE_RECEIPT.json', PROD / 'observed/6214/MTR_WOMD_S20261006_NAS.json', dest) if a.returncode == 0 else None
    eq = {n: (dest / n).is_file() and (dest / n).read_bytes() == (PROD / n).read_bytes() for n in NAMES}
    good = a.returncode == 0 and b is not None and b.returncode == 0 and all(eq.values())
    print('CASE reproduce_recovery13 %s rc=%s/%s %s' % ('PASS' if good else 'FAIL', a.returncode, b and b.returncode, json.dumps(eq)))
    if not good:
        print(a.stderr[-1500:], b and b.stderr[-1500:])
    ok.append(good)
    facts = json.loads((HERE / 'night_watch_20261207/FACTS13_6213.json').read_bytes())
    facts['completed_epochs'] = 27
    bad = scratch / 'FACTS_no_progress.json'
    bad.write_text(json.dumps(facts), encoding='utf-8')
    c = run('prepare', 12, 6181, bad, scratch / 'refused')
    refused = c.returncode != 0 and not (scratch / 'refused').exists()
    print('CASE no_progress_refused %s rc=%s %s' % ('PASS' if refused else 'FAIL', c.returncode, c.stderr.strip().splitlines()[-1:]))
    ok.append(refused)
    print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))


if __name__ == '__main__':
    main()
