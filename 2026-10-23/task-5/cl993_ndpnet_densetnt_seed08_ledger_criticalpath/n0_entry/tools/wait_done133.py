"""Wait, read-only, for <dir>/DONE (or NOT_RUN) of an N0 job on 133; one record file for all polls.

Usage: python -B wait_done133.py <job name> <record name> <cap seconds> <interval seconds>
Each poll runs 'cat DONE NOT_RUN steps.txt' (read only) through the same ssh route as n0_133.py. Exits 0 when DONE
or NOT_RUN exists, 2 when the cap is reached, 1 after 5 consecutive ssh failures.
"""
import datetime, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SSH133 = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
          '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@10.4.42.133']
job, name, cap, interval = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
assert job.replace('_', '').isalnum()
J = f'/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/n0_20261207/{job}'
remote = f'cd {J} && for f in DONE NOT_RUN steps.txt run_exit.txt; do [ -e $f ] && echo "== $f" && cat $f; done; date -Is'
end = time.monotonic() + cap
fails = 0
with (HERE.parent / 'records' / name).open('x', encoding='utf-8', buffering=1) as rec:
    rec.write(f'PC_START {datetime.datetime.now().astimezone().isoformat()} job {job} cap {cap} interval {interval}\n')
    while True:
        r = subprocess.run(SSH133 + [remote], capture_output=True, timeout=60)
        out = r.stdout.decode('utf-8', 'replace')
        rec.write(f'--- {datetime.datetime.now().astimezone().isoformat()} exit {r.returncode}\n{out}')
        fails = 0 if r.returncode == 0 else fails + 1
        if '== DONE' in out or '== NOT_RUN' in out:
            print('JOB_FINISHED', job, out.replace('\n', ' | '), flush=True)
            raise SystemExit(0)
        if fails >= 5:
            print('SSH_FAILING', job, flush=True)
            raise SystemExit(1)
        if time.monotonic() > end:
            print('CAP_REACHED', job, out.replace('\n', ' | '), flush=True)
            raise SystemExit(2)
        time.sleep(interval)
