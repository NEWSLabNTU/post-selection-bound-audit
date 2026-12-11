"""Cache/forward protocol tests using deterministic fake frozen predictors."""
import contextlib
import io
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from confirmation_experiment_v1._engine.common import digest_json, read_json, sha256, write_json
from confirmation_experiment_v1._engine.inference import (audit_repeats, canonical_subset, infer,
                                        legacy_scene)


class SyntheticFiles:
    def __init__(self, root, count=2):
        self.root = Path(root)
        self.pools = self.root / 'pools'
        self.pools.mkdir()
        self.project = self.root / 'project'
        for folder in ['Wayformer', 'diagnostics']:
            (self.project / folder).mkdir(parents=True)
            (self.project / folder / 'model.py').write_text('# audited code\n')
        self.checkpoint = self.root / 'model.ckpt'
        self.checkpoint.write_bytes(b'fake weights')
        self.vae = self.root / 'vae.pth'
        self.vae.write_bytes(b'fake VAE')
        self.stats = self.root / 'stats.pt'
        self.stats.write_bytes(b'fake statistics')
        entries = []
        self.metas = []
        for i in range(count):
            sid = f'{i:016x}__0'
            n, k = 20, 18
            pool = np.zeros((n, 20, 9), dtype=np.float32)
            pool[:, :, 0] = np.arange(n)[:, None] + 1
            ego = np.zeros((20, 9), dtype=np.float32)
            p = self.pools / (sid + '.npz')
            np.savez_compressed(p, pool=pool, ego=ego,
                matrix=np.zeros((1, 20, 5), dtype=np.float32),
                labels=np.zeros((30, 2), dtype=np.float32),
                baseline_agents=np.concatenate([ego[None], pool[:k]]),
                dist2=np.arange(n, dtype=float))
            tokens = [f'token-{i}-{j}' for j in range(n)]
            m = dict(schema=1, scene_id=sid, scenario_token=f'{i:016x}',
                     iteration=0, timestamp_us=1000000+i, N=n, K=k,
                     ego_slots=1, pipeline_config_NUM_AGENTS=19,
                     pipeline_variant='local_token_aware_ego_in_NUM_AGENTS',
                     agent_tokens=tokens, baseline_tokens=['ego']+tokens[:k],
                     baseline_tensor_equal=True, baseline_tokens_equal=True,
                     npz_sha256=sha256(p))
            write_json(p.with_suffix('.json'),m)
            self.metas.append(m)
            entries.append(dict(scene_id=sid, group=f'recording-{i}', N=n,K=k,
                pool_sha256=sha256(p), metadata_sha256=sha256(p.with_suffix('.json'))))
        panel = dict(protocol='oracle_transfer_r1_v1',seed=42,
                     decision_epsilon_m=1e-5, entries=entries)
        panel['signature']=digest_json(panel)
        self.panel=self.root/'panel.json';write_json(self.panel,panel)
        self.spec=dict(id='A', enabled=True, kind='skillformer',
                       project_root=str(self.project),checkpoint=str(self.checkpoint),
                       vae_weights=str(self.vae),z_stats=str(self.stats))
        self.config=self.root/'models.json';write_json(self.config,dict(models=[self.spec]))

    def args(self, model='A', output='results'):
        return SimpleNamespace(panel=self.panel,pools=self.pools,config=self.config,
                               model=model,device='cpu',output=self.root/output)


class FakeAdapter:
    identity_info={'kind':'deterministic_fake'}
    def __init__(self):self.calls=0
    def bind(self, arrays, meta):
        def score(subset):
            self.calls+=1
            if tuple(subset)==tuple(range(18)):return {'J':1.0}
            outside=[i for i in subset if i>=18]
            removed=list(set(range(18))-set(subset))
            return {'J': 1.0-(removed[0]+1)*0.01+(outside[0]-18)*0.002}
        return score


class InferenceTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.files=SyntheticFiles(self.temp.name)
        self.fake=FakeAdapter()
        self.torch=SimpleNamespace(__version__='fake-test',cuda=SimpleNamespace())
    def tearDown(self):self.temp.cleanup()
    def execute(self,args=None):
        with patch.dict(sys.modules,{'torch':self.torch}), \
             patch('confirmation_experiment_v1._engine.adapters.create_adapter',return_value=self.fake), \
             contextlib.redirect_stdout(io.StringIO()):
            infer(args or self.files.args())

    def test_full_domain_and_resume_preserves_completed_outputs(self):
        self.execute()
        out=self.files.root/'results'/'A'
        before={str(p.relative_to(out)):p.read_bytes() for p in out.rglob('*') if p.is_file()}
        self.assertEqual(self.fake.calls,2*(1+36+3+4))
        for m in self.files.metas:
            row=read_json(out/m['scene_id']/'result.json')
            self.assertEqual(row['r1_subsets'],36)
            self.assertAlmostEqual(row['G1'],0.18)
        calls=self.fake.calls
        self.execute()
        after={str(p.relative_to(out)):p.read_bytes() for p in out.rglob('*') if p.is_file()}
        self.assertEqual(before,after)
        self.assertEqual(calls,self.fake.calls)

    def test_corrupt_cache_and_checkpoint_provenance_rejected(self):
        self.execute()
        f=self.files.root/'results'/'A'/self.files.metas[0]['scene_id']/'gains.npz'
        with f.open('ab') as h:h.write(b'corrupt')
        with self.assertRaisesRegex(ValueError,'damaged'):self.execute()
        self.files.checkpoint.write_bytes(b'changed weight')
        with self.assertRaisesRegex(ValueError,'Resume'):self.execute()

    def test_resume_incomplete_status_rejected(self):
        self.execute()
        p=self.files.root/'results'/'A'/self.files.metas[0]['scene_id']/'result.json'
        r=read_json(p);r['status']='interrupted';write_json(p,r)
        with self.assertRaisesRegex(ValueError,'[Cc]omplete|status|provenance'):self.execute()

    def test_resume_wrong_metadata_or_cardinality_rejected(self):
        self.execute()
        p=self.files.root/'results'/'A'/self.files.metas[0]['scene_id']/'result.json'
        r=read_json(p);r['metadata_sha256']='wrong';r['r1_subsets']=35;write_json(p,r)
        with self.assertRaisesRegex(ValueError,'metadata|enumeration|cardinality'):self.execute()

    def test_subset_is_canonical_and_audit_detects_instability(self):
        self.assertEqual(canonical_subset(18,3,1),tuple(list(range(3))+list(range(4,18))+[19]))
        with self.assertRaisesRegex(ValueError,'discrepancy'):
            audit_repeats(lambda subset:{'J':1.0},np.ones((18,2))*0.1,1.0,18,1e-5)

    def test_replay_nonfinite_or_negative_scores_rejected(self):
        for bad in [float('nan'),float('inf'),-0.01]:
            with self.subTest(score=bad):
                with self.assertRaises(ValueError):
                    audit_repeats(lambda subset:{'J':bad},np.zeros((18,2)),1.0,18,1e-5)
        def only_interventions_invalid(subset):
            return {'J':1.0 if subset==tuple(range(18)) else float('nan')}
        with self.assertRaises(ValueError):
            audit_repeats(only_interventions_invalid,np.zeros((18,2)),1.0,18,1e-5)

    def legacy(self):
        f=self.files;root=f.root/'legacy';root.mkdir()
        code={f'{folder}/model.py':sha256(f.project/folder/'model.py')
              for folder in ['Wayformer','diagnostics']}
        man=dict(checkpoint_sha256=sha256(f.checkpoint),vae_sha256=sha256(f.vae),
                 z_stats_sha256=sha256(f.stats),code_sha256=code)
        man['signature']=hashlib.sha256(json.dumps(man,sort_keys=True).encode()).hexdigest()
        write_json(root/'run_manifest.json',man)
        e=read_json(f.panel)['entries'][0];folder=root/e['scene_id'];folder.mkdir()
        m=f.metas[0];D=np.arange(36).reshape(18,2)*0.001
        np.savez_compressed(folder/'gains.npz',D=D,out_tokens=m['agent_tokens'][:18],
                            in_tokens=m['agent_tokens'][18:])
        write_json(folder/'result.json',dict(status='complete',run_signature=man['signature'],
            pool_sha256=e['pool_sha256'],gains_sha256=sha256(folder/'gains.npz'),
            r1_subsets=D.size,baseline={'J':1.0}))
        return root,e,m,man,code,D

    def write_legacy_manifest(self,path,manifest):
        unsigned={k:v for k,v in manifest.items() if k!='signature'}
        manifest=dict(unsigned,signature=hashlib.sha256(json.dumps(unsigned,sort_keys=True).encode()).hexdigest())
        write_json(path,manifest)

    def test_legacy_reuse_requires_checkpoint_vae_stats_and_code_hashes(self):
        root,e,m,man,code,D=self.legacy()
        got,base,_=legacy_scene(root,e,m,self.files.spec,code)
        np.testing.assert_array_equal(got,D);self.assertEqual(base,1.0)
        for key in ['checkpoint_sha256','vae_sha256','z_stats_sha256']:
            wrong=dict(man);wrong[key]='wrong';self.write_legacy_manifest(root/'run_manifest.json',wrong)
            with self.assertRaises(ValueError):legacy_scene(root,e,m,self.files.spec,code)
        write_json(root/'run_manifest.json',man)
        with self.assertRaisesRegex(ValueError,'source changed'):
            legacy_scene(root,e,m,self.files.spec,{k:'changed' for k in code})

    def test_legacy_missing_code_proof_rejected(self):
        root,e,m,man,code,_=self.legacy()
        man['code_sha256']={};self.write_legacy_manifest(root/'run_manifest.json',man)
        with self.assertRaisesRegex(ValueError,'code|source|provenance'):
            legacy_scene(root,e,m,self.files.spec,code)


if __name__=='__main__':unittest.main()
