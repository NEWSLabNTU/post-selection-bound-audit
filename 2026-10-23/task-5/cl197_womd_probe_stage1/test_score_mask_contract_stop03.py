"""Synthetic original-scorer interface checks; no experimental data or model use."""
import sys,unittest
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'cl131_post_seed2_tools/tools'))
from cl131 import scoring as SC
ES=SC.load_ego_scorer(str(HERE.parent/'cl100_f3_scorer'))

class MaskContract(unittest.TestCase):
    def test_cv_mask_requires_30_and_uses_first_30(self):
        gt=np.zeros((60,2));gt[30:]=1000
        pred=np.zeros((30,2));mask=np.ones(60,dtype=bool)
        with self.assertRaisesRegex(ValueError,'exactly 30 frames'):ES.ade(pred,gt,mask)
        self.assertEqual(ES.ade(pred,gt,mask[:30]),0.)

    def test_order_mask_requires_30_and_uses_first_30(self):
        gt=np.zeros((60,2));gt[30:]=1000
        pred=np.zeros((6,60,5));probs=np.array([1.,0,0,0,0,0]);mask=np.ones(60,dtype=bool)
        with self.assertRaisesRegex(ValueError,'exactly 30 frames'):ES.multimodal_metrics(pred,probs,gt,mask)
        self.assertEqual(ES.multimodal_metrics(pred,probs,gt,mask[:30])['top1_ade'],0.)

if __name__=='__main__':unittest.main(verbosity=2)
