"""Synthetic CL788 checks. No production path is opened."""
import argparse
from pathlib import Path
import sys
import unittest

import numpy as np
import torch

from model import extract_launch
from packing_gate import access_gate
from prechecks_r2 import forward_controls, input_preflight, speed_rows
from production_ledger_r3 import write_packing
from project_r2 import read_group, one_window, T1_FIELDS
from run_stage_b_r3 import bind_release, receive, transfer
from test_stage_a import Toy, fixture_inputs
from wfledger.adapter import WayformerAdapter
from wfledger.history import build_window, save_cache
from wfledger.packing import compare_ledgers
from wfledger.storage import file_sha, json_new

ROOT = None
IDENTITY = dict(epoch=150, model='Wayformer', checkpoint_sha256='1'*64,
                config_sha256='2'*64, source_sha256='3'*64)
PINS = dict(h5_sha256='4'*64, window_manifest_sha256='5'*64,
            projection_sha256='6'*64, source_sha256='7'*64)


def file(path, obj):
    json_new(path, obj)
    return dict(path=str(path), sha256=file_sha(path))


class FakeGroup(dict):
    def __init__(self, items):
        super().__init__(items)
        self.requested = []

    def __getitem__(self, key):
        self.requested.append(key)
        return super().__getitem__(key)


