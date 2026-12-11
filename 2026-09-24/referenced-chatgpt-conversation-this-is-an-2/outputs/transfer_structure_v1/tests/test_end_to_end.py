"""Synthetic full-format 50-scene integration; not real experiment outcomes."""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest

import numpy as np

from transfer_structure_v1.analysis import run
from transfer_structure_v1.common import digest_json, read_json, sha256, write_json
from transfer_structure_v1.inputs import P2_ADAPTER_SHA256
from test_inputs import fixture_manifest, fixture_result


def populate(root):
    pools, p1, p2 = root/'pools', root/'p1', root/'p2'
    pools.mkdir()
    entries, matrices = [], {}
    for i in range(50):
        n = 44 if i < 33 else 43
        sid = 'synthetic_%03d__0' % i
        tokens = ['t%03d' % j for j in range(n)]
        pool = np.zeros((n, 20, 9), dtype=np.float32)
        pool[:, :, 0] = np.arange(1, n+1, dtype=np.float32)[:, None]
        ego = np.zeros((20, 9), dtype=np.float32)
        path = pools/(sid+'.npz')
        np.savez_compressed(path, pool=pool, ego=ego, labels=np.zeros((30, 2)),
            matrix=np.zeros((1, 21, 8)), dist2=np.arange(1, n+1)**2,
            baseline_agents=np.concatenate([ego[None], pool[:18]]))
        meta = dict(schema=1, scene_id=sid, N=n, K=18, ego_slots=1,
            pipeline_config_NUM_AGENTS=19, pipeline_variant='local_token_aware_ego_in_NUM_AGENTS',
            agent_tokens=tokens, baseline_tokens=['ego']+tokens[:18],
            baseline_tensor_equal=True, baseline_tokens_equal=True, npz_sha256=sha256(path))
        write_json(path.with_suffix('.json'), meta)
        entries.append(dict(scene_id=sid, group='recording_%02d' % (i % 40), N=n, K=18,
            pool_sha256=sha256(path), metadata_sha256=sha256(path.with_suffix('.json'))))
        A = np.linspace(-.02, .03, 18*(n-18)).reshape(18, n-18)
        matrices[sid] = (A, .4*A+.003, -.3*A+.0005)
    unsigned = dict(protocol='oracle_transfer_r1_v1', schema=1, size=50, seed=20260930,
        decision_epsilon_m=1e-5, total_r1_swaps=23094, entries=entries)
    panel = dict(unsigned, signature=digest_json(unsigned))
    panel_path = root/'panel'/'panel.json'
    write_json(panel_path, panel)
    for path, model, kind, base in [(p1, 'skillformer_v3', 0, .3),
            (p1, 'skillformer_v2', 1, .5), (p2, 'skillformer_v3', 0, .3),
            (p2, 'direct_wayformer', 2, .8)]:
        manifest = fixture_manifest(model, panel)
        if path == p2:
            manifest['harness_sha256']['adapters.py'] = P2_ADAPTER_SHA256
            if model == 'skillformer_v3':
                manifest['adapter']['config'].update(k_components=6, NUM_HEADS=8)
            manifest['signature'] = digest_json({k: v for k, v in manifest.items()
                if k not in ('signature', 'adapter')})
        write_json(path/model/'run_manifest.json', manifest)
        for entry in entries:
            fixture_result(path, model, entry, panel, matrices[entry['scene_id']][kind], base, manifest)
    return SimpleNamespace(panel=str(panel_path), pools=str(pools),
        p1_results=str(p1), p2_results=str(p2), output=str(root/'results'))


class FullPipelineTests(unittest.TestCase):
    def test_complete_pipeline_freezes_common_source_and_preserves_inputs(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            args = populate(root)
            before = {str(p): sha256(p) for p in root.rglob('*') if p.is_file()}
            torch_before = 'torch' in sys.modules
            with contextlib.redirect_stdout(io.StringIO()):
                run(args)
            summary = read_json(root/'results'/'summary.json')
            self.assertEqual(summary['status'], 'complete')
            self.assertEqual(summary['scenes'], 50)
            self.assertEqual(summary['recording_groups'], 40)
            self.assertEqual(summary['protocol']['source_top_percent'], 5)
            self.assertFalse(summary['protocol']['new_model_inference'])
            self.assertEqual(summary['source_audit']['max_source_gain_difference_m'], 0)
            self.assertEqual(summary['source_audit']['config_snapshot_audit']['status'],
                'verified_P2_logging_extension')
            self.assertAlmostEqual(summary['directions']['skillformer_v3->skillformer_v2']['measures']['spearman']['mean'], 1)
            self.assertAlmostEqual(summary['directions']['skillformer_v3->direct_wayformer']['measures']['spearman']['mean'], -1)
            self.assertAlmostEqual(summary['paired_target_contrast']['measures']['spearman']['mean'], 2)
            self.assertGreater(summary['directions']['skillformer_v3->skillformer_v2']['measures']['top5_gain_m']['mean'], 0)
            self.assertLess(summary['directions']['skillformer_v3->direct_wayformer']['measures']['top5_gain_m']['mean'], 0)
            self.assertEqual(torch_before, 'torch' in sys.modules)
            for path, fingerprint in before.items():
                self.assertEqual(sha256(path), fingerprint, 'Input file modified')
            with self.assertRaisesRegex(ValueError, 'overwrite'):
                run(args)

    def test_missing_scene_refuses_partial_population_and_output(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            args = populate(root)
            missing = root/'p2'/'direct_wayformer'/'synthetic_049__0'/'result.json'
            missing.unlink()
            with self.assertRaises(FileNotFoundError):
                run(args)
            self.assertFalse((root/'results').exists())


if __name__ == '__main__':
    unittest.main()
