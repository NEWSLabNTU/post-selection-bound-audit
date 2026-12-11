"""CL v0.72 read-only preflight runner: ONE ssh, no retry (refuses if SSH_EXIT.json exists).
The payload lists every path the v0.72 template binds (plus the 18 sample file_list.pkl to hash), the 2,915 dev
allow-list files, the paths that must not exist, the ledger config and the isolation root.  SSH parameters are the
v0.50/r2 ones.  Server side: remote_preflight.py (read-only)."""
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
TEMPLATE = L72 / 'SERIAL_CONFIG_TEMPLATE_v0_72.json'
DEV_ALLOWLIST = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\evidence\dev_allowlist\DEV_ALLOWLIST.json')
DEV_ALLOWLIST_SHA = '9a2237f8c40574bc5b64897b10c8a2a3ef9ab8bac0ba511e8d73632148d12cb2'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'


def sha(b): return hashlib.sha256(b).hexdigest()


def build_payload(template, dev_rows, ledger_config, isolation_root):
    files, seen = [], {}

    def add(label, binding):
        if not binding:
            return
        path, digest = binding['path'], binding.get('sha256')
        digest = None if digest in (None, 'PREFLIGHT_REQUIRED') else digest
        if path in seen:
            assert seen[path] == digest, 'conflicting expected SHA for ' + path
            return
        seen[path] = digest
        files.append({'label': label, 'path': path, 'sha256': digest})
    t = template
    add('A list', t['sequence'][0]['a_targets'])
    add('read_config', t['read_config'])
    for n, d in sorted(t['e_sha256'].items()):
        add('E ' + n, {'path': t['e_dir'] + '/' + n, 'sha256': d})
    for rel, d in sorted(t['unitraj_source_sha256'].items()):
        add('UniTraj ' + rel, {'path': t['unitraj_root'] + '/' + rel, 'sha256': d})
    add('cross_stage_ledger.py', {'path': t['c_dir'] + '/cross_stage_ledger.py', 'sha256': t['cross_stage_ledger_sha256']})
    add('python', {'path': t['python'], 'sha256': None})
    add('batch-6 signature sample h5', t['signature_reference_batch6_sample']['h5'])
    add('batch-6 signature sample file_list', t['signature_reference_batch6_sample']['file_list'])
    for e in t['sequence']:
        b = e['batch_id']
        if e['kind'] == 'TRAIN' and e['batch_id'] != 'train-s02-batch-0001':
            add(b + ' scene_manifest', e['scene_manifest'])
            add(b + ' conversion_binding', e['conversion_binding'])
        add(b + ' dataset_mapping', e['dataset_mapping'])
        add(b + ' start_tokens', e['start_tokens'])
        add(b + ' commit token source', e['commit_tokens'].get('source'))
        if e['sample']:
            add(b + ' sample h5', e['sample']['h5'])
            add(b + ' sample file_list', e['sample']['file_list'])
            add(b + ' sample E receipt', e['sample']['e_receipt'])
    return {'project_root': t['project_root'], 'ledger_config': ledger_config, 'isolation_root': isolation_root,
            'must_not_exist': [e['output_root'] for e in t['sequence']] + [t['code_dir'], t['control_dir']],
            'files': files, 'dev_files': [{'path': r['path'], 'sha256': r['sha256']} for r in dev_rows]}


def script_for(payload):
    body = (HERE / 'remote_preflight.py').read_text(encoding='utf-8')
    b64 = base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii')
    return 'PAYLOAD_B64 = %r\n' % b64 + body


def main():
    if (HERE / 'SSH_EXIT.json').exists():
        raise SystemExit('already run once; no retry')
    template = json.loads(TEMPLATE.read_bytes())
    raw = DEV_ALLOWLIST.read_bytes()
    assert sha(raw) == DEV_ALLOWLIST_SHA
    P = template['project_root']
    payload = build_payload(template, json.loads(raw)['rows'], P + '/configs/task_C_cross_stage_ledger_v1_0/production.json',
                            P + '/isolation')
    script = script_for(payload)
    (HERE / 'PAYLOAD.json').write_text(json.dumps(payload, sort_keys=True, indent=1), encoding='utf-8')
    (HERE / 'stdin.sha256').write_text(sha(script.encode('utf-8')) + '\n', encoding='utf-8')
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    try:
        cp = subprocess.run(SSH + [REMOTE], input=script.encode('utf-8'), capture_output=True, timeout=5400)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout 5400 s'
    (HERE / 'stdout.jsonl').write_bytes(out)
    (HERE / 'stderr.raw').write_bytes(err)
    result = {'local_start_utc': start, 'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'exit_code': rc, 'note': note, 'stdout_bytes': len(out), 'stderr_bytes': len(err),
              'stdin_sha256': sha(script.encode('utf-8')), 'template_sha256': sha(TEMPLATE.read_bytes()),
              'files_checked': len(payload['files']), 'dev_files_checked': len(payload['dev_files']), 'attempts': 1}
    (HERE / 'SSH_EXIT.json').write_text(json.dumps(result, indent=1), encoding='utf-8')
    print(json.dumps(result, indent=1))


if __name__ == '__main__':
    main()
