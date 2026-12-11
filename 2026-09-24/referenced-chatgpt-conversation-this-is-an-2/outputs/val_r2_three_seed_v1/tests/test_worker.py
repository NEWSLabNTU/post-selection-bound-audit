import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import numpy as np
from val_r2_three_seed_v1 import workflow as w
from val_r2_three_seed_v1.common import save,signed,load
from val_r2_three_seed_v1.domain import pairs,subset,open_journal,commit_row
from val_r2_three_seed_v1._engine.inference import canonical_subset


class FakeNative:
    """Analytical CPU score, not a real neural model/GPU test."""
    def __init__(self):self.calls=[]
    def bind(self,arrays,meta):return self
    def __call__(self,s):
        self.calls.append(tuple(s))
        return {'J':.05+.001*sum(s)}


class WorkerTests(unittest.TestCase):
    def case(self,root,n):
        mid=w.IDS[0]
        c=dict(signature='synthetic_contract',pools=str(root/'pools'))
        e=dict(scene_id='synthetic',N=n,pool_sha256='numeric_mock',metadata_sha256='meta_mock')
        meta=dict(agent_tokens=['a%d'%i for i in range(n)])
        model=FakeNative();j=model(tuple(range(18)))['J']
        D1=np.array([[j-model(canonical_subset(18,o,i))['J'] for i in range(n-18)] for o in range(18)])
        model.calls.clear()
        save(root/'benchmark'/(mid+'.json'),signed(dict(passed=True,contract_signature=c['signature'])))
        return mid,c,e,meta,model,j,D1

    def infer(self,root,case):
        mid,c,e,meta,model,j,D1=case
        with patch.object(w,'verify',return_value=(c,dict(entries=[e]),{})),patch.object(w,'adapter',return_value=model),patch.object(w,'load_pool',return_value=({},meta)),patch.object(w,'r1',return_value=(D1,j,{})):
            w.infer(SimpleNamespace(workspace=str(root),model=mid))

    def test_real_worker_resumes_committed_rows_then_validates_complete_matrix(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);case=self.case(root,21);mid,c,e,meta,model,j,D1=case
            out,inside=pairs(21);folder=root/'runs'/mid/e['scene_id']
            D,state=open_journal(folder,(153,3),w.binding(c,e,mid,j))
            values=np.array([j-model(subset(out[0],i,21))['J'] for i in inside])
            commit_row(folder,D,state,0,values,.1);del D
            model.calls.clear()
            self.infer(root,case)
            self.assertFalse((folder/'D2.partial.npy').exists())
            actual,record=w.load_r2(root,c,mid,e,meta,j)
            self.assertEqual(actual.size,459);self.assertEqual(record['exact_r2_subsets'],459)
            expected=np.array([[j-(.05+.001*sum(subset(o,i,21))) for i in inside] for o in out])
            np.testing.assert_array_equal(actual,expected)
            # 456 new domain calls + 3 baseline + 6 fixed-r1 + <=6 repeated-r2 calls.
            self.assertLessEqual(len(model.calls),471)
            before=len(model.calls);self.infer(root,case)
            self.assertEqual(len(model.calls),before)

    def test_structural_no_r2_record_retains_baseline_and_r1_audit(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);case=self.case(root,19);mid,c,e,meta,model,j,D1=case
            self.infer(root,case)
            actual,record=w.load_r2(root,c,mid,e,meta,j)
            self.assertIsNone(actual);self.assertTrue(record['structurally_no_r2'])
            self.assertEqual(record['exact_r2_subsets'],0)
            self.assertEqual(len(model.calls),9)

    def test_signed_but_inconsistent_repeat_error_is_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);case=self.case(root,19);mid,c,e,meta,model,j,D1=case
            self.infer(root,case)
            path=root/'runs'/mid/e['scene_id']/'result.json'
            r=load(path);del r['signature'];r['numerical_audit']['maximum_error_m']=1e-6
            save(path,signed(r))
            with self.assertRaises(ValueError):w.load_r2(root,c,mid,e,meta,j)


if __name__=='__main__':unittest.main()
