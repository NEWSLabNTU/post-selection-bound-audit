"""CL v0.76.2 stage B, B-0 version (tool fa3c6266) runner: ONE ssh.  Before connecting, the three governing files
(STAGE_B_ADDENDUM_B0.md 2ec8fe61..., APPROVAL_NOTE_stage_B_B0.md 0fa58d81..., PROMPT v0.76.2 c045bb80...) are
SHA-checked and the approval note must carry the pasted line; PAYLOAD_MANIFEST_B0.json (81bc83a0...) is SHA-checked
and every one of the 16 staged files and the config is compared with its full SHA there (the abbreviations of
CL81_REPORT.md §4.3 are never used as comparison values).  Any mismatch: stop, no connection.
Refuses if evidence/SSH_EXIT.json exists; an attempt that never connected -- exit 255, no stdout -- is recorded as
attempt_NN.json only.  Server side: remote_stage_b_b0.py.  Afterwards: supplement/ files unpacked under
evidence/files/supplement/, each SUPPLEMENT record appended to cl74_contract_revision/SUPPLEMENT_LEDGER.jsonl through
local_ledgers_supplement.py (append-only, duplicate token refused).
argv: run   (nothing else)"""
import base64
import datetime
import hashlib
import json
import subprocess
import sys
import zlib
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
B0 = HERE.parent
T5 = B0.parent
GOVERNING = {
    B0 / 'STAGE_B_ADDENDUM_B0.md': '2ec8fe61ad50a531ff329318cb7dce1d1ce2dd18308fcf4f6baf35ffb8c80f6f',
    B0 / 'APPROVAL_NOTE_stage_B_B0.md': '0fa58d81a065dc968dc40ea3bff9d2383f24e102451e1763b0c503581923c623',
    T5 / 'cl76_supplement_6_7/PROMPT_CL_v0_76_2_supplement_batches_6_7.md': 'c045bb80d7750cf3296aecc10622430d1214962c43421e13c736e1792b4abf86',
}
APPROVAL_LINE = '批准 CL v0.76.2 阶段 B（B-0 版本 fa3c6266）'
MANIFEST = B0 / 'PAYLOAD_MANIFEST_B0.json'
MANIFEST_SHA = '81bc83a0ebd34bf4e6019e4b68d53860cdec019ae280087d45de5bc53ffe4df2'
TOOL_SHA = 'fa3c6266afebe7c54858d456958d55d38bfc8a21c14649e167d8efc87101569e'
CONFIG = B0 / 'config/SUPPLEMENT_CONFIG_v1_B0.json'
CONFIG_SHA = '2f0ac88873d00173d5b5500896316c7831ce316318e437adfe85daee59e98241'
V4_MANIFEST = T5 / 'cl75_driver_v4/stage_b/evidence/PAYLOAD_MANIFEST.json'
V4_MANIFEST_SHA = '2afe0f9f1a9a1cceaf9e9bf6567891aa98169cdd7a3835ecfe0089c28ba3df2f'
LOCAL_REGISTER_TOOL = B0 / 'local_ledgers_supplement.py'
LOCAL_REGISTER_TOOL_SHA = 'e7d111b5af435233e151e080dbad8e1bb534f322fb259f9e422d73dd33417366'
LOCAL_REGISTER = T5 / 'cl74_contract_revision/SUPPLEMENT_LEDGER.jsonl'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE_PYTHON = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
WAIT_SECONDS = 5 * 3600
WATCH_NAMES = ('serial_driver', 'supplement_committed', 'run_full_autobot_h5', 'd_parent', 'supervisor.py',
               'expected_set', 'verify_full_h5', 'dev_filter_confirm')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def local_checks():
    """Returns (manifest, manifest_raw, cfg, cfg_raw, files{rel: bytes}, binding rows); raises SystemExit on any mismatch."""
    rows = []
    for path, want in GOVERNING.items():
        got = sha(path.read_bytes())
        rows.append({'file': str(path), 'sha256': got, 'want': want, 'ok': got == want})
        if got != want:
            raise SystemExit('governing file SHA mismatch: %s' % path)
    if APPROVAL_LINE not in (B0 / 'APPROVAL_NOTE_stage_B_B0.md').read_text(encoding='utf-8'):
        raise SystemExit('approval note lacks the pasted line')
    manifest_raw = MANIFEST.read_bytes()
    if sha(manifest_raw) != MANIFEST_SHA:
        raise SystemExit('PAYLOAD_MANIFEST_B0.json SHA mismatch')
    m = json.loads(manifest_raw)
    cfg_raw = CONFIG.read_bytes()
    if sha(cfg_raw) != CONFIG_SHA or m['config'] != {'name': 'SUPPLEMENT_CONFIG_v1_B0.json', 'sha256': CONFIG_SHA}:
        raise SystemExit('config SHA / manifest config entry mismatch')
    cfg = json.loads(cfg_raw)
    if m['file_count'] != 16 or len(m['files']) != 16 or m['files'].get('supplement_committed.py') != TOOL_SHA:
        raise SystemExit('manifest is not the 16-file B-0 set')
    staging = Path(m['local_staging_dir'])
    if staging.resolve() != (B0 / 'deploy/task_CL76_supplement_v1').resolve():
        raise SystemExit('manifest staging dir differs')
    on_disk = sorted(p.relative_to(staging).as_posix() for p in staging.rglob('*') if p.is_file())
    if on_disk != sorted(m['files']):
        raise SystemExit('staging dir entries differ from the manifest: %s' % on_disk)
    files = {}
    for rel, want in sorted(m['files'].items()):
        data = (staging / rel).read_bytes()
        rows.append({'file': 'deploy/task_CL76_supplement_v1/' + rel, 'sha256': sha(data), 'want': want, 'ok': sha(data) == want})
        if sha(data) != want:
            raise SystemExit('staged file SHA mismatch: ' + rel)
        files[rel] = data
    if m['server_code_dir'] != cfg['code_dir']:
        raise SystemExit('manifest server_code_dir differs from config code_dir')
    if any(cfg['code_sha256'][n] != m['files'][n] for n in cfg['code_sha256']) or len(cfg['code_sha256']) != 12:
        raise SystemExit('config code_sha256 differs from the manifest')
    v4_raw = V4_MANIFEST.read_bytes()
    if sha(v4_raw) != V4_MANIFEST_SHA:
        raise SystemExit('v4 PAYLOAD_MANIFEST.json SHA mismatch')
    v4 = json.loads(v4_raw)
    v4_files = {**v4['code_files'], **{'inputs/' + n: s for n, s in v4['inputs'].items()}}
    if len(v4_files) != 15 or any(m['files'][k] != v for k, v in v4_files.items()):
        raise SystemExit('the 15 v4 files differ between the v4 manifest and PAYLOAD_MANIFEST_B0')
    return m, manifest_raw, cfg, cfg_raw, files, v4, v4_files, rows


