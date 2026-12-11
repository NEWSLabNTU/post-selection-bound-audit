import base64
import datetime as dt
import hashlib
import json
import pathlib
import subprocess
import sys
import time

BASE = pathlib.Path(__file__).resolve().parent
ROOT = BASE.parent
REMOTE = '/mnt/wd/thsxw/cl204_check'
DATA = '/mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder'
MANIFEST = ROOT / 'cl118_transfer_243_to_139/tool/expected_h5.sha256'
EXPECTED = '5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db'

WORKER = r'''import datetime, hashlib, json, pathlib, subprocess, time
base = pathlib.Path('/mnt/wd/thsxw/cl204_check')
data = pathlib.Path('/mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder')
manifest = base / 'expected_h5.sha256'
def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()
result = {'started_utc': now(), 'manifest_sha256': hashlib.sha256(manifest.read_bytes()).hexdigest()}
begin = time.monotonic()
if result['manifest_sha256'] != '5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db':
    result['state'] = 'STOP_MANIFEST_MISMATCH'
else:
    missing = [line.split('  ', 1)[1] for line in manifest.read_text().splitlines() if not (data / line.split('  ', 1)[1]).is_file()]
    result['missing'] = missing
    if missing:
        result['state'] = 'STOP_MISSING'
    else:
        command = ['setsid', 'nohup', 'ionice', '-c2', '-n7', 'nice', '-n', '19', 'sha256sum', '-c', str(manifest)]
        result['command'] = command
        result['state'] = 'RUNNING'
        (base / 'started.json').write_text(json.dumps(result, indent=2))
        with (base / 'sha256sum.out').open('wb') as output, open('/dev/null', 'rb') as null:
            proc = subprocess.Popen(command, cwd=str(data), stdin=null, stdout=output, stderr=subprocess.STDOUT)
            (base / 'sha256sum.pid').write_text(str(proc.pid) + '\n')
            stopped = False
            while proc.poll() is None:
                time.sleep(1)
                text = (base / 'sha256sum.out').read_text(errors='replace')
                if 'FAILED' in text or 'No such file' in text:
                    proc.terminate()
                    stopped = True
                    break
            result['returncode'] = proc.wait()
        text = (base / 'sha256sum.out').read_text(errors='replace')
        result['ok_count'] = sum(line.endswith(': OK') for line in text.splitlines())
        result['state'] = 'PASS' if result['returncode'] == 0 and result['ok_count'] == 40 else 'STOP_FAILURE'
        result['terminated_on_failure'] = stopped
result['ended_utc'] = now()
result['elapsed_seconds'] = time.monotonic() - begin
(base / 'result.json').write_text(json.dumps(result, indent=2))
'''

def main():
    mode = sys.argv[1]
    raw = MANIFEST.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == EXPECTED
    assert hashlib.sha256((BASE / 'PROMPT_CL204_disk_check.md').read_bytes()).hexdigest() == '2d4f011e7c5df52305c9b20e77e9bca442892e3bb8b166ec9a0929cbcba49fd0'
    roots = [line.split('  ', 1)[1].split('/')[0] for line in raw.decode().splitlines()[::2]]
    assert len(roots) == 20 and len(raw.decode().splitlines()) == 40
    if mode == 'launch':
        host = '139'
        script = f'''set -eu
nvidia-smi
test ! -e {REMOTE}
test -d {DATA}
command -v python3 setsid nohup ionice nice sha256sum
mkdir -- {REMOTE}
printf '%s' '{base64.b64encode(raw).decode()}' | base64 -d > {REMOTE}/expected_h5.sha256
printf '%s' '{base64.b64encode(WORKER.encode()).decode()}' | base64 -d > {REMOTE}/worker.py
sha256sum {REMOTE}/expected_h5.sha256
test "$(sha256sum {REMOTE}/expected_h5.sha256 | cut -d ' ' -f1)" = '{EXPECTED}'
setsid nohup python3 {REMOTE}/worker.py > {REMOTE}/worker.out 2>&1 < /dev/null &
printf 'WORKER_PID=%s\n' "$!"
date -u +%FT%TZ
'''
    elif mode == 'disk':
        host = '241'
        # On 241 only df, ls, du and shell builtins are used. Include hidden directories.
        script = """set -eu
printf '=== DF ===\n'
df -B1 /mnt/evo
printf '=== TOP LS ===\n'
ls -la /mnt/evo/thsxw/
printf '=== TOP DU ===\n'
for d in /mnt/evo/thsxw/* /mnt/evo/thsxw/.[!.]* /mnt/evo/thsxw/..?*; do
    if [ -d "$d" ]; then du -sb -- "$d"; fi
done
printf '=== H5 LS ===\n'
ls -la /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/
printf '=== H5 DU ===\n'
""" + ''.join('du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/' + root + '\n' for root in roots) + "printf '=== END ===\\n'\n"
    elif mode == 'status':
        host = '139'
        prior = sorted((BASE / 'evidence').glob('*_139_*/record.json'))
        ends = [json.loads(p.read_text())['end_epoch'] for p in prior]
        if ends and time.time() - max(ends) < 1200:
            raise SystemExit('STOP: fewer than 20 minutes since previous 139 SSH completed')
        script = f'''set -eu
date -u +%FT%TZ
for f in started.json sha256sum.pid sha256sum.out result.json worker.out; do
  printf '\n=== %s ===\n' "$f"
  if [ -f {REMOTE}/"$f" ]; then cat {REMOTE}/"$f"; else printf 'NOT_PRESENT\n'; fi
done
'''
    else:
        raise SystemExit('unknown mode')
    stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    out = BASE / 'evidence' / f'{stamp}_{host}_{mode}'
    out.mkdir(parents=True, exist_ok=False)
    (out / 'remote.sh').write_bytes(script.encode())
    gpu = subprocess.run(['nvidia-smi'], capture_output=True)
    (out / 'local_nvidia-smi.txt').write_bytes(gpu.stdout + gpu.stderr)
    if gpu.returncode:
        raise SystemExit('STOP: local nvidia-smi failed')
    command = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'PasswordAuthentication=no', '-o', 'KbdInteractiveAuthentication=no', '-o', 'ConnectTimeout=15', '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=3', f'thsxw@10.4.42.{host}', 'bash --noprofile --norc -s']
    record = {'command': command, 'start_utc': dt.datetime.now(dt.timezone.utc).isoformat(), 'script_sha256': hashlib.sha256(script.encode()).hexdigest()}
    try:
        p = subprocess.run(command, input=script.encode(), capture_output=True, timeout=900 if mode == 'disk' else 90)
        stdout, stderr, rc = p.stdout, p.stderr, p.returncode
    except subprocess.TimeoutExpired as e:
        stdout, stderr, rc = e.stdout or b'', e.stderr or b'', 'timeout'
    (out / 'stdout.txt').write_bytes(stdout)
    (out / 'stderr.txt').write_bytes(stderr)
    record.update(returncode=rc, end_epoch=time.time(), end_utc=dt.datetime.now(dt.timezone.utc).isoformat())
    (out / 'record.json').write_text(json.dumps(record, indent=2), encoding='utf-8')
    print(out)
    print(stdout.decode(errors='replace'))
    print(stderr.decode(errors='replace'))
    print('RETURN_CODE:', rc)

if __name__ == '__main__':
    main()
