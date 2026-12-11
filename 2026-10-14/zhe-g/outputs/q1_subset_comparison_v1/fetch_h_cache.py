"""Read-only transfer of the exact 933 H cache pairs; never runs a model.

Remote reads are limited to the H analysis input manifests, cross-checked
against the frozen H action-map scene IDs. The only remote command is tar.
"""
import hashlib
import io
import json
import shlex
import subprocess
import tarfile
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent
REMOTE_PREFIX = '/root/autodl-tmp/data_size_learning_curve_v1/data/'


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def prepare_files():
    expected = {}
    for model, count in [('SF', 474), ('WF', 459)]:
        with np.load(BASE/'h_run_v1'/'structure'/f'action_map_{model}.npz', allow_pickle=False) as z:
            sids = {str(s) for s in z['scene_ids']}
        assert len(sids) == count
        manifest = json.loads((BASE/'h_run_v1'/'analysis_r2'/f'inputs_sha256_{model}.json').read_text(encoding='utf-8'))
        for e in manifest['entries']:
            if e['path'].startswith(REMOTE_PREFIX + model + '/'):
                rel = e['path'][len(REMOTE_PREFIX):]
                parts = Path(rel).parts
                assert len(parts) == 3 and parts[0] == model and parts[1] in sids
                assert parts[2] in ('complete.json', 'gains.npz')
                assert rel not in expected
                expected[rel] = {'sha256': e['sha256'], 'size': e['size']}
        assert sum(k.startswith(model + '/') for k in expected) == 2*count
    assert len(expected) == 1866
    return expected


def main():
    expected = prepare_files()
    dest = ROOT/'inputs'/'h_cache'
    meta = ROOT/'inputs'/'H_CACHE_SOURCE_MANIFEST.json'
    dest.mkdir(parents=True, exist_ok=True)
    if meta.exists():
        assert json.loads(meta.read_text(encoding='utf-8')) == expected
    else:
        meta.write_text(json.dumps(expected, indent=2), encoding='utf-8')
    missing = []
    for rel, e in expected.items():
        p = dest/rel
        if p.exists():
            assert p.stat().st_size == e['size'] and sha_bytes(p.read_bytes()) == e['sha256'], rel
        else:
            missing.append(rel)
    if missing:
        logs = ROOT/'local_logs'
        logs.mkdir(exist_ok=True)
        # Short argv-only requests avoid the stalled long stdin/tar stream.
        # This retries only the read-only transfer, never an analysis/model run.
        for offset in range(0, len(missing), 64):
            batch=missing[offset:offset+64]
            command='cd /root/autodl-tmp/data_size_learning_curve_v1/data && tar -czf - -- '+ ' '.join(shlex.quote(x) for x in batch)
            args = ['ssh', '-p', '48329', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=15',
                    '-o', 'ServerAliveInterval=30', '-o', 'ServerAliveCountMax=3',
                    'root@connect.bjb1.seetacloud.com', command]
            proc = subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            with (logs/'local_pids.jsonl').open('a', encoding='utf-8') as f:
                f.write(json.dumps({'utc': datetime.now(timezone.utc).isoformat(), 'pid': proc.pid,
                                    'kind': 'ssh_read_only_tar_batch', 'files_requested': len(batch), 'offset':offset})+'\n')
            try:
                payload, err = proc.communicate(timeout=90)
            except subprocess.TimeoutExpired:
                proc.kill()
                payload, err = proc.communicate()
                (logs/f'fetch_batch_{offset}_stderr.txt').write_bytes(err)
                raise RuntimeError('Read-only batch transfer timed out; own SSH client stopped')
            (logs/f'fetch_batch_{offset}_stderr.txt').write_bytes(err)
            assert proc.returncode == 0, 'SSH/tar failed: '+err.decode(errors='replace')
            seen = set()
            with tarfile.open(fileobj=io.BytesIO(payload), mode='r:gz') as tf:
                for item in tf:
                    assert item.isfile() and item.name in batch and item.name not in seen, item.name
                    data = tf.extractfile(item).read()
                    e = expected[item.name]
                    assert len(data) == e['size'] and sha_bytes(data) == e['sha256'], item.name
                    p = dest/item.name
                    assert not p.exists()
                    p.parent.mkdir(parents=True, exist_ok=True)
                    with p.open('xb') as f:
                        f.write(data)
                    seen.add(item.name)
            assert seen == set(batch), 'Incomplete archive'
            print(json.dumps({'transferred':offset+len(batch),'requested':len(missing)}), flush=True)
    verified = []
    for rel, e in expected.items():
        p = dest/rel
        actual = sha_bytes(p.read_bytes())
        assert actual == e['sha256'] and p.stat().st_size == e['size'], rel
        verified.append({'path': rel, 'expected': e['sha256'], 'actual': actual, 'equal': True})
    report = ROOT/'inputs'/'H_CACHE_COPY_VERIFICATION.json'
    assert not report.exists(), 'Verification already exists; do not overwrite'
    report.write_text(json.dumps({'status': 'PASS', 'files': len(verified),
                                  'bytes': sum(e['size'] for e in expected.values()),
                                  'new_forwards': 0, 'remote_writes': 0, 'entries': verified}, indent=2), encoding='utf-8')
    print(json.dumps({'status': 'PASS', 'files': len(verified), 'new_forwards': 0, 'remote_writes': 0}))


if __name__ == '__main__':
    main()