def build_payload(m, cfg, cfg_raw, files, v4, v4_files, wait_seconds=WAIT_SECONDS):
    batches = [{k: b[k] for k in ('batch_id', 'token', 'task_id', 'output_root', 'receipt', 'committed_tree_state',
                                  'committed_actual_bytes')} for b in cfg['supplement']['batches']]
    return {'code_dir': cfg['code_dir'], 'control_dir': cfg['control_dir'], 'project_root': cfg['project_root'],
            'python': cfg['python'], 'endpoint': cfg['endpoint'], 'c_dir': cfg['c_dir'],
            'cross_stage_ledger_sha256': cfg['cross_stage_ledger_sha256'],
            'files': {rel: {'b64': base64.b64encode(data).decode('ascii'), 'sha256': m['files'][rel]} for rel, data in files.items()},
            'config': {'name': m['config']['name'], 'sha256': m['config']['sha256'], 'b64': base64.b64encode(cfg_raw).decode('ascii')},
            'v4_code_dir': v4['code_dir'], 'v4_files': v4_files, 'batches': batches, 'wait_seconds': wait_seconds,
            'watch_names': list(WATCH_NAMES)}


def script_for(payload, remote_path=HERE / 'remote_stage_b_b0.py'):
    body = remote_path.read_bytes()
    return ('PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii')).encode('utf-8') + body


