"""Meaningful action identity, missing-label and stop-accounting checks."""
import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).absolute().parent.parent/'wf_risk_cd_v2'))
from d_rules import episode_clusters,closed_episodes
from screen import action_subset,policy_queries

class ProtocolTests(unittest.TestCase):
 def test_same_K_all_actions(self):
  tokens=[str(i) for i in range(29)]
  for j in range(190):
   s=action_subset(tokens,j);self.assertEqual(len(s),19);self.assertEqual(len(set(s)),19);self.assertEqual(len(set(s)-set(tokens[:19])),1);self.assertEqual(len(set(tokens[:19])-set(s)),1)
 def test_noop_and_stable_tie(self):
  self.assertEqual(policy_queries([]),(None,[]));self.assertEqual(policy_queries([-1,0])[0],None);self.assertEqual(policy_queries([1,1])[0],0)
 def test_near_fraction(self):
  self.assertEqual(len(policy_queries(list(range(11)))[1]),2)
 def test_repeat_policy_is_not_independent(self):
  r=dict(group='g',scene_id='s',seed_timestamp_us=0);self.assertEqual(len(episode_clusters([r]*15)),1)
 def test_closure_not_premature(self):
  r=dict(group='g',scene_id='s',seed_timestamp_us=0);self.assertFalse(closed_episodes([r],{'g':60000000})[0]['closed']);self.assertTrue(closed_episodes([r],{'g':60000001})[0]['closed'])
 def test_missing_labels(self):
  import numpy as np
  d=np.full(100,np.nan);d[[0,10]]=[0,-1];mask=np.isfinite(d);self.assertTrue(np.isnan(d[~mask]).all());self.assertEqual(mask.sum(),2)
if __name__=='__main__':unittest.main()
