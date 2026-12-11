"""Local stand-in rehearsal (tooling, not an acceptance check): unpack the deploy tar, make three synthetic windows
(full with 2 candidates, partial without candidates, full with 1 candidate), run womd_throughput.py --mode synthetic
and verify_throughput.py --mode synthetic --negative on them. No server, no real data, no model weights.

usage: python -B smoke_local.py NEW_SCRATCH_DIR DEPLOY_DIR
"""
import hashlib
import io
import json
import lzma
import os
import subprocess
import sys
import tarfile
from pathlib import Path

import numpy as np

T5 = Path(__file__).resolve().parents[5]
UNITRAJ = T5 / 'cl649_three_model_tech_survey/repos/UniTraj'
STANDIN_WINDOWS_SHA = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'  # stand-in receipt value


def sha(data):
    return hashlib.sha256(data).hexdigest()


def window(rng, wid, nv, L, idx):
    def rows(n, valid_rows):
        x = np.zeros((n, 21, 39), dtype=np.float32)
        m = np.zeros((n, 21), dtype=bool)
        pos = np.zeros((n, 21, 3), dtype=np.float32)
        last = np.zeros((n, 3), dtype=np.float32)
        for r in range(valid_rows):
            m[r] = rng.random(21) > 0.2
            m[r, -1] = True
            pos[r][m[r]] = rng.normal(0, 20, (int(m[r].sum()), 3)).astype(np.float32)
            x[r, :, 0:3] = pos[r]
            x[r][m[r], 3:] = rng.normal(0, 1, (int(m[r].sum()), 36)).astype(np.float32)
            last[r] = pos[r, -1]
        return x, m, pos, last
    arrays = {}
    for prefix, n, valid in (('s0_', 32, nv), ('cand_', L, L)):
        x, m, pos, last = rows(n, valid)
        arrays.update({prefix + 'obj_trajs': x, prefix + 'obj_trajs_mask': m, prefix + 'obj_trajs_pos': pos,
                       prefix + 'obj_trajs_last_pos': last})
    arrays.update(w_map_polylines=rng.normal(0, 1, (8, 20, 29)).astype(np.float32), w_map_polylines_mask=np.ones((8, 20), dtype=bool),
                  w_map_polylines_center=np.zeros((8, 3), dtype=np.float32), w_track_index_to_predict=np.array(0, dtype=np.int64),
                  w_center_objects_world=np.zeros(10, dtype=np.float32), w_map_center=np.zeros(3, dtype=np.float32))
    ids = ['%s-obj-%02d' % (wid, i) for i in range(nv)] + [None] * (32 - nv)
    return arrays, {'window_id': wid, 'target_id': ids[0], 'slot_ids': ids, 'cand_ids': ['%s-cand-%d' % (wid, i) for i in range(L)],
                    'center_objects_type': 1, 'dataset_name': 'waymo', 'noise_window_index': idx}


