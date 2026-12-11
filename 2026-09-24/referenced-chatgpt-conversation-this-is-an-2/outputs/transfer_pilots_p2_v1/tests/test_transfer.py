"""Oracle transfer identity, signed effects and paired summary integration."""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_inference import SyntheticFiles
from transfer_pilots_p2_v1.common import align_matrix,read_json,sha256,write_json
from transfer_pilots_p2_v1.core import action,aggregate,cluster_summary,transfer_row
from transfer_pilots_p2_v1.analysis import summarize


class TransferTests(unittest.TestCase):
    def setUp(self):
        self.meta={'K':2,'agent_tokens':['a','b','c','d']}
        self.entry={'scene_id':'scene','group':'recording','N':4,'K':2}
    def row(self,A,B,**kw):
        return transfer_row('A','B',np.asarray(A),np.asarray(B),1.0,1.0,
                            self.entry,self.meta,**kw)

    def test_identity_retention_and_upper_bound(self):
        D=np.array([[-0.2,0.1],[0.6,-0.4]])
        r=self.row(D,D)
        self.assertAlmostEqual(r['T'],.6)
        self.assertEqual(r['retention'],1)
        self.assertEqual(r['category'],'beneficial')
        self.assertEqual((r['source_out_token'],r['source_in_token']),('b','c'))
        self.assertTrue(r['exact_action_agreement'])
        rng=np.random.default_rng(55)
        for _ in range(100):
            r=self.row(rng.normal(size=(2,2)),rng.normal(size=(2,2)))
            self.assertLessEqual(r['T'],r['target_G1']+1e-5)

    def test_negative_transfer_and_zero_target_headroom_no_ratio(self):
        A=np.array([[.4,.1],[.2,0]])
        B=np.array([[-.3,.2],[.05,-.1]])
        r=self.row(A,B)
        self.assertEqual(r['category'],'harmful')
        self.assertAlmostEqual(r['T'],-.3)
        self.assertAlmostEqual(r['retention'],-1.5)
        zero=self.row(A,np.array([[-.3,0],[-.1,-.2]]))
        self.assertIsNone(zero['retention'])
        self.assertFalse(zero['target_headroom_usable'])
        self.assertIsNone(aggregate([zero])['aggregate_retention'])

    def test_source_abstention_preserves_zero_effect_and_conditional_controls(self):
        r=self.row(np.full((2,2),-0.1),np.array([[-.3,.2],[.05,-.1]]))
        self.assertFalse(r['source_active'])
        for key in ['T','uniform_swap_expected_T','T_minus_uniform',
                    'fixed_out_random_in_expected_T','fixed_in_random_out_expected_T']:
            self.assertEqual(r[key],0)
        self.assertIsNone(r['source_out_token'])
        active=self.row([[.4,.1],[.2,0]],[[-.3,.2],[.05,-.1]])
        self.assertAlmostEqual(active['fixed_out_random_in_expected_T'],-.05)
        self.assertAlmostEqual(active['fixed_in_random_out_expected_T'],-.125)

    def test_exact_ties_and_nonfinite_oracle(self):
        self.assertEqual(action(np.ones((2,2))*.1)[0],(0,0))
        self.assertIsNone(action(np.ones((2,2))*1e-6)[0])
        for a in [np.array([1.0]),np.empty((2,0)),np.array([[np.nan]])]:
            with self.assertRaises(ValueError):action(a)

    def test_token_permutation_preserves_matrix_missing_column_fails(self):
        D=np.array([[1.,2.],[3.,4.]])
        restored=align_matrix(D[::-1,::-1],['b','a'],['d','c'],self.meta)
        np.testing.assert_array_equal(restored,D)
        for cols,values in [(['c'],D[:,:1]),(['c','c'],D),(['c','unknown'],D)]:
            with self.assertRaises(ValueError):align_matrix(values,['a','b'],cols,self.meta)

    def test_cluster_draws_resample_whole_groups_and_same_draws(self):
        r1=self.row([[1.,0],[0,0]],[[.1,0],[0,0]])
        r2=dict(r1,scene_id='scene2',group='recording2',T=.3,T_minus_uniform=.3)
        rows=[r1,r2]
        draws=np.array([[0,0],[1,1],[0,1]])
        summary=cluster_summary(rows,draws,['recording','recording2'])
        expected=np.percentile([.1,.3,.2],[2.5,97.5])
        np.testing.assert_allclose(summary['descriptive_ci95']['mean_T'],expected)
        self.assertEqual(summary['valid_bootstrap_draws']['mean_T'],3)
        reverse=cluster_summary([dict(r,T=2*r['T']) for r in rows],draws,
                                ['recording','recording2'])
        np.testing.assert_allclose(reverse['descriptive_ci95']['mean_T'],expected*2)


class AnalysisIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.f=SyntheticFiles(self.temp.name)
        self.results=self.f.root/'results'
        panel=read_json(self.f.panel)
        self.entries=panel['entries']
        for model in ['A','B']:
            write_json(self.results/model/'run_manifest.json',dict(signature=f'sig-{model}'))
            for i,e in enumerate(self.entries):
                folder=self.results/model/e['scene_id'];folder.mkdir()
                D=np.full((18,2),-.01);D[2,1]=.2+i*.1
                m=self.f.metas[i]
                np.savez_compressed(folder/'gains.npz',D=D,
                    out_tokens=m['agent_tokens'][:18],in_tokens=m['agent_tokens'][18:])
                write_json(folder/'result.json',dict(status='complete',
                    scene_id=e['scene_id'],model=model,
                    panel_signature=panel['signature'],signature=f'sig-{model}',
                    pool_sha256=e['pool_sha256'],metadata_sha256=e['metadata_sha256'],
                    gains_sha256=sha256(folder/'gains.npz'),r1_subsets=36,baseline_ADE=1.0))
    def tearDown(self):self.temp.cleanup()
    def args(self):
        return SimpleNamespace(panel=self.f.panel,pools=self.f.pools,results=self.results,
            models=['A','B'],bootstrap=200,output=self.f.root/'summary')
    def run_summary(self):
        with contextlib.redirect_stdout(io.StringIO()):summarize(self.args())

    def test_complete_shared_panel_and_identity_end_to_end(self):
        self.run_summary()
        out=read_json(self.f.root/'summary'/'summary.json')
        self.assertEqual(out['scenes'],2)
        self.assertEqual(out['recording_groups'],2)
        for direction in ['A->B','B->A']:
            r=out['directions'][direction]['all']
            self.assertEqual(r['n'],2)
            self.assertEqual(r['aggregate_retention'],1.0)
        self.assertEqual(out['normalized_sensitivity_contrasts']['A-B']
            ['mean_paired_G1_over_J0_difference'],0)

    def test_no_missing_shared_scene_silently_dropped(self):
        p=self.results/'B'/self.entries[1]['scene_id']/'result.json'
        p.unlink()
        with self.assertRaises(FileNotFoundError):self.run_summary()
        self.assertFalse((self.f.root/'summary').exists())

    def test_corrupt_matrix_and_wrong_provenance_fail_before_reporting(self):
        p=self.results/'A'/self.entries[0]['scene_id']/'result.json'
        r=read_json(p);r['pool_sha256']='wrong';write_json(p,r)
        with self.assertRaisesRegex(ValueError,'provenance'):self.run_summary()
        r['pool_sha256']=self.entries[0]['pool_sha256'];write_json(p,r)
        g=p.parent/'gains.npz'
        with g.open('ab') as h:h.write(b'damaged')
        with self.assertRaisesRegex(ValueError,'Corrupt'):self.run_summary()
        self.assertFalse((self.f.root/'summary').exists())

    def test_invalid_target_errors_rejected_before_reporting(self):
        p=self.results/'A'/self.entries[0]['scene_id']/'result.json'
        original=read_json(p)
        for bad in [-1.0,float('nan'),0.01]:
            r=dict(original,baseline_ADE=bad)
            write_json(p,r)
            with self.subTest(baseline=bad):
                with self.assertRaises((ValueError,TypeError)):self.run_summary()
        self.assertFalse((self.f.root/'summary').exists())

    def test_wrong_scene_or_model_identity_rejected(self):
        p=self.results/'A'/self.entries[0]['scene_id']/'result.json'
        original=read_json(p)
        for key,bad in [('scene_id','foreign_scene'),('model','B')]:
            r=dict(original);r[key]=bad;write_json(p,r)
            with self.subTest(field=key):
                with self.assertRaisesRegex(ValueError,'identity|[Ss]cene|model'):
                    self.run_summary()
        self.assertFalse((self.f.root/'summary').exists())


if __name__=='__main__':unittest.main()
