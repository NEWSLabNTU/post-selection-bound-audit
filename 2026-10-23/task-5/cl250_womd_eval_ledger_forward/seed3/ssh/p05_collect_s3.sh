nvidia-smi || exit 30
# CL250 supplement 04: post-run readback of phase_b_s3 (from collect_phase_b_r3_241.sh). Writes only inside phase_b_s3.
set -euo pipefail
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
cd /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import ast
import hashlib
import json
import shutil
import time
from pathlib import Path

import numpy as np

root = Path.cwd()
data = root.parent
started = time.monotonic()


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(4*1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()


def load(path):
    return json.loads(path.read_text())


def same(left, right):
    return left.dtype == right.dtype and left.shape == right.shape and left.tobytes() == right.tobytes()


def allocated(path):
    return sum(item.stat().st_blocks*512 for item in path.rglob('*') if item.is_file())


assert not list(root.glob('STOP_*'))
assert (root/'DONE_phase_b_s3').is_file()
expected = load(data/'INPUT_SUMMARY.json')
cache = [json.loads(row) for row in (data/'cache/WINDOWS.jsonl').read_text().splitlines()]
assert sha(data/'cache/WINDOWS.jsonl') == expected['cache_index_sha256']
assert sha(data/'STOP_phase_b') == 'f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a'
results = {}
for seed in (20261008,):
    gate = load(root/f'DONE_gate_{seed}')
    done = load(root/f'DONE_ledger_{seed}')
    ledger = root/f'ledger_{seed}'
    header = load(ledger/'HEADER.json')
    assert header['store'] == 'xy30' and header['batch_size'] == 128
    for name, digest in done['artifacts'].items():
        assert sha(ledger/name) == digest
    index = load(ledger/'INDEX.json')
    assert len(index) == len(cache) == gate['repeated_bitwise_pass'] == 5858
    for c, r in zip(cache, index):
        assert c['scenario_id'] == r['scenario_id'] and c['superset_index'] == r['superset_index']
        assert r['actions'] == sum(c[k] for k in ('native', 'deletion', 'replacement', 'order'))
        file = ledger/r['file']
        assert sha(file) == r['sha256']
        with np.load(file, allow_pickle=False) as packed, np.load(root/f'gate_{seed}'/Path(r['file']).name, allow_pickle=False) as native:
            assert set(packed.files) == {'top1', 'probs', 'a_type', 'o_slot', 'i_index', 'traj',
                                         'order_traj', 'order_probs', 'order_top1', 'full_s0'}
            assert packed['traj'].shape[1:] == (6, 30, 2)
            assert packed['order_traj'].shape[1:] == (6, 30, 2)
            assert packed['full_s0'].shape == (6, 60, 5)
            assert same(packed['traj'][0], native['traj'][:, :30, :2])
            assert same(packed['full_s0'], native['traj']) and same(packed['probs'][0], native['probs'])
            for key in ('traj', 'probs', 'order_traj', 'order_probs', 'full_s0'):
                assert np.isfinite(packed[key]).all()
    logical = sum(p.stat().st_size for p in ledger.rglob('*') if p.is_file())
    results[seed] = dict(gate=gate, ledger=done, index_sha256=sha(ledger/'INDEX.json'),
                         header_sha256=sha(ledger/'HEADER.json'), header=header, logical_bytes=logical,
                         allocated_bytes=allocated(ledger), readback_pass=len(index))

first = data/'phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl'
third = root/'ledger_20261008/ACTION_IDENTITIES.jsonl'
assert first.read_bytes() == third.read_bytes()
forbidden = {'ego_scorer', 'score_window', 'cl152_desc', 'cl172_analysis', 'wrap_cl168', 'wrap_cl176'}
for path in root.glob('*.py'):
    for node in ast.walk(ast.parse(path.read_bytes())):
        if isinstance(node, ast.Call):
            assert getattr(node.func, 'id', getattr(node.func, 'attr', None)) not in forbidden
        elif isinstance(node, ast.ImportFrom):
            assert not set((node.module or '').split('.')) & forbidden
        elif isinstance(node, ast.Import):
            assert not any(set(alias.name.split('.')) & forbidden for alias in node.names)
inventory = root/'ARTIFACT_INVENTORY.jsonl'
if not inventory.exists():
    with inventory.open('x') as stream:
        for path in sorted(p for p in root.rglob('*') if p.is_file() and p != inventory):
            stream.write(json.dumps(dict(file=str(path.relative_to(root)), bytes=path.stat().st_size,
                                         sha256=sha(path)))+'\n')
result = dict(run_identity='phase_b_s3', B0=load(root/'B0_READY.json'), config_bind=load(root/'CONFIG_BIND_20261008.json'),
              config_bind_sha256=sha(root/'CONFIG_BIND_20261008.json'),
              start=load(root/'START_SNAPSHOT.json'), finish=load(root/'DONE_phase_b_s3'),
              seeds=results, action_identities_bitwise_equal_to_r3_20261006=True, action_identities_sha256=sha(third),
              r3_action_identities_sha256=sha(first), scripts_sha256=(root/'SCRIPTS.sha256').read_text(),
              run_state=(root/'RUN_STATE.md').read_text(),
              available_bytes=shutil.disk_usage('/mnt/evo').free,
              inventory_sha256=sha(inventory), forbidden_calls_or_imports=0,
              output_files=sum(1 for p in root.rglob('*') if p.is_file()),
              old_stop_sha256=sha(data/'STOP_phase_b'),
              input_access_sha256=sha(data/'INPUT_PROCESS_ACCESS.jsonl'),
              truth_access=0, score_access=0, readback_seconds=time.monotonic()-started)
out = root/'VERIFICATION_PHASE_B_S3.json'
if not out.exists():
    with out.open('x') as stream:
        json.dump(result, stream, sort_keys=True, indent=2)
        stream.write('\n')
result['verification_sha256'] = sha(out)
print('CL250_PHASE_B_S3_VERIFIED '+json.dumps(result, ensure_ascii=True, separators=(',', ':')))
PY
echo "=== end"
