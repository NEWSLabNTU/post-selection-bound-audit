"""Synthetic numeric regressions for R03 review 047; no data or source reads."""
import hashlib
import math
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

import numpy as np

from formal_data_boundary_v3 import BoundaryError
import formal_nuplan_processor_v3 as processor

TYPES = NS(PEDESTRIAN="pedestrian", VEHICLE="vehicle", BICYCLE="bicycle")
LAYERS = NS(LANE="lane", LANE_CONNECTOR="connector")


def interpolate(points, count):
    distance = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]
    target = np.linspace(0.0, distance[-1], count)
    return np.stack([np.interp(target, distance, points[:, j]) for j in range(2)], axis=1)


def namespace():
    def lights(ids, data):
        by_id = dict(data)
        return NS(to_vector=lambda: [by_id.get(key, [0, 0, 0, 1]) for key in ids.lane_ids])

    return {"Point2D": lambda x, y: NS(x=x, y=y), "TrackedObjectType": TYPES,
            "SemanticMapLayer": LAYERS, "LaneSegmentLaneIDs": lambda ids: NS(lane_ids=ids),
            "get_traffic_light_encoding": lights, "interpolate_polyline": interpolate,
            "wrap_angle": lambda a: (a + math.pi) % (2 * math.pi) - math.pi,
            "sampled_tracked_ego_to_tensor": lambda states, *args, **kw:
                np.zeros((len(list(states)), 9), dtype=np.float32)}


def lane(identity, center, left, right):
    def path(x):
        return NS(discrete_path=[NS(x=x, y=0.0, array=np.array([x, 0.0, 0.7])),
                                 NS(x=x, y=20.0, array=np.array([x, 20.0, 0.7]))])
    return NS(id=identity, baseline_path=path(center),
              left_boundary=path(left), right_boundary=path(right))


def agent(token, x, kind="vehicle"):
    return NS(track_token=token, center=NS(x=x, y=0.0, heading=0.0),
              velocity=NS(x=2.0, y=0.0), tracked_object_type=kind)


class Scenario:
    def __init__(self, lanes=None, frames=None, times=None):
        self.lanes = [] if lanes is None else lanes
        self.frames = [[] for _ in range(20)] if frames is None else frames
        self.times = [NS(time_s=i * 0.1) for i in range(20)] if times is None else times
        self.map_queries = 0
        self.map_api = NS(get_proximal_map_objects=self.map_objects)
        self.ego = NS(rear_axle=NS(x=0.0, y=0.0, heading=math.pi / 2))

    def map_objects(self, point, radius, layers):
        self.map_queries += 1
        if layers != ["lane", "connector"]:
            raise AssertionError("unexpected map scope")
        return {"lane": self.lanes, "connector": []}

    def get_number_of_iterations(self):
        return 1

    def get_ego_state_at_iteration(self, iteration):
        return self.ego

    def get_traffic_light_status_at_iteration(self, iteration):
        return [("A", [0, 0, 1, 0]), ("B", [1, 0, 0, 0])]

    def get_past_tracked_objects(self, **kwargs):
        return [NS(tracked_objects=NS(tracked_objects=frame)) for frame in self.frames]

    def get_ego_past_trajectory(self, **kwargs):
        return [self.ego] * 20

    def get_past_timestamps(self, **kwargs):
        return self.times

    def get_ego_future_trajectory(self, *args, **kwargs):
        raise AssertionError("future read")

    get_future_timestamps = get_ego_future_trajectory
    get_future_tracked_objects = get_ego_future_trajectory


