#!/usr/bin/env python3
"""CL104r1: the 16 tests.  Fixtures are synthetic: two small roots written the upstream way (create_group, then
create_dataset(key, data=value), strings as np.bytes_), plus a variable-length string dataset, root/group/dataset attrs."""
import contextlib
import hashlib
import io
import json
import os
import pickle
import sys
import tempfile
import unittest
from unittest import mock

import h5py
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import compare_manifest_identity  # noqa: E402
import repack_h5  # noqa: E402
import verify_repack  # noqa: E402

ROOTS = (('train-s02-batch-9001-autobot-full', 7), ('train-s02-batch-9002-autobot-full', 5))


def sha(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def write_json(path, obj):
    with open(path, 'wb') as fh:
        fh.write(json.dumps(obj, sort_keys=True).encode('utf-8'))
    return sha(path)


def write_manifest(path, rows):
    with open(path, 'wb') as fh:
        for r in rows:
            fh.write((json.dumps(r, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode('utf-8'))
    return sha(path)


def run_quiet(fn, args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = fn(args)
    return code, [json.loads(line) for line in buf.getvalue().splitlines()]


class Fixture:
    def __init__(self, base, extra_top=False, vlen_int=False, bad_h5_path=False, spec=ROOTS, real_size=False, two_large=False,
                 group_attr=False, shared_ds=False, root_vlen_attr=False, chunked=False, root_compound_attr=False):
        rng = np.random.RandomState(7)
        self.base, self.roots, self.created = base, [], {}
        for rid, n in spec:
            h5_dir = os.path.join(base, 'orig', rid)
            os.makedirs(h5_dir)
            h5 = os.path.join(h5_dir, '0.h5')
            file_list, keys = {}, []
            with h5py.File(h5, 'w') as f:
                f.attrs.create('producer', np.bytes_('fixture'))
                f.attrs['scale'] = np.float64(1.5)
                if root_compound_attr:  # a compound attr with a variable-length string field (test 32)
                    cdt = np.dtype([('a', np.int32), ('s', h5py.string_dtype())])
                    f.attrs.create('compound', np.array((1, 'x'), dtype=cdt), dtype=cdt)
                if root_vlen_attr:  # since r4 the profile check refuses variable-length root attrs (test 31)
                    f.attrs.create('note', 'root-vlen', dtype=h5py.string_dtype())
                for i in range(n):
                    key = '%s_sample-0-%d-0' % (rid.split('-autobot')[0], i)
                    grp = f.create_group(key)
                    if real_size:  # probe sizes: obj_trajs 209,664 B (large), obj_mask 1,344 B and the rest small
                        record = {'obj_trajs': rng.rand(64, 21, 39).astype(np.float32), 'obj_mask': rng.rand(64, 21) > 0.5,
                                  'track_index_to_predict': np.int64(i), 'center_objects_type': np.int64(i % 3),
                                  'scenario_id': 'scn-%d' % i, 'dataset_name': 'av2'}
                    else:
                        record = {'obj_trajs': rng.rand(3, 4).astype(np.float32), 'track_index_to_predict': np.int64(i),
                                  'center_objects_type': np.int64(i % 3), 'obj_mask': rng.rand(3) > 0.5,
                                  'scenario_id': 'scn-%d' % i, 'dataset_name': 'av2'}
                    for k, v in record.items():
                        if chunked and i == 0 and k == 'obj_trajs':  # a chunked source dataset (test 30)
                            grp.create_dataset(k, data=v, chunks=True)
                        else:
                            grp.create_dataset(k, data=np.bytes_(v) if isinstance(v, str) else v)
                    if not real_size:  # one large dataset (2,400 B >= 2,048 B) per sample, for the physical order rule only
                        grp.create_dataset('large_block', data=np.arange(600, dtype=np.float32) + i)
                    if two_large:  # a second large dataset per sample (test 23)
                        grp.create_dataset('large_block_2', data=np.arange(600, dtype=np.float32) + 1000 + i)
                    grp.create_dataset('note', data='vlen-%d' % i, dtype=h5py.string_dtype())
                    if vlen_int and i == 1:
                        ds = grp.create_dataset('vl', (2,), dtype=h5py.vlen_dtype(np.int32))
                        ds[0], ds[1] = [1, 2], [3]
                    # Upstream writes no group or dataset attrs; the source profile check refuses them (test 26).
                    if group_attr and i == 1:
                        grp.attrs['made_by'] = 'fixture'
                    if shared_ds and i == 1:  # a second hard link to sample 0's dataset (test 27)
                        grp['shared'] = f[keys[0]]['obj_trajs']
                    path = '/elsewhere/0.h5' if bad_h5_path and i == 0 else h5
                    file_list[key] = {'kalman_difficulty': rng.rand(1, 3), 'h5_path': path}
                    keys.append(key)
                if extra_top:
                    f.create_dataset('stray', data=np.int64(1))
            fl = os.path.join(h5_dir, 'file_list.pkl')
            with open(fl, 'wb') as fh:
                pickle.dump(file_list, fh)
            self.created[rid] = keys
            self.roots.append({'root_id': rid, 'h5_dir': h5_dir, 'artifact_sha256': sha(h5), 'file_list_sha256': sha(fl), 'h_count': n})
        self.table = os.path.join(base, 'roots.json')
        self.spec = spec
        self.table_sha = write_json(self.table, {'n': sum(n for _r, n in spec), 'roots': self.roots})
        # Stand-in for the formal run's manifest: base_dataset line 528 order under the seed, root after root.
        np.random.seed(20261006)
        self.rows = []
        for r in self.roots:
            with open(os.path.join(r['h5_dir'], 'file_list.pkl'), 'rb') as fh:
                data_list = list(pickle.load(fh).items())
            np.random.shuffle(data_list)
            self.rows += [{'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256'], 'h5_name': '0.h5', 'record_key': k}
                          for k, _v in data_list]
        self.manifest = os.path.join(base, 'sample_manifest.jsonl')
        self.manifest_sha = write_manifest(self.manifest, self.rows)
        self.out = os.path.join(base, 'h5_trainorder')
        os.makedirs(self.out)

    def keys(self, rid):
        return [r['record_key'] for r in self.rows if r['root_id'] == rid]

    def repack(self, manifest=None, manifest_sha=None, table=None, table_sha=None, extra=()):
        with contextlib.redirect_stdout(io.StringIO()):
            return repack_h5.main([table or self.table, table_sha or self.table_sha, manifest or self.manifest,
                                   manifest_sha or self.manifest_sha, self.out] + list(extra))

    def repack_rows(self, extra=()):
        return run_quiet(repack_h5.main, [self.table, self.table_sha, self.manifest, self.manifest_sha, self.out] + list(extra))

    def verify(self, mode, manifest=None, manifest_sha=None):
        return run_quiet(verify_repack.main, [self.table, self.table_sha, manifest or self.manifest, manifest_sha or self.manifest_sha,
                                              self.out] + mode)

    def verify_all(self):
        code, lines = self.verify(['--order-only'])
        for rid, _n in self.spec:
            c, more = self.verify(['--root', rid])
            code, lines = max(code, c), lines + more
        return code, lines


def problems(lines):
    return [p for line in lines for p in line.get('problems', [])]


def occupancy(out_dir):
    """Independent of repack_h5: per entry max(st_blocks x 512, st_size up to 4 KiB) plus the directory's own blocks."""
    total = os.lstat(out_dir).st_blocks * 512
    for name in os.listdir(out_dir):
        st = os.lstat(os.path.join(out_dir, name))
        total += max(st.st_blocks * 512, (st.st_size + 4095) // 4096 * 4096)
    return total


def write_by_plan(src_h5, new_h5, keys, plan):
    """Hand-write new_h5: root attrs, every group with its attrs, then datasets in the given (key, name) order."""
    with h5py.File(src_h5, 'r') as src, h5py.File(new_h5, 'w-') as dst:
        repack_h5.copy_root_attrs(src, dst)
        for key in keys:
            repack_h5.copy_root_attrs(src[key], dst.create_group(key))
        for key, name in plan:
            od = src[key][name]
            nd = dst[key].create_dataset(name, data=od[()], dtype=od.dtype)
            repack_h5.copy_root_attrs(od, nd)


def offset_order(h5):
    with h5py.File(h5, 'r') as f:
        starts = {k: min(f[k][d].id.get_offset() for d in f[k]) for k in f}
    return sorted(starts, key=starts.get)


class RepackTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.fx = Fixture(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def new(self, rid, name):
        return os.path.join(self.fx.out, rid, name)

    def remake(self, **kw):
        self.tmp.cleanup()
        self.tmp = tempfile.TemporaryDirectory()
        self.fx = Fixture(self.tmp.name, **kw)

    def assert_fails_with(self, lines, text):
        self.assertTrue(any(text in p for p in problems(lines)), problems(lines))

    def test_01_write_order_is_manifest_order(self):
        self.fx.repack()
        for rid, _n in ROOTS:
            self.assertNotEqual(self.fx.keys(rid), self.fx.created[rid], 'fixture order must differ from creation order')
            self.assertEqual(offset_order(self.new(rid, '0.h5')), self.fx.keys(rid))

    def test_02_all_dataset_bytes_equal_including_strings(self):
        self.fx.repack()
        code, lines = self.fx.verify_all()
        self.assertEqual(code, 0, problems(lines))
        for r in self.fx.roots:
            with h5py.File(os.path.join(r['h5_dir'], '0.h5'), 'r') as old, h5py.File(self.new(r['root_id'], '0.h5'), 'r') as new:
                self.assertEqual(sorted(old.keys()), sorted(new.keys()))
                for name in old.attrs:
                    self.assertTrue(old.attrs.get_id(name).get_type().equal(new.attrs.get_id(name).get_type()), name)
                    self.assertEqual(old.attrs[name], new.attrs[name])
                for key in old:
                    self.assertEqual(dict(old[key].attrs), dict(new[key].attrs))
                    for name in old[key]:
                        od, nd = old[key][name], new[key][name]
                        self.assertTrue(od.id.get_type().equal(nd.id.get_type()), (key, name))
                        self.assertEqual((od.dtype, od.shape, nd.chunks, nd.compression), (nd.dtype, nd.shape, None, None))
                        ov, nv = od[()], nd[()]
                        if od.dtype.kind == 'O':
                            self.assertEqual(ov, nv)
                        else:
                            self.assertEqual(np.asarray(ov).tobytes(), np.asarray(nv).tobytes(), (key, name))
                        self.assertEqual(dict(od.attrs), dict(nd.attrs))
                self.assertEqual(old[key]['scenario_id'].dtype.kind, 'S')

    def test_03_file_list_same_key_order_only_h5_path_changes(self):
        self.fx.repack()
        for r in self.fx.roots:
            with open(os.path.join(r['h5_dir'], 'file_list.pkl'), 'rb') as fh:
                old = pickle.load(fh)
            with open(self.new(r['root_id'], 'file_list.pkl'), 'rb') as fh:
                new = pickle.load(fh)
            self.assertEqual(list(new), list(old))
            for k in old:
                self.assertEqual(list(new[k]), list(old[k]))
                self.assertEqual(new[k]['h5_path'], self.new(r['root_id'], '0.h5'))
                self.assertNotEqual(old[k]['h5_path'], new[k]['h5_path'])
                np.testing.assert_array_equal(new[k]['kalman_difficulty'], old[k]['kalman_difficulty'])
                self.assertEqual(new[k]['kalman_difficulty'].dtype, old[k]['kalman_difficulty'].dtype)

    def test_04_verify_catches_one_changed_byte(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        with h5py.File(self.new(rid, '0.h5'), 'r+') as f:
            ds = f[self.fx.keys(rid)[2]]['obj_trajs']
            arr = ds[()]
            arr.view(np.uint8).flat[0] ^= 1
            ds[...] = arr
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assert_fails_with(lines, 'obj_trajs: sha256 differs')

    def test_05_verify_catches_missing_group(self):
        self.fx.repack()
        rid = ROOTS[1][0]
        gone = self.fx.keys(rid)[1]
        with h5py.File(self.new(rid, '0.h5'), 'r+') as f:
            del f[gone]
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assertIn('key %s: group missing in new 0.h5' % gone, problems(lines))

    def test_06_verify_catches_wrong_physical_order(self):
        reversed_path = os.path.join(self.tmp.name, 'reversed_manifest.jsonl')
        reversed_sha = write_manifest(reversed_path, self.fx.rows[::-1])
        self.fx.repack(manifest=reversed_path, manifest_sha=reversed_sha)
        code, lines = self.fx.verify_all()
        self.assertEqual(code, 1)
        self.assertTrue(lines[0]['passed'], 'the order replay itself still matches the true manifest')
        found = problems(lines)
        self.assertTrue(found and all(p.startswith('physical order:') for p in found), found)

    def test_07_existing_output_dir_refused(self):
        os.makedirs(os.path.join(self.fx.out, ROOTS[1][0]))
        with self.assertRaisesRegex(repack_h5.RepackError, 'already exists'):
            self.fx.repack()
        self.assertEqual(os.listdir(self.fx.out), [ROOTS[1][0]])
        self.assertEqual(os.listdir(os.path.join(self.fx.out, ROOTS[1][0])), [])

    def test_08_input_sha_mismatch_refused(self):
        roots = [dict(r) for r in self.fx.roots]
        roots[0]['artifact_sha256'] = '0' * 64
        table = os.path.join(self.tmp.name, 'roots_bad.json')
        table_sha = write_json(table, {'n': sum(n for _r, n in ROOTS), 'roots': roots})
        manifest = os.path.join(self.tmp.name, 'manifest_bad.jsonl')
        manifest_sha = write_manifest(manifest, [dict(r, artifact_sha256='0' * 64) if r['root_id'] == ROOTS[0][0] else r
                                                 for r in self.fx.rows])
        with self.assertRaisesRegex(repack_h5.RepackError, 'SHA-256 differs from the roots table'):
            self.fx.repack(manifest=manifest, manifest_sha=manifest_sha, table=table, table_sha=table_sha)
        self.assertEqual(os.listdir(self.fx.out), [])

    def test_09_new_file_list_value_none_fails(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        path = self.new(rid, 'file_list.pkl')
        with open(path, 'rb') as fh:
            data = pickle.load(fh)
        key = self.fx.keys(rid)[3]
        data[key] = None
        with open(path, 'wb') as fh:
            pickle.dump(data, fh)
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assertIn('new file_list key %s: value is None' % key, problems(lines))

    def test_10_vlen_int_dataset_unsupported(self):
        # Since r3 repack_h5 refuses this source (profile check), so the new root is written by hand for the verifier.
        self.remake(vlen_int=True)
        rid = ROOTS[0][0]
        keys, src_h5 = self.fx.keys(rid), os.path.join(self.fx.roots[0]['h5_dir'], '0.h5')
        os.makedirs(os.path.join(self.fx.out, rid))
        with h5py.File(src_h5, 'r') as src:
            plan = [(k, n) for k in keys for n in sorted(src[k].keys())]
        write_by_plan(src_h5, self.new(rid, '0.h5'), keys, plan)
        with open(os.path.join(self.fx.roots[0]['h5_dir'], 'file_list.pkl'), 'rb') as fh:
            data = {k: dict(v, h5_path=self.new(rid, '0.h5')) for k, v in pickle.load(fh).items()}
        with open(self.new(rid, 'file_list.pkl'), 'wb') as fh:
            pickle.dump(data, fh)
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assert_fails_with(lines, 'dataset vl: unsupported type')

    def test_11_root_attr_difference_fails(self):
        self.fx.repack()
        rid = ROOTS[1][0]
        with h5py.File(self.new(rid, '0.h5'), 'r+') as f:
            f.attrs.modify('scale', np.float64(2.5))
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assertIn('file root group attr scale: value differs', problems(lines))

    def test_12_original_top_level_object_outside_manifest_fails(self):
        self.remake(extra_top=True)
        self.fx.repack()
        code, lines = self.fx.verify(['--root', ROOTS[0][0]])
        self.assertEqual(code, 1)
        self.assert_fails_with(lines, 'original 0.h5 top level: 1 objects not in the manifest')

    def test_13_original_h5_path_elsewhere_fails(self):
        self.remake(bad_h5_path=True)
        self.fx.repack()
        rid = ROOTS[0][0]
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assert_fails_with(lines, "h5_path '/elsewhere/0.h5' is not")

    def test_14_interleaved_extents_fail(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        keys = self.fx.keys(rid)
        new_h5 = self.new(rid, '0.h5')
        os.remove(new_h5)
        with h5py.File(os.path.join(self.fx.roots[0]['h5_dir'], '0.h5'), 'r') as src, h5py.File(new_h5, 'w-') as dst:
            repack_h5.copy_root_attrs(src, dst)
            for key in keys:
                repack_h5.copy_root_attrs(src[key], dst.create_group(key))
            names = sorted(n for n in src[keys[0]].keys() if n != 'large_block')
            # Samples 0 and 1 written dataset by dataset, alternating, sample 1's large dataset before sample 0's;
            # the rest one after another.
            plan = ([(k, n) for n in names for k in keys[:2]] + [(keys[1], 'large_block'), (keys[0], 'large_block')]
                    + [(k, n) for k in keys[2:] for n in names + ['large_block']])
            for key, name in plan:
                od = src[key][name]
                nd = dst[key].create_dataset(name, data=od[()], dtype=od.dtype)
                repack_h5.copy_root_attrs(od, nd)
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        found = problems(lines)
        self.assertTrue(found and all(p.startswith('physical order: key %s ' % keys[1]) for p in found), found)

    def test_15_overrun_stops_before_the_limit_is_crossed(self):
        # Real-size samples (~211 KB each); the limit sits a little above what the reserve C alone needs, so a few
        # groups fit and the gate refuses the next one before writing it.
        rid = 'train-s02-batch-9201-autobot-full'
        self.remake(spec=((rid, 20),), real_size=True)
        limit = 66 << 20  # above C + 1 MiB (the start check since r3), so a few groups fit
        with self.assertRaisesRegex(repack_h5.OverrunStop, 'before group'):
            self.fx.repack(extra=['--max-allocated-bytes', str(limit)])
        out_dir = os.path.join(self.fx.out, rid)
        with h5py.File(os.path.join(out_dir, '0.h5'), 'r') as f:
            written = len(f.keys())
        self.assertTrue(0 < written < 20, written)
        self.assertFalse(os.path.exists(os.path.join(out_dir, 'file_list.pkl')))
        self.assertLessEqual(occupancy(out_dir), limit)
        self.assertLessEqual(sum(os.lstat(os.path.join(out_dir, n)).st_blocks * 512 for n in os.listdir(out_dir)), limit)

    def test_16_compare_manifest_identity(self):
        rid = ROOTS[0][0]
        swapped = [dict(r, artifact_sha256='a' * 64) if r['root_id'] == rid else r for r in self.fx.rows]
        new_path = os.path.join(self.tmp.name, 'new_manifest.jsonl')
        new_sha = write_manifest(new_path, swapped)
        code, lines = run_quiet(compare_manifest_identity.main, [self.fx.manifest, self.fx.manifest_sha, new_path, new_sha])
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines[0]['mapping'][rid], [[self.fx.roots[0]['artifact_sha256'], 'a' * 64]])
        moved = list(swapped)
        moved[0], moved[1] = moved[1], moved[0]
        bad_path = os.path.join(self.tmp.name, 'moved_manifest.jsonl')
        bad_sha = write_manifest(bad_path, moved)
        code, lines = run_quiet(compare_manifest_identity.main, [self.fx.manifest, self.fx.manifest_sha, bad_path, bad_sha])
        self.assertEqual(code, 1)
        self.assertEqual(lines[0]['first_mismatches'], [0, 1])

    def test_17_real_size_400_samples_pass_and_report_drift(self):
        spec = (('train-s02-batch-9101-autobot-full', 400),)
        self.remake(spec=spec, real_size=True)
        self.fx.repack()
        code, lines = self.fx.verify_all()
        self.assertEqual(code, 0, problems(lines))
        drift = lines[2]['small_data_drift']
        self.assertEqual(drift['count'], 400 * 6)  # obj_mask, two int64, two fixed strings, one vlen string per sample
        sys.stderr.write('\nREAL_SIZE_DRIFT %s\n' % json.dumps(dict(drift, zero_storage_datasets=lines[2]['zero_storage_datasets']),
                                                               sort_keys=True))

    def test_18_gate_holds_on_a_normal_rewrite(self):
        rid = 'train-s02-batch-9301-autobot-full'
        n = 400
        self.remake(spec=((rid, n),), real_size=True)
        src_h5 = os.path.join(self.fx.roots[0]['h5_dir'], '0.h5')
        new_h5 = os.path.join(self.fx.out, rid, '0.h5')
        with open(os.path.join(self.fx.roots[0]['h5_dir'], 'file_list.pkl'), 'rb') as fh:
            p = len(pickle.dumps({k: dict(v, h5_path=new_h5) for k, v in pickle.load(fh).items()}))
        with h5py.File(src_h5, 'r') as f:
            storage = sum(f[k][d].id.get_storage_size() for k in f for d in f[k])
            datasets = sum(len(f[k]) for k in f)
            vlen = sum(len(f[k][d][()]) for k in f for d in f[k] if f[k][d].dtype.kind == 'O')  # scalar vlen strings
            vlen += 64 * sum(1 for k in f for d in f[k] if f[k][d].dtype.kind == 'O')  # 64 B heap overhead each (r4)
            attrs = sum(f.attrs.get_id(a).get_storage_size() for a in f.attrs)
        # Expected occupancy: the bounds the gate uses for the attrs and every group (storage + vlen bytes + 4 KiB per
        # dataset + 64 KiB), plus the reserve C, plus 8 KiB start.
        expected = 8192 + attrs + 65536 + storage + vlen + datasets * 4096 + n * 65536 + (64 << 20) + p + 8192
        limit = expected + (1 << 20)
        code, rows = self.fx.repack_rows(extra=['--max-allocated-bytes', str(limit)])
        self.assertEqual(code, 0)
        row = rows[0]
        self.assertEqual(row['gate_checks'], 1 + n + 1)
        self.assertLessEqual(row['max_check_bytes'], limit)
        self.assertLessEqual(row['final_used_bytes'], limit)
        self.assertLessEqual(occupancy(os.path.join(self.fx.out, rid)), limit)
        sys.stderr.write('\nGATE %s\n' % json.dumps({k: row[k] for k in ('limit_bytes', 'gate_checks', 'max_used_bytes',
                                                                           'max_check_bytes', 'final_used_bytes')}, sort_keys=True))

    def test_19_external_link_in_new_file_fails(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        key = self.fx.keys(rid)[0]
        with h5py.File(self.new(rid, '0.h5'), 'r+') as f:
            del f[key]
            f[key] = h5py.ExternalLink(os.path.join(self.fx.roots[0]['h5_dir'], '0.h5'), '/' + key)
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assertIn('new 0.h5 top-level %s is a ExternalLink, not a hard link' % key, problems(lines))

    def test_20_virtual_dataset_in_new_file_fails(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        key = self.fx.keys(rid)[0]
        orig = os.path.join(self.fx.roots[0]['h5_dir'], '0.h5')
        with h5py.File(self.new(rid, '0.h5'), 'r+') as f:
            del f[key]['obj_trajs']
            layout = h5py.VirtualLayout(shape=(3, 4), dtype=np.float32)
            layout[...] = h5py.VirtualSource(orig, key + '/obj_trajs', shape=(3, 4))
            f[key].create_virtual_dataset('obj_trajs', layout)
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assertIn('key %s dataset obj_trajs: new layout %d is not contiguous or compact' % (key, h5py.h5d.VIRTUAL), problems(lines))

    def test_21_structured_scalar_or_dtype_metadata_in_file_list_fails(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        path, key = self.new(rid, 'file_list.pkl'), self.fx.keys(rid)[0]
        with open(path, 'rb') as fh:
            original = pickle.load(fh)
        for value in (np.zeros(1, dtype=[('a', 'f8')])[0],
                      original[key]['kalman_difficulty'].view(np.dtype('f8', metadata={'m': 1}))):
            if value.dtype.kind == 'f':
                self.assertEqual(value.dtype.metadata, {'m': 1})
            data = dict(original)
            data[key] = dict(original[key], kalman_difficulty=value)
            with open(path, 'wb') as fh:
                pickle.dump(data, fh)
            code, lines = self.fx.verify(['--root', rid])
            self.assertEqual(code, 1)
            self.assert_fails_with(lines, 'new file_list key %s field kalman_difficulty: unsupported type' % key)

    def test_22_root_mode_checks_its_own_manifest_rows(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        first = next(i for i, r in enumerate(self.fx.rows) if r['root_id'] == rid)
        bad_sha_rows = [dict(r) for r in self.fx.rows]
        bad_sha_rows[first]['artifact_sha256'] = '0' * 64
        path = os.path.join(self.tmp.name, 'manifest_bad_sha.jsonl')
        code, lines = self.fx.verify(['--root', rid], manifest=path, manifest_sha=write_manifest(path, bad_sha_rows))
        self.assertEqual(code, 1)
        self.assert_fails_with(lines, 'roots table has 0.h5/%s' % self.fx.roots[0]['artifact_sha256'])
        bad_key_rows = [dict(r) for r in self.fx.rows]
        bad_key_rows[first]['record_key'] = 'not-a-key'
        path = os.path.join(self.tmp.name, 'manifest_bad_key.jsonl')
        code, lines = self.fx.verify(['--root', rid], manifest=path, manifest_sha=write_manifest(path, bad_key_rows))
        self.assertEqual(code, 1)
        self.assert_fails_with(lines, 'manifest key set of root %s differs from the original file_list (1 only in manifest, 1 only in file_list)' % rid)

    def test_23_two_large_datasets_interleaved_fail(self):
        self.remake(two_large=True)
        self.fx.repack()
        rid = ROOTS[0][0]
        keys = self.fx.keys(rid)
        new_h5 = self.new(rid, '0.h5')
        os.remove(new_h5)
        with h5py.File(os.path.join(self.fx.roots[0]['h5_dir'], '0.h5'), 'r') as src:
            names = sorted(src[keys[0]].keys())
        small = [n for n in names if n not in ('large_block', 'large_block_2')]
        # A1, B1, A2, B2: smallest offsets rise (A1 < B1) but the large ranges interleave.
        plan = ([(keys[0], 'large_block'), (keys[1], 'large_block'), (keys[0], 'large_block_2'), (keys[1], 'large_block_2')]
                + [(k, n) for k in keys[:2] for n in small] + [(k, n) for k in keys[2:] for n in names])
        write_by_plan(os.path.join(self.fx.roots[0]['h5_dir'], '0.h5'), new_h5, keys, plan)
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        found = problems(lines)
        self.assertTrue(found and all(p.startswith('physical order: key %s ' % keys[1]) for p in found), found)

    def test_24_relative_h5_path_in_new_file_list_fails(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        path, key = self.new(rid, 'file_list.pkl'), self.fx.keys(rid)[0]
        with open(path, 'rb') as fh:
            data = pickle.load(fh)
        relative = os.path.relpath(self.new(rid, '0.h5'))
        data[key] = dict(data[key], h5_path=relative)
        with open(path, 'wb') as fh:
            pickle.dump(data, fh)
        code, lines = self.fx.verify(['--root', rid])
        self.assertEqual(code, 1)
        self.assertIn('new file_list key %s: h5_path %r is not absolute' % (key, relative), problems(lines))

    def test_25_repack_root_rejects_unsafe_or_unknown_root_id(self):
        root, keys = dict(self.fx.roots[0]), self.fx.keys(ROOTS[0][0])
        table_ids = {r['root_id'] for r in self.fx.roots}
        with self.assertRaisesRegex(repack_h5.RepackError, 'not a single safe path component'):
            repack_h5.repack_root(dict(root, root_id='../x'), keys, self.fx.out, None, table_ids | {'../x'})
        with self.assertRaisesRegex(repack_h5.RepackError, 'is not in the roots table'):
            repack_h5.repack_root(dict(root, root_id='train-s02-batch-9999-autobot-full'), keys, self.fx.out, None, table_ids)
        self.assertEqual(os.listdir(self.fx.out), [])
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, 'x')))

    def test_26_source_group_attr_profile_stop(self):
        self.remake(group_attr=True)
        with self.assertRaisesRegex(repack_h5.ProfileStop, 'has attrs'):
            self.fx.repack()
        self.assertEqual(os.listdir(self.fx.out), [])

    def test_27_shared_dataset_object_profile_stop(self):
        self.remake(shared_ds=True)
        with self.assertRaisesRegex(repack_h5.ProfileStop, 'is the same object as'):
            self.fx.repack()
        self.assertEqual(os.listdir(self.fx.out), [])

    def test_28_limit_below_reserve_creates_nothing(self):
        with self.assertRaisesRegex(repack_h5.OverrunStop, 'nothing created'):
            self.fx.repack(extra=['--max-allocated-bytes', str(64 << 20)])
        self.assertEqual(os.listdir(self.fx.out), [])

    def test_29_original_top_level_external_link_fails_verify(self):
        self.fx.repack()
        rid = ROOTS[0][0]
        key = self.fx.keys(rid)[0]
        orig = os.path.join(self.fx.roots[0]['h5_dir'], '0.h5')
        with h5py.File(orig, 'r+') as f:
            del f[key]
            f[key] = h5py.ExternalLink(self.new(rid, '0.h5'), '/' + key)
        roots = [dict(r, artifact_sha256=sha(orig)) if r['root_id'] == rid else r for r in self.fx.roots]
        table = os.path.join(self.tmp.name, 'roots_extlink.json')
        table_sha = write_json(table, {'n': sum(n for _r, n in ROOTS), 'roots': roots})
        manifest = os.path.join(self.tmp.name, 'manifest_extlink.jsonl')
        manifest_sha = write_manifest(manifest, [dict(r, artifact_sha256=sha(orig)) if r['root_id'] == rid else r for r in self.fx.rows])
        code, lines = run_quiet(verify_repack.main, [table, table_sha, manifest, manifest_sha, self.fx.out, '--root', rid])
        self.assertEqual(code, 1)
        self.assertIn('original 0.h5 top-level %s is a ExternalLink, not a hard link' % key, problems(lines))

    def test_30_chunked_source_dataset_profile_stop(self):
        self.remake(chunked=True)
        with self.assertRaisesRegex(repack_h5.ProfileStop, 'dataset obj_trajs has layout %d, not contiguous or compact' % h5py.h5d.CHUNKED):
            self.fx.repack()
        self.assertEqual(os.listdir(self.fx.out), [])

    def test_31_variable_length_root_attr_profile_stop(self):
        self.remake(root_vlen_attr=True)
        with self.assertRaisesRegex(repack_h5.ProfileStop, 'root group attr note is variable-length'):
            self.fx.repack()
        self.assertEqual(os.listdir(self.fx.out), [])

    def test_32_compound_root_attr_with_vlen_field_profile_stop(self):
        self.remake(root_compound_attr=True)
        with self.assertRaisesRegex(repack_h5.ProfileStop, 'root group attr compound has dtype'):
            self.fx.repack()
        self.assertEqual(os.listdir(self.fx.out), [])

    def test_33_pickle_check_stop_carries_close_usage(self):
        # Inside the profile the file_list check cannot fail on its own (C already covers P), so it is made to fail.
        real = repack_h5.Gate.check

        def check(gate, bound, where):
            if where == 'file_list.pkl':
                raise repack_h5.OverrunStop('injected at %s' % where)
            return real(gate, bound, where)

        rid = ROOTS[0][0]
        with mock.patch.object(repack_h5.Gate, 'check', check):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), self.assertRaises(repack_h5.OverrunStop) as caught:
                repack_h5.main([self.fx.table, self.fx.table_sha, self.fx.manifest, self.fx.manifest_sha, self.fx.out,
                                '--max-allocated-bytes', str(200 << 20)])
        result = caught.exception.result
        self.assertEqual(result['stopped_before'], 'file_list.pkl')
        self.assertIsInstance(result['u_before_close'], int)
        self.assertIsInstance(result['u_after_close'], int)
        self.assertGreater(result['u_after_close'], 0)
        self.assertEqual(json.loads(buf.getvalue().splitlines()[-1]), result)
        self.assertTrue(os.path.exists(self.new(rid, '0.h5')))
        self.assertFalse(os.path.exists(self.new(rid, 'file_list.pkl')))


if __name__ == '__main__':
    unittest.main()
