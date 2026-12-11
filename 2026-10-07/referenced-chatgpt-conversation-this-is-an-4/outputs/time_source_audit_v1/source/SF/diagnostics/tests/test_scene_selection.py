import unittest
from diagnostics.scene_selection import manifest_filter_kwargs


class SceneSelectionTests(unittest.TestCase):
    def test_exact_token_cohort_without_sampling(self):
        settings = manifest_filter_kwargs([{'scenario_token': 'b', 'iteration': 0},
                                          {'scenario_token': 'a', 'iteration': 1},
                                          {'scenario_token': 'b', 'iteration': 2}])
        self.assertEqual(settings['scenario_tokens'], ['a', 'b'])
        self.assertIsNone(settings['scenario_types'])
        self.assertIsNone(settings['num_scenarios_per_type'])
        self.assertIsNone(settings['limit_total_scenarios'])
        self.assertFalse(settings['remove_invalid_goals'])
        self.assertFalse(settings['expand_scenarios'])

    def test_empty_manifest_rejected(self):
        with self.assertRaises(ValueError):
            manifest_filter_kwargs([])
