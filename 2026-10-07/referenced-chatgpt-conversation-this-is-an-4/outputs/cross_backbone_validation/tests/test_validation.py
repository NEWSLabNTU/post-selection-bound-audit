import importlib.util
import json
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).absolute().parents[1]))
from cross_backbone.features import axes, shared120, build184, recover_future16, select
from cross_backbone import legacy_core
from cross_backbone.common import save_npz, write, verify_commit, commit
from cross_backbone.report import metrics, bootstrap_scene_means
from cross_backbone.relevance import token_gains, oracle_tokens, overlap


def fixture(n=24):
    pool = np.zeros((n,20,9),np.float32)
    pool[:,:,0] = np.arange(n)[:,None]+1+np.arange(20)[None,:]/10
    pool[:,:,1] = 2
    pool[:,:,3] = 1
    pool[:,:,6] = 1
    pool[:,:,8] = np.arange(20)[None,:]/10
    present = np.column_stack([pool[:,-1,:2],np.zeros(n),np.ones(n),np.zeros(n),np.ones(n),np.ones(n)]).astype(np.float32)
    return dict(pool=pool,ego=np.zeros((20,9),np.float32),present=present,
                ego_present=np.asarray([0,0,np.pi/2,0,2],np.float32))


class ValidationTests(unittest.TestCase):
    def test_K18_reproduces_legacy_features_and_K19_remaps(self):
        inp = fixture()
        np.testing.assert_array_equal(shared120(inp,18),legacy_core.shared_features(inp['pool'],inp['ego'],inp['present']))
        f = legacy_core.future_features(inp,legacy_core.cv_predictions(inp))
        inp['shared'] = shared120(inp,18)
        x = build184(inp,f,18)
        np.testing.assert_array_equal(x,legacy_core.selection_features(inp,legacy_core.cv_predictions(inp)))
        np.testing.assert_array_equal(recover_future16(x,24),f)
        self.assertEqual(build184(inp,f,19).shape,(19*5,184))

    def test_action_decoding_and_zero_noop(self):
        for k in (18,19):
            n=25
            out, inc=axes(n,k)
            for index in (0,len(out)-1,k-1):
                scores=np.zeros(len(out));scores[index]=1
                j,subset=select(scores,n,k)
                self.assertEqual(j,index)
                self.assertEqual(set(subset),set(range(k))-{int(out[index])}|{int(inc[index])})
            self.assertEqual(select(np.zeros(len(out)),n,k),(None,tuple(range(k))))
        self.assertEqual(select(np.array([]),19,19),(None,tuple(range(19))))

    def test_future_GT_cannot_change_features(self):
        inp=fixture(); f=legacy_core.future_features(inp,legacy_core.cv_predictions(inp))
        original=build184(inp,f,18)
        inp['labels']=np.full((30,3),np.nan);inp['targets']='poison'
        np.testing.assert_array_equal(original,build184(inp,f,18))

    def test_native_pool_difference_does_not_block_main_alignment(self):
        from cross_backbone.panel import alignment
        parent=Path(__file__).absolute().parent/'tmp';parent.mkdir(exist_ok=True)
        sf=fixture(24);wf=fixture(25)
        def record(inp,k):
            return dict(arrays=dict(pool=inp['pool'],ego=inp['ego'],matrix=np.zeros((2,20,32)),
                                   labels=np.zeros((30,3)),baseline_agents=np.concatenate([inp['ego'][None],inp['pool'][:k]])),
                        metadata=dict(agent_tokens=['t'+str(j) for j in range(len(inp['pool']))]))
        with tempfile.TemporaryDirectory(dir=parent) as tmp:
            cfg=dict(run_root=tmp,wf_pools_root=tmp,tolerances=dict(input=1e-5))
            cohort=dict(contract='fixture',entries=[dict(scene_id='s',scenario_token='s')])
            with patch('cross_backbone.panel.panel',return_value=cohort),patch('cross_backbone.panel.scene',side_effect=lambda c,e,m:record(sf,18) if m=='SF' else record(wf,19)):
                audit=alignment(cfg)
            self.assertTrue(audit['passed'])
            self.assertFalse(audit['strict_pool_equal'])
            self.assertEqual(audit['scenes'][0]['status'],'passed_with_native_pool_differences')

    def test_native_future_lookup_is_token_keyed_and_original_CV(self):
        from cross_backbone.frontend import native_descriptors
        inp=fixture(25);inp['present'][-6:,6]=0;inp['pool'][-6:,:,6]=0;inp['pool'][-6:,:,5]=1
        inp['skill_eligible']=inp['present'][:,6]==1
        sf_tokens=['s'+str(j) for j in range(24)]
        wf_tokens=list(reversed(sf_tokens[:19]))+['ped'+str(j) for j in range(6)]
        desc=np.arange(24*16,dtype=np.float32).reshape(24,16)
        actual,extras=native_descriptors(sf_tokens,desc,wf_tokens,inp)
        np.testing.assert_array_equal(actual[:19],desc[np.arange(18,-1,-1)])
        expected=legacy_core.future_features(inp,legacy_core.cv_predictions(inp))
        np.testing.assert_array_equal(actual[-6:],expected[-6:])
        self.assertEqual(len(extras),6)
        self.assertEqual(build184(inp,actual,19).shape,(114,184))
        inp['skill_eligible'][-1]=True
        with self.assertRaises(ValueError):native_descriptors(sf_tokens,desc,wf_tokens,inp)

    def test_metrics_noop_E_and_scene_denominator(self):
        rows=[dict(U=.2,E=.3,J0=1,G1=.4,swapped=True),dict(U=0,E=0,J0=1,G1=.4,swapped=False),
              dict(U=-.1,E=-.05,J0=1,G1=.4,swapped=True)]
        m=metrics(rows)
        self.assertAlmostEqual(m['beneficial_scene_pct'],100/3)
        self.assertEqual(m['beneficial_among_swaps_pct'],50)
        self.assertAlmostEqual(m['selected_ADE'],1-1/30)
        ci=bootstrap_scene_means(np.ones((3,100))*.02,draws=50)
        np.testing.assert_allclose(ci,[.02,.02])

    def test_token_alignment_uses_id_not_matrix_position(self):
        g=dict(out_tokens=np.asarray(['o1','o2']),in_tokens=np.asarray(['i2','i1']),D=np.asarray([[1,2],[3,4]]))
        a=token_gains(g)
        self.assertEqual(a[('o1','i1')],2)
        self.assertEqual(oracle_tokens(a,1e-5),({'o2'},{'i1'}))
        self.assertIsNone(overlap(set(),set())['jaccard'])

    def test_cache_tampering_fails(self):
        parent=Path(__file__).absolute().parent/'tmp'
        parent.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=parent) as tmp:
            p=Path(tmp)/'x.npz';meta=p.with_suffix('.json')
            save_npz(p,X=np.ones(3));commit(meta,'contract',[p]);verify_commit(meta,'contract')
            save_npz(p,X=np.zeros(3))
            with self.assertRaises(ValueError):verify_commit(meta,'contract')

    def test_network_architecture_and_loss_match_original(self):
        import torch
        from cross_backbone.train import ranker,scene_loss
        torch.manual_seed(2); model=ranker()
        self.assertEqual(sum(p.numel() for p in model.parameters()),14321)
        x=torch.randn(6,184);y=torch.tensor([-.03,-.001,0.,.002,.03,.1])
        rng=np.random.default_rng(2);score=model(x);ia=rng.integers(0,6,size=512);ib=rng.integers(0,6,size=512)
        d=y[ia]-y[ib];keep=d.abs()>1e-5;valid=y.abs()>1e-5
        bce=torch.nn.functional.binary_cross_entropy_with_logits(score[valid],(y[valid]>0).float())
        noop=torch.nn.functional.softplus(-torch.sign(y[valid])*score[valid]).mean()
        rank=torch.nn.functional.softplus(-torch.sign(d[keep])*(score[ia[keep]]-score[ib[keep]])).mean()
        actual=scene_loss(model,x,y,np.random.default_rng(2))
        torch.testing.assert_close(actual,bce+noop+rank)
        actual.backward();self.assertTrue(all(torch.isfinite(p.grad).all() for p in model.parameters()))
        self.assertEqual(float(scene_loss(model,x,torch.zeros(6),np.random.default_rng(2)).detach()),0)


if __name__=='__main__':
    unittest.main()
