"""Fabricated boundary, generation and rehearsal-control checks."""
import json
import os
from pathlib import Path
import subprocess
import sys
import types
import unittest
from unittest.mock import patch

import numpy as np

from build_a_release import GROUPS, Inventory, build, sha
from check_a_inputs import check
from check_a_outputs import FIELDS168, FIELDS176, check as check_outputs, covered, manifest
from check_a_staging import check as check_staging
from generate_a_inputs import SEEDS, generate
from serial_a_policy import run_sequence

HERE = Path(__file__).resolve().parent
RUNS = HERE / 'fixture_runs_03'
sys.path.insert(0, str(HERE / 'candidate/dev34'))
if os.name == 'nt':
    sys.modules.setdefault('resource', types.ModuleType('resource'))

from womdr import entry, joint_main, provider, release, seed_main
from womdr.common import ReleaseRefused, Stop
from womdr.launch_history import LaunchHistory, annotation_exists


def dump(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data), encoding='utf-8')
    return {'path': str(p), 'sha256': sha(p)}


class Fixtures(unittest.TestCase):
    def setUp(self):
        self.base = RUNS / self._testMethodName
        self.base.mkdir()
        self.root = self.base / 'run_case'
        self.run_path = self.root / 'run'
        self.run_path.mkdir(parents=True)

    def history(self, name='entry_events', seed=20261006, mode='standin'):
        return LaunchHistory(str(self.base / (name + '.jsonl')), self.root, 'seed', seed, mode)

    def state(self, values):
        return dump(self.run_path / 'STATUS.json', {'seeds': {str(s): {'state': v} for s, v in values.items()}})

    def category(self, st, expected, clean=None):
        self.assertEqual(st['stop']['category'], expected)
        if clean is not None:
            self.assertIs(st.get('clean_refusal', False), clean)

    def no_seed_state_or_access(self):
        self.assertFalse(any((self.run_path / p).exists() for p in (
            'STATUS.json', 'STOP.json', 'ACCESS_20261006.jsonl', 'ACCESS_20261007.jsonl')))

    def test_d_later_state(self):
        p = self.run_path / 'STATUS.json'
        self.state({20261007: 'preflight'})
        old = p.read_bytes()
        self.category(seed_main.run_seed(20261006, {}, 'standin', self.root), 'seed_order', True)
        self.assertEqual(p.read_bytes(), old)
        self.assertFalse((self.run_path / 'STOP.json').exists())

    def test_d_later_access(self):
        p = self.run_path / 'ACCESS_20261008.jsonl'
        p.write_bytes(b'fabricated existing record\n')
        self.category(seed_main.run_seed(20261006, {}, 'standin', self.root), 'seed_order', False)
        self.assertEqual(p.read_bytes(), b'fabricated existing record\n')
        self.assertFalse((self.run_path / 'STATUS.json').exists())

    def test_d_early_refusals_and_recovery_boundary(self):
        cfg = dump(self.base / 'settings.json', {})
        args = ['--config', cfg['path'], '--mode', 'standin', '--root', str(self.root)]
        h = self.base / 'early.jsonl'
        with patch.object(seed_main.ENV, 'establish', side_effect=Stop('environment', 'fabricated')):
            self.assertEqual(entry.main(args + ['--launch-history', str(h), 'seed', '20261006']), 4)
        rows = list(map(json.loads, h.read_text(encoding='utf-8').splitlines()))
        self.assertEqual([r['event'] for r in rows], ['entry', 'exit'])
        self.assertEqual((rows[-1]['stage'], rows[-1]['category'], rows[-1]['clean_refusal']),
                         ('environment', 'environment', True))
        self.no_seed_state_or_access()
        with patch.object(seed_main.ENV, 'establish'), patch.object(
                release, 'verify_release', side_effect=ReleaseRefused('fabricated digest')):
            bad = seed_main.run_seed(20261006, {}, 'standin', self.root, release=('x', '0' * 64))
        self.category(bad, 'release_refused', True)
        self.category(seed_main.run_seed(20261007, {}, 'standin', self.root), 'seed_order', True)
        self.no_seed_state_or_access()
        with patch.object(seed_main.ENV, 'establish'), patch.object(
                seed_main, 'bound_modules', side_effect=Stop('fixture_checkpoint', 'after claim')):
            result = seed_main.run_seed(20261006, {}, 'standin', self.root, history=self.history())
        self.category(result, 'fixture_checkpoint', False)
        self.assertEqual(seed_main.run_status(self.root)['20261006']['state'], 'stopped')
        self.category(seed_main.run_seed(20261006, {}, 'standin', self.root), 'attempt_consumed', False)

    def test_d_uncertain_first_write(self):
        real_write = seed_main.Writer.seed_state

        def uncertain(w, seed, state):
            if state == 'preflight':
                (self.run_path / 'STATUS.json.tmp').write_text('{', encoding='utf-8')
                raise Stop('write_failed', 'fabricated partial write')
            raise OSError('fabricated unavailable state writer')

        with patch.object(seed_main.ENV, 'establish'), patch.object(
                seed_main.Writer, 'seed_state', new=uncertain):
            st = seed_main.run_seed(20261006, {}, 'standin', self.root, history=self.history())
        self.assertIs(seed_main.Writer.seed_state, real_write)
        self.category(st, 'write_failed', False)
        self.assertIs(st['stop']['state_recorded'], False)
        self.assertTrue((self.run_path / 'STOP.json').exists())
        self.category(seed_main.run_seed(20261006, {}, 'standin', self.root), 'attempt_consumed', False)

    def test_d_mode_and_existing(self):
        rec = self.run_path / 'RELEASE.json'
        dump(rec, {'mode': 'real'})
        existing = rec.read_bytes()
        args = ['--config', str(self.base / 'must_not_open.json'), '--mode', 'standin', '--root', str(self.root)]
        self.assertEqual(entry.main(args + ['seed', '20261006']), 4)
        self.assertEqual(entry.main(args + ['joint']), 4)
        self.category(joint_main.run_joint({}, self.root), 'standin_in_released_root', False)
        self.assertEqual(rec.read_bytes(), existing)
        self.no_seed_state_or_access()
        dump(rec, {'mode': 'standin'})
        self.assertIsNone(release.check_mode(self.root, 'standin'))
        v = types.SimpleNamespace(record=lambda: {'release_sha256': '1' * 64})
        rec.unlink()
        writer = seed_main.Writer(self.root)
        seed_main.record_release(writer, self.root, 20261006, v, 'standin')
        seed_main.record_release(writer, self.root, 20261007, v, 'standin')
        with self.assertRaisesRegex(Stop, 'different release'):
            seed_main.record_release(writer, self.root, 20261007, v, 'real')

    def test_existence_scope_order_and_durability(self):
        annotation = str(self.base / 'fabricated_annotation.bin')
        Path(annotation).write_bytes(b'fixture')
        grant = dict(identity='annotation', path=annotation, operation='exists_regular_file')
        history = self.history(mode='real')
        annotation_exists(annotation, grant, '7' * 64, history)
        with patch('womdr.launch_history.regular_file') as metadata:
            with self.assertRaisesRegex(Stop, 'not designated'):
                annotation_exists(annotation, dict(grant, path=annotation + '.other'), '7' * 64, history)
            with patch.object(history, 'append', side_effect=OSError('fabricated history failure')):
                with self.assertRaises(OSError):
                    annotation_exists(annotation, grant, '7' * 64, history)
            metadata.assert_not_called()
        rows = list(map(json.loads, history.path.read_text(encoding='utf-8').splitlines()))
        self.assertEqual([r['event'] for r in rows], ['entry', 'existence_begin', 'existence_result'])
        self.assertEqual([r['ordinal'] for r in rows], [1, 2, 3])
        self.assertTrue(rows[-1]['regular_file'])
        self.assertEqual(rows[-1]['release_sha256'], '7' * 64)
        self.assertEqual(rows[-1]['path_identity'], 'annotation')
        Path(annotation).unlink()
        token = release.VerifiedRelease(release._TOKEN, {'release_sha256': '7' * 64}, str(self.root), {},
                                        {'path': annotation}, {}, {}, grant)
        with patch.object(seed_main.ENV, 'establish'), patch.object(release, 'verify_release', return_value=token):
            st = seed_main.run_seed(20261006, {}, 'real', self.root, release=('x', '7' * 64), history=history)
        self.category(st, 'existence_failed', True)
        self.no_seed_state_or_access()

    def test_access_record_failure_precludes_setup_and_lookup(self):
        token = release.VerifiedRelease(release._TOKEN, {'release_sha256': '7' * 64}, str(self.root), {},
                                        {}, {}, {})
        with patch.object(provider.RealProvider, '_prepare') as setup:
            obj = provider.RealProvider(token, {}, str(self.run_path))
            setup.assert_not_called()
            before = provider.Boundary.real_lookups
            with patch.object(provider.os, 'fsync', side_effect=OSError('fabricated fsync error')):
                with self.assertRaisesRegex(Stop, 'durability'):
                    list(obj.scan(20261006, [{'scenario_id': 'fabricated'}]))
            setup.assert_not_called()
            self.assertEqual(provider.Boundary.real_lookups, before)
            self.assertTrue((self.run_path / 'ACCESS_20261006.jsonl').exists())

    def test_post_access_refusal_and_serial_stop(self):
        self.state({20261006: 'complete', 20261007: 'complete'})
        f = self.run_path / 'ACCESS_20261006.jsonl'
        f.write_text('fabricated\n', encoding='utf-8')
        before = (self.run_path / 'STATUS.json').read_bytes()
        with patch.object(seed_main.ENV, 'establish', side_effect=Stop('environment', 'fabricated')):
            self.category(seed_main.run_seed(20261008, {}, 'standin', self.root), 'environment', False)
        self.assertEqual((self.run_path / 'STATUS.json').read_bytes(), before)
        self.assertFalse((self.run_path / 'STOP.json').exists())
        success = {'exit_code': 0, 'state': 'complete', 'manifest_mismatches': 0, 'access_lines': 1, 'max_rss_kib': 20}
        for broken in ('exit_code', 'state', 'manifest_mismatches', 'access_lines', 'max_rss_kib'):
            phases = []
            changed = dict(success, **{broken: 'stopped' if broken == 'state' else 2 if broken != 'max_rss_kib' else 0})
            self.assertFalse(run_sequence(lambda p: True, lambda p: changed if p == '20261007' else success,
                                          lambda e, p, *r: phases.append((e, p))))
            self.assertEqual([p for e, p in phases if e == 'will_start'], ['20261006', '20261007'])
        self.assertTrue(run_sequence(lambda p: True,
                                     lambda p: dict(success, access_lines=int(p != 'joint')), lambda *args: None))
        self.assertEqual(covered([20261006, 20261007])['step1a_oriented_prefixes'], 2)
        self.assertFalse(covered([20261006])['pooled_readings'])

    def make_stage(self, folder, reverse=False, bad_top=False):
        ids = ['scene-a', '場景-β', 'é', 'e\u0301', 'scene-E', 'scene-F', 'scene-G']
        census = [{'id': w, 'cached': True, 'track_ids': ['20', '3', '01', '01']} for w in ids] + [
            {'id': f'exception-{i}', 'cached': False, 'track_ids': ['1']} for i in range(9)]
        if reverse:
            census.reverse()
            ids.reverse()
        data = {'purpose': 'A-fixture', 'original_s0': {}}
        rec = dump(folder / 'census.json', census)
        data['census'] = {'file': 'census.json', 'sha256': rec['sha256']}
        for seed in SEEDS:
            p = folder / f's0_{seed}.npz'
            coords = np.array([[[[seed % 100 + len(w) / 100, j / 10] for j in range(30)]] * 3 for w in ids])
            coords[:, 1:, :, :] += 5
            np.savez(p, ids=ids, probs=np.tile([0.4, 0.4, 0.2], (len(ids), 1)),
                     top1=np.full(len(ids), 1 if bad_top else 0), traj=coords)
            data['original_s0'][str(seed)] = {'file': p.name, 'sha256': sha(p)}
        p = folder / 'stage.json'
        dump(p, data)
        return p

    def test_adapter_and_staging_mutations(self):
        paths = []
        for i in (0, 1):
            stage = self.make_stage(self.base / f'stage_{i}', reverse=bool(i))
            path = self.base / f'adapter_{i}.npz'
            stats = generate(stage, sha(stage), path, True)
            report = check(stage, sha(stage), path, sha(path), True)
            self.assertEqual((stats['cached'], stats['exceptions']), (7, 9))
            self.assertEqual(sorted(report['base_counts'].values()), [2, 2, 3])
            paths.append(path)
        with np.load(paths[0]) as a, np.load(paths[1]) as b:
            np.testing.assert_array_equal(a['gt'], b['gt'][::-1])
            self.assertEqual(a['ids'].tolist(), b['ids'][::-1].tolist())
            original = {k: a[k].copy() for k in a.files}
        stage = self.base / 'stage_0/stage.json'
        for field, i, value in (('valid', (0, 0), 0), ('gt', (0, 29, 0), 55.0), ('gt', (7, 0, 0), 0.0),
                                ('has_gt', 7, True), ('ann_unresolved', 0, 1)):
            mutated = {k: x.copy() for k, x in original.items()}
            mutated[field][i] = value
            target = self.base / 'mutated.npz'
            np.savez(target, **mutated)
            with self.assertRaises(ValueError):
                check(stage, sha(stage), target, sha(target), True)
        bad_stage = self.make_stage(self.base / 'bad_stage', bad_top=True)
        with self.assertRaisesRegex(ValueError, 'first argmax'):
            generate(bad_stage, sha(bad_stage), self.base / 'unused.npz', True)
        with patch.dict(provider.Boundary.synthetic_scans, {}, clear=True):
            for seed in SEEDS:
                p = provider.SyntheticProvider([paths[0], sha(paths[0])], str(self.run_path))
                rows = [{'scenario_id': w, 'cached': bool(c)} for w, c in zip(original['ids'], original['has_gt'])]
                scanned = list(p.scan(seed, rows))
                np.testing.assert_array_equal(scanned[0][2], original['gt'][0])
                self.assertIsNone(scanned[-1][2])
                self.assertEqual(p.annotations([rows[0]['scenario_id']])[rows[0]['scenario_id']]['selected'], {'01'})

    def test_release_positive_inventory(self):
        inputs = self.base / 'inputs'
        credentials = inputs / 'credential_bundle'
        protected = self.base / 'excluded_zone'
        adapter = inputs / 'adapter_bundle' / 'a.npz'
        inventory = []

        def add(p, contents, group):
            r = dump(p, contents)
            inventory.append(dict(r, group=group))
            return r

        for group in GROUPS - {'adapter', 'credentials'}:
            add(inputs / group / 'sample.json', {}, group)
        adapter_record = add(adapter, {}, 'adapter')
        stage = add(inputs / 'stage_a' / 'stage_marker.json', {'artifacts': {}}, 'stage_a')
        root30 = add(credentials / 'CL308_ROOT_30.json', {'sets': [
            {'seed': s, 'method': m, 'a': i} for s in SEEDS for m, n in (('N1', 4), ('N1b', 4), ('N2', 2))
            for i in range(n)]}, 'credentials')
        evidence = add(credentials / 'reference.json', {}, 'credentials')
        keys = release.REQUIRED_RELEASE_ITEMS
        cache = inputs / 'cache'
        meta = add(cache / 'meta.json', {'scenario_id': 'fabricated', 'n_occ': 1}, 'cache')
        shard = add(cache / 'array.json', {}, 'cache')
        index = add(cache / 'WINDOWS.jsonl', {'superset_index': 0, 'scenario_id': 'fabricated',
                    'meta_file': 'meta.json', 'meta_sha256': meta['sha256'],
                    'npz_file': 'array.json', 'npz_sha256': shard['sha256']}, 'cache')
        stage0 = add(inputs / 'stage0' / 'rows.jsonl', {'scenario_id': 'fabricated', 'context': ['x']}, 'stage0')
        ledgers = {}
        for s in SEEDS:
            group = 'original_' + str(s)[-2:]
            directory = inputs / group
            shard = add(directory / 'shard.json', {}, group)
            idx = add(directory / 'INDEX.json', [{'superset_index': 0, 'scenario_id': 'fabricated',
                                                  'file': 'shard.json', 'sha256': shard['sha256']}], group)
            head = add(directory / 'HEADER.json', {}, group)
            action = add(directory / 'ACTION_IDENTITIES.jsonl', {}, group)
            ledgers[str(s)] = {'dir': str(directory), 'index_sha256': idx['sha256'],
                               'header_sha256': head['sha256'], 'identities_sha256': action['sha256']}
        config = add(inputs / 'cfg.json', {'protected_roots': [str(protected)], 'formal_root': str(inputs),
                     'noise': {}, 'stage_a': {'DONE_inputs_shared': list(stage.values())},
                     'stage0': [str(Path(stage0['path']).relative_to(inputs)), stage0['sha256']],
                     'cache': {'dir': str(cache), 'index_sha256': index['sha256'], 'expected_n': 1},
                     'ledgers': ledgers,
                     'standin_truth': list(adapter_record.values())}, 'launcher')
        binding = {'purpose': 'CL436-A', 'mode': 'standin', 'run_root': str(self.base / 'fresh'),
                   'protected_roots': [str(protected)], 'label_free_roots': [str(inputs)], 'inventory': inventory,
                   'release_evidence_roots': [str(credentials)], 'config': config, 'configured_leaves': [],
                   'items': {k: [root30] if k == 'cl308_root_seal' else [evidence] for k in keys},
                   'user_release_ruling': evidence, 'timestamp_record': evidence, 'push_commit': '1' * 40}
        for k in ('environment', 'candidate_manifest', 'environment_receipt', 't3', 'launch_checker'):
            binding[k] = evidence
        plan = self.base / 'binding.json'
        dump(plan, binding)
        out = self.base / 'release_candidate.json'
        self.assertEqual(build(plan, sha(plan), out, keys)['cl308_sets'], 30)
        emitted = json.loads(out.read_bytes())
        self.assertEqual(emitted['mode'], 'standin')
        self.assertEqual(emitted['label_free_roots'], [str(credentials)])
        self.assertEqual(check_staging(plan, sha(plan))['original_index_rows'], 3)
        changed = dump(Path(stage0['path']), {'scenario_id': 'fabricated', 'context': []})
        for row in inventory:
            if row['path'] == changed['path']:
                row['sha256'] = changed['sha256']
        cpath = Path(config['path'])
        cfg = json.loads(cpath.read_bytes())
        cfg['stage0'][1] = changed['sha256']
        rec = dump(cpath, cfg)
        config.update(rec)
        for row in inventory:
            if row['path'] == rec['path']:
                row['sha256'] = rec['sha256']
        dump(plan, binding)
        with self.assertRaisesRegex(ValueError, 'context length'):
            check_staging(plan, sha(plan))
        with self.assertRaises(ValueError):
            Inventory(dict(binding, label_free_roots=[str(self.base)]))
        bad = dict(binding, release_evidence_roots=[str(inputs)])
        dump(plan, bad)
        with self.assertRaisesRegex(ValueError, 'adapter directory'):
            build(plan, sha(plan), self.base / 'unwritten.json', keys)

    def test_import_walk_and_output_manifest(self):
        module = self.base / 'a_fabricated_import.py'
        module.write_text('VALUE = 1\n', encoding='utf-8')
        plan = self.base / 'imports.json'
        launcher = self.base / 'walk_driver.py'
        launcher.write_text(
            'import runpy, sys\nfrom pathlib import Path\n'
            'script, root = sys.argv[1:3]\nsys.argv = [script] + sys.argv[3:]\n'
            'sys.path.insert(0, root)\n'
            'runpy.run_path(script, run_name="__main__")\n', encoding='utf-8')
        snapshot = subprocess.check_output([sys.executable, '-B', '-c',
                                            'import sys,json; print(json.dumps(sys.path[1:]))'],
                                           text=True)
        paths = [str(self.base), str(self.base), *json.loads(snapshot)]
        data = {'purpose': 'fixture', 'fixture_module': module.stem,
                'allowed_roots': [str(self.base)], 'protected_roots': [str(self.base / 'excluded_zone')],
                'expected': {'seed': {'fixture_import': {'modules': {module.stem: [str(module), sha(module)]},
                                                        'sys_path': paths}}}}
        dump(plan, data)

        def get_result():
            return subprocess.run([sys.executable, '-B', str(launcher), str(HERE / 'import_walk.py'),
                                   str(self.base), 'seed', str(plan), sha(plan), '--fixture'],
                                  text=True, capture_output=True)

        response = get_result()
        self.assertEqual(response.returncode, 0, response.stdout + response.stderr)
        module.write_text('VALUE = 2\n', encoding='utf-8')
        self.assertEqual(get_result().returncode, 1)
        product = self.root / 'joint' / 'bounded.json'
        r = dump(product, {'state': 'complete'})
        (product.parent / 'SHA256SUMS.txt').write_text(
            f"{r['sha256']}  joint/bounded.json\n", encoding='utf-8')
        self.assertIn(product, manifest(self.root, Path('joint')))
        dump(product, {'state': 'stopped'})
        with self.assertRaises(ValueError):
            manifest(self.root, Path('joint'))

    def test_output_checker_coverage_and_residual(self):
        census = {'prenative': 5867, 'cached': 5858, 'native_failures': 9, 'C': 5858, 'F': 9,
                  'C_plus_F': 5867, 'cap': 58, 'cap_pass': True, 'n': 5858}
        control = {'purpose': 'CL436-A', 'census': census, 'context_full_length_mismatches': 0,
                   'adapter_sha256': '3' * 64, 'joint_disclosure': 'fabricated wording',
                   'phases': [{'phase': p, 'exit_code': 0, 'max_rss_kib': 100, 'import_check': 'pass',
                               't3': 'pass', 'staged_inputs': 'pass', 'state': 'complete'}
                              for p in (*map(str, SEEDS), 'joint')]}

        def products(folder, records, relative=False):
            names = []
            for name, doc in records.items():
                path = self.root / folder / name
                r = dump(path, doc)
                label = name if relative else path.relative_to(self.root).as_posix()
                names.append(f"{r['sha256']}  {label}\n")
            p = self.root / folder / 'SHA256SUMS.txt'
            p.write_text(''.join(names), encoding='utf-8')
            return sha(p)

        status = {}
        for s in SEEDS:
            dump(self.run_path / f'ACCESS_{s}.jsonl', {'seed': s, 'attempt': 1,
                 'source_identity': {'provider': 'synthetic', 'sha256': control['adapter_sha256']}})
            digest = products(f'seed/{s}', {'INPUT_STATUS.json': {
                'seed': s, 'state': 'complete', 'n': 5858, 'gate_pass': s == SEEDS[0],
                'boundary': {'synthetic_scans': {str(s): 1}, 'real_constructed': 0, 'real_lookups': 0,
                             'real_annotation_lookups': 0}},
                'FINAL_IDS.json': {'census': census}, 'PROJECTION_SIGN.json': {'status': 'complete'}})
            status[str(s)] = {'state': 'complete', 'products_sha256': digest}
        dump(self.run_path / 'STATUS.json', {'seeds': status})
        joint = {'PROJECTION_SIGN.json': {'status': 'complete', 'passing': [SEEDS[0]], 'site': {},
                                          'disclosure': control['joint_disclosure']},
                 'INTEGRITY.json': {'integrity_stop': [], 'original_implicated': False, 'prefix_check': {}},
                 'READINGS.json': {}}
        products('joint', joint)
        (self.root / 'joint/DONE').touch()
        for i, a in enumerate(SEEDS):
            for b in SEEDS[i + 1:]:
                for kind in (168, 176):
                    label = f'pair/{a}_{b}_cl{kind}'
                    c = ({'seed_a': dict.fromkeys(FIELDS168, 0), 'seed_b': dict.fromkeys(FIELDS168, 0)} if kind == 168
                         else dict(dict.fromkeys(FIELDS176, 0), positive_ties=0))
                    recon = {'ok': True}
                    if kind == 176:
                        recon.update({f'five_term_sum_{k}': {'abs_diff': 0} for k in ('23', '32', '22', '33')})
                    products(label, {'RUN_CHECKS.json': {'checks': c, 'reconciliation': recon}}, True)
                    (self.root / label / 'DONE').touch()
            for eps in (0, 1):
                label = f'pair/{a}_original_eps{eps}_cl168'
                products(label, {'RUN_CHECKS.json': {'checks': {'seed_a': dict.fromkeys(FIELDS168, 0),
                                                               'seed_b': dict.fromkeys(FIELDS168, 0)},
                                                     'reconciliation': {'ok': True}}}, True)
                (self.root / label / 'DONE').touch()
        report = check_outputs(self.root, control)
        self.assertEqual(report['status'], 'pass')
        self.assertFalse(report['coverage']['pooled_readings'])
        label = f'pair/{SEEDS[0]}_{SEEDS[1]}_cl176'
        p = self.root / label / 'RUN_CHECKS.json'
        broken = json.loads(p.read_bytes())
        broken['checks']['identity'] = 2e-9
        products(label, {'RUN_CHECKS.json': broken}, True)
        with self.assertRaisesRegex(ValueError, 'numerical check'):
            check_outputs(self.root, control)


if __name__ == '__main__':
    RUNS.mkdir()
    unittest.main(verbosity=2)
