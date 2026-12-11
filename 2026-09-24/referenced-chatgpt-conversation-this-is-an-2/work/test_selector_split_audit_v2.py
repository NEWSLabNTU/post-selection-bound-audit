"""Synthetic integration check: leakage detection, DB segmentation and missing cache."""
import importlib.util
import json
from pathlib import Path
import pickle
import sqlite3
import subprocess
import sys
import tempfile
import zlib
import numpy as np

SCRIPT = Path('outputs/split_audit_v2/audit_local_split.py').resolve()


def run_case(root, output, extra=None):
    subprocess.run([sys.executable, str(SCRIPT), '--project', str(root),
                    '--data-root', str(root / 'db'), '--audit', 'audit.json',
                    '--output', output] + (['--extra-cache', str(extra), '--extra-cache', str(extra)] if extra else []), check=True, capture_output=True, text=True)
    return json.loads((root / output / 'split_audit.json').read_text())


with tempfile.TemporaryDirectory() as temp:
    root = Path(temp)
    (root / 'db').mkdir(); (root / 'temp_config').mkdir(); (root / 'traj_data').mkdir()
    a = '2021.05.12.22.00.38_veh-35'
    b = '2021.05.13.22.00.38_veh-35'
    tokens = ['0000000000000001', '0000000000000002', '0000000000000003']
    names = [a + '_00001_00100', a + '_00101_00200', b + '_00001_00100']
    for name, token in zip(names, tokens):
        con = sqlite3.connect(root / 'db' / (name + '.db'))
        con.execute('CREATE TABLE log (logfile TEXT)')
        con.execute('CREATE TABLE lidar_pc (token BLOB)')
        con.execute('INSERT INTO log VALUES (?)', (name,))
        con.execute('INSERT INTO lidar_pc VALUES (?)', (bytes.fromhex(token),))
        con.commit(); con.close()
    (root / 'audit.json').write_text(json.dumps({'scene_log_mapping': {tokens[0]: {'logfile': names[0]}}}))
    labels = np.ones((30, 3), dtype=np.float32)
    for mode, ids in [('train', tokens[:2]), ('val', tokens[:1])]:
        rows = [zlib.compress(pickle.dumps({'token': t, 'labels': labels, 'iteration': 0})) for t in ids]
        (root / 'temp_config' / ('ex_list_nuplan_' + mode + '.pkl')).write_bytes(pickle.dumps(rows))
    np.save(root / 'traj_data' / 'ego_trajs.npy', labels[None, :, :2])
    before = {p: p.read_bytes() for p in root.rglob('*') if p.is_file()}
    out = run_case(root, 'check1')
    assert out['summary']['database_recordings'] == 2
    assert out['candidate_recordings_NOT_CERTIFIED'] == [b]
    assert out['cache_pair_overlaps'][0]['shared_scenario_tokens'] == [tokens[0]]
    assert out['cache_pair_overlaps'][0]['shared_recordings'] == [a]
    assert out['summary']['certified_clean_test_recordings'] is None
    assert all(p.read_bytes() == data for p, data in before.items())
    with tempfile.TemporaryDirectory(prefix='external cache (test)') as external:
        ep = Path(external) / 'ex_list_nuplan_train.pkl'
        ep.write_bytes(pickle.dumps([zlib.compress(pickle.dumps({'token': tokens[2], 'labels': labels}))]))
        saved = ep.read_bytes()
        ext = run_case(root, 'external_check', ep)
        assert ext['summary']['cache_files'] == 3
        assert ext['candidate_recordings_NOT_CERTIFIED'] == []
        assert ep.read_bytes() == saved
        assert any(c['path'] == str(ep.resolve()) for c in ext['caches'])
    (root / 'temp_config' / 'ex_list_nuplan_train.pkl').write_bytes(b'corrupt')
    out = run_case(root, 'check2')
    assert out['summary']['unreadable_cache_files'] == 1
    assert out['summary']['certified_clean_test_recordings'] is None
    result = subprocess.run([sys.executable, str(SCRIPT), '--project', str(root),
                             '--data-root', str(root / 'db'), '--audit', 'audit.json',
                             '--output', 'check2'], capture_output=True)
    assert result.returncode != 0
print('PASS: shared tokens/recordings, segment merge, unknown provenance, corrupt cache, no source writes, no overwrite')
