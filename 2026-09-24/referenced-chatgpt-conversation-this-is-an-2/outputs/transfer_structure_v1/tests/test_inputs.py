"""Actual schema fixtures exercise checksum, alignment and refusal paths."""
import copy
from pathlib import Path
import tempfile
import unittest

import numpy as np

from transfer_structure_v1.common import align_matrix, digest_json, sha256, write_json
from transfer_structure_v1.inputs import (compare_source_data, compare_source_manifests,
    load_manifest, load_result, P1_ADAPTER_SHA256, P2_ADAPTER_SHA256)


def fixture_manifest(model_id, panel):
    direct = model_id == 'direct_wayformer'
    kind = 'direct_wayformer' if direct else 'skillformer'
    spec = dict(id=model_id, kind=kind)
    if direct:
        spec.update(contract_verified=True, expected_tensor_agents=19,
            output_contract='top_score_singleton_xy', predict_kwargs={'num_query': 1},
            trajectory_path=[], xy_channels=5)
    signed = dict(protocol=panel['protocol'], model=spec, panel_signature=panel['signature'],
        seed=panel['seed'], decision_epsilon_m=panel['decision_epsilon_m'],
        checkpoint_sha256=('d' if direct else 'c')*64, vae_sha256='v'*64 if not direct else None,
        z_stats_sha256=None, code_sha256={'Wayformer/wayformer.py': 'a'*64},
        harness_sha256={'inference.py': 'b'*64, 'adapters.py': P1_ADAPTER_SHA256})
    adapter = dict(kind=kind, config={'NUM_AGENTS': 19, 'DIM_T': 20, 'pred_horizon': 30},
        native_flags={'uses_module_config_history': True,
            'checkpoint_USE_HISTORY': False, 'active_global_USE_HISTORY': False,
            'utils_source': '/synthetic/Wayformer/utils.py'},
        prediction_protocol='top_score_single_ego_local_xy_ADE' if direct else 'single_ego_local_xy_ADE')
    if direct:
        adapter.update(expected_tensor_agents=19, predict_kwargs={'num_query': 1})
    else:
        adapter['modes'] = 1
    return dict(signed, signature=digest_json(signed), adapter=adapter)