def payload_summary(payload):
    out = {k: v for k, v in payload.items() if k not in ('files', 'config')}
    out['files'] = {rel: v['sha256'] for rel, v in payload['files'].items()}
    out['config'] = {'name': payload['config']['name'], 'sha256': payload['config']['sha256'],
                     'server_path': payload['code_dir'] + '/' + payload['config']['name']}
    return out


def unpack(rows, dest):
    written = []
    for r in rows:
        if r.get('kind') != 'control_files':
            continue
        root = r['root']
        for f in r['files']:
            c = f.get('content')
            if not c:
                written.append({'remote': f['path'], 'local': None, 'sha256': f['sha256'], 'note': 'not packed (> 32 MB)'})
                continue
            data = zlib.decompress(base64.b64decode(c['zlib_b64']))
            assert len(data) == c['raw_bytes'] and sha(data) == c['sha256'] == f['sha256'], f['path']
            out = Path(dest) / f['path'][len(root) + 1:]
            out.parent.mkdir(parents=True, exist_ok=True)
            with open(out, 'xb') as handle:
                handle.write(data)
            written.append({'remote': f['path'], 'local': out.as_posix(), 'sha256': f['sha256']})
    return written


def register(sup_dir, tokens, register_path):
    if sha(LOCAL_REGISTER_TOOL.read_bytes()) != LOCAL_REGISTER_TOOL_SHA:
        return {'error': 'local_ledgers_supplement.py SHA mismatch; nothing registered'}
    sys.path.insert(0, str(B0))
    import local_ledgers_supplement as LS
    out = {}
    for token in tokens:
        rec_path = Path(sup_dir) / ('SUPPLEMENT_%s.json' % token)
        if not rec_path.exists():
            out[token] = 'no SUPPLEMENT record'
            continue
        record = json.loads(rec_path.read_text(encoding='utf-8'))
        try:
            out[token] = LS.append_supplement(register_path, record)
        except SystemExit as exc:
            out[token] = 'refused: %s' % exc
    return out


def main():
    if sys.argv[1:] != ['run']:
        raise SystemExit(__doc__)
    ev = HERE / 'evidence'
    ev.mkdir(exist_ok=True)
    if (ev / 'SSH_EXIT.json').exists():
        raise SystemExit('stage B SSH already reached the server once; no retry')
    m, manifest_raw, cfg, cfg_raw, files, v4, v4_files, rows = local_checks()
    payload = build_payload(m, cfg, cfg_raw, files, v4, v4_files)
    assert payload['python'] == REMOTE_PYTHON
    script = script_for(payload)
    (ev / 'LOCAL_CHECKS.json').write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding='utf-8')
    (ev / 'stdin.sha256').write_text(sha(script) + '\n', encoding='utf-8')
    (ev / 'PAYLOAD.json').write_text(json.dumps({**payload_summary(payload), 'manifest_sha256': MANIFEST_SHA,
                                                 'remote_stage_b_b0_sha256': sha((HERE / 'remote_stage_b_b0.py').read_bytes()),
                                                 'run_stage_b_b0_sha256': sha(Path(__file__).read_bytes())},
                                                indent=1, sort_keys=True), encoding='utf-8')
    n = len(list(ev.glob('attempt_*.json'))) + 1
    start = datetime.datetime.now(datetime.timezone.utc)
    try:
        cp = subprocess.run(SSH + [REMOTE_PYTHON + ' -B -I -S -'], input=script, capture_output=True, timeout=WAIT_SECONDS + 3600)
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
    result['unpacked'] = unpack(rows, ev / 'files' / 'supplement')
    tokens = [b['token'] for b in payload['batches']]
    result['local_register'] = register(ev / 'files' / 'supplement', tokens, LOCAL_REGISTER)
    (ev / 'SSH_EXIT.json').write_text(json.dumps(result, indent=1, ensure_ascii=False, default=str), encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'unpacked'}, indent=1, ensure_ascii=False, default=str))


if __name__ == '__main__':
    main()
