import copy
import itertools
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import numpy as np
from new_log_seed_confirmation_v1.common import save,signed,load
from new_log_seed_confirmation_v1.workflow import unused_groups,freeze,summarize,IDS,MIN_PARENTS


class NewParentTests(unittest.TestCase):
    def inputs(self):
        plan=dict(signature='p',excluded_recordings=['mini'],groups=[dict(group=g,candidates=[dict(group=g)]) for g in ('mini','accepted','failed','train','new1','new2')])
        state=dict(status='complete',plan_signature='p',attempts=[dict(group='accepted'),dict(group='failed')],accepted=[dict(group='accepted')])
        return plan,state

    def test_excludes_failed_attempted_and_training_without_mutation(self):
        p,s=self.inputs();before=copy.deepcopy(p)
        groups,excluded,attempted=unused_groups(p,s,['train'])
        self.assertEqual({g['group'] for g in groups},{'new1','new2'})
        self.assertEqual(p,before);self.assertIn('failed',excluded);self.assertEqual(attempted,{'accepted','failed'})

    def test_incomplete_or_wrong_original_plan_rejected(self):
        p,s=self.inputs();s['status']='in_progress'
        with self.assertRaises(ValueError):unused_groups(p,s,[])
        s['status']='complete';s['plan_signature']='different'
        with self.assertRaises(ValueError):unused_groups(p,s,[])

    def test_duplicate_or_foreign_parent_rejected(self):
        p,s=self.inputs();p['groups'].append(copy.deepcopy(p['groups'][-1]))
        with self.assertRaises(ValueError):unused_groups(p,s,[])
        p,s=self.inputs();p['groups'][-1]['candidates'][0]['group']='foreign'
        with self.assertRaises(ValueError):unused_groups(p,s,[])


class FreezeTests(unittest.TestCase):
    def fixture(self,root,n):
        p=signed(dict(excluded_recordings=['mini'],selection_rule='fixed',groups=[dict(group=str(i)) for i in range(20)]))
        save(root/'candidate_plan.json',p)
        rows=[dict(scene_id=str(i),group=str(i),K=18,N=20) for i in range(n)]
        save(root/'pools/extraction_audit.json',signed(dict(plan_signature=p['signature'],status='insufficient_native_eligible_recordings',accepted=rows)))
        return dict(model_seed=20260930)

    def test_less_than_ten_stops_before_panel_or_gpu(self):
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);c=self.fixture(r,MIN_PARENTS-1)
            with self.assertRaisesRegex(ValueError,'Fewer than 10'):freeze(r,c)
            self.assertFalse((r/'panel/panel.json').exists())

    def test_variable_eligible_count_prespecified_and_panel_locked(self):
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);c=self.fixture(r,13)
            with patch('new_log_seed_confirmation_v1.workflow.validate_panel'):
                freeze(r,c);before=(r/'panel/panel.json').read_bytes();freeze(r,c)
            p=load(r/'panel/panel.json')
            self.assertEqual(p['size'],13);self.assertEqual(p['total_r1_swaps'],468)
            self.assertEqual(before,(r/'panel/panel.json').read_bytes())


class SummaryTests(unittest.TestCase):
    def test_all_six_directions_including_negative_published(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);entries=[dict(scene_id=str(i),group='g'+str(i),N=20,K=18) for i in range(10)]
            panel=dict(entries=entries,signature='p',total_r1_swaps=360)
            c=dict(signature='c')
            models=dict(models=[dict(id=m,checkpoint_sha256=m) for m in IDS])
            mats={IDS[0]:np.linspace(-.02,.02,36).reshape(18,2),IDS[1]:np.linspace(-.01,.01,36).reshape(18,2),IDS[2]:np.linspace(.01,-.01,36).reshape(18,2)}
            def manifest(folder,mid,p):return dict(model=next(s for s in models['models'] if s['id']==mid),checkpoint_sha256=mid,adapter=dict(config=dict(USE_HISTORY=False,NUM_HEADS=2,use_z_norm=True))),{}
            def result(folder,mid,e,meta,p,m):return mats[mid],.5,dict(result_source='fresh_exact_r1')
            save(root/'models.json',models)
            with patch('new_log_seed_confirmation_v1.workflow.verify',return_value=(c,{},models)), \
                 patch('new_log_seed_confirmation_v1.workflow.validate_panel',return_value=panel), \
                 patch('new_log_seed_confirmation_v1.workflow.load_manifest',side_effect=manifest), \
                 patch('new_log_seed_confirmation_v1.workflow.load_result',side_effect=result), \
                 patch('new_log_seed_confirmation_v1.workflow.checked',side_effect=lambda x:x), \
                 patch('new_log_seed_confirmation_v1.workflow.load_pool',return_value=({},dict(agent_tokens=list(map(str,range(20)))))):
                summarize(root)
            s=load(root/'tables/summary.json')
            self.assertEqual(set(s['directions']),{a+'->'+b for a,b in itertools.permutations(IDS,2)})
            self.assertLess(s['directions'][IDS[0]+'->'+IDS[2]]['measures']['top5_gain_m']['mean'],0)
            self.assertTrue((root/'tables/completion.json').exists());self.assertFalse((root/'tables.partial').exists())


if __name__=='__main__':unittest.main()
