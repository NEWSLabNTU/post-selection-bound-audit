import unittest
from swap_followup_v1.retrain_plan import partition_candidates


class CandidateRoles(unittest.TestCase):
    def test_100_observed_parents_never_assigned(self):
        plan=dict(excluded_recordings=['mini'],groups=[dict(group='g'+str(i)) for i in range(132)])
        panel=dict(entries=[dict(group='g'+str(i)) for i in range(100)],excluded_recordings=['mini'])
        roles,excluded=partition_candidates(plan,panel)
        self.assertEqual([len(roles[k]) for k in ('train','dev','fresh_test')],[20,6,6])
        selected={r['group'] for rows in roles.values() for r in rows}
        self.assertFalse(selected.intersection(excluded))
        self.assertEqual(partition_candidates(plan,panel)[0],roles)

    def test_missing_candidate_coverage_does_not_reassign_holdout(self):
        plan=dict(excluded_recordings=[],groups=[dict(group='g'+str(i)) for i in range(131)])
        panel=dict(entries=[dict(group='g'+str(i)) for i in range(100)],excluded_recordings=[])
        with self.assertRaisesRegex(ValueError,'32'):
            partition_candidates(plan,panel)


if __name__=='__main__':unittest.main()
