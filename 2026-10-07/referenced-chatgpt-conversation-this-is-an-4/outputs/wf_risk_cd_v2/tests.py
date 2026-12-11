"""Checks for reference-class removal, matched CDF, isolation and queue closure."""
import unittest,sqlite3,itertools,numpy as np
from d_rules import spaced,round_robin,episode_clusters,closed_episodes
from d_prepare import authorizer
from c_probe import jackknife_percentile,percentile,eligible_reference_ids
class DesignChecks(unittest.TestCase):
 def test_other_danger_reference_retained(self):
  records={'query':'g1','same_event':'g1','other_danger':'g2','safe':'g3'}
  self.assertEqual(eligible_reference_ids(list(records),records,'query'),['other_danger','safe'])
 def test_jackknife_is_exact_all_omissions_not_one_selected_scene(self):
  d=np.array([.1,.3,.4,.6,.9,1.2,1.5,2.,2.2,3.1,4.2,5.]);base=np.array([2.5,3.1,3.5,4.2,4.5])
  expected=np.mean([percentile(base,np.sort(np.delete(d,i))[9]) for i in range(len(d))]);self.assertAlmostEqual(jackknife_percentile(d,base),expected,12)
 def test_no_false_distance_percentile_small_reference(self):self.assertIsNone(jackknife_percentile(np.arange(10),np.arange(5)))
 def test_sql_metadata_only(self):
  con=sqlite3.connect(':memory:');con.executescript('CREATE TABLE log(logfile,location);CREATE TABLE lidar_pc(token,timestamp);CREATE TABLE scenario_tag(lidar_pc_token,type);CREATE TABLE ego_pose(x,y);INSERT INTO lidar_pc VALUES (1,10);');con.set_authorizer(authorizer)
  self.assertEqual(con.execute('SELECT min(timestamp),max(timestamp) FROM lidar_pc').fetchone(),(10,10))
  with self.assertRaises(sqlite3.DatabaseError):con.execute('SELECT x FROM ego_pose').fetchall()
  with self.assertRaises(sqlite3.DatabaseError):con.execute('DELETE FROM lidar_pc')
  con.close()
 def test_old_attempt_envelope_excluded(self):
  rows=[dict(scene_id=str(t),seed_timestamp_us=t) for t in [20000000,30000000,45000000,60000000]];x,reject=spaced(rows,[(19000000,21000000)]);self.assertNotIn('20000000',[r['scene_id'] for r in x]);self.assertTrue(any(r['reason']=='prior_observed_window_overlap' for r in reject))
 def test_spacing_is_outcome_blind_and_order_invariant(self):
  rows=[dict(scene_id=str(t),seed_timestamp_us=t,D=-1 if t%2 else 1) for t in range(0,180000000,10000000)];a,_=spaced(rows,[]);b,_=spaced(list(reversed(rows)),[]);self.assertEqual([r['scene_id'] for r in a],[r['scene_id'] for r in b]);self.assertTrue(all(y['seed_timestamp_us']-x['seed_timestamp_us']>=15000000 for x,y in zip(a,a[1:])))
 def test_multiple_scenes_per_recording_kept(self):
  rows=[dict(scene_id=str(t),seed_timestamp_us=t,group='g') for t in [0,30000000,60000000,90000000]];x,_=spaced(rows,[]);self.assertEqual(len(x),4)
 def test_prior_observed_episode_is_not_remined_as_new(self):
  rows=[dict(scene_id='near',seed_timestamp_us=30000000),dict(scene_id='far',seed_timestamp_us=120000000)];x,_=spaced(rows,[(-68000000,65000000)]);self.assertEqual([r['scene_id'] for r in x],['far'])
 def test_policy_duplicates_not_independent_events(self):
  rows=[dict(group='g',scene_id='a',seed_timestamp_us=0) for _ in range(15)]+[dict(group='g',scene_id='b',seed_timestamp_us=50000000),dict(group='g',scene_id='c',seed_timestamp_us=200000000)];self.assertEqual(len(episode_clusters(rows)),2)
  e=closed_episodes(rows,{'g':210000000});self.assertEqual(sum(r['closed'] for r in e),1)
 def test_round_robin_preserves_recording_chronology(self):
  groups={'a':[dict(group='a',scene_id='a1',seed_timestamp_us=1),dict(group='a',scene_id='a2',seed_timestamp_us=2)],'b':[dict(group='b',scene_id='b1',seed_timestamp_us=1)]};q=round_robin(groups);self.assertEqual(len(q),3);self.assertEqual([x['scene_id'] for x in q if x['group']=='a'],['a1','a2'])
if __name__=='__main__':unittest.main()