def main():
    scratch, deploy = Path(sys.argv[1]), Path(sys.argv[2])
    scratch.mkdir(exist_ok=False)
    code = scratch / 'code'
    code.mkdir()
    with tarfile.open(fileobj=io.BytesIO(lzma.decompress((deploy / 'code.tar.xz').read_bytes()))) as tar:
        tar.extractall(code)
    for line in (deploy / 'CODE_SUMS.txt').read_text(encoding='utf-8').splitlines():
        digest, name = line.split('  ', 1)
        assert sha((code / name).read_bytes()) == digest, name
    sys.path.insert(0, str(code / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'))
    sys.path.insert(0, str(code / 'cl131_post_seed2_tools/tools'))
    import entry
    rng = np.random.default_rng(7)
    inputs = scratch / 'inputs'
    (inputs / 'w').mkdir(parents=True)
    manifest, selection, population = [], [], []
    for idx, (wid, nv, L) in enumerate((('wA', 32, 2), ('wB', 10, 0), ('wC', 32, 1))):
        arrays, meta = window(rng, wid, nv, L, idx)
        meta['frame'] = dict(entry.FRAME)
        entry.validate_window(meta, arrays)
        buf = io.BytesIO()
        np.savez(buf, **arrays)
        name = 'w/%s.npz' % wid
        (inputs / name).write_bytes(buf.getvalue())
        digest = sha(buf.getvalue())
        manifest.append({'file': name, 'sha256': digest, 'meta': meta})
        n = 1 + (nv - 1) + 31 * L
        full, tail = divmod(n, 128)
        selection.append({'window_id': wid, 'superset_index': idx, 'noise_window_index': idx, 'n_valid': nv, 'L_mtr': L,
                          'n_actions': n, 'formal_batches': [128] * full + ([tail] if tail else []), 'n1_tries': 31 * L,
                          'npz_sha256': digest})
        population.append({'window_id': wid, 'mtr_n_valid': nv, 'match_unique': nv, 'match_zero': 0, 'match_multi': 0})
    (inputs / 'INPUT.json').write_bytes((json.dumps({'version': 'mtr-history-membership-1', 'producer': 'smoke_local stand-in',
                                                     'windows': manifest}) + '\n').encode())
    (inputs / 'SELECTION.json').write_bytes((json.dumps({'windows': selection}) + '\n').encode())
    (inputs / 'POPULATION.jsonl').write_bytes(''.join(json.dumps(p) + '\n' for p in population).encode())
    (inputs / 'BUILD_RECEIPT.json').write_bytes((json.dumps({
        'windows_jsonl_sha256': STANDIN_WINDOWS_SHA, 'windows_failed': 0, 'failure_reasons': {},
        'mtr_actions_formula_all_windows': sum(s['n_actions'] for s in selection),
        'mtr_actions_matched_windows': sum(s['n_actions'] for s in selection), 'documented_actions': 3150786}) + '\n').encode())
    mu = 'unitraj/models/mtr/motion_utils.py'
    config = {'fields': {k: {'value': v} for k, v in {
        'run_identity': 'cl829-mtr-womd-s20261006-a0010', 'seed': 20261006, 'unitraj_root': str(UNITRAJ),
        'bound_source_sha256': {mu: sha((UNITRAJ / mu).read_bytes())}, 'float32_matmul_precision': 'medium',
        'deterministic': True, 'benchmark': False}.items()},
        'mtr': {'registered_identity': 'cl829-mtr-womd-s20261006', 'anchors': {'path': 'stand-in', 'sha256': '0' * 64}}}
    cfg_raw = (json.dumps(config) + '\n').encode()
    (scratch / 'run_config.json').write_bytes(cfg_raw)
    env = dict(os.environ, CUDA_VISIBLE_DEVICES='', PYTHONIOENCODING='utf-8:backslashreplace')
    py = [sys.executable, '-B']
    run = py + [str(code / 'derived/womd_throughput.py'), '--mode', 'synthetic', '--run-config', str(scratch / 'run_config.json'),
                '--run-config-sha256', sha(cfg_raw), '--entry-dir', 'unused', '--out', str(scratch / 'synth'), '--epoch', '0',
                '--input', str(inputs / 'INPUT.json'), '--input-sha256', sha((inputs / 'INPUT.json').read_bytes()),
                '--selection', str(inputs / 'SELECTION.json'), '--selection-sha256', sha((inputs / 'SELECTION.json').read_bytes()),
                '--budget-seconds', '60', '--stop-new-at', '40', '--segments', 'formal=3,certificate=3,n1=2,n1b=2,n2=2']
    p = subprocess.run(run, env=env, capture_output=True, text=True, encoding='utf-8', errors='backslashreplace')
    (scratch / 'synth.log').write_text(p.stdout + '\n--stderr--\n' + p.stderr, encoding='utf-8')
    print('SYNTH rc', p.returncode)
    print(p.stdout[-6000:])
    print(p.stderr[-4000:])
    if p.returncode != 0:
        return
    ver = py + [str(code / 'derived/verify_throughput.py'), '--mode', 'synthetic', '--out', str(scratch / 'synth'), '--inputs', str(inputs),
                '--run-config', str(scratch / 'run_config.json'), '--run-config-sha256', sha(cfg_raw),
                '--record', str(scratch / 'verify_synth.json'), '--negative']
    p = subprocess.run(ver, env=env, capture_output=True, text=True, encoding='utf-8', errors='backslashreplace')
    (scratch / 'verify.log').write_text(p.stdout + '\n--stderr--\n' + p.stderr, encoding='utf-8')
    print('VERIFY rc', p.returncode)
    print(p.stdout[-8000:])
    print(p.stderr[-4000:])


if __name__ == '__main__':
    main()
