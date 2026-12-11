"""CL v0.75 stage B runner: ONE ssh (refuses if SSH_EXIT.json exists; an attempt that never connected -- exit 255,
no stdout -- is recorded as attempt_NN.json only).  Payload: the 11 code files named in the bound config's
code_sha256 (each local SHA must equal it), the 4 inputs bound under code_dir/inputs/, the bound config itself,
the devkit locations and the batch-8 acceptance arguments.  Server side: remote_stage_b.py.  SSH parameters as in
v0.50/r2/v0.72/v0.73.  Afterwards: control-dir files unpacked under evidence/files/, and a PASS ACCEPTANCE record
appended to cl74_contract_revision/ACCEPTANCE_LEDGER.jsonl (append-only, local_ledgers.py)."""
import base64
import datetime
import hashlib
import json
import subprocess
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
T5 = V4.parent
S0 = T5 / 'cl61_h5_contract/stage0/code'
R2 = T5 / 'cl61_h5_contract/stage1r2/code'
SOURCES = {'d_parent.py': S0, 'run_full_autobot_h5.py': S0, 'base_dataset_provenance.py': S0, 'shared_budget.py': S0,
           'ledger_client.py': S0, 'supervisor.py': R2, 'verify_full_h5.py': V4, 'serial_driver.py': V4,
           'dev_filter_confirm.py': V4, 'expected_set.py': V4, 'v4_rules.py': V4}
INPUTS = {'dev_scene_manifest.json': T5 / 'cl63_serial_driver/dev_inputs/dev_scene_manifest.json',
          'dev_targets_ego.csv.gz': T5 / 'cl63_serial_driver/dev_inputs/dev_targets_ego.csv.gz',
          'batch1_scene_manifest.json': T5 / 'cl63_serial_driver/batches_1_5/batch1_scene_manifest.json',
          'a_ego_exclusions.json': V4 / 'inputs/a_ego_exclusions.json'}
CONFIG = HERE / 'SERIAL_CONFIG_v4_BOUND.json'
CONFIG_NAME = 'serial_config_v4.json'
LOCAL_ACCEPTANCE = T5 / 'cl74_contract_revision/ACCEPTANCE_LEDGER.jsonl'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
WAIT_SECONDS = 5 * 3600


def sha(b): return hashlib.sha256(b).hexdigest()


def item(data): return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': sha(data)}


def build_payload(cfg_raw):
    cfg = json.loads(cfg_raw)
    assert set(cfg['code_sha256']) == set(SOURCES)
    code = {}
    for name, digest in cfg['code_sha256'].items():
        data = (SOURCES[name] / name).read_bytes()
        assert sha(data) == digest, 'local code differs from the config: ' + name
        code[name] = item(data)
    bound = {}
    for b in [cfg['a_ego_exclusions']] + [e.get(k) for e in cfg['sequence'] for k in ('scene_manifest', 'a_targets')]:
        if b and b['path'].startswith(cfg['code_dir'] + '/inputs/'):
            bound[b['path'].rsplit('/', 1)[1]] = b['sha256']
    assert set(bound) == set(INPUTS), (sorted(bound), sorted(INPUTS))
    ins = {}
    for name, path in INPUTS.items():
        data = Path(path).read_bytes()
        assert sha(data) == bound[name], 'input differs from the config: ' + name
        ins[name] = item(data)
    a = cfg['acceptance'][0]
    e8 = next(e for e in cfg['sequence'] if e['batch_id'] == a['batch_id'])
    return {'code_dir': cfg['code_dir'], 'control_dir': cfg['control_dir'], 'python': cfg['python'],
            'code_files': code, 'inputs': ins, 'config': {**item(cfg_raw), 'name': CONFIG_NAME},
            'devkit_root': P + '/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit',
            'convert_env_root': P + '/env/miniforge3/envs/convert_nuplan',
            'accept': {'batch_id': a['batch_id'], 'token': a['token'], 'output_root': a['output_root'],
                       'tree_state': a['expected_tree_state_sha256'], 'manifest_sha256': e8['scene_manifest']['sha256']},
            'wait_seconds': WAIT_SECONDS}


