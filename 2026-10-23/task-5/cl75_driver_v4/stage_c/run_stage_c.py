"""CL v0.75 stage C runner: ONE ssh, only with「批准 CL v0.75 阶段 C」as argv[1]; refuses if evidence/SSH_EXIT.json
exists (an attempt that never connected -- exit 255, no stdout -- is recorded as attempt_NN.json only).  Server side:
remote_stage_c.py (read-only preflight and four-gate dry run with the deployed code; the driver's own `launch` only if
every criterion holds).  Payload, all from bound local evidence: the server config name and SHA (0fb017ff...), the
stage B manifest's code and input SHAs (2afe0f9f...), the B-3 control-dir files and directories (stage_b3 evidence) incl.
the ACCEPTANCE record (e85e1ae1...), the old HELD token, start batch 9 through batch 1, the isolation root, the number of
bound files the config names.  Interpreter: python -B -I - (site-packages needed for numpy, see the remote docstring)."""
import base64
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
MANIFEST = V4 / 'stage_b/evidence/PAYLOAD_MANIFEST.json'
MANIFEST_SHA = '2afe0f9f1a9a1cceaf9e9bf6567891aa98169cdd7a3835ecfe0089c28ba3df2f'
CONFIG = V4 / 'stage_b/SERIAL_CONFIG_v4_BOUND.json'
CONFIG_SHA = '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3'
B3 = V4 / 'stage_b3/evidence/stdout.jsonl'
ACCEPTANCE_SHA = 'e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d'
OLD_HELD = '973eb53b534e4845af2ae608751484f2'
APPROVAL = '批准 CL v0.75 阶段 C'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -'


def sha(b): return hashlib.sha256(b).hexdigest()


def remote_module():
    ns = {'PAYLOAD_B64': base64.b64encode(b'{}').decode(), '__name__': 'remote_stage_c'}
    exec(compile((HERE / 'remote_stage_c.py').read_text(encoding='utf-8'), 'remote_stage_c.py', 'exec'), ns)
    return ns


def build_payload(launch=True):
    m_raw, c_raw = MANIFEST.read_bytes(), CONFIG.read_bytes()
    assert sha(m_raw) == MANIFEST_SHA and sha(c_raw) == CONFIG_SHA
    m, cfg = json.loads(m_raw), json.loads(c_raw)
    rows = [json.loads(l) for l in B3.read_text(encoding='utf-8').splitlines() if l.startswith('{')]
    files = next(r for r in rows if r['kind'] == 'control_files')['files']
    new = next(r for r in rows if r['kind'] == 'write_scope')['new_control_entries']
    control = cfg['control_dir']
    control_files = {f['path'][len(control) + 1:]: f['sha256'] for f in files if not f['path'].endswith('/' + m['config']['name'])}
    control_dirs = sorted(e for e in new if e not in control_files)
    token = cfg['acceptance'][0]['token']
    assert control_files['acceptance/ACCEPTANCE_%s.json' % token] == ACCEPTANCE_SHA and len(control_files) == 12
    return {'code_dir': cfg['code_dir'], 'control_dir': control, 'config_name': m['config']['name'], 'config_sha256': CONFIG_SHA,
            'code_files': m['code_files'], 'inputs': m['inputs'], 'control_files': control_files, 'control_dirs': control_dirs,
            'acceptance_sha256': ACCEPTANCE_SHA, 'accepted_token': token, 'old_held': OLD_HELD,
            'start': 'train-s02-batch-0009', 'through': 'train-s02-batch-0001',
            'isolation_root': cfg['project_root'] + '/isolation', 'bound_count': len(remote_module()['bindings'](cfg)),
            'launch': launch}


def script_for(payload):
    body = (HERE / 'remote_stage_c.py').read_bytes()
    return ('PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii')).encode('utf-8') + body


def main():
    if sys.argv[1:] != [APPROVAL]:
        raise SystemExit('usage: run_stage_c.py "%s"' % APPROVAL)
    ev = HERE / 'evidence'
    ev.mkdir(exist_ok=True)
    if (ev / 'SSH_EXIT.json').exists():
        raise SystemExit('stage C SSH already reached the server once; no retry')
    payload = build_payload()
    script = script_for(payload)
    (ev / 'stdin.sha256').write_text(sha(script) + '\n', encoding='utf-8')
    (ev / 'PAYLOAD.json').write_text(json.dumps({**payload, 'remote_stage_c_sha256': sha((HERE / 'remote_stage_c.py').read_bytes())},
                                                indent=1, sort_keys=True), encoding='utf-8')
    n = len(list(ev.glob('attempt_*.json'))) + 1
    start = datetime.datetime.now(datetime.timezone.utc)
    try:
        cp = subprocess.run(SSH + [REMOTE], input=script, capture_output=True, timeout=3 * 3600)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'
    end = datetime.datetime.now(datetime.timezone.utc)
    result = {'attempt': n, 'local_clock_utc_start': start.isoformat(), 'local_clock_utc_end': end.isoformat(),
              'exit_code': rc, 'note': note, 'stdout_bytes': len(out), 'stderr_bytes': len(err),
              'stderr_tail': err.decode('utf-8', 'replace')[-2000:], 'stdin_sha256': sha(script)}
    (ev / ('attempt_%02d.json' % n)).write_text(json.dumps(result, indent=1), encoding='utf-8')
    if rc == 255 and not out:
        print(json.dumps(result, indent=1))
        raise SystemExit('ssh did not connect; nothing ran on the server')
    (ev / 'stdout.jsonl').write_bytes(out)
    (ev / 'stderr.raw').write_bytes(err)
    rows = [json.loads(l) for l in out.decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    result['kinds'] = [r['kind'] for r in rows]
    verdict = next((r for r in rows if r['kind'] == 'preflight_verdict'), None)
    result['all_pass'] = verdict and verdict['all_pass']
    result['stop_reasons'] = verdict and verdict['stop_reasons']
    started = next((r for r in rows if r['kind'] == 'driver_started'), None)
    result['driver'] = started and {k: started[k] for k in ('pid', 'stat', 'ppid_is_1', 'own_session', 'alive', 'logs')}
    (ev / 'SSH_EXIT.json').write_text(json.dumps(result, indent=1, ensure_ascii=False, default=str), encoding='utf-8')
    print(json.dumps(result, indent=1, ensure_ascii=False, default=str))


if __name__ == '__main__':
    main()
