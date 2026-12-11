"""Validate saved results and prepare resumable scene IDs without inference."""
import argparse
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def inspect(root, design, verify_pools=False):
    folder = root / 'diagnostic_r2_cutoff_sensitivity_v1'
    actual = read(folder / 'run_manifest.json')
    if actual != design['run_manifest']:
        raise ValueError('Sensitivity run manifest changed; do not overwrite it.')
    done, remaining = [], []
    for row in design['scenes']:
        sid = row['scene_id']
        if verify_pools:
            if sha(root / 'diagnostic_pools_val_v1' / (sid + '.npz')) != row['pool_sha256']:
                raise ValueError('Pool changed: ' + sid)
        path = folder / sid / 'result.json'
        if not path.exists():
            if row.get('completed_reference_sha256'):
                raise ValueError('Previously completed panel result missing: ' + sid)
            remaining.append(sid)
            continue
        if row.get('completed_reference_sha256') and sha(path) != row['completed_reference_sha256']:
            raise ValueError('Previously completed panel result changed: ' + sid)
        r = read(path)
        if (r['scene_id'] != sid or r['status'] != 'complete'
            or r['run_signature'] != actual['signature'] or r['pool_sha256'] != row['pool_sha256']):
            raise ValueError('Result identity/status mismatch: ' + sid)
        if sha(path.parent / 'gains.npz') != r['gains_sha256']:
            raise ValueError('Gain matrix checksum mismatch: ' + sid)
        best = {}
        for cutoff in (60, 'full'):
            found = [s for s in r['search'] if s['r'] == 2 and str(s['cutoff']) == str(cutoff)]
            if len(found) != 1:
                raise ValueError('Missing/duplicate r2 record: ' + sid)
            s = found[0]
            n = row['N'] if cutoff == 'full' else min(row['N'], cutoff)
            expected = math.comb(row['K'], 2) * math.comb(n-row['K'], 2)
            if not (s['method'] == 'exact' and s['shell_exact'] and s['B'] == s['shell_size'] == expected):
                raise ValueError('Enumeration check failed: ' + sid)
            if not math.isfinite(s['G']) or not math.isfinite(s['J']):
                raise ValueError('Nonfinite result: ' + sid)
            best[cutoff] = s['G']
        if best['full'] < best[60] - 1e-6:
            raise ValueError('Cumulative gain check failed: ' + sid)
        done.append(sid)
    return done, remaining

def main():
    p = argparse.ArgumentParser()
    p.add_argument('mode', choices=['prepare', 'progress'])
    p.add_argument('--root', type=Path, default=Path('/root/autodl-tmp/skillformer-project'))
    a = p.parse_args()
    d = read(HERE / 'manifest.json')
    done, remaining = inspect(a.root, d, verify_pools=a.mode == 'prepare')
    if a.mode == 'prepare':
        reference = d['run_manifest']
        checks = dict(reference['code_sha256'])
        checks['output/wayformer.skill_only/version_3/checkpoints/epoch=64-val_loss=0.1399.ckpt'] = reference['checkpoint_sha256']
        checks['pth/trajectory_vae_8d_best.pth'] = reference['vae_sha256']
        for file, digest in checks.items():
            if sha(a.root / file) != digest:
                raise ValueError('Code/weights changed: ' + file)
        target = HERE / 'remaining_ids.json'
        temporary = HERE / 'remaining_ids.tmp'
        temporary.write_text(json.dumps(remaining, indent=2)+'\n', encoding='utf-8')
        temporary.replace(target)
    print('Validated full-pool sensitivity results: %d / 106' % len(done), flush=True)
    print('Remaining scenes:', len(remaining), flush=True)
    total = sum(s['r2_full'] for s in d['scenes'] if s['scene_id'] in remaining)
    print('Remaining unique r2 forward calls:', total, flush=True)
    if a.mode == 'prepare':
        print('Preflight passed. Existing completed scenes will not be rerun.', flush=True)

if __name__ == '__main__':
    main()
