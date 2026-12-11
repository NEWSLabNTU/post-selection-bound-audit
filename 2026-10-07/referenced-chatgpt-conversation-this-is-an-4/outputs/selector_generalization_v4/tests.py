import unittest
from evaluate import subset,metrics
from remaining import merge,overlap
class Invariants(unittest.TestCase):
 def test_same_K_every_action(self):
  t=list('abcdefghijklmnopqrstuvw')
  for k in [18,19]:
   for i in range(k*(len(t)-k)):
    s=subset(t,i,k);self.assertEqual(len(set(s)),k);self.assertEqual(len(set(t[:k])-set(s)),1);self.assertEqual(len(set(s)-set(t[:k])),1);self.assertEqual(list(s),sorted(s,key=t.index))
 def test_invalid_action(self):
  with self.assertRaises(AssertionError):subset(list('abc'),1,3)
 def test_MR_modes_and_different_minima(self):
  import numpy as np
  gt=np.zeros((30,2));a=np.zeros((2,30,2));a[0,:29,0]=10;a[0,29,0]=1;a[1,:,0]=3;m=metrics(a,gt);self.assertAlmostEqual(m['minADE'],3);self.assertEqual(m['minFDE'],1);self.assertEqual(m['MR'],0);self.assertEqual(m['mode_count'],2)
 def test_window_closed_boundary(self):
  a=merge([(1,4),(4,8),(12,15)]);self.assertTrue(overlap((8,9),a));self.assertFalse(overlap((9,11),a));self.assertTrue(overlap((11,12),a))
 def test_exact_wilson_precision(self):
  from gate import worst_case_wilson_half_width
  self.assertGreater(worst_case_wilson_half_width(38),.15);self.assertLess(worst_case_wilson_half_width(39),.15)
 def test_paired_null_type1(self):
  from gate import paired_power
  self.assertLessEqual(paired_power(20,0.,.5,.025),.025+1e-12)
if __name__=='__main__':unittest.main()
