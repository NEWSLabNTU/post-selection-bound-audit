"""Synthetic tests only; real nuPlan preprocessing must be checked on user's host."""
import importlib.util
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('availability', Path(__file__).with_name('check_availability.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class InventoryTests(unittest.TestCase):
    def test_empty_inventory_is_not_input_validation_success(self):
        self.assertEqual(m.completion_status([]), 'no_builder_scenes_input_checks_not_run')
        self.assertEqual(m.completion_status([{'status': 'inputs_ok'}]), 'complete')
        self.assertEqual(m.completion_status([{'status': 'not_checked'}]), 'incomplete_or_has_errors')

    def test_db_tag_counts_unique_and_source_unchanged(self):
        with tempfile.TemporaryDirectory() as folder:
            db = Path(folder) / 'sample.db'
            con = sqlite3.connect(db)
            con.executescript('CREATE TABLE log(logfile TEXT); CREATE TABLE lidar_pc(token BLOB, timestamp INT, lidar_token BLOB); CREATE TABLE scenario_tag(lidar_pc_token BLOB, type TEXT);')
            name = '2021.06.07.18.53.26_veh-26_00005_00427'
            con.execute('INSERT INTO log VALUES (?)', (name,))
            for t in range(3):
                con.execute('INSERT INTO lidar_pc VALUES (?, ?, ?)', (bytes([t]), t * 1000000, b'stream'))
            for t, kind in [(0,'wanted'),(0,'wanted'),(0,'other'),(1,'other')]:
                con.execute('INSERT INTO scenario_tag VALUES (?, ?)', (bytes([t]), kind))
            con.commit(); con.close()
            before = db.read_bytes()
            inv, meta = m.db_inventory(db, ['wanted'])
            self.assertEqual(inv['original_type_tokens'], 1)
            self.assertEqual(inv['unique_tagged_tokens'], 2)
            self.assertEqual(inv['tag_token_counts'], {'wanted': 1, 'other': 2})
            self.assertEqual(meta['00']['seed_timestamp_us'], 0)
            self.assertEqual(db.read_bytes(), before)

    def test_recording_names_do_not_truncate_at_timestamp_dot(self):
        self.assertEqual(m.recording('2021.06.07.18.53.26_veh-26_00005_00427.db'), '2021.06.07.18.53.26_veh-26')
        with self.assertRaises(ValueError):
            m.recording('arbitrary.db')

    def test_counts_exclude_failed_unchecked_and_out_of_bounds(self):
        inv = [dict(recording='a'), dict(recording='b')]
        rows = [dict(recording='a', status='inputs_ok', N=19,
                     time_bounds_cover_history_and_future=True, anchor_timestamp_us=t)
                for t in [0,0,1_000_000,5_000_000,10_000_000]]
        rows += [dict(recording='a', status='error', N=90, stage='map'),
                 dict(recording='a', status='not_checked'),
                 dict(recording='a', status='inputs_ok', N=90, time_bounds_cover_history_and_future=False),
                 dict(recording='a', status='inputs_ok', N=18, time_bounds_cover_history_and_future=True)]
        a = m.summarize(rows, inv)
        self.assertEqual(a['a']['N_distribution'], {'N>18':5,'N=18':1})
        self.assertEqual(a['a']['unique_replaceable_anchors'], 4)
        self.assertEqual(a['a']['descriptive_5s_spaced_replaceable_anchors'], 3)
        self.assertEqual(a['b']['N_distribution'], {})
        self.assertEqual(a['a']['error_stages'], {'map':1})

    def test_hook_restored_when_original_history_raises(self):
        def original(*args):
            raise RuntimeError('expected source failure')
        wf = SimpleNamespace(sampled_tracked_objects_to_agents=original,
                             TrackedObjectType=SimpleNamespace(PEDESTRIAN=1,VEHICLE=2,BICYCLE=3))
        class Processor:
            def __init__(self, scenario, iteration):
                pass
            def collect_agents(self):
                return wf.sampled_tracked_objects_to_agents([])
        wf.data_processor = Processor
        with patch.dict(sys.modules, {'torch': SimpleNamespace()}):
            with self.assertRaisesRegex(RuntimeError, 'expected source failure'):
                m.capture_history(wf, None)
        self.assertIs(wf.sampled_tracked_objects_to_agents, original)


if __name__ == '__main__':
    unittest.main()
