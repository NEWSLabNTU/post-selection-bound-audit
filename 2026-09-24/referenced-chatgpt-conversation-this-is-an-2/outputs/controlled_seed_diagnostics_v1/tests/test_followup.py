import copy
import tempfile
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import numpy as np
from controlled_seed_diagnostics_v1 import __main__ as cli


class TrainingBindingTests(unittest.TestCase):
    def fixture(self, root):
        (root/'smoke').mkdir()
        (root/'source').mkdir()
        for name in ('code.py','vae','z'):
            (root/'source'/name).write_text(name)
        source = root/'source'
        native=dict(project=str(source),code_sha256={'code.py':cli.sha256(source/'code.py')},
                    vae=str(source/'vae'),vae_sha256=cli.sha256(source/'vae'),
                    z_stats=str(source/'z'),z_stats_sha256=cli.sha256(source/'z'))
        c=cli.signed(dict(protocol='controlled_predictor_seed_mini_v1',seeds=[20261003,20261004],
                          workspace=str(root.resolve()),native=native,harness_sha256={}))
        cli.write_json(root/'training_contract.json',c)
        gate=cli.signed(dict(passed=True,contract_signature=c['signature'],runtime={'test':'runtime'},
                            initial_predictor_sha256_by_seed={'20261003':'init-a','20261004':'init-b'}))
        cli.write_json(root/'smoke/gate.json',gate)
        specs=[]
        for seed,mid in zip(c['seeds'],cli.IDS):
            folder=root/'runs'/('seed_%s'%seed)
            folder.mkdir(parents=True)
            ckpt=folder/'final_epoch_070.ckpt'
            ckpt.write_bytes(str(seed).encode())
            fingerprint=cli.sha256(ckpt)
            record=dict(contract_signature=c['signature'],seed=seed,completed_epochs=70,optimizer_updates=3920,
                        runtime=gate['runtime'],VAE_z_unchanged=True,
                        checkpoint_selection='final_epoch_070; no development/confirmation selection',
                        checkpoint=str(ckpt),checkpoint_sha256=fingerprint,
                        initial_predictor_sha256=gate['initial_predictor_sha256_by_seed'][str(seed)],
                        native_checkpoint_roundtrip=dict(strict_native_adapter_loaded=True,
                            exact_state_tensors_equal=True,absolute_tolerance=1e-6,maximum_prediction_error=0,
                            checkpoint_sha256=fingerprint),final_dev={'ADE':0.3})
            cli.write_json(folder/'complete.json',cli.signed(record))
            specs.append(dict(id=mid,checkpoint=str(ckpt),checkpoint_sha256=fingerprint,
                source_sha256=native['code_sha256'],project_root=native['project'],
                vae_weights=native['vae'],z_stats=native['z_stats']))
        cli.write_json(root/'trained_models.json',cli.signed(dict(contract_signature=c['signature'],models=specs)))

    def test_verified_final_pair_and_checkpoint_tamper_rejection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            self.fixture(root)
            with patch('controlled_seed_training_v1_1.common.code_hashes',return_value={}):
                self.assertEqual(len(cli.verify_training(root)[3]),2)
                (root/'runs/seed_20261003/final_epoch_070.ckpt').write_bytes(b'changed')
                with self.assertRaisesRegex(ValueError,'checksum/path'):
                    cli.verify_training(root)

    def test_resigned_incomplete_training_record_still_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            self.fixture(root)
            path=root/'runs/seed_20261004/complete.json'
            result=cli.read_json(path)
            result.pop('signature')
            result['completed_epochs']=69
            cli.write_json(path,cli.signed(result))
            with patch('controlled_seed_training_v1_1.common.code_hashes',return_value={}):
                with self.assertRaisesRegex(ValueError,'budget'):
                    cli.verify_training(root)


class SummaryIntegrationTest(unittest.TestCase):
    def test_bidirectional_target_blind_summary_and_preserved_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            entries=[dict(scene_id='scene_%s'%i,group='parent_%s'%i,N=20,K=18) for i in range(100)]
            panel=dict(entries=entries,selection_seed=123,signature='panel')
            binding=dict(pools=str(root/'pools'),completed_records={},protocol='followup',interpretation='observed')
            cli.write_json(root/'binding.json',{'test':'binding'})
            source=np.linspace(-0.02,0.02,36).reshape(18,2)
            target=-source
            def result(folder,mid,e,meta,p,m):
                D=source if mid==cli.IDS[0] else target
                return D,0.5,dict(result_source='fresh_exact_r1')
            meta=dict(agent_tokens=['token_%s'%i for i in range(20)])
            with patch.object(cli,'verify_binding',return_value=(binding,{'signature':'training'},None,panel)), \
                 patch.object(cli,'manifests',return_value={mid:{} for mid in cli.IDS}), \
                 patch.object(cli,'load_pool',return_value=({},meta)),patch.object(cli,'load_result',side_effect=result):
                cli.summarize(SimpleNamespace(workspace=str(root)))
                summary=cli.read_json(root/'tables/summary.json')
                self.assertEqual(len(summary['directions']),2)
                for direction in summary['directions'].values():
                    self.assertLess(direction['measures']['top5_gain_m']['mean'],0)
                    self.assertAlmostEqual(direction['measures']['spearman']['mean'],-1)
                self.assertEqual(summary['paired_model_difference']['measures']['baseline_ADE_m']['mean'],0)
                with self.assertRaisesRegex(ValueError,'Summary exists'):
                    cli.summarize(SimpleNamespace(workspace=str(root)))


if __name__=='__main__': unittest.main()
