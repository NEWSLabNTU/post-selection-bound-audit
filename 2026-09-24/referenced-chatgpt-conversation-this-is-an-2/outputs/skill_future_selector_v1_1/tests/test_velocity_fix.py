import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
import numpy as np
from skill_future_selector_v1_1.core import ego_body_velocity_to_forward_y,rotate
from skill_future_selector_v1_1.fix import corrected_arrays,exact_anchor_row
import test_data_boundary as boundary


class VelocityFix(unittest.TestCase):
    def test_body_to_forward_y_matches_two_step_global_route_for_all_yaws(self):
        for v in ([3.,0.],[5.,2.],[-4.,1.]):
            for yaw in (-np.pi,-1.,0.,.7,np.pi/2,np.pi):
                expected=rotate(rotate(v,yaw),np.pi/2-yaw)
                np.testing.assert_allclose(ego_body_velocity_to_forward_y(v),expected,atol=1e-6)

    def test_nonzero_yaw_native_fixture_catches_old_double_rotation(self):
        inp,_,_=boundary.FutureBoundary().extract(boundary.fixture())
        np.testing.assert_allclose(inp['ego_present'][3:5],[0.,1.],atol=1e-7)
        self.assertGreater(np.max(np.abs(rotate([1.,0.],np.pi/2-.7)-inp['ego_present'][3:5])),.5)

    def test_correction_preserves_all_other_arrays_and_pose_bits(self):
        a=dict(ego_present=np.array([0.,0.,np.pi/2,7.,-4.],np.float32),
               motion=np.arange(6,dtype=np.float32).reshape(2,3),
               skill_eligible=np.array([True,False]))
        r=dict(original_ego_velocity_xy_mps=[7.,-4.],body_velocity_xy_mps=[3.,2.],
               corrected_ego_velocity_xy_mps=[-2.,3.])
        b=corrected_arrays(a,r)
        np.testing.assert_array_equal(b['ego_present'][3:5],[-2.,3.])
        for k in ('motion','skill_eligible'):self.assertEqual(a[k].tobytes(),b[k].tobytes())
        self.assertEqual(a['ego_present'][:3].tobytes(),b['ego_present'][:3].tobytes())
        np.testing.assert_array_equal(a['ego_present'][3:5],[7.,-4.])

    def test_wrong_source_or_wrong_mapping_stops(self):
        a=dict(ego_present=np.array([0.,0.,0.,7.,-4.],np.float32))
        r=dict(original_ego_velocity_xy_mps=[7.,-4.],body_velocity_xy_mps=[3.,2.],
               corrected_ego_velocity_xy_mps=[-2.,3.])
        for key,value in [('original_ego_velocity_xy_mps',[7.,4.]),('corrected_ego_velocity_xy_mps',[2.,3.])]:
            bad=dict(r);bad[key]=value
            with self.assertRaises(ValueError):corrected_arrays(a,bad)

    def test_bad_velocity_rejected(self):
        for v in ([1.],[1.,float('nan')],[[1.,2.]]):
            with self.assertRaises(ValueError):ego_body_velocity_to_forward_y(v)

    def test_sql_anchor_uses_lidar_time_not_seed_token_or_ego_time(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'fixture.db'
            with closing(sqlite3.connect(path)) as c:
                c.execute('CREATE TABLE lidar_pc(token BLOB,timestamp INTEGER,ego_pose_token BLOB)')
                c.execute('CREATE TABLE ego_pose(token BLOB,timestamp INTEGER,qw REAL,qx REAL,qy REAL,qz REAL,vx REAL,vy REAL)')
                c.execute('INSERT INTO ego_pose VALUES(?,?,?,?,?,?,?,?)',(b'e',999,1.,0.,0.,0.,4.,2.))
                c.execute('INSERT INTO lidar_pc VALUES(?,?,?)',(b'l',1000,b'e'))
                c.commit()
            row=exact_anchor_row(path,1000)
            self.assertEqual(row['lidar_timestamp'],1000)
            self.assertEqual(row['ego_timestamp'],999)
            self.assertEqual((row['vx'],row['vy']),(4.,2.))
            with self.assertRaises(ValueError):exact_anchor_row(path,999)
            with closing(sqlite3.connect(path)) as c:
                c.execute('INSERT INTO lidar_pc VALUES(?,?,?)',(b'm',1000,b'e'))
                c.commit()
            with self.assertRaises(ValueError):exact_anchor_row(path,1000)

if __name__=='__main__':unittest.main()
