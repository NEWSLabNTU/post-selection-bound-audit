import ast
import copy
import itertools
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import numpy as np
from controlled_seed_extension_v1.protocol import build_contract,check_invariants,INVARIANTS,IDS,OLD_IDS,NEW_ID
from controlled_seed_extension_v1 import workflow
from controlled_seed_extension_v1.common import signed,save,load
from controlled_seed_extension_v1.statistics import top_actions,scene_metrics,direction_summary


class ExtensionContractTests(unittest.TestCase):
    def parent(self):
        c={k:{'original':k} for k in INVARIANTS}
        c.update(signature='parent',seeds=[20261003,20261004],limitations=['Two new runs assess this seed pair'])
        return c

    def test_build_retains_scientific_settings_and_does_not_mutate_parent(self):
        parent=self.parent();before=copy.deepcopy(parent)
        c=build_contract(parent,'/tmp/test-training',{})
        self.assertEqual(parent,before)
        self.assertEqual(c['seeds'],[20261005])
        check_invariants(parent,c)

    def test_new_seed_and_changed_learning_rate_rejected(self):
        parent=self.parent();c=build_contract(parent,'/tmp/test-training',{})
        c['training']['learning_rate']=1
        with self.assertRaisesRegex(ValueError,'Scientific training setting'):
            check_invariants(parent,c)
        c=build_contract(parent,'/tmp/test-training',{})
        c['seeds']=[20261006]
        with self.assertRaisesRegex(ValueError,'20261005'):
            check_invariants(parent,c)

    def test_algorithm_bodies_match_original_v11(self):
        root=Path(__file__).parents[2]
        old=ast.parse((root/'controlled_seed_training_v1_1/runtime.py').read_text(encoding='utf-8'))
        new=ast.parse((root/'controlled_seed_extension_v1/runtime.py').read_text(encoding='utf-8'))
        old={x.name:ast.dump(x,include_attributes=False) for x in old.body if isinstance(x,ast.FunctionDef)}
        new={x.name:ast.dump(x,include_attributes=False) for x in new.body if isinstance(x,ast.FunctionDef)}
        for name in ('environment','native_modules','native_config','init_model','loss_parts','optimizers',
                     'batches','evaluate','update','rng_state','restore_rng','checkpoint','save_checkpoint',
                     'roundtrip','resume_equivalence','train'):
            self.assertEqual(old[name],new[name],name)


class SixDirectionIntegrationTests(unittest.TestCase):
    def test_original_pair_retained_and_all_six_directions_published(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)/'new';root.mkdir();prior=Path(temp)/'old';(prior/'tables').mkdir(parents=True)
            entries=[dict(scene_id='scene_%s'%i,group='parent_%s'%i,K=18,N=20) for i in range(100)]
            groups=sorted(e['group'] for e in entries)
            draws=np.random.default_rng(123).integers(0,100,size=(2000,100))
            bootstrap=dict(groups=groups,draws=draws.tolist(),seed=123)
            save(prior/'tables/bootstrap_plan.json',bootstrap)
            panel=dict(entries=entries,selection_seed=123)
            mats={IDS[0]:np.linspace(-.02,.02,36).reshape(18,2),
                  IDS[1]:np.linspace(-.01,.01,36).reshape(18,2),
                  IDS[2]:np.linspace(.015,-.015,36).reshape(18,2)}
            old_directions={}
            for s,t in itertools.permutations(OLD_IDS,2):
                chosen,detail=top_actions(mats[s]);rs=[]
                for e in entries:
                    rs.append(dict(scene_id=e['scene_id'],group=e['group'],**detail,
                        **scene_metrics(mats[s],mats[t],.5,.5,chosen,1e-5)))
                old_directions[s+'->'+t]=direction_summary(rs,groups,draws)
            save(prior/'tables/summary.json',dict(directions=old_directions))
            old_bytes=(prior/'tables/summary.json').read_bytes()
            plan=dict(previous_diagnostics=str(prior),pools='unused',protocol='test',signature='plan',
                      all_directions=[s+'->'+t for s,t in itertools.permutations(IDS,2)],
                      primary_estimands=['U','E'],required_parallel_reporting=[],interpretation='observed')
            save(root/'plan.json',plan)
            def result(folder,mid,entry,meta,panel,manifest):
                return mats[mid],.5,dict(result_source='fresh_exact_r1')
            meta=dict(agent_tokens=['agent_%s'%i for i in range(20)])
            with patch.object(workflow,'model_config',return_value=(plan,{},None,panel,{'final_dev':{}},{})), \
                 patch.object(workflow,'load_manifest',return_value=({},{})), \
                 patch.object(workflow,'verify_new_manifest',return_value={}), \
                 patch.object(workflow,'load_pool',return_value=({},meta)), \
                 patch.object(workflow,'load_result',side_effect=result):
                workflow.summarize(SimpleNamespace(workspace=str(root)))
            summary=load(root/'tables/summary.json')
            self.assertEqual(len(summary['directions']),6)
            self.assertEqual((prior/'tables/summary.json').read_bytes(),old_bytes)
            for key,value in old_directions.items():self.assertEqual(summary['directions'][key],value)
            self.assertTrue((root/'tables/completion.json').exists())
            self.assertFalse((root/'tables.partial').exists())
            self.assertLess(summary['directions'][IDS[0]+'->'+IDS[2]]['measures']['top5_gain_m']['mean'],0)


if __name__=='__main__':unittest.main()