def script_for(payload):
    body = (HERE / 'remote_stage_b.py').read_text(encoding='utf-8')
    return 'PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii') + body


def unpack(rows, dest, control_dir):
    written = []
    for r in rows:
        if r.get('kind') != 'control_files':
            continue
        for f in r['files']:
            c = f.get('content')
            if not c:
                continue
            data = zlib.decompress(base64.b64decode(c['zlib_b64']))
            assert len(data) == c['raw_bytes'] and sha(data) == c['sha256'] == f['sha256'], f['path']
            rel = f['path'][len(control_dir) + 1:]
            out = dest / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data)
            written.append({'remote': f['path'], 'local': out.relative_to(HERE).as_posix(), 'sha256': f['sha256']})
    return written


def main():
    ev = HERE / 'evidence'
    ev.mkdir(exist_ok=True)
    if (ev / 'SSH_EXIT.json').exists():
        raise SystemExit('stage B SSH already reached the server once; no retry')
    cfg_raw = CONFIG.read_bytes()
    sys.path[:0] = [str(V4)]
    import serial_driver as S
    cfg = S.load_config(CONFIG, sha(cfg_raw))
    payload = build_payload(cfg_raw)
    script = script_for(payload)
    (ev / 'stdin.sha256').write_text(sha(script.encode('utf-8')) + '\n', encoding='utf-8')
    (ev / 'PAYLOAD_MANIFEST.json').write_text(json.dumps(
        {'config': {'name': CONFIG_NAME, 'sha256': payload['config']['sha256']},
         'code_files': {n: v['sha256'] for n, v in payload['code_files'].items()},
         'inputs': {n: v['sha256'] for n, v in payload['inputs'].items()},
         **{k: payload[k] for k in ('code_dir', 'control_dir', 'devkit_root', 'convert_env_root', 'accept', 'wait_seconds')}},
        indent=1, sort_keys=True), encoding='utf-8')
    n = len(list(ev.glob('attempt_*.json'))) + 1
    start = datetime.datetime.now(datetime.timezone.utc)
    try:
        cp = subprocess.run(SSH + [REMOTE], input=script.encode('utf-8'), capture_output=True, timeout=WAIT_SECONDS + 3600)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'
    end = datetime.datetime.now(datetime.timezone.utc)
    result = {'attempt': n, 'local_clock_utc_start': start.isoformat(), 'local_clock_utc_end': end.isoformat(),
              'exit_code': rc, 'note': note, 'stdout_bytes': len(out), 'stderr_bytes': len(err),
              'stderr_tail': err.decode('utf-8', 'replace')[-2000:], 'stdin_sha256': sha(script.encode('utf-8')),
              'config_sha256': payload['config']['sha256']}
    (ev / ('attempt_%02d.json' % n)).write_text(json.dumps(result, indent=1), encoding='utf-8')
    if rc == 255 and not out:
        print(json.dumps(result, indent=1))
        raise SystemExit('ssh did not connect; nothing ran on the server')
    (ev / 'stdout.jsonl').write_bytes(out)
    (ev / 'stderr.raw').write_bytes(err)
    rows = [json.loads(l) for l in out.decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    result['kinds'] = [r['kind'] for r in rows if r['kind'] != 'heartbeat']
    result['heartbeats'] = sum(1 for r in rows if r['kind'] == 'heartbeat')
    result['unpacked'] = unpack(rows, ev / 'files', payload['control_dir'])
    rec_path = ev / 'files' / 'acceptance' / ('ACCEPTANCE_%s.json' % payload['accept']['token'])
    if rec_path.exists():
        import local_ledgers as L
        record = json.loads(rec_path.read_text(encoding='utf-8'))
        result['local_register'] = L.append_acceptance(LOCAL_ACCEPTANCE, record) if record.get('result') == 'PASS' else 'not PASS'
    (ev / 'SSH_EXIT.json').write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'unpacked'}, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
