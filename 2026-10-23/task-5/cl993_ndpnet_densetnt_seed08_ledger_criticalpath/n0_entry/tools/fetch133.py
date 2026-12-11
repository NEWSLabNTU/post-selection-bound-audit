"""Copy files of an N0 job from 133 to the PC, read-only on 133 (cat), never overwriting a local file.

Usage: python -B fetch133.py <record name> <job name> <local dir> <relative path> [...]
Each file: sha256sum on 133, then cat; the local copy must have the same digest. Record in n0_entry/records/<name>.
"""
import datetime, hashlib, shlex, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SSH133 = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
          '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@10.4.42.133']
name, job, dest = sys.argv[1], sys.argv[2], Path(sys.argv[3])
assert job.replace('_', '').isalnum()
J = f'/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/n0_20261207/{job}'
dest.mkdir(parents=True, exist_ok=True)
code = 0
with (HERE.parent / 'records' / name).open('x', encoding='utf-8', buffering=1) as rec:
    rec.write(f'PC_START {datetime.datetime.now().astimezone().isoformat()} job {job} dest {dest}\n')
    for rel in sys.argv[4:]:
        assert '..' not in rel and not rel.startswith('/')
        remote = f'{J}/{rel}'
        s = subprocess.run(SSH133 + [shlex.join(['sha256sum', remote])], capture_output=True, timeout=120)
        c = subprocess.run(SSH133 + [shlex.join(['cat', remote])], capture_output=True, timeout=600)
        digest = s.stdout.decode().split()[0] if s.returncode == 0 else None
        got = hashlib.sha256(c.stdout).hexdigest()
        local = dest / rel.replace('/', '__')
        ok = s.returncode == 0 and c.returncode == 0 and digest == got and not local.exists()
        if ok:
            local.write_bytes(c.stdout)
        else:
            code = 1
        rec.write(f'FETCH {remote} remote_sha256 {digest} cat_sha256 {got} bytes {len(c.stdout)} -> {local} {"OK" if ok else "FAIL"}\n')
        print('FETCH', rel, 'OK' if ok else 'FAIL', got, flush=True)
    rec.write(f'PC_END {datetime.datetime.now().astimezone().isoformat()} EXIT {code}\n')
raise SystemExit(code)
