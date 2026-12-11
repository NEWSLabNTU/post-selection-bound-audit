"""CL v0.75 stage B-2 runner: ONE read-only ssh (refuses if evidence/SSH_EXIT.json exists; an attempt that never
connected -- exit 255, no stdout -- is recorded as attempt_NN.json only).  Payload: the devkit root, the path and
stage-B SHA of vehicle_parameters.py, the 20 KB registration limit.  Server side: remote_stage_b2.py (reads files,
nvidia-smi / id / hostname / date; writes nothing).  SSH parameters as in v0.50/r2/v0.72/v0.73/stage B."""
import base64
import datetime
import hashlib
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
PAYLOAD = {'devkit_root': P + '/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit',
           'vehicle_parameters_rel': 'nuplan/common/actor_state/vehicle_parameters.py',
           'vehicle_parameters_sha256': 'abef0f3869261467dec6d5641d0554efe99d9314d0338ccc77cbc6be9b3705d5',
           'size_limit_bytes': 20 * 1024}


def sha(b): return hashlib.sha256(b).hexdigest()


def main():
    ev = HERE / 'evidence'
    ev.mkdir(exist_ok=True)
    if (ev / 'SSH_EXIT.json').exists():
        raise SystemExit('stage B-2 SSH already reached the server once; no retry')
    body = (HERE / 'remote_stage_b2.py').read_bytes()
    script = ('PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(PAYLOAD, sort_keys=True).encode('utf-8')).decode('ascii')).encode('utf-8') + body
    (ev / 'stdin.sha256').write_text(sha(script) + '\n', encoding='utf-8')
    (ev / 'PAYLOAD.json').write_text(json.dumps({**PAYLOAD, 'remote_stage_b2_sha256': sha(body)}, indent=1, sort_keys=True), encoding='utf-8')
    n = len(list(ev.glob('attempt_*.json'))) + 1
    start = datetime.datetime.now(datetime.timezone.utc)
    try:
        cp = subprocess.run(SSH + [REMOTE], input=script, capture_output=True, timeout=1800)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'
    end = datetime.datetime.now(datetime.timezone.utc)
    result = {'attempt': n, 'local_clock_utc_start': start.isoformat(), 'local_clock_utc_end': end.isoformat(),
              'exit_code': rc, 'note': note, 'stdout_bytes': len(out), 'stderr_bytes': len(err),
              'stderr_tail': err.decode('utf-8', 'replace')[-2000:], 'stdin_sha256': sha(script), 'remote_stage_b2_sha256': sha(body)}
    (ev / ('attempt_%02d.json' % n)).write_text(json.dumps(result, indent=1), encoding='utf-8')
    if rc == 255 and not out:
        print(json.dumps(result, indent=1))
        raise SystemExit('ssh did not connect; nothing ran on the server')
    (ev / 'stdout.jsonl').write_bytes(out)
    (ev / 'stderr.raw').write_bytes(err)
    rows = [json.loads(l) for l in out.decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    result['kinds'] = [r['kind'] for r in rows]
    result['verdict'] = next((r['result'] for r in rows if r['kind'] == 'verdict'), None)
    full = next((r for r in rows if r['kind'] == 'vehicle_parameters_full'), None)
    if full:
        raw = base64.b64decode(full['raw_b64'])
        assert sha(raw) == full['sha256'] == PAYLOAD['vehicle_parameters_sha256'] and raw.decode('utf-8') == full['text']
        (ev / 'vehicle_parameters.py.server').write_bytes(raw)
        result['vehicle_parameters_local_copy_sha256'] = sha(raw)
    (ev / 'SSH_EXIT.json').write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
