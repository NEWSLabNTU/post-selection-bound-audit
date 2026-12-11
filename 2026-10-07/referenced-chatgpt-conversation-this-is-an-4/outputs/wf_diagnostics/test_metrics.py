import unittest
import numpy as np
from metrics import auc,ndcg,scene_metrics

class DiagnosticMetricsTests(unittest.TestCase):
    def test_perfect_and_reverse(self):
        d=np.array([-.2,-.1,.1,.2]);m=scene_metrics(d,d)
        self.assertEqual(m['AUC'],1);self.assertEqual(m['pairwise_accuracy'],1)
        self.assertEqual(m['NDCG10pct'],1);self.assertEqual(m['oracle_percentile_rank_lower_is_better'],0)
        r=scene_metrics(-d,d);self.assertEqual(r['AUC'],0);self.assertEqual(r['pairwise_accuracy'],0)
        self.assertEqual(r['oracle_percentile_rank_lower_is_better'],100)
    def test_ties_and_no_oracle(self):
        d=np.array([-.1,0,.1,.2]);m=scene_metrics(np.zeros(4),d)
        self.assertEqual(m['AUC'],.5);self.assertEqual(m['pairwise_accuracy'],.5)
        self.assertEqual(m['oracle_percentile_rank_lower_is_better'],50)
        self.assertAlmostEqual(ndcg(np.zeros(4),d),.075/.2)
        self.assertIsNone(scene_metrics(np.ones(4),-np.ones(4))['oracle_rank'])
        self.assertIsNone(auc([1,2],[True,True]))
    def test_zero_swap_scene(self):
        m=scene_metrics(np.empty(0),np.empty(0))
        self.assertEqual(m['actions'],0);self.assertEqual(m['selected_U'],0)
        self.assertIsNone(m['AUC']);self.assertIsNone(m['max_score'])

if __name__=='__main__':unittest.main()