class TestPrep(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)
        cls.adapter = WayformerAdapter(Toy(), IDENTITY)
        cls.cache = ROOT / 'cache'
        cls.windows = [build_window(*fixture_inputs('one', 31, 4)),
                       build_window(*fixture_inputs('two', 2, 0, 'filled'))]
        cls.cache_sha = save_cache(cls.cache, cls.windows, PINS)
        cls.autobot = file(ROOT / 'autobot.json', dict(positive_L=[26]*837+[52]*818+[53]*800))
        cls.preflight = ROOT / 'preflight'
        cls.controls = ROOT / 'controls.json'

    def test_01_bindings_and_step_release(self):
        expected = dict(seed=20261006, unitraj_root='/synthetic/tree', sha256='ab')
        raw = dict(schema='cl94-run-config-v2', fields={key: {'value':expected[key]} for key in ('seed','unitraj_root')})
        self.assertEqual(extract_launch(raw, expected)['seed'], 20261006)
        with self.assertRaisesRegex(ValueError, 'actual generation'):
            extract_launch(raw, {**expected, 'seed':20261007})
        release = dict(schema='cl788-step-release-v1', approved_by='synthetic', request_sha256='a',
                       step='cache', code_sha256='b', host=241)
        bind_release('a', release, 'b', 'cache')
        with self.assertRaises(ValueError):
            bind_release('a', {**release, 'host':142}, 'b', 'cache')
        print('P1 release: cache on 241 accepted, same request with host 142 refused')

    def test_02_projection_and_anchor(self):
        key, _, day, coverage, slots, h5, pool = fixture_inputs('window', 31, 2)
        extra = {k: np.array(0, dtype=np.float32) for k in T1_FIELDS if k not in h5}
        native = {**h5, **extra, 'scenario_id': b'synthetic', 'center_objects_id': b'ego'}
        group = FakeGroup({k: np.array(value) for k, value in native.items()})
        sliced = read_group(group)
        with self.assertRaisesRegex(ValueError, 'before lookup'):
            read_group(group, ('center_gt_trajs',))
        self.assertNotIn('center_gt_trajs', group.requested)
        row = dict(**key, scenario_id='synthetic', vehicle_day=day, coverage=coverage)
        bound = dict(recording_id=key['recording_id'], actual_anchor_timestamp_us=key['anchor_us'],
                     start_timestamp_us=key['anchor_us']-2000000)
        hist = dict(metadata=dict(sdc_id='ego', scenario_id='synthetic', ts=np.arange(21)/10))
        provenance = dict(slot_object_ids=slots, n_valid_slots=32)
        class Projection:
            def count_pool(self, *_):
                return len(pool)-1, 0

            def project(self, *_):
                return dict(rows=pool, window={**h5, **extra})
        observed = one_window(row, bound, bound, hist, provenance, sliced, Projection())
        self.assertEqual(len(observed.actions), 94)
        with self.assertRaisesRegex(ValueError, 'identity differs'):
            one_window(row, bound, {**bound, 'actual_anchor_timestamp_us':key['anchor_us']+1},
                       hist, provenance, sliced, Projection())
        print('P2 whitelist was the complete access set. Projected actions observed=94 expected=94')

    def test_03_checks_before_forward(self):
        with self.assertRaisesRegex(ValueError, 'bindings differ'):
            input_preflight(self.cache, self.cache_sha, self.preflight, self.autobot,
                            'rehearsal', {**PINS, 'h5_sha256':'8'*64})
        out = input_preflight(self.cache, self.cache_sha, self.preflight, self.autobot, 'rehearsal', PINS)
        self.assertEqual(out['coverage']['all']['R'], 124)
        self.assertEqual(out['coverage']['added']['n'], 1)
        checks = self.preflight / 'INPUT_PREFLIGHT.json'
        forward_controls(self.cache, self.cache_sha, self.adapter, checks, file_sha(checks), self.controls)
        rows = [dict(id=str(i), L=1+i%7) for i in range(104)]
        self.assertEqual(speed_rows(rows), speed_rows(rows[::-1]))
        self.assertEqual(len(speed_rows(rows)), 100)
        print('P3 counts R=124, 4 strata produce 100 ordered speed cases and tied key control')

    def test_04_paired_packing_and_resume(self):
        control = dict(path=self.controls, sha256=file_sha(self.controls))
        schema = 'a'*64
        f, c, resume = (ROOT / name for name in ('formal', 'certificate', 'resumed'))
        self.adapter.model.seen_batches.clear()
        fsha = write_packing(self.cache, self.cache_sha, self.adapter, control, f, 'formal', schema)
        form = self.adapter.model.seen_batches[:]
        self.adapter.model.seen_batches.clear()
        csha = write_packing(self.cache, self.cache_sha, self.adapter, control, c, 'certificate', schema)
        cert = self.adapter.model.seen_batches[:]
        self.assertEqual(form, [128, 28, 3])
        self.assertEqual(cert, [1]*159)
        wid = self.windows[0].identity
        prior = dict(path=str(f), header=file_sha(f/'HEADER.json'), windows={wid:file_sha(f/(wid+'.json'))})
        self.adapter.model.seen_batches.clear()
        resha = write_packing(self.cache, self.cache_sha, self.adapter, control, resume, 'formal', schema, prior)
        self.assertEqual(resha, fsha)
        self.assertEqual(self.adapter.model.seen_batches, [3])
        with self.assertRaisesRegex(ValueError, 'JSON digest differs'):
            write_packing(self.cache, self.cache_sha, self.adapter, control, ROOT/'bad_resume',
                          'formal', schema, {**prior, 'windows':{wid:'0'*64}})
        rec = compare_ledgers(f, fsha, c, csha, ROOT/'compare')
        self.assertEqual((rec['actions'], rec['top1_flips'], rec['status']), (159, 0, 'ready'))
        print('P4 effective groups', form, len(cert), 'all single; resume groups observed=[3] expected=[3]')

    def test_05_contested_coordinate_access(self):
        folder = ROOT / 'held'
        folder.mkdir()
        data = folder / 'DIFFERENCES.jsonl'
        with data.open('xb') as stream:
            stream.write(b'{}\n')
        f, c = 'a'*64, 'b'*64
        diff = file_sha(data)
        packing = file(folder/'RECEIPT.json', dict(schema='cl787-packing-v1', formal_sha256=f,
                      certificate_sha256=c, differences_sha256=diff, actions=1, status='hold', max_xy_mm=1.2))
        sha = packing['sha256']
        with self.assertRaisesRegex(ValueError, 'investigation'):
            access_gate(packing['path'], sha, f, c)
        report = file(folder/'review.json', dict(status='complete', cause_resolved=False, packing_sha256=sha))
        owner = file(folder/'owner.json', dict(owner='synthetic owner', comparison='exclude',
                     packing_sha256=sha, investigation_sha256=report['sha256']))
        decision = dict(schema='cl788-packing-disposition-v1', packing_sha256=sha, formal_sha256=f,
                        certificate_sha256=c, differences_sha256=diff, comparison='exclude',
                        reviewer='synthetic reviewer', owner='synthetic owner', rationale='fixture reason',
                        investigation=report, owner_disposition=owner)
        ruling = file(folder/'ruling.json', decision)
        self.assertEqual(access_gate(packing['path'], sha, f, c, ruling)['comparison'], 'exclude')
        with self.assertRaisesRegex(ValueError, 'identity'):
            access_gate(packing['path'], sha, f, c, file(folder/'wrong.json', {**decision, 'certificate_sha256':f}))
        owner2 = file(folder/'owner2.json', dict(owner='synthetic owner', comparison='include',
                      packing_sha256=sha, investigation_sha256=report['sha256']))
        unresolved = file(folder/'unresolved.json', {**decision, 'comparison':'include', 'owner_disposition':owner2})
        with self.assertRaisesRegex(ValueError, 'resolved cause'):
            access_gate(packing['path'], sha, f, c, unresolved)
        print('P5 unresolved coordinate >1 mm cannot be included; owner exclusion preserved')

    def test_06_transfer_manifest(self):
        import tarfile
        b = file(ROOT/'build_receipt.json', dict(status='pass', cache_sha256=self.cache_sha))
        path = ROOT/'cache.tar'
        transfer(self.cache, self.cache_sha, b, path)
        with tarfile.open(path) as archive:
            self.assertEqual(set(archive.getnames()), {'INDEX.json', *[w.identity+'.npz' for w in self.windows]})
        receipt = ROOT/'cache.receipt.json'
        received = ROOT/'received'
        receive(path, dict(path=receipt, sha256=file_sha(receipt)), received)
        self.assertEqual(file_sha(received/'INDEX.json'), self.cache_sha)
        with self.assertRaisesRegex(ValueError, 'completed historical cache'):
            transfer(self.cache, '0'*64, b, ROOT/'bad.tar')
        print('P6 transfer archive contains two cache shards and the ordered index only')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, required=True)
    options = parser.parse_args()
    ROOT = options.out
    ROOT.mkdir()
    unittest.main(argv=[sys.argv[0]], verbosity=2)
