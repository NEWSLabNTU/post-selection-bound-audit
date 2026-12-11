import unittest
from types import SimpleNamespace
from diagnostics.extract import first_seen_token_ids


def obj(token, kind):
    return SimpleNamespace(track_token=token, tracked_object_type=kind)


class TokenOrderTests(unittest.TestCase):
    def test_mixed_types_keep_raw_order(self):
        frames = [SimpleNamespace(tracked_objects=[obj('v', 'vehicle'), obj('p', 'pedestrian'),
                                                   obj('b', 'bicycle')])]
        result = first_seen_token_ids(frames, ['pedestrian', 'vehicle', 'bicycle'])
        self.assertEqual(result, {'v': 0, 'p': 1, 'b': 2})

    def test_first_seen_across_frames_and_excluded_types(self):
        frames = [SimpleNamespace(tracked_objects=[obj('x', 'cone'), obj('b', 'bicycle')]),
                  SimpleNamespace(tracked_objects=[obj('v', 'vehicle'), obj('b', 'bicycle'),
                                                   obj('p', 'pedestrian')])]
        self.assertEqual(first_seen_token_ids(frames, ['pedestrian', 'vehicle', 'bicycle']),
                         {'b': 0, 'v': 1, 'p': 2})


if __name__ == '__main__':
    unittest.main()
