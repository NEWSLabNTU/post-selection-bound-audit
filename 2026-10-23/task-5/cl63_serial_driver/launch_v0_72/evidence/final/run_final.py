"""CL v0.72 read-only final retrieval runner: ONE completed ssh.  Refuses if an earlier attempt reached the server
(SSH_EXIT.json with any stdout); an attempt that never connected (exit 255, no stdout) is recorded as
attempt_NN.json and does not count as the retrieval.  Server side: remote_final.py (read-only).  The packed file
contents are unpacked under files/ (path relative to P); stdout.jsonl keeps every row as received."""
import base64
import datetime
import hashlib
import json
import subprocess
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
L72 = HERE.parents[1]
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
TOUCHED = ('train-s02-batch-0007', 'train-s02-batch-0008')
TOKENS = ('12840f22610844b9badbc95aaf087d91', 'b7e7505aaaf54087aa1aa77c625496bf')  # old HELD 973eb53b shows in non_terminal
FULL = ('gate_report.json', 'checker.stderr', 'checker_plan.json', 'checker.stdout.json', 'supervisor_receipt.json',
        'supervisor_receipt_verify.json', 'verification.json', 'writer_identity.json', 'identities.json',
        'full_sample.json', 'native.log')
GREP = ('native.log', 'checker.stdout.json', 'checker.stderr')
WORDS = ('traceback', 'error', 'exception', 'fail', 'mismatch')


def sha(b): return hashlib.sha256(b).hexdigest()


def build_payload(cfg, launch):
    seq = {e['batch_id']: e for e in cfg['sequence']}
    return {'project_root': cfg['project_root'], 'code_dir': cfg['code_dir'], 'control_dir': cfg['control_dir'],
            'driver_pid': launch['pid'], 'driver_start_ticks': launch['stat']['start_ticks'],
            'product_dirs': [seq[b]['output_root'] for b in TOUCHED],
            'must_still_be_absent': [e['output_root'] for e in cfg['sequence'] if e['batch_id'] not in TOUCHED],
            'product_full_names': list(FULL), 'product_grep_names': list(GREP), 'grep_words': list(WORDS),
            'ledger_config': cfg['project_root'] + '/configs/task_C_cross_stage_ledger_v1_0/production.json',
            'tokens': list(TOKENS),
            'task_ids': [seq[b]['task_id'] for b in TOUCHED]}


def script_for(payload):
    body = (HERE / 'remote_final.py').read_text(encoding='utf-8')
    return 'PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload, sort_keys=True).encode('utf-8')).decode('ascii') + body


def unpack(rows, project_root, dest):
    written = []
    for r in rows:
        for key, suffix in (('content', ''), ('head', '.head'), ('tail', '.tail')):
            item = r.get(key)
            if not isinstance(item, dict) or 'zlib_b64' not in item:
                continue
            data = zlib.decompress(base64.b64decode(item['zlib_b64']))
            assert len(data) == item['raw_bytes'] and sha(data) == item['sha256'], r['path']
            rel = r['path'][len(project_root) + 1:] if r['path'].startswith(project_root + '/') else r['path'].lstrip('/')
            out = dest / (rel + suffix)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data)
            written.append({'remote': r['path'], 'part': key, 'local': out.relative_to(dest.parent).as_posix(),
                            'bytes': len(data), 'sha256': item['sha256']})
    return written


def main():
    if (HERE / 'SSH_EXIT.json').exists():
        raise SystemExit('final retrieval already reached the server once; no retry')
    cfg_raw = (L72 / 'SERIAL_CONFIG_v0_72_BOUND.json').read_bytes()
    cfg = json.loads(cfg_raw)
    launch = json.loads((L72 / 'evidence/launch/SSH_EXIT.json').read_text(encoding='utf-8'))['driver']
    payload = build_payload(cfg, launch)
    script = script_for(payload)
    (HERE / 'PAYLOAD.json').write_text(json.dumps(payload, sort_keys=True, indent=1), encoding='utf-8')
    (HERE / 'stdin.sha256').write_text(sha(script.encode('utf-8')) + '\n', encoding='utf-8')
    n = len(list(HERE.glob('attempt_*.json'))) + 1
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    try:
        cp = subprocess.run(SSH + [REMOTE], input=script.encode('utf-8'), capture_output=True, timeout=3600)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout 3600 s'
    result = {'attempt': n, 'local_start_utc': start, 'local_end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'exit_code': rc, 'note': note, 'stdout_bytes': len(out), 'stderr_bytes': len(err),
              'stderr_tail': err.decode('utf-8', 'replace')[-2000:], 'stdin_sha256': sha(script.encode('utf-8')),
              'config_sha256': sha(cfg_raw)}
    (HERE / ('attempt_%02d.json' % n)).write_text(json.dumps(result, indent=1), encoding='utf-8')
    if rc == 255 and not out:
        print(json.dumps(result, indent=1))
        raise SystemExit('ssh did not connect; nothing ran on the server')
    (HERE / 'stdout.jsonl').write_bytes(out)
    (HERE / 'stderr.raw').write_bytes(err)
    rows = [json.loads(l) for l in out.decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    result['kinds_count'] = {k: sum(1 for r in rows if r['kind'] == k) for k in sorted({r['kind'] for r in rows})}
    result['done'] = bool(rows) and rows[-1]['kind'] == 'done'
    result['unpacked'] = unpack(rows, cfg['project_root'], HERE / 'files')
    (HERE / 'SSH_EXIT.json').write_text(json.dumps(result, indent=1), encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'unpacked'}, indent=1))


if __name__ == '__main__':
    main()
