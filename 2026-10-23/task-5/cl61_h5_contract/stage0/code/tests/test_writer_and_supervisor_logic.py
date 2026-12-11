"""Local tests of the parts of run_full_autobot_h5.py / supervisor.py / d_parent.py that do not need
Linux, h5py or UniTraj: allow-list binding, full-batch expectations, the guarded scene read, Landlock
right sets, plan validation and the §2 command line.  The real W (74afc0e0) module is imported."""
import csv
import gzip
import hashlib
import io
import json
import pickle
import shutil
import sys
import tempfile
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
E_DIR = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\E')
sys.path[:0] = [str(CODE), str(E_DIR)]
import run_dynamic_autobot_sample as W  # noqa: E402
import run_full_autobot_h5 as F  # noqa: E402
import types  # noqa: E402
sys.modules.setdefault('resource', types.ModuleType('resource'))  # Windows test host only: supervisor needs it on Linux
import supervisor as S  # noqa: E402
import d_parent as D  # noqa: E402


def sha(b): return hashlib.sha256(b).hexdigest()


def expect_error(fn, text):
    try:
        fn()
    except Exception as exc:
        assert text in str(exc), (text, exc)
        return str(exc)
    raise AssertionError('expected error: ' + text)


def main():
    out = {}
    tmp = Path(tempfile.mkdtemp(prefix='cl61_logic_')).resolve()
    try:
        assert sha(Path(W.__file__).read_bytes()) == F.WRITER_SHA
        src, index = tmp / 'src', tmp / 'index'
        src.mkdir(); index.mkdir()
        scenes, rows, a_rows = {}, [], []
        for i, (rid, ts) in enumerate([('2021.01.01.00.00.00_veh-1', 100), ('2021.01.01.00.00.00_veh-1', 200),
                                       ('2021.01.02.00.00.00_veh-2', 300)]):
            sid = 'tok%04d' % i
            name = 'sd_nuplan_v1.1_%s.pkl' % sid
            data = pickle.dumps({'metadata': {'scenario_id': sid}})
            (src / name).write_bytes(data)
            scenes[name] = data
            rows.append({'recording_id': rid, 'actual_anchor_timestamp_us': ts, 'scenario_id': sid, 'export_name': name,
                         'path': str(src / name), 'sha256': sha(data)})
            a_rows.append({'recording_id': rid, 'actual_anchor_timestamp_us': str(ts), 'actual_anchor_token': 'a%d' % i,
                           'model_timestamps_sha256': 'm%d' % i, 'eligible_vehicle_track_ids_json': json.dumps(['ego', 'v%d' % i]),
                           'eligible_vehicle_target_count': '2'})
        manifest = json.dumps({'batch_id': 'b1', 'scenes': rows}).encode()
        (index / 'scene_manifest.json').write_bytes(manifest)
        mapping = pickle.dumps({r['export_name']: '../src' for r in rows})
        (index / 'dataset_mapping.pkl').write_bytes(mapping)
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=list(a_rows[0]))
        writer.writeheader(); writer.writerows(a_rows)
        a_gz = gzip.compress(buf.getvalue().encode())
        (tmp / 'A.csv.gz').write_bytes(a_gz)
        plan = {'batch_id': 'b1', 'expected_scene_count': 3, 'scenario_root': str(index),
                'scene_manifest': {'path': str(index / 'scene_manifest.json'), 'sha256': sha(manifest)},
                'dataset_mapping': {'path': str(index / 'dataset_mapping.pkl'), 'sha256': sha(mapping)},
                'a_targets': {'path': str(tmp / 'A.csv.gz'), 'sha256': sha(a_gz)}}
        root, mp, allow = F.allowlist(W, plan)
        assert list(allow) == [r['export_name'] for r in rows]
        sample, identities = F.full_sample(plan, allow)
        expected = W.build_expectations(a_list=tmp / 'A.csv.gz', a_sha256=sha(a_gz), sample=sample, batch_id='b1',
                                        batch_identities={tuple(x) for x in identities})
        assert expected['target_count'] == 6 and expected['expected_ego_training_targets'] == 3
        out['allowlist_and_expectations'] = {'scenes': len(allow), 'targets': expected['target_count']}

        bad = dict(plan, expected_scene_count=4)
        out['scene_count_mismatch'] = expect_error(lambda: F.allowlist(W, bad), 'allow-list size')
        (index / rows[0]['export_name']).write_bytes(scenes[rows[0]['export_name']])  # decoy with identical bytes
        (index / 'dataset_mapping.pkl').write_bytes(pickle.dumps({r['export_name']: '.' for r in rows}))
        plan2 = dict(plan, dataset_mapping={'path': str(index / 'dataset_mapping.pkl'),
                                            'sha256': sha((index / 'dataset_mapping.pkl').read_bytes())})
        out['mapping_target_mismatch'] = expect_error(lambda: F.allowlist(W, plan2), 'mapping target differs')
        (index / rows[0]['export_name']).unlink()

        import collections
        counters = collections.Counter()
        native = lambda data_path, m, name: pickle.loads((Path(data_path) / m[name] / name).read_bytes())
        read = F.guarded_reader(native, W, allow, counters)
        for name in allow:
            read(str(root), mp, name)
        assert counters['sha_and_scenario_id_verified'] == 3
        first = rows[0]['export_name']
        (src / first).write_bytes(pickle.dumps({'metadata': {'scenario_id': 'other'}}))
        out['sha_mismatch_rejected'] = expect_error(lambda: read(str(root), mp, first), 'scene SHA differs')
        allow2 = dict(allow)
        allow2[first] = dict(allow[first], sha256=sha((src / first).read_bytes()))
        read2 = F.guarded_reader(native, W, allow2, counters)
        out['scenario_id_mismatch_rejected'] = expect_error(lambda: read2(str(root), mp, first), 'metadata.scenario_id differs')

        assert S.write_rights(4) & S.FS['TRUNCATE'] and S.write_rights(4) & S.FS['REFER']
        assert not S.write_rights(1) & (S.FS['TRUNCATE'] | S.FS['REFER'])
        assert not S.write_rights(4) & (S.FS['READ_FILE'] | S.FS['READ_DIR'] | S.FS['EXECUTE'])
        out['landlock_abi4_handled_access_fs'] = S.write_rights(4)
        shell = {'tmpfs_bytes': 1, 'shm_bytes': 1, 'rlimit_fsize_bytes': 1, 'rlimit_as_bytes': 1, 'wall_seconds': 1,
                 'heartbeat_seconds': 1, 'max_files': 16, 'hash_limit_bytes': 1, 'worker_argv': ['x'],
                 'writable_dirs': ['/mnt/p/data/h5/b'], 'product_dir': '/mnt/p/data/h5/b', 'receipt_name': 'r.json'}
        S.validate_shell(shell)
        for bad_dirs in (['/'], ['/tmp'], ['rel/dir'], ['/mnt/p/../x']):
            expect_error(lambda: S.validate_shell(dict(shell, writable_dirs=bad_dirs, product_dir=None)), 'writable dir')
        expect_error(lambda: S.validate_shell(dict(shell, receipt_name='a/b.json')), 'receipt_name')
        expect_error(lambda: S.validate_shell(dict(shell, product_dir='/other')), 'product_dir')
        out['shell_plan_validation'] = 'PASS'

        cmd = D.shell_command('h5-b-1234', 12 * 1024 ** 3, '/py', '/s.py', '/plan.json')
        assert cmd == ['systemd-run', '--user', '--scope', '--unit=h5-b-1234', '-p', 'MemoryMax=12884901888',
                       '-p', 'MemorySwapMax=0', '-p', 'TasksMax=64', '-p', 'CPUQuota=100%', '--', 'unshare', '--user',
                       '--map-root-user', '--mount', '--pid', '--fork', '--mount-proc', '--', '/py', '-B', '-I',
                       '/s.py', '/plan.json']
        out['shell_command'] = 'matches §2'
        out['status'] = 'PASS'
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps(out, sort_keys=True))


if __name__ == '__main__':
    main()
