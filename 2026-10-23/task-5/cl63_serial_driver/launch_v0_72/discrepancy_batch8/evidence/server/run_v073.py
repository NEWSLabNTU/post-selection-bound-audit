"""CL v0.73 runner: ONE read-only ssh.  Refuses if an earlier attempt reached the server (SSH_EXIT.json); an attempt
that never connected (exit 255, no stdout) is recorded as attempt_NN.json only.  Every server path and SHA comes from
the v0.72 bound config, the batch-8 scene manifest (local copy, SHA-checked) and the v0.72 deploy manifest.
Server side: remote_v073.py; worker (inside the read-only shell): worker_v073.py, passed as `python -c`."""
import base64
import datetime
import hashlib
import json
import secrets
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
L72 = HERE.parents[2]
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
MANIFEST8 = Path(r'D:\Codex\2026-10-23\task-5\readonly_h5_inputs_and_filelock_20261026\originals\runtime'
                 r'\task_D_batch6_recovery_v0_5_attempt1\train-s02-batch-0008\scenes\index\scene_manifest.json')
BATCH = 'train-s02-batch-0008'
SCENARIO_ID = 'ee974e47c43b5421'
ANCHOR = ('2021.05.26.17.38.48_veh-47', 1622065746000411)
METADRIVE_SHA = 'f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf'
TOKEN, ARTIFACT = 'b7e7505aaaf54087aa1aa77c625496bf', 'b10cc092cc834d278c25f4f6de75e642'


def sha(b): return hashlib.sha256(b).hexdigest()


def build_payload(cfg, deploy, manifest_raw, unit):
    e = next(x for x in cfg['sequence'] if x['batch_id'] == BATCH)
    assert sha(manifest_raw) == e['scene_manifest']['sha256']
    row = next(r for r in json.loads(manifest_raw)['scenes'] if r['scenario_id'] == SCENARIO_ID)
    assert (row['recording_id'], row['actual_anchor_timestamp_us']) == ANCHOR
    code, ur, ed = cfg['code_dir'], cfg['unitraj_root'], cfg['e_dir']
    files = [{'label': 'supervisor.py', 'path': code + '/supervisor.py', 'sha256': deploy['supervisor.py']},
             {'label': 'dev_filter_confirm.py', 'path': code + '/dev_filter_confirm.py', 'sha256': deploy['dev_filter_confirm.py']}]
    files += [{'label': 'UniTraj ' + rel, 'path': ur + '/' + rel, 'sha256': d} for rel, d in sorted(cfg['unitraj_source_sha256'].items())]
    files += [{'label': 'E run_dynamic_autobot_sample.py', 'path': ed + '/run_dynamic_autobot_sample.py',
               'sha256': cfg['e_sha256']['run_dynamic_autobot_sample.py']},
              {'label': 'batch-8 scene_manifest.json', 'path': e['scene_manifest']['path'], 'sha256': e['scene_manifest']['sha256']},
              {'label': 'batch-8 dataset_mapping.pkl', 'path': e['dataset_mapping']['path'], 'sha256': e['dataset_mapping']['sha256']},
              {'label': 'scene ' + row['export_name'], 'path': row['path'], 'sha256': row['sha256']}]
    params = {'files': files[1:], 'code_dir': code,
              'native': {'unitraj_root': ur, 'unitraj_source_sha256': cfg['unitraj_source_sha256'], 'e_dir': ed,
                         'writer_sha256': cfg['e_sha256']['run_dynamic_autobot_sample.py']},
              'mapping_path': e['dataset_mapping']['path'], 'export_name': row['export_name'],
              'scenario_root': e['scenario_root'], 'scene_path': row['path'], 'scene_sha256': row['sha256'],
              'scenario_id': SCENARIO_ID, 'metadrive_sha256': METADRIVE_SHA}
    worker = (HERE / 'worker_v073.py').read_text(encoding='utf-8')
    shell = {'tmpfs_bytes': cfg['tmpfs_bytes'], 'shm_bytes': 64 * 1024 * 1024,
             'rlimit_fsize_bytes': cfg['devfilter_rlimit_fsize_bytes'], 'rlimit_as_bytes': cfg['rlimit_as_bytes'],
             'wall_seconds': 1800, 'heartbeat_seconds': 10, 'max_files': 16, 'hash_limit_bytes': 256 * 1024 * 1024,
             'writable_dirs': [], 'product_dir': None, 'receipt_name': 'cl73_receipt_printed_not_written.json',
             'worker_argv': [cfg['python'], '-B', '-I', '-c', worker, '/dev/stdin'],
             'worker_env': {'CL73_PARAMS': json.dumps(params, sort_keys=True)}}
    plan = {'schema': 'cl73-readonly-filter-plan-v1', 'batch_id': BATCH, 'role': 'CL73_READONLY_FILTER', 'shell': shell}
    return {'precheck_files': files, 'plan': plan, 'unit': unit, 'python': cfg['python'],
            'supervisor': code + '/supervisor.py', 'memory_max_bytes': cfg['memory_max_bytes'],
            'residual_dir': e['output_root'], 'residual_hash_names': ['0.h5', 'provenance.jsonl'],
            'ledger_config': cfg['project_root'] + '/configs/task_C_cross_stage_ledger_v1_0/production.json',
            'token': TOKEN, 'artifact_id': ARTIFACT, 'task_id': e['task_id']}