class ProcessorTests(unittest.TestCase):
    def build(self, scenario, config=None, ns=None):
        cfg = dict(processor.EXPECTED_CONFIG) if config is None else config
        return processor._processor_type(namespace() if ns is None else ns, cfg)(scenario)

    def test_map_identity_survives_conflicting_orders(self):
        scenario = Scenario([lane("A", 20, 1, 40), lane("B", 10, 30, 2)])
        actual = self.build(scenario).get_map_features()
        self.assertEqual(scenario.map_queries, 1)
        self.assertEqual(actual.shape, (2, 20, 32))
        np.testing.assert_allclose(actual[:, 0, -3], [10, 20])
        np.testing.assert_allclose(actual[:, 0, -12], [30, 1])
        np.testing.assert_allclose(actual[:, 0, -14], [2, 40])
        np.testing.assert_array_equal(actual[:, 0, [-8, -9, -10, -11]],
                                      [[1, 0, 0, 0], [0, 0, 1, 0]])

    def test_map_query_permutation_preserves_result(self):
        a, b = lane("A", 20, 1, 40), lane("B", 10, 30, 2)
        np.testing.assert_array_equal(self.build(Scenario([a, b])).get_map_features(),
                                      self.build(Scenario([b, a])).get_map_features())

    def test_map_cap_truncates_whole_identity_records(self):
        config = dict(processor.EXPECTED_CONFIG, LANE_NUM=1)
        actual = self.build(Scenario([lane("A", 20, 1, 40), lane("B", 10, 30, 2)]), config).get_map_features()
        self.assertEqual(actual.shape, (1, 20, 32))
        self.assertEqual(actual[0, 0, -12], 30)
        self.assertEqual(actual[0, 0, -8], 1)
        many = [lane(str(i), float(i + 1), float(i), float(i + 2)) for i in range(65)]
        self.assertEqual(self.build(Scenario(many)).get_map_features().shape[0], 60)

    def test_duplicate_lane_identity_rejected(self):
        with self.assertRaises(BoundaryError):
            self.build(Scenario([lane("A", 1, 0, 2), lane("A", 3, 2, 4)])).get_map_features()

    def test_no_lanes_has_explicit_empty_shape(self):
        self.assertEqual(self.build(Scenario()).get_map_features().shape, (0, 20, 32))

    def test_presence_precedes_neighbor_ranking_and_truncation(self):
        near = [agent("near%02d" % i, 10 + i) for i in range(19)]
        frames = [near + ([agent("far_partial", 1000)] if t != 10 else []) for t in range(20)]
        instance = self.build(Scenario(frames=frames))
        actual = instance.collect_agents()
        self.assertEqual(actual.shape, (20, 20, 9))
        self.assertEqual(instance.agent_tokens, ["ego"] + [a.track_token for a in near])
        self.assertNotIn("far_partial", instance.agent_tokens)
        self.assertTrue((actual[1:, :, 4] == 0).all())

    def test_no_hundred_track_cap_before_ranking(self):
        far = [agent("far%03d" % i, 1000 + i) for i in range(101)]
        near = agent("nearest_after_100", 0.0)
        instance = self.build(Scenario(frames=[far + [near] for _ in range(20)]))
        instance.collect_agents()
        self.assertEqual(instance.agent_tokens[1], near.track_token)
        self.assertEqual(len(instance.agent_tokens), 20)

    def test_partial_presence_preserved_and_absent_frame_zero(self):
        frames = [[agent("partial", 5)] if t != 10 else [] for t in range(20)]
        instance = self.build(Scenario(frames=frames))
        actual = instance.collect_agents()
        self.assertEqual(instance.agent_tokens, ["ego", "partial"])
        self.assertTrue((actual[1, 10] == 0).all())
        self.assertEqual(actual[1, 9, 0], 5)

    def test_endpoint_and_elapsed_eligibility_preserved(self):
        frames = [[agent("missing_start", 5)] if t else [] for t in range(20)]
        instance = self.build(Scenario(frames=frames))
        self.assertEqual(instance.collect_agents().shape[0], 1)
        short = [NS(time_s=i * 0.09) for i in range(20)]
        instance = self.build(Scenario(frames=[[agent("short", 5)]] * 20, times=short))
        self.assertEqual(instance.collect_agents().shape[0], 1)

    def test_future_bombs_and_empty_neighbors(self):
        instance = self.build(Scenario([lane("A", 10, 9, 11)]))
        self.assertEqual(instance.collect_agents().shape, (1, 20, 9))
        self.assertEqual(instance.get_map_features().shape, (1, 20, 32))
        self.assertFalse(hasattr(instance, "collect_future"))
        self.assertFalse(hasattr(instance, "build_mapping"))

    def test_hash_mismatch_fails_before_dependency_import(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "source.py"
            path.write_bytes(b"raise AssertionError('must not execute')")
            source = {"path": str(path), "sha256": "0" * 64}
            with patch.object(processor, "_load_dependencies", side_effect=AssertionError("imported")):
                with self.assertRaises(BoundaryError):
                    processor.make_processor({"processor_sources": {"wf_dataset": source, "utils": source},
                                              "processor_config": processor.EXPECTED_CONFIG})
            self.assertEqual([p.name for p in Path(folder).iterdir()], ["source.py"])

    def test_source_class_is_never_executed(self):
        with tempfile.TemporaryDirectory() as folder:
            paths = [Path(folder) / name for name in ("dataset.py", "utils.py")]
            sources = ["raise AssertionError('dataset module executed')\n",
                       "raise AssertionError('utils module executed')\n"
                       "def interpolate_polyline(points, t): return points\n"
                       "def wrap_angle(a): return a\n"
                       "def sampled_tracked_ego_to_tensor(*a, **k): return np.zeros((20, 9))\n"]
            for path, text in zip(paths, sources):
                path.write_bytes(text.encode())
            request = {"processor_config": processor.EXPECTED_CONFIG,
                       "processor_sources": {key: {"path": str(path),
                           "sha256": hashlib.sha256(text.encode()).hexdigest()}
                           for key, path, text in zip(("wf_dataset", "utils"), paths, sources)}}
            with patch.object(processor, "_load_dependencies", return_value=namespace()):
                cls = processor.make_processor(request)
            self.assertFalse(hasattr(cls(Scenario()), "collect_future"))


if __name__ == "__main__":
    unittest.main()
