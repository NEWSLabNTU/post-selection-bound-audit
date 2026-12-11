"""Bound global strata; ordinary full-scene observations only, no stress H5 mean."""
from __future__ import annotations
from fractions import Fraction
from math import ceil
from bound_io import Rejected


class Forecast:
    def __init__(self, plan, source, by_batch, a_rows):
        self.plan, self.source, self.by_batch = plan, source, by_batch
        ranked = sorted(a_rows, key=lambda r: (int(r['eligible_vehicle_target_count']),
                        r['recording_id'].encode('utf-8'), int(r['actual_anchor_timestamp_us'])))
        self.strata = {}
        n = len(ranked)
        for q in range(4):
            for row in ranked[q*n//4:(q+1)*n//4]:
                self.strata[(row['recording_id'], int(row['actual_anchor_timestamp_us']))] = 'Q' + str(q+1)
        self.prior = source['budget']['strata']['scenario_allocated_mean_per_anchor_bytes']
        self.observed = {q: [0, 0] for q in self.prior}
        self.completed = set(plan['already_completed_batch_ids'])
        self.finished_h5 = set(plan['already_completed_batch_ids'])

    def record(self, bid, receipt):
        expected = set(self.by_batch[bid])
        costs = receipt['scene_costs']
        actual = [(r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in costs]
        if len(actual) != len(set(actual)) or set(actual) != expected:
            raise Rejected('complete ordinary cost identity mismatch')
        if any(type(r['allocated_bytes']) is not int or r['allocated_bytes'] < 0 for r in costs):
            raise Rejected('invalid allocated scene bytes')
        if sum(r['allocated_bytes'] for r in costs) > receipt['total_committed_bytes']:
            raise Rejected('scene cost exceeds total committed charge')
        # First-batch stress measurements are charged but never train a mean.
        if self.plan['mode']=='PRODUCTION' and bid != self.source['batches'][0]['batch_id']:
            for row, key in zip(costs, actual):
                value = self.observed[self.strata[key]]
                value[0] += row['allocated_bytes']
                value[1] += 1
        self.completed.add(bid)

    def check(self, status, next_reservation_bytes=0, next_stage='scenes'):
        declared=self.plan.get('stage_budgets')
        if declared is not None:
            if set(status['stages'])!=set(declared) or any(
                status['stages'][s].get(k)!=v[k]
                for s,v in declared.items() for k in ('cap_bytes','fixed_overhead_bytes')):
                raise Rejected('live stage caps/fixed overhead differ from bound production configuration')
        counts = {q: 0 for q in self.prior}
        remaining = [r for r in self.source['batches'] if r['batch_id'] not in self.completed]
        recording_remaining = [r for r in remaining if not (
            self.plan.get('continuation_mode') == 'batch6_recovery' and r['batch_id'] == 'train-s02-batch-0006')]
        for row in recording_remaining:
            for key in self.by_batch[row['batch_id']]:
                counts[self.strata[key]] += 1
        means = {q: (Fraction(*self.observed[q]) if self.observed[q][1]
                     else Fraction(self.prior[q])) for q in counts}
        scene_files = sum(ceil(means[q] * counts[q]) for q in counts)
        # A separately bound upper bound covers future per-recording/index runtime
        # overhead; measured committed overhead is already in status, never doubled.
        policy = self.plan['budget_policy']
        if policy.get('future_index_policy') != 'MAXIMUM_RESERVED_PER_REMAINING_INDEX':
            raise Rejected('explicit revised index forecast policy required')
        index_future=sum(self.plan['batch_limits'][r['batch_id']]['index_maximum_reservation_bytes'] for r in remaining)
        recording_future=sum(v['reservation_bytes'] for r in recording_remaining
                             for v in self.plan['batch_limits'][r['batch_id']]['recording_limits'].values())
        runtime_future=sum(v['runtime']['reservation_bytes'] for r in recording_remaining
                           for v in self.plan['batch_limits'][r['batch_id']]['recording_limits'].values())
        # Conservative task maxima replace (not add to) the old density/overhead
        # estimate in hard gates. Committed tasks are excluded, including reused
        # batch6 recording outputs in a future separately approved recovery.
        h5_future = sum(self.plan['batch_limits'][bid]['autobot_reservation_bytes']
                        for bid in self.plan['batch_ids'] if bid not in self.finished_h5)
        future = {'scenes': recording_future + runtime_future + index_future, 'autobot_h5': h5_future, 'wayformer_h5': 0}
        stages = {}
        for name, usage in status['stages'].items():
            # fixed_overhead_bytes is counted exactly once for each stage.
            projected = usage['committed_bytes'] + usage['reserved_bytes'] + usage['fixed_overhead_bytes'] + future.get(name, 0)
            if projected > usage['cap_bytes']:
                raise Rejected('forecast exceeds stage budget: ' + name)
            immediate = usage['committed_bytes'] + usage['reserved_bytes'] + usage['fixed_overhead_bytes']
            if name == next_stage:
                immediate += next_reservation_bytes
            if immediate > usage['cap_bytes']:
                raise Rejected('next reservation exceeds stage budget: ' + name)
            stages[name] = {'projected_completion_bytes': projected, 'cap_bytes': usage['cap_bytes'],
                            'future_bytes': future.get(name, 0), 'fixed_overhead_counted_once': True}
        if status['reserve_free_bytes'] != 4000000000000:
            raise Rejected('live disk floor differs from registered 4 TB')
        projected_free = status['current_free_bytes'] - status['inflight_unwritten_bytes'] - next_reservation_bytes
        if projected_free < status['reserve_free_bytes']:
            raise Rejected('live df next-write floor rejected')
        completion_free = status['current_free_bytes'] - status['inflight_unwritten_bytes'] - sum(future.values())
        if completion_free < status['reserve_free_bytes']:
            raise Rejected('forecast completion disk floor rejected')
        return {'stages': stages, 'remaining_stratum_counts': counts,
                'final_scene_file_estimate_bytes':scene_files,'future_recording_reserved_maxima_bytes':recording_future,
                'future_runtime_reserved_maxima_bytes':runtime_future,
                'future_index_reserved_maxima_bytes':index_future,'inflight_unwritten_bytes':status['inflight_unwritten_bytes'],
                'mean_bytes_per_anchor': {q: {'numerator': means[q].numerator, 'denominator': means[q].denominator,
                                            'ordinary_observations': self.observed[q][1]} for q in means},
                'first_batch_excluded_from_means': True, 'next_projected_free_bytes': projected_free,
                'completion_projected_free_bytes': completion_free,
                'wayformer_projection': 'DEFERRED_NOT_AUTHORIZED_NOT_PREDICTED_HERE'}
