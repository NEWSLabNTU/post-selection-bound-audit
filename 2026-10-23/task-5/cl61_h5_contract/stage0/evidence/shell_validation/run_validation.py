"""Local driver for the three V0-V8 SSH sessions (MAIN, V7B dropped at 20 s, read-only POSTCHECK). No retry.
SSH list as in task_CL_v0_50_memory_compare_resume/deploy_once.py."""
import base64
import datetime
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODE = HERE.parents[1] / 'code'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
FILES = {'supervisor.py': CODE / 'supervisor.py', 'd_parent.py': CODE / 'd_parent.py',
         'synth_worker.py': CODE / 'shell_validation' / 'synth_worker.py',
         'cross_stage_ledger.py': Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\C\cross_stage_ledger.py')}
assert hashlib.sha256(FILES['cross_stage_ledger.py'].read_bytes()).hexdigest() == \
    '81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f'


def sha(b): return hashlib.sha256(b).hexdigest()


def script(mode, units=()):
    payload = {'files': {n: {'b64': base64.b64encode(p.read_bytes()).decode(), 'sha256': sha(p.read_bytes())}
                         for n, p in FILES.items()}, 'units': list(units)}
    return ('MODE = %r\nPAYLOAD = %s\n' % (mode, json.dumps(payload))).encode() + (CODE / 'shell_validation' / 'harness.py').read_bytes()


def session(name, data, kill_after=None, timeout=1800):
    d = HERE / name
    d.mkdir(exist_ok=False)
    (d / 'stdin.py').write_bytes(data)
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with open(d / 'stdout.jsonl', 'wb') as out, open(d / 'stderr.raw', 'wb') as err:
        proc = subprocess.Popen(SSH + [REMOTE], stdin=subprocess.PIPE, stdout=out, stderr=err)
        proc.stdin.write(data)
        proc.stdin.close()
        killed = None
        t0 = time.monotonic()
        while proc.poll() is None:
            if kill_after is not None and time.monotonic() - t0 >= kill_after:
                proc.kill()
                killed = 'local ssh client killed at %.1f s' % (time.monotonic() - t0)
                break
            if time.monotonic() - t0 > timeout:
                proc.kill()
                killed = 'local timeout'
                break
            time.sleep(0.2)
        code = proc.wait()
    raw = (d / 'stdout.jsonl').read_bytes()
    exit_doc = {'session': name, 'local_start_utc': start,
                'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'exit_code': code,
                'killed': killed, 'stdin_sha256': sha(data), 'stdout_bytes': len(raw), 'stdout_sha256': sha(raw),
                'stderr_bytes': (d / 'stderr.raw').stat().st_size, 'attempts': 1}
    (d / 'SSH_EXIT.json').write_text(json.dumps(exit_doc, indent=2), encoding='utf-8')
    return [json.loads(l) for l in raw.decode('utf-8', 'replace').splitlines() if l.startswith('{')], exit_doc


if __name__ == '__main__':
    step = sys.argv[1]
    if step == 'MAIN':
        rows, ex = session('MAIN', script('MAIN'))
    elif step == 'V7B':
        rows, ex = session('V7B', script('V7B'), kill_after=20)
    elif step == 'POSTCHECK':
        units = []
        for name in ('MAIN', 'V7B'):
            for line in (HERE / name / 'stdout.jsonl').read_text(encoding='utf-8').splitlines():
                row = json.loads(line)
                if row['kind'] == 'shell_start':
                    units.append(row['unit'])
                if row['kind'] == 'V0':
                    units.append(row['facts']['empty_scope']['argv'][3].split('=', 1)[1])
        rows, ex = session('POSTCHECK', script('POSTCHECK', units))
    print(json.dumps(ex))
    for r in rows:
        if r['kind'] in ('V0', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7A', 'V8'):
            print(r['kind'], r['passed'], {k: v for k, v in r['checks'].items() if not v})
        elif r['kind'] in ('deployed', 'done', 'shell_start', 'V7B_unexpected_return'):
            print(r['kind'], r.get('unit') or r.get('mode') or '')
