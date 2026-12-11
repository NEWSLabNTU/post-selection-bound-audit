"""One predeclared fabricated run for the dev34 local correction."""
import json
import os
from pathlib import Path
import sys
from threading import Event
import types
import unittest
from unittest.mock import patch

import numpy as np

from a_control import PHASES, REFERENCE_BYTES, consume_refusal, inspect_root, memory_summary, observe_child
from a_output_review import branch_coverage, residuals
from build_a_release import GROUPS, sha
from extract_a_s0 import SEEDS, transfer
from generate_a_inputs import generate
from check_a_inputs import check

HERE = Path(__file__).resolve().parent
ROOT = HERE / 'fixture_01'
if os.name == 'nt':
    sys.modules.setdefault('resource', types.ModuleType('resource'))
from womdr import entry


def save(path, value, jsonl=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = '\n'.join(json.dumps(r, ensure_ascii=False) for r in value) if jsonl else json.dumps(value, ensure_ascii=False)
    path.write_bytes(raw.encode())
    return sha(path)


class Fixtures(unittest.TestCase):
    def setUp(self):
        self.scope = ROOT / self._testMethodName
        self.scope.mkdir()

    def test_extract_source_to_adapter_and_payload_swap(self):
        home = self.scope / 'inputs'
        inventory = []

        def add(path, value, group, jsonl=False):
            h = save(path, value, jsonl)
            inventory.append(dict(path=str(path), sha256=h, group=group))
            return h

        for group in GROUPS:
            add(home / group / 'group.json', {}, group)
        rows = [{'superset_index': 20, 'scenario_id': 'é'}, {'superset_index': 10, 'scenario_id': 'e\u0301'}]
        exceptions = [{'superset_index': i + 31, 'scenario_id': f'ex-{i}', 'exception_type': 'IndexError',
                       'function': 'find_true_segments'} for i in range(9)]
        stage = [dict(r, context=[{'track_id': '02'}], outside=[{'track_id': '11'}]) for r in [*rows, *exceptions]]
        cache_dir = home / 'cache'
        cache = add(cache_dir / 'WINDOWS.jsonl', rows, 'cache', True)
        stage_pin = add(home / 'stage0/rows.jsonl', stage, 'stage0', True)
        excluded = add(home / 'exclusions/rows.jsonl', exceptions, 'exclusions', True)
        ledgers = {}
        for seed in SEEDS:
            group = 'original_' + str(seed)[-2:]
            base = home / group
            items, ids = [], []
            for ordinal, r in enumerate(sorted(rows, key=lambda q: q['superset_index'])):
                shard = base / f'shard{ordinal}.npz'
                full = np.full((6, 60, 3), 100 * ordinal + seed % 100, dtype=np.float32)
                xy30 = np.stack((full[:, :30, :2], full[:, :30, :2] + 2))
                np.savez(shard, a_type=np.array([0, 1]), o_slot=np.array([-1, 1]), i_index=np.array([-1, -1]),
                         probs=np.tile([.4, .4, .1, .05, .03, .02], (2, 1)), top1=np.array([0, 0]),
                         traj=xy30, full_s0=full)
                h = sha(shard)
                inventory.append(dict(path=str(shard), sha256=h, group=group))
                items.append(dict(r, file=shard.name, sha256=h))
                ids.append(dict(r, action_ids=[[0, -1, -1], [1, 1, -1]]))
            index = add(base / 'INDEX.json', list(reversed(items)), group)
            identities = add(base / 'ACTION_IDENTITIES.jsonl', ids, group, True)
            header = add(base / 'HEADER.json', dict(seed=seed, store='xy30', cache_index_sha256=cache), group)
            ledgers[str(seed)] = dict(dir=str(base), index_sha256=index, identities_sha256=identities, header_sha256=header)
        binding = self.scope / 'source.json'
        pin = save(binding, dict(purpose='CL436-A-fixture-source', mode='standin', inventory=inventory,
                                  label_free_roots=[str(home)], protected_roots=[str(self.scope / 'excluded_zone')],
                                  inputs=dict(cache=dict(dir=str(cache_dir), index_sha256=cache),
                                              formal_root=str(home), stage0=['stage0/rows.jsonl', stage_pin],
                                              excluded=['exclusions/rows.jsonl', excluded], ledgers=ledgers)))
        out = self.scope / 'stage'
        initial = transfer(binding, pin, out, fixture=True)
        self.assertEqual(transfer(binding, pin, out, fixture=True, verify=True), initial)
        staged = out / 'stage.json'
        adapter = self.scope / 'adapter.npz'
        generate(staged, initial['stage_sha256'], adapter, True)
        a = check(staged, initial['stage_sha256'], adapter, sha(adapter), True)
        self.assertEqual((a['prenative'], a['cached'], a['exceptions']), (11, 2, 9))
        data = json.loads((out / 'census.json').read_bytes())
        self.assertEqual([r['id'] for r in data[:2]], ['é', 'e\u0301'])
        self.assertEqual(data[0]['track_ids'], ['02', '11'])
        p = out / 'original_20261006.npz'
        with np.load(p, allow_pickle=False) as z:
            arrays = {k: z[k] for k in z.files}
        np.savez(p, **dict(arrays, traj=arrays['traj'][::-1]))
        with self.assertRaisesRegex(ValueError, 'extract payload differs from original S0'):
            transfer(binding, pin, out, fixture=True, verify=True)
        print(json.dumps({'fixture': 'S0', 'expected_partition': [11, 2, 9], 'observed_partition':
                          [a['prenative'], a['cached'], a['exceptions']], 'same_shape_swap': 'refused'}))

    def test_refusal_is_not_identity_availability(self):
        cfg = self.scope / 'config.json'
        save(cfg, {})

        def launch(name, seed, preexisting=False):
            root = self.scope / name
            root.mkdir()
            if preexisting:
                q = root / 'run/STATUS.json'
                save(q, {'seeds': {'20261007': {'state': 'preflight'}}})
                initial = q.read_bytes()
            before = inspect_root(root)
            history = self.scope / f'{name}.jsonl'
            rc = entry.main(['--mode', 'standin', '--root', str(root), '--config', str(cfg),
                             '--launch-history', str(history), 'seed', str(seed)])
            self.assertEqual(rc, 4)
            rec = json.loads(history.read_bytes().splitlines()[-1])
            self.assertIs(rec['clean_refusal'], True)
            observed = []
            out = consume_refusal(root, before, history, False, observed.append)
            self.assertEqual(observed, [out])
            if preexisting:
                self.assertEqual(q.read_bytes(), initial)
            return out

        observed = [launch('early', 20261007), launch('occupied', 20261006, True)]
        expected = ['invocation_refused_before_claim', 'occupied_evaluation']
        self.assertEqual(observed, expected)
        print(json.dumps({'fixture': 'D', 'expected': expected, 'observed': observed}))

    def test_wait4_sampler_and_phase_delta(self):
        sample_seen = Event()
        child = types.SimpleNamespace(pid=901, returncode=None)
        usage = types.SimpleNamespace(ru_maxrss=12 * 1024**2 + 2)

        def proc(_):
            sample_seen.set()
            return {'VmRSS': 11 * 1024**2, 'VmHWM': 12 * 1024**2 + 1}

        def wait(pid, flags):
            self.assertTrue(sample_seen.wait(3))
            self.assertEqual((pid, flags), (901, 0))
            return pid, 0, usage

        sample = self.scope / 'RSS_20261006.jsonl'
        with patch('a_control.subprocess.Popen', return_value=child), patch('a_control.proc_memory', side_effect=proc), patch(
                'a_control.os.wait4', side_effect=wait, create=True), patch(
                'a_control.os.waitstatus_to_exitcode', return_value=0, create=True):
            rec = observe_child(['fabricated'], self.scope, {}, self.scope / 'capture.txt', sample, 2)
        summary = memory_summary(rec, sample, 2)
        counter = summary['counters']
        observed = [counter[k]['delta_from_reference_bytes'] for k in ('wait4_peak', 'VmRSS', 'VmHWM')]
        expected = [2048, -2**30, 1024]
        self.assertEqual(summary['reference_bytes'], REFERENCE_BYTES)
        self.assertEqual(observed, expected)
        with self.assertRaisesRegex(ValueError, 'RSS sample identity'):
            memory_summary(dict(rec, pid=902), sample, 2)
        self.assertEqual(PHASES, ('20261006', '20261007', '20261008', 'joint'))
        print(json.dumps({'fixture': 'RSS', 'expected_delta_bytes': expected, 'observed_delta_bytes': observed,
                          'changed_child_pid': 'refused'}))

    def test_branch_evidence_and_residual_taxonomy(self):
        a, b, c = SEEDS
        na = {'point': None, 'reason': 'two passing incoming sources required'}
        def target(s):
            other = b if s == a else a
            ordinary = dict(T=na)
            first = dict(Tprime=na, Sprime=na)
            second = dict(first, S=na)
            if s != c:
                ordinary[f'Q_{other}'] = {'point': 0.0}
                first[f"Q'_{other}"] = second[f"Q'_{other}"] = {'point': 0.0}
            return {'ordinary': ordinary, 'eps': {'0.01': first, '0.1': second}}

        doc = {'item11': {f'{a}-{b}': {'finite': 1}}, 'three_seed_means': {'status': 'not applicable'},
               'W1_eq_W2_plus_W4': {'pass': True}, 'step1a': {'targets': {str(s): target(s) for s in SEEDS}}}
        integ = {'prefix_check': {f'{a}->{b}': {}, f'{b}->{a}': {}}}
        ps = {'site': {'mean': {}, 'tier': None}}
        actual = branch_coverage((a, b), doc, integ, ps)
        self.assertEqual(actual['item11'][f'{a}-{b}']['status'], 'observed')
        self.assertEqual(actual['item11'][f'{a}-{c}']['status'], 'gated_out')
        self.assertEqual(actual['step1a_incoming'][f'{a}->{b}']['0.01']['status'], 'observed')
        self.assertEqual(actual['step1a_combined'][str(b)]['T']['status'], 'gated_out')
        missing = branch_coverage((a, b), dict(doc, item11={}), integ, ps)
        self.assertEqual(missing['item11'][f'{a}-{b}']['status'], 'eligible_product_missing')
        three = branch_coverage(SEEDS, dict(doc, three_seed_means={'test': {'mean': None}}), integ, ps)
        self.assertEqual((three['three_seed_mean_table']['rows'], three['three_seed_mean_table']['defined_rows']), (1, 0))
        r = residuals({f'{a}->{b}': {'max_abs_ratio_diff': 1e-10, 'max_abs_numerator_diff': 0.0},
                       f'{a}_{b}_cl176': {'max_abs_dR2_vs_B7': 1e-10}}, actual)
        self.assertEqual(r[f'{a}->{b}']['max_abs_ratio_diff'],
                         {'status': 'measured', 'unit': 'dimensionless', 'tolerance': 1e-9, 'value': 1e-10})
        self.assertEqual(r[f'{a}->{c}']['status'], 'gated_out')
        self.assertEqual(r['scorer_T6']['status'], 'unavailable_measured_residual')
        print(json.dumps({'fixture': 'coverage', 'positive_pair': 'observed', 'removed_pair': 'eligible_product_missing',
                          'ineligible_direction': 'gated_out', 'T6': 'unavailable_measured_residual'}))


if __name__ == '__main__':
    ROOT.mkdir()
    unittest.main(verbosity=2)
