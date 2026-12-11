"""CL v0.72 deploy + launch runner: ONE ssh, no retry (refuses if SSH_EXIT.json exists).
Payload: the 9 code files named in the bound config's code_sha256 (each local SHA must equal it), the 3 derived inputs
(each SHA must equal the config binding that points at code_dir/inputs/), the bound config itself, start 7 / through 1.
Server side: remote_launch.py.  SSH parameters as v0.50/r2."""
import base64
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
L72 = HERE.parents[1]
ROOT = L72.parent
S0_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code')
S1R2_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1r2\code')
SOURCES = {'d_parent.py': S0_CODE, 'run_full_autobot_h5.py': S0_CODE, 'base_dataset_provenance.py': S0_CODE,
           'shared_budget.py': S0_CODE, 'ledger_client.py': S0_CODE, 'supervisor.py': S1R2_CODE,
           'verify_full_h5.py': ROOT, 'serial_driver.py': ROOT, 'dev_filter_confirm.py': ROOT}
INPUTS = {'dev_scene_manifest.json': ROOT / 'dev_inputs/dev_scene_manifest.json',
          'dev_targets_ego.csv.gz': ROOT / 'dev_inputs/dev_targets_ego.csv.gz',
          'batch1_scene_manifest.json': ROOT / 'batches_1_5/batch1_scene_manifest.json'}
CONFIG_NAME = 'serial_config_v0_72.json'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
START, THROUGH = 'train-s02-batch-0007', 'train-s02-batch-0001'


def sha(b): return hashlib.sha256(b).hexdigest()


def item(data): return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': sha(data)}


def build_payload(cfg_raw, sources=SOURCES, inputs=INPUTS):
    cfg = json.loads(cfg_raw)
    assert set(cfg['code_sha256']) == set(sources)
    code = {}
    for name, digest in cfg['code_sha256'].items():
        data = (sources[name] / name).read_bytes()
        assert sha(data) == digest, 'local code differs from the config: ' + name
        code[name] = item(data)
    bound = {}
    for e in cfg['sequence']:
        for key in ('scene_manifest', 'a_targets'):
            b = e.get(key) or {}
            if b.get('path', '').startswith(cfg['code_dir'] + '/inputs/'):
                bound[b['path'].rsplit('/', 1)[1]] = b['sha256']
    assert set(bound) == set(inputs)
    ins = {}
    for name, path in inputs.items():
        data = Path(path).read_bytes()
        assert sha(data) == bound[name], 'derived input differs from the config: ' + name
        ins[name] = item(data)
    return {'code_dir': cfg['code_dir'], 'control_dir': cfg['control_dir'], 'python': cfg['python'],
            'product_dirs': [e['output_root'] for e in cfg['sequence']], 'code_files': code, 'inputs': ins,
            'config': {**item(cfg_raw), 'name': CONFIG_NAME}, 'start': START, 'through': THROUGH}


def script_for(payload):
    body = (HERE / 'remote_launch.py').read_text(encoding='utf-8')
    return 'PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii') + body


def main():
    if (HERE / 'SSH_EXIT.json').exists():
        raise SystemExit('already run once; no retry')
    cfg_path = L72 / 'SERIAL_CONFIG_v0_72_BOUND.json'
    cfg_raw = cfg_path.read_bytes()
    sys.path[:0] = [str(ROOT)]
    import serial_driver as S
    S.load_config(cfg_path, sha(cfg_raw))  # the same validation the driver runs first
    payload = build_payload(cfg_raw)
    script = script_for(payload)
    (HERE / 'stdin.sha256').write_text(sha(script.encode('utf-8')) + '\n', encoding='utf-8')
    (HERE / 'PAYLOAD_MANIFEST.json').write_text(json.dumps(
        {'config': {'name': CONFIG_NAME, 'sha256': payload['config']['sha256']},
         'code_files': {n: v['sha256'] for n, v in payload['code_files'].items()},
         'inputs': {n: v['sha256'] for n, v in payload['inputs'].items()},
         'code_dir': payload['code_dir'], 'control_dir': payload['control_dir'], 'start': START, 'through': THROUGH},
        indent=1, sort_keys=True), encoding='utf-8')
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    try:
        cp = subprocess.run(SSH + [REMOTE], input=script.encode('utf-8'), capture_output=True, timeout=600)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout 600 s'
    (HERE / 'stdout.jsonl').write_bytes(out)
    (HERE / 'stderr.raw').write_bytes(err)
    rows = [json.loads(l) for l in out.decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    started = next((r for r in rows if r['kind'] == 'driver_started'), None)
    result = {'local_start_utc': start, 'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'exit_code': rc, 'note': note, 'stderr_bytes': len(err), 'stdin_sha256': sha(script.encode('utf-8')),
              'config_sha256': payload['config']['sha256'], 'attempts': 1,
              'driver': started and {k: started[k] for k in ('pid', 'stat', 'alive', 'ppid_is_1', 'own_session', 'logs')},
              'kinds': [r['kind'] for r in rows]}
    (HERE / 'SSH_EXIT.json').write_text(json.dumps(result, indent=1), encoding='utf-8')
    print(json.dumps(result, indent=1))


if __name__ == '__main__':
    main()
