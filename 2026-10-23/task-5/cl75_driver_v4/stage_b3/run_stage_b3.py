"""CL v0.75 stage B-3 runner: ONE ssh, only with the pasted line as argv[1] (PROMPT_CL_v0_75_stage_B2_B3.md: the
server is contacted only after the B-2 report is reviewed and「批准 CL v0.75 阶段 B-3」is received).  Refuses if
evidence/SSH_EXIT.json exists; an attempt that never connected -- exit 255, no stdout -- is recorded as attempt_NN.json
only.  Payload: the expectations of the stage B PAYLOAD_MANIFEST.json (SHA 2afe0f9f..., kept unchanged) -- code and
input SHAs, config name and SHA, code/control dirs, the batch-8 acceptance arguments -- and the bound config's python;
nothing is deployed.  Server side: remote_stage_b3.py.  Afterwards: control-dir files unpacked under
evidence/files/, a PASS ACCEPTANCE record appended to cl74_contract_revision/ACCEPTANCE_LEDGER.jsonl (local_ledgers.py,
append-only)."""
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
MANIFEST = V4 / 'stage_b/evidence/PAYLOAD_MANIFEST.json'
MANIFEST_SHA = '2afe0f9f1a9a1cceaf9e9bf6567891aa98169cdd7a3835ecfe0089c28ba3df2f'
CONFIG = V4 / 'stage_b/SERIAL_CONFIG_v4_BOUND.json'
CONFIG_SHA = '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3'
LOCAL_ACCEPTANCE = T5 / 'cl74_contract_revision/ACCEPTANCE_LEDGER.jsonl'
APPROVAL = '批准 CL v0.75 阶段 B-3'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
WAIT_SECONDS = 5 * 3600


def sha(b): return hashlib.sha256(b).hexdigest()


def build_payload(manifest_raw, cfg_raw, wait_seconds):
    m = json.loads(manifest_raw)
    cfg = json.loads(cfg_raw)
    assert m['config']['sha256'] == sha(cfg_raw) and m['code_dir'] == cfg['code_dir'] and m['control_dir'] == cfg['control_dir']
    assert len(m['code_files']) == 11 and len(m['inputs']) == 4
    return {'code_dir': m['code_dir'], 'control_dir': m['control_dir'], 'python': cfg['python'],
            'code_files': m['code_files'], 'inputs': m['inputs'], 'config': m['config'], 'accept': m['accept'],
            'wait_seconds': wait_seconds}


def script_for(payload):
    body = (HERE / 'remote_stage_b3.py').read_bytes()
    return ('PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii')).encode('utf-8') + body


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
            out = Path(dest) / f['path'][len(control_dir) + 1:]
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data)
            written.append({'remote': f['path'], 'local': out.as_posix(), 'sha256': f['sha256']})
    return written


def register(files_dir, token, register_path):
    rec_path = Path(files_dir) / 'acceptance' / ('ACCEPTANCE_%s.json' % token)
    if not rec_path.exists():
        return 'no ACCEPTANCE record'
    record = json.loads(rec_path.read_text(encoding='utf-8'))
    if record.get('result') != 'PASS':
        return 'record not PASS'
    sys.path[:0] = [str(V4)]
    import local_ledgers as L
    return L.append_acceptance(register_path, record)


def main():
    if sys.argv[1:] != [APPROVAL]:
        raise SystemExit('usage: run_stage_b3.py "%s"  (only after the B-2 report is reviewed)' % APPROVAL)
    ev = HERE / 'evidence'
    ev.mkdir(exist_ok=True)
    if (ev / 'SSH_EXIT.json').exists():
        raise SystemExit('stage B-3 SSH already reached the server once; no retry')
    manifest_raw, cfg_raw = MANIFEST.read_bytes(), CONFIG.read_bytes()
    assert sha(manifest_raw) == MANIFEST_SHA and sha(cfg_raw) == CONFIG_SHA
    payload = build_payload(manifest_raw, cfg_raw, WAIT_SECONDS)
    script = script_for(payload)
    (ev / 'stdin.sha256').write_text(sha(script) + '\n', encoding='utf-8')
    (ev / 'PAYLOAD.json').write_text(json.dumps({**payload, 'manifest_sha256': MANIFEST_SHA,
                                                 'remote_stage_b3_sha256': sha((HERE / 'remote_stage_b3.py').read_bytes())},
                                                indent=1, sort_keys=True), encoding='utf-8')
    n = len(list(ev.glob('attempt_*.json'))) + 1
    start = datetime.datetime.now(datetime.timezone.utc)
    try:
        cp = subprocess.run(SSH + [REMOTE], input=script, capture_output=True, timeout=WAIT_SECONDS + 3600)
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
    result['kinds'] = [r['kind'] for r in rows if r['kind'] != 'heartbeat']
    result['heartbeats'] = sum(1 for r in rows if r['kind'] == 'heartbeat')
    result['unpacked'] = unpack(rows, ev / 'files', payload['control_dir'])
    result['local_register'] = register(ev / 'files', payload['accept']['token'], LOCAL_ACCEPTANCE)
    (ev / 'SSH_EXIT.json').write_text(json.dumps(result, indent=1, ensure_ascii=False, default=str), encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'unpacked'}, indent=1, ensure_ascii=False, default=str))


if __name__ == '__main__':
    main()
