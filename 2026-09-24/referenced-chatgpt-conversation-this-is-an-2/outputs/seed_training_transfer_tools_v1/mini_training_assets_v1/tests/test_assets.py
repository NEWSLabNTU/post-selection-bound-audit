import argparse
import copy
from contextlib import closing, redirect_stdout
import io
import json
from pathlib import Path
import pickle
import sqlite3
import tarfile
import tempfile
import unittest
from unittest import mock
import sys
import types
import zlib
import numpy as np
from ..audit import audit, bind_samples, inspect_cache
from ..common import exclusion_contract, load, sha, signed, save
from ..package import member_path, stage, verify


REPO = Path(__file__).resolve().parents[3]
FROZEN_PANEL = Path(__file__).with_name('fixtures') / 'confirmation_panel.json'


def mapping(key, value=1.0, anchor=False):
    row = {'token': key, 'agents': np.full((20, 20, 9), value, dtype=np.float32),
           'matrix': np.full((2, 20, 32), value, dtype=np.float32),
           'labels': np.full((30, 3), value, dtype=np.float32)}
    if anchor:
        row.update(iteration=0, timestamp_us=1000000, ego_global_pose=np.zeros(3))
    return row


def dump(path, values):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(pickle.dumps([zlib.compress(pickle.dumps(x, protocol=4)) for x in values], protocol=4))


def database(path, group, key, stamp=3998782):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute('CREATE TABLE log(token BLOB, logfile TEXT)')
        db.execute('CREATE TABLE lidar_pc(token BLOB, timestamp INTEGER)')
        db.execute('INSERT INTO log VALUES(?,?)', (bytes.fromhex('1234567890abcdef'), group + '_00001_00300'))
        db.execute('INSERT INTO lidar_pc VALUES(?,?)', (bytes.fromhex(key), stamp))


class AssetsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.project = self.root / 'project'
        self.project.mkdir()
        self.dbroot = self.root / 'mini'
        self.dbroot.mkdir()
        self.contract, _ = exclusion_contract()
        self.groups = self.contract['known_mini_parents'][:3]
        self.keys = ['0000000000000001', '0000000000000002', '0000000000000003']
        for i, (g, k) in enumerate(zip(self.groups, self.keys)):
            database(self.dbroot / ('%s.db' % i), g, k)
        self.cache = self.project / 'config' / 'ex_list_nuplan_train.pkl'
        dump(self.cache, [mapping(self.keys[0], anchor=True), mapping(self.keys[1]), mapping(self.keys[2])])
        (self.project / 'train_wf.py').write_text('# synthetic source snapshot only\n')

    def tearDown(self):
        self.temp.cleanup()

    def audited(self, extra=()):
        with redirect_stdout(io.StringIO()):
            return audit(argparse.Namespace(project=str(self.project), data_root=str(self.dbroot),
                  cache=list(extra), output=str(self.root / 'audit')))

    def staged(self):
        a = self.audited()
        with redirect_stdout(io.StringIO()):
            s = stage(argparse.Namespace(audit=str(self.root / 'audit' / 'audit.json'),
                  cache=str(self.cache), output=str(self.root / 'stage')))
        return a, s

    def test_roundtrip_unknown_anchors_and_shift_are_preserved_and_inputs_unchanged(self):
        before = {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        a, s = self.staged()
        cache = a['caches'][0]
        self.assertTrue(cache['portable_samples_ready'])
        self.assertEqual(cache['summary']['missing_anchor_timestamp'], 2)
        self.assertEqual(cache['rows'][0]['timestamp_us'], 1000000)
        self.assertEqual(cache['rows'][0]['seed_timestamp_us'], 3998782)
        self.assertIsNone(cache['rows'][1]['iteration'])
        self.assertFalse(cache['training_ready'])
        with redirect_stdout(io.StringIO()):
            v = verify(argparse.Namespace(archive=s['archive'], sha256=s['sha256'], panel=str(FROZEN_PANEL),
                                          output=str(self.root / 'server')))
        self.assertEqual(v['verified_samples'], 3)
        self.assertEqual(v['confirmation_parent_overlap'], 0)
        self.assertFalse(v['training_started'])
        self.assertTrue(all(p.read_bytes() == content for p, content in before.items()))
        with np.load(self.root / 'server' / 'samples' / '000000.npz', allow_pickle=False) as data:
            self.assertEqual(data['agents'].shape, (20, 20, 9))
            self.assertEqual(set(data.files), {'agents', 'matrix', 'labels'})

    def test_no_cache_merge(self):
        val = self.project / 'temp_config' / 'ex_list_nuplan_val.pkl'
        dump(val, [mapping(self.keys[0], value=2)])
        a = self.audited()
        self.assertEqual(a['summary']['cache_files'], 2)
        self.assertEqual(a['cache_pair_overlap_counts'][0]['shared_parent_logs'], 1)
        with redirect_stdout(io.StringIO()):
            s = stage(argparse.Namespace(audit=str(self.root / 'audit' / 'audit.json'), cache=str(self.cache),
                                          output=str(self.root / 'stage')))
        self.assertEqual(s['samples'], 3)

    def test_changed_cache_rejected(self):
        self.audited()
        dump(self.cache, [mapping(self.keys[0], value=2)])
        with self.assertRaisesRegex(ValueError, 'changed after audit'):
            stage(argparse.Namespace(audit=str(self.root / 'audit' / 'audit.json'), cache=str(self.cache),
                                      output=str(self.root / 'stage')))

    def test_nonfinite_or_corrupt_row_not_replaced(self):
        bad = mapping(self.keys[1]); bad['labels'][0, 0] = np.nan
        dump(self.cache, [mapping(self.keys[0]), bad])
        a = self.audited()
        self.assertFalse(a['caches'][0]['portable_samples_ready'])
        self.assertEqual(len(a['caches'][0]['issues']), 1)
        self.assertEqual(a['caches'][0]['rows_count'], 2)
        with self.assertRaisesRegex(ValueError, 'failed numeric'):
            stage(argparse.Namespace(audit=str(self.root / 'audit' / 'audit.json'), cache=str(self.cache),
                                      output=str(self.root / 'stage')))

    def test_duplicate_exact_retained_but_conflicting_identity_rejected(self):
        row = mapping(self.keys[0])
        dump(self.cache, [row, copy.deepcopy(row)])
        a = self.audited()
        c = a['caches'][0]
        self.assertTrue(c['portable_samples_ready'])
        self.assertEqual(c['summary']['exact_duplicate_rows_retained'], 1)
        dump(self.cache, [row, mapping(self.keys[0], value=2)])
        with redirect_stdout(io.StringIO()):
            c = inspect_cache(self.cache)
            bind_samples([c], {self.keys[0]: {'parent': self.groups[0], 'seed_timestamp_us': 1, 'matches': []}},
                         set(self.groups), set())
        self.assertFalse(c['portable_samples_ready'])
        self.assertEqual(len(c['summary']['conflicting_identity_rows']), 1)

    def test_entire_parent_excluded(self):
        with redirect_stdout(io.StringIO()):
            c = inspect_cache(self.cache)
            bind_samples([c], {k: {'parent': g, 'seed_timestamp_us': 1, 'matches': []}
                              for k, g in zip(self.keys, self.groups)}, set(self.groups), {self.groups[0]})
        self.assertFalse(c['portable_samples_ready'])
        self.assertEqual(c['summary']['confirmation100_parent_overlap'], [self.groups[0]])

    def test_unmapped_sample_rejected(self):
        dump(self.cache, [mapping('0000000000000099')])
        a = self.audited()
        self.assertFalse(a['caches'][0]['portable_samples_ready'])
        self.assertEqual(a['caches'][0]['summary']['unresolved_samples'], 1)

    def test_conflicting_database_parent_rejected(self):
        database(self.dbroot / 'conflict.db', self.groups[1], self.keys[0])
        with self.assertRaisesRegex(ValueError, 'conflicting parent/timestamp'), redirect_stdout(io.StringIO()):
            self.audited()

    def test_same_parent_segment_allowed_but_different_seed_timestamp_rejected(self):
        p = self.dbroot / 'segment.db'
        database(p, self.groups[0], self.keys[0])
        a = self.audited()
        self.assertEqual(len(a['caches'][0]['rows'][0]['db_matches']), 2)
        with closing(sqlite3.connect(p)) as db, db:
            db.execute('UPDATE lidar_pc SET timestamp=5555')
        with self.assertRaisesRegex(ValueError, 'conflicting parent/timestamp'), redirect_stdout(io.StringIO()):
            audit(argparse.Namespace(project=str(self.project), data_root=str(self.dbroot), cache=[],
                                     output=str(self.root / 'audit2')))

    def test_unexpected_nonmini_database_root_rejected(self):
        database(self.dbroot / 'new.db', self.contract['excluded_parents'][0], '0000000000000099')
        with self.assertRaisesRegex(ValueError, 'unexpected non-mini'), redirect_stdout(io.StringIO()):
            self.audited()

    def test_source_modified_after_audit_rejected(self):
        self.audited()
        (self.project / 'train_wf.py').write_text('# changed\n')
        with self.assertRaisesRegex(ValueError, 'Source/config changed'), redirect_stdout(io.StringIO()):
            stage(argparse.Namespace(audit=str(self.root / 'audit' / 'audit.json'), cache=str(self.cache),
                                      output=str(self.root / 'stage')))

    def test_package_wrong_hash_rejected_before_extraction(self):
        a, s = self.staged()
        with self.assertRaisesRegex(ValueError, 'archive hash mismatch'), redirect_stdout(io.StringIO()):
            verify(argparse.Namespace(archive=s['archive'], sha256='0' * 64, panel=str(FROZEN_PANEL),
                                      output=str(self.root / 'server')))
        self.assertFalse((self.root / 'server').exists())

    def test_archive_path_and_symlink_rejected(self):
        for bad in ('../escape', '/absolute', 'a/../escape', 'a\\b', 'C:/outside', 'a//b', './bad'):
            with self.assertRaises(ValueError):
                member_path(bad)
        archive = self.root / 'malicious.tar.gz'
        with tarfile.open(archive, 'w:gz') as tar:
            item = tarfile.TarInfo('link'); item.type = tarfile.SYMTYPE; item.linkname = '../outside'
            tar.addfile(item)
        with self.assertRaisesRegex(ValueError, 'Only regular files'), redirect_stdout(io.StringIO()):
            verify(argparse.Namespace(archive=str(archive), sha256=sha(archive), panel=str(FROZEN_PANEL),
                                      output=str(self.root / 'server')))

    def test_wrong_panel_signature_and_no_overwrite(self):
        a, s = self.staged()
        p = self.root / 'panel.json'
        value = load(FROZEN_PANEL); value['entries'][0]['group'] = self.groups[0]
        save(p, value)
        with self.assertRaisesRegex(ValueError, 'signature mismatch'), redirect_stdout(io.StringIO()):
            verify(argparse.Namespace(archive=s['archive'], sha256=s['sha256'], panel=str(p),
                                      output=str(self.root / 'server')))
        with self.assertRaisesRegex(ValueError, 'already exists'), redirect_stdout(io.StringIO()):
            self.audited()

    def test_bad_integer_and_budget_not_truncated(self):
        value = mapping(self.keys[0]); value['iteration'] = True
        dump(self.cache, [value])
        a = self.audited()
        self.assertFalse(a['caches'][0]['portable_samples_ready'])
        self.assertIn('must be an integer', a['caches'][0]['issues'][0]['error'])

    def test_missing_caches_are_not_identical_bytes(self):
        a = self.audited([str(self.root / 'missing1.pkl'), str(self.root / 'missing2.pkl')])
        missing_pair = next(x for x in a['cache_pair_overlap_counts'] if 'missing' in x['left'] and 'missing' in x['right'])
        self.assertFalse(missing_pair['same_bytes'])

    def test_sdk_map_object_discarded_without_sdk_import(self):
        name = 'nuplan.common.maps.nuplan_map.nuplan_map'
        modules = {}
        parts = name.split('.')
        for i in range(1, len(parts) + 1):
            key = '.'.join(parts[:i]); mod = types.ModuleType(key); mod.__path__ = []
            modules[key] = mod
            if i > 1:
                setattr(modules['.'.join(parts[:i - 1])], parts[i - 1], mod)
        cls = type('NuPlanMap', (), {'__module__': name})
        modules[name].NuPlanMap = cls
        with mock.patch.dict(sys.modules, modules):
            value = mapping(self.keys[0]); value['map_api'] = cls()
            dump(self.cache, [value])
        from .. import _restricted_pickle as reader
        original = reader.importlib.import_module
        def guard(module, *args, **kwargs):
            if module.startswith('nuplan'):
                raise AssertionError('SDK import forbidden')
            return original(module, *args, **kwargs)
        with mock.patch.object(reader.importlib, 'import_module', side_effect=guard):
            a = self.audited()
        self.assertTrue(a['caches'][0]['portable_samples_ready'])
        self.assertEqual(a['caches'][0]['discarded_map_types'], [name + '.NuPlanMap'])

    def test_unknown_pickle_constructor_is_not_executed(self):
        class Forbidden:
            def __reduce__(self):
                return (eval, ('1 / 0',))
        value = mapping(self.keys[0]); value['map_api'] = Forbidden()
        dump(self.cache, [value])
        a = self.audited()
        self.assertFalse(a['caches'][0]['portable_samples_ready'])
        self.assertIn('unsupported native restoration: builtins.eval', a['caches'][0]['issues'][0]['error'])


if __name__ == '__main__':
    unittest.main()
