"""Fabricated source-inventory and refusal-binding witnesses for the r3 overlay."""
from dataclasses import replace
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

import numpy as np

from a_control import ChildInvocation, consume_refusal, inspect_root
from build_a_release import Inventory, sha
from check_a_inputs import check
from extract_a_s0 import SEEDS, transfer
from generate_a_inputs import generate

ROOT = Path(__file__).resolve().parent / 'fixture_02'


def save(path, value, jsonl=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = '\n'.join(json.dumps(r, ensure_ascii=False) for r in value) if jsonl else json.dumps(value, ensure_ascii=False)
    path.write_bytes(raw.encode('utf-8'))
    return sha(path)


class Fixtures(unittest.TestCase):
    def setUp(self):
        self.scope = ROOT / self._testMethodName
        self.scope.mkdir()

    def test_source_inventory_before_adapter(self):
        home = self.scope / 'inputs'
        inventory = []

        def add(path, value, group, jsonl=False):
            h = save(path, value, jsonl)
            inventory.append(dict(path=str(path), sha256=h, group=group))
            return h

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
            base.mkdir()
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
        expected_groups = ['cache', 'exclusions', 'original_06', 'original_07', 'original_08', 'stage0']
        groups = sorted({r['group'] for r in inventory})
        self.assertEqual((groups, len(inventory)), (expected_groups, 18))
        plan = dict(purpose='CL436-A-fixture-source', mode='standin', inventory=inventory,
                    label_free_roots=[str(home)], protected_roots=[str(self.scope / 'excluded_zone')],
                    inputs=dict(cache=dict(dir=str(cache_dir), index_sha256=cache),
                                formal_root=str(home), stage0=['stage0/rows.jsonl', stage_pin],
                                excluded=['exclusions/rows.jsonl', excluded], ledgers=ledgers))
        binding = self.scope / 'source.json'
        pin = save(binding, plan)
        out = self.scope / 'stage'
        with self.assertRaisesRegex(ValueError, 'incomplete positive inventory'):
            Inventory(plan)
        self.assertFalse(out.exists())
        initial = transfer(binding, pin, out, fixture=True)
        self.assertEqual(transfer(binding, pin, out, fixture=True, verify=True), initial)
        adapter = self.scope / 'adapter.npz'
        staged = out / 'stage.json'
        generate(staged, initial['stage_sha256'], adapter, True)
        a = check(staged, initial['stage_sha256'], adapter, sha(adapter), True)
        counts = [a['prenative'], a['cached'], a['exceptions']]
        self.assertEqual(counts, [11, 2, 9])
        census = json.loads((out / 'census.json').read_bytes())
        self.assertEqual([r['id'] for r in census[:2]], ['é', 'e\u0301'])
        self.assertEqual(census[0]['track_ids'], ['02', '11'])

        wrong_plan = dict(plan, inventory=[dict(inventory[0], group='adapter'), *inventory[1:]])
        wrong = self.scope / 'wrong_group.json'
        wrong_pin = save(wrong, wrong_plan)
        refused = self.scope / 'refused_stage'
        with self.assertRaisesRegex(ValueError, 'duplicate evidence path or unknown group'):
            transfer(wrong, wrong_pin, refused, fixture=True)
        self.assertFalse(refused.exists())

        altered = self.scope / 'swapped_stage'
        altered.mkdir()
        for name in ('census.json', 'stage.json', 'EXTRACTION_RECEIPT.json',
                     *(f'original_{seed}.npz' for seed in SEEDS)):
            shutil.copyfile(out / name, altered / name)
        p = altered / 'original_20261006.npz'
        with np.load(p, allow_pickle=False) as z:
            arrays = {k: z[k] for k in z.files}
        np.savez(p, **dict(arrays, traj=arrays['traj'][::-1]))
        with self.assertRaisesRegex(ValueError, 'extract payload differs from original S0'):
            transfer(binding, pin, altered, fixture=True, verify=True)
        print(json.dumps({'fixture': 'source', 'expected_groups': expected_groups, 'observed_groups': groups,
                          'expected_leaves': 18, 'observed_leaves': len(inventory), 'expected_partition': [11, 2, 9],
                          'observed_partition': counts, 'source_mislabelling': 'refused', 'same_shape_swap': 'refused',
                          'final_inventory_with_only_source_groups': 'refused',
                          'receipt_sha256': initial['extraction_sha256']}), flush=True)

    def test_controller_checks_independent_child_and_registry(self):
        cfg = self.scope / 'config.json'
        save(cfg, {})
        # Drive the existing reader in a real local child. The unused Linux resource import is stubbed on Windows.
        dispatch = ('import os, sys, types; '
                    'sys.modules.setdefault("resource", types.ModuleType("resource")) if os.name == "nt" else None; '
                    'from womdr.entry import main; sys.exit(main())')

        def launch(name, phase, occupied=False):
            root = self.scope / name
            root.mkdir()
            marker = root / 'run/STATUS.json'
            if occupied:
                save(marker, {'seeds': {'20261007': {'state': 'preflight'}}})
                original = marker.read_bytes()
            before = inspect_root(root)
            history = self.scope / f'{name}.jsonl'
            mode = 'standin'
            with (self.scope / f'{name}_child.txt').open('xb') as capture:
                child = subprocess.Popen([sys.executable, '-B', '-c', dispatch, '--mode', mode, '--root', str(root),
                                          '--config', str(cfg), '--launch-history', str(history), 'seed', phase],
                                         stdin=subprocess.DEVNULL, stdout=capture, stderr=subprocess.STDOUT)
                result = child.wait()
            self.assertEqual(result, 4)
            rows = [json.loads(line) for line in history.read_bytes().splitlines()]
            self.assertIs(rows[-1]['clean_refusal'], True)
            if occupied:
                self.assertEqual(marker.read_bytes(), original)
            return ChildInvocation(root, phase, mode, child.pid, result), before, history, rows

        def consume(invocation, before, history, registry):
            recorded = []
            verdict = consume_refusal(invocation, before, history, registry, recorded.append)
            self.assertEqual(recorded, [verdict])
            return verdict

        inv, before, history, events = launch('early', '20261007')
        other_root = self.scope / 'other_root'
        other_root.mkdir()
        mutations = {'step': 'joint', 'seed': 20261008, 'mode': 'real', 'pid': inv.pid + 1}
        observed = {'matching': consume(inv, before, history, False),
                    'unknown_registry': consume(inv, before, history, None),
                    'known_prior_claim': consume(inv, before, history, True),
                    'different_run_root': consume(replace(inv, root=other_root), inspect_root(other_root),
                                                  history, False)}
        for field, value in mutations.items():
            changed = self.scope / f'different_{field}.jsonl'
            save(changed, [dict(row, **{field: value}) for row in events], jsonl=True)
            observed[f'different_{field}'] = consume(inv, before, changed, False)
        changed = self.scope / 'different_exit.jsonl'
        save(changed, [*events[:-1], dict(events[-1], exit_code=1)], jsonl=True)
        observed['different_exit'] = consume(inv, before, changed, False)
        oi, ob, oh, _ = launch('occupied', '20261006', occupied=True)
        observed['existing_later_state'] = consume(oi, ob, oh, False)

        uncertain = 'claim_or_evidence_uncertain'
        expected = {'matching': 'invocation_refused_before_claim', 'unknown_registry': uncertain,
                    'known_prior_claim': 'occupied_evaluation', 'different_exit': uncertain,
                    'existing_later_state': 'occupied_evaluation', 'different_run_root': uncertain,
                    **{f'different_{field}': uncertain for field in mutations}}
        print(json.dumps({'fixture': 'controller', 'expected': expected, 'observed': observed}, sort_keys=True),
              flush=True)
        self.assertEqual(observed, expected)


if __name__ == '__main__':
    ROOT.mkdir()
    unittest.main(verbosity=2, failfast=True)