def script_for(payload):
    body = (HERE / 'remote_v073.py').read_text(encoding='utf-8')
    return 'PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii') + body


def main():
    if (HERE / 'SSH_EXIT.json').exists():
        raise SystemExit('the v0.73 read-only SSH already reached the server once; no retry')
    cfg_raw = (L72 / 'SERIAL_CONFIG_v0_72_BOUND.json').read_bytes()
    cfg = json.loads(cfg_raw)
    deploy = json.loads((L72 / 'evidence/launch/PAYLOAD_MANIFEST.json').read_text(encoding='utf-8'))['code_files']
    payload = build_payload(cfg, deploy, MANIFEST8.read_bytes(), 'h5-cl73-readonly-' + secrets.token_hex(4))
    script = script_for(payload)
    (HERE / 'PAYLOAD.json').write_text(json.dumps(payload, sort_keys=True, indent=1), encoding='utf-8')
    (HERE / 'stdin.sha256').write_text(sha(script.encode('utf-8')) + '\n', encoding='utf-8')
    n = len(list(HERE.glob('attempt_*.json'))) + 1
    start = datetime.datetime.now(datetime.timezone.utc)
    try:
        cp = subprocess.run(SSH + [REMOTE], input=script.encode('utf-8'), capture_output=True, timeout=3600)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout 3600 s'
    end = datetime.datetime.now(datetime.timezone.utc)
    result = {'attempt': n, 'local_clock_utc_start': start.isoformat(), 'local_clock_utc_end': end.isoformat(),
              'local_start_ns': int(start.timestamp() * 1e9), 'local_end_ns': int(end.timestamp() * 1e9),
              'exit_code': rc, 'note': note, 'stdout_bytes': len(out), 'stderr_bytes': len(err),
              'stderr_tail': err.decode('utf-8', 'replace')[-2000:], 'stdin_sha256': sha(script.encode('utf-8')),
              'config_sha256': sha(cfg_raw), 'unit': payload['unit']}
    (HERE / ('attempt_%02d.json' % n)).write_text(json.dumps(result, indent=1), encoding='utf-8')
    if rc == 255 and not out:
        print(json.dumps(result, indent=1))
        raise SystemExit('ssh did not connect; nothing ran on the server')
    (HERE / 'stdout.jsonl').write_bytes(out)
    (HERE / 'stderr.raw').write_bytes(err)
    rows = [json.loads(l) for l in out.decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    result['kinds'] = [r['kind'] for r in rows]
    result['done'] = bool(rows) and rows[-1]['kind'] == 'done'
    (HERE / 'SSH_EXIT.json').write_text(json.dumps(result, indent=1), encoding='utf-8')
    print(json.dumps(result, indent=1))


if __name__ == '__main__':
    main()