def fixture_result(root, model_id, entry, panel, D, base, manifest):
    folder = Path(root)/model_id/entry['scene_id']
    folder.mkdir(parents=True, exist_ok=True)
    tokens = ['t%03d' % i for i in range(entry['N'])]
    with (folder/'gains.npz').open('wb') as f:
        np.savez_compressed(f, D=D, out_tokens=tokens[:18], in_tokens=tokens[18:])
    idx = list(map(int, np.unravel_index(int(D.argmax()), D.shape))) if D.max() > 1e-5 else None
    out, incoming = 0, 0
    j = base-float(D[out, incoming])
    result = dict(status='complete', scene_id=entry['scene_id'], model=model_id,
        signature=manifest['signature'], panel_signature=panel['signature'],
        pool_sha256=entry['pool_sha256'], metadata_sha256=entry['metadata_sha256'],
        baseline_ADE=base, current_baseline_ADE=base, G1=max(0., float(D.max())),
        chosen_action=idx, r1_subsets=D.size, gains_sha256=sha256(folder/'gains.npz'),
        mode_rule='single_or_highest_model_score', result_source='synthetic_test_fixture',
        numerical_audit=dict(max_abs_delta=0., epsilon_m=1e-5,
            baseline_repeat_J=[base]*3, intervention_repeats=[dict(out_index=out,
                in_column=incoming, J=[j, j], stored_J=j, max_abs_delta=0.)]))
    write_json(folder/'result.json', result)
    return folder, result, dict(K=18, agent_tokens=tokens)


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.panel = dict(protocol='oracle_transfer_r1_v1', signature='p'*64,
            seed=20260930, decision_epsilon_m=1e-5)
        self.manifest = fixture_manifest('skillformer_v3', self.panel)
        self.mpath = self.root/'skillformer_v3'/'run_manifest.json'
        write_json(self.mpath, self.manifest)

    def test_adapter_attached_after_signature_is_compatible(self):
        loaded, record = load_manifest(self.root, 'skillformer_v3', self.panel)
        self.assertEqual(loaded, self.manifest)
        self.assertEqual(record['file_sha256'], sha256(self.mpath))

    def test_signed_provenance_tampering_stops(self):
        altered = copy.deepcopy(self.manifest)
        altered['checkpoint_sha256'] = 'f'*64
        write_json(self.mpath, altered)
        with self.assertRaisesRegex(ValueError, 'signature mismatch'):
            load_manifest(self.root, 'skillformer_v3', self.panel)

    def test_direct_minade_or_unverified_contract_stops(self):
        m = fixture_manifest('direct_wayformer', self.panel)
        m['model']['predict_kwargs'] = {'num_query': 6}
        m['signature'] = digest_json({k: v for k, v in m.items() if k not in ('signature', 'adapter')})
        write_json(self.root/'direct_wayformer'/'run_manifest.json', m)
        with self.assertRaisesRegex(ValueError, 'Top-1 contract'):
            load_manifest(self.root, 'direct_wayformer', self.panel)

    def test_different_harness_allowed_different_native_code_stops(self):
        other = copy.deepcopy(self.manifest)
        other['harness_sha256'] = {'inference.py': 'e'*64}
        other['code_sha256'] = {'Wayformer\\wayformer.py': 'a'*64}
        compare_source_manifests(self.manifest, other)
        other['code_sha256']['Wayformer\\wayformer.py'] = 'x'*64
        with self.assertRaisesRegex(ValueError, 'native code'):
            compare_source_manifests(self.manifest, other)

    def test_different_vae_or_flags_stops(self):
        other = copy.deepcopy(self.manifest)
        other['vae_sha256'] = 'f'*64
        with self.assertRaisesRegex(ValueError, 'vae_sha256'):
            compare_source_manifests(self.manifest, other)
        other = copy.deepcopy(self.manifest)
        other['adapter']['native_flags']['active_global_USE_HISTORY'] = True
        with self.assertRaisesRegex(ValueError, 'history flags'):
            compare_source_manifests(self.manifest, other)

    def test_known_p2_added_snapshot_fields_are_audited_not_runtime_changes(self):
        other = copy.deepcopy(self.manifest)
        other['harness_sha256']['adapters.py'] = P2_ADAPTER_SHA256
        other['adapter']['config'].update(k_components=6, NUM_HEADS=8, HIDDEN_SIZE=256,
            FUTURE_TIME_HORIZON=3., NUM_FUTURE_POSES=30)
        audit = compare_source_manifests(self.manifest, other)
        self.assertEqual(audit['status'], 'verified_P2_logging_extension')
        self.assertEqual(len(audit['snapshot_differences']), 5)
        self.assertTrue(all(not d['P1_present'] and d['P2_present'] for d in audit['snapshot_differences']))

    def test_changed_shared_value_still_stops_with_specific_diff(self):
        other = copy.deepcopy(self.manifest)
        other['harness_sha256']['adapters.py'] = P2_ADAPTER_SHA256
        other['adapter']['config']['DIM_T'] = 21
        other['adapter']['config']['k_components'] = 6
        with self.assertRaisesRegex(ValueError, 'DIM_T.*P1_present'):
            compare_source_manifests(self.manifest, other)

    def test_unknown_p2_snapshot_addition_is_not_silently_intersected(self):
        other = copy.deepcopy(self.manifest)
        other['harness_sha256']['adapters.py'] = P2_ADAPTER_SHA256
        other['adapter']['config']['UNKNOWN_INFERENCE_FLAG'] = True
        with self.assertRaisesRegex(ValueError, 'UNKNOWN_INFERENCE_FLAG'):
            compare_source_manifests(self.manifest, other)

    def test_added_snapshot_field_requires_audited_recorder_hash_pair(self):
        other = copy.deepcopy(self.manifest)
        other['harness_sha256']['adapters.py'] = 'f'*64
        other['adapter']['config']['k_components'] = 6
        with self.assertRaisesRegex(ValueError, 'known_recorder_pair.*false'):
            compare_source_manifests(self.manifest, other)

    def test_added_field_present_on_both_sides_cannot_change_value(self):
        first = copy.deepcopy(self.manifest)
        first['adapter']['config']['NUM_HEADS'] = 8
        other = copy.deepcopy(first)
        other['harness_sha256']['adapters.py'] = P2_ADAPTER_SHA256
        other['adapter']['config']['NUM_HEADS'] = 16
        with self.assertRaisesRegex(ValueError, 'NUM_HEADS'):
            compare_source_manifests(first, other)

    def test_missing_p2_field_cannot_be_treated_as_logging_extension(self):
        other = copy.deepcopy(self.manifest)
        other['harness_sha256']['adapters.py'] = P2_ADAPTER_SHA256
        del other['adapter']['config']['DIM_T']
        with self.assertRaisesRegex(ValueError, 'DIM_T'):
            compare_source_manifests(self.manifest, other)

    def test_common_source_bounded_difference_and_same_top_set(self):
        A = np.arange(40, dtype=float).reshape(2, 20)/100
        result = compare_source_data(A, A+1e-7, .5, .5+1e-7, 1e-5)
        self.assertFalse(result['exact_gain_equality'])
        self.assertTrue(result['top5_membership_equal'])
        B = A.copy()
        B.flat[-3], B.flat[-2] = B.flat[-2], B.flat[-3]
        with self.assertRaises(ValueError):
            compare_source_data(A, B, .5, .5, 1e-5)

    def test_tiny_source_change_altering_top_membership_stops(self):
        A = np.zeros((2, 20))
        A.flat[0] = 1e-6
        A.flat[1] = 5e-7
        B = A.copy()
        B.flat[2] = 7e-7
        with self.assertRaisesRegex(ValueError, 'Top-5% membership'):
            compare_source_data(A, B, .5, .5, 1e-5)


class GainValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.panel = dict(protocol='oracle_transfer_r1_v1', signature='p'*64,
            seed=20260930, decision_epsilon_m=1e-5)
        self.entry = dict(scene_id='scene__0', N=21, K=18,
            pool_sha256='a'*64, metadata_sha256='b'*64)
        self.manifest = fixture_manifest('skillformer_v3', self.panel)
        self.D = np.linspace(-.03, .06, 54).reshape(18, 3)
        self.folder, self.result, self.meta = fixture_result(self.root, 'skillformer_v3',
            self.entry, self.panel, self.D, .3, self.manifest)

    def load(self):
        return load_result(self.root, 'skillformer_v3', self.entry, self.meta, self.panel, self.manifest)

    def replace_result(self):
        write_json(self.folder/'result.json', self.result)

    def test_token_permutation_preserves_canonical_gain_and_audits(self):
        tokens = self.meta['agent_tokens']
        rows, columns = np.arange(18)[::-1], np.arange(3)[::-1]
        with (self.folder/'gains.npz').open('wb') as f:
            np.savez_compressed(f, D=self.D[np.ix_(rows, columns)],
                out_tokens=np.asarray(tokens[:18])[rows], in_tokens=np.asarray(tokens[18:])[columns])
        self.result['gains_sha256'] = sha256(self.folder/'gains.npz')
        self.replace_result()
        np.testing.assert_array_equal(self.load()[0], self.D)

    def test_corrupt_npz_stops(self):
        with (self.folder/'gains.npz').open('ab') as f:
            f.write(b'corruption')
        with self.assertRaisesRegex(ValueError, 'checksum'):
            self.load()

    def test_partial_matrix_or_wrong_full_count_stops(self):
        self.result['r1_subsets'] -= 1
        self.replace_result()
        with self.assertRaisesRegex(ValueError, 'enumeration'):
            self.load()

    def test_failed_numerical_audit_stops(self):
        self.result['numerical_audit']['max_abs_delta'] = 2e-5
        self.replace_result()
        with self.assertRaisesRegex(ValueError, 'audit'):
            self.load()

    def test_implied_negative_trajectory_error_stops(self):
        bad = self.D.copy()
        bad[-1, -1] = .5
        self.folder, self.result, self.meta = fixture_result(self.root, 'skillformer_v3',
            self.entry, self.panel, bad, .3, self.manifest)
        with self.assertRaisesRegex(ValueError, 'negative trajectory ADE'):
            self.load()

    def test_wrong_pool_or_scene_identity_stops(self):
        self.result['pool_sha256'] = 'f'*64
        self.replace_result()
        with self.assertRaisesRegex(ValueError, 'pool_sha256'):
            self.load()

    def test_constant_or_negative_headroom_keeps_noop_metadata(self):
        negative = np.full((18, 3), -.01)
        self.folder, self.result, self.meta = fixture_result(self.root, 'skillformer_v3',
            self.entry, self.panel, negative, .3, self.manifest)
        np.testing.assert_array_equal(self.load()[0], negative)

    def test_duplicate_or_missing_track_tokens_stops(self):
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            align_matrix(self.D, ['t000']*18, self.meta['agent_tokens'][18:], self.meta)
        with self.assertRaisesRegex(ValueError, 'omits eligible'):
            align_matrix(self.D[:, :2], self.meta['agent_tokens'][:18],
                         self.meta['agent_tokens'][18:20], self.meta)


if __name__ == '__main__':
    unittest.main()
