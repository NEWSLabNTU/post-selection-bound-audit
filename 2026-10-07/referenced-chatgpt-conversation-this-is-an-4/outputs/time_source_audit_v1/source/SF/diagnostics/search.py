"""Subset search independent of SkillFormer. Indices are immutable pool ranks."""
from itertools import combinations
from math import comb
import random
import sys

import numpy as np


class Evaluator:
    """Cache canonical subsets; ordered controls deliberately bypass this cache."""
    def __init__(self, n, k, score):
        if not 0 < k <= n:
            raise ValueError('Fixed-K search requires 0 < K <= N')
        self.n, self.k, self.score = n, k, score
        self.baseline = tuple(range(k))
        self.cache = {}

    def __call__(self, subset):
        key = tuple(sorted(subset))
        if len(key) != self.k or len(set(key)) != self.k or not all(0 <= i < self.n for i in key):
            raise ValueError('Subset must contain exactly K distinct eligible neighbors')
        if key not in self.cache:
            result = self.score(key)
            if not np.isfinite(result['J']):
                raise ValueError('Nonfinite forward objective')
            self.cache[key] = result
        return self.cache[key]


def exact_one(evaluate):
    base = evaluate.baseline
    baseline = evaluate(base)['J']
    outside = list(range(evaluate.k, evaluate.n))
    gains = np.empty((evaluate.k, len(outside)), dtype=np.float64)
    best = base
    for o in base:
        for col, i in enumerate(outside):
            subset = tuple(sorted(set(base) - {o} | {i}))
            value = evaluate(subset)['J']
            gains[o, col] = baseline - value
            if value < evaluate(best)['J']:
                best = subset
    return gains, best


def shell(k, outside, r):
    base = set(range(k))
    for removed in combinations(range(k), r):
        for added in combinations(outside, r):
            yield tuple(sorted(base - set(removed) | set(added)))


def multi_search(evaluate, cutoff=40, max_r=3, exact_limit=100000, beam_width=8):
    """Exact shells 1/2 when feasible; monotone beam for higher shells.

    Count distinct logical subset evaluations per shell, including cache hits.
    These are the equivalent cold-cache forward budgets used by random control.
    No pruning based on beneficial gain: negative intermediates remain eligible.
    """
    if max_r < 2 or beam_width < 1 or exact_limit < 0:
        raise ValueError('Invalid Level-2 search configuration')
    outside = list(range(evaluate.k, min(evaluate.n, cutoff or evaluate.n)))
    best = evaluate.baseline
    frontier = [best]
    result = []
    cumulative_exact = True
    for r in range(1, min(max_r, evaluate.k, len(outside)) + 1):
        size = comb(evaluate.k, r) * comb(len(outside), r)
        exact = r == 1 or (r == 2 and size <= exact_limit)
        if exact:
            candidates = shell(evaluate.k, outside, r)
        else:
            candidates = set()
            for parent in frontier:
                for removed in set(parent) & set(evaluate.baseline):
                    for added in set(outside) - set(parent):
                        candidates.add(tuple(sorted(set(parent) - {removed} | {added})))
            candidates = iter(sorted(candidates))
        ranked = []
        before = len(evaluate.cache)
        budget = 0
        for subset in candidates:
            value = evaluate(subset)['J']
            budget += 1
            if value < evaluate(best)['J']:
                best = subset
            ranked.append((value, subset))
            # Bounded retained beam; exact enumeration itself is streamed.
            if len(ranked) > 2 * beam_width:
                ranked = sorted(ranked)[:beam_width]
        frontier = [s for _, s in sorted(ranked)[:beam_width]]
        cumulative_exact = cumulative_exact and exact
        result.append(dict(r=r, cutoff=cutoff or 'full', outside_count=len(outside),
                           shell_size=size, shell_exact=exact,
                           method='exact' if cumulative_exact else 'beam_approximate',
                           B=budget, new_forward_calls=len(evaluate.cache)-before,
                           best_subset=best, J=evaluate(best)['J'],
                           G=evaluate(evaluate.baseline)['J']-evaluate(best)['J']))
    return result


def unrank_combination(items, r, index):
    result = []
    start = 0
    for left in range(r, 0, -1):
        for pos in range(start, len(items)):
            count = comb(len(items)-pos-1, left-1)
            if index < count:
                result.append(items[pos])
                start = pos + 1
                break
            index -= count
    return result


def matched_random(evaluate, search_rows, repeats=20, seed=42):
    """Uniform unique subsets per shell, matching every shell's exact budget.

    Shell 1 is already exhaustively known. Both cumulative best-of-B paths share
    that reference; shell r additionally reports its own best. Sampling by
    combinatorial index avoids rejection loops near exhaustive budgets.
    """
    if repeats < 1:
        raise ValueError('Random repeats must be positive')
    rng = random.Random(seed)
    rows = []
    if not search_rows:
        return rows
    cutoff = search_rows[0]['cutoff']
    outside = list(range(evaluate.k, evaluate.n if cutoff == 'full' else min(cutoff, evaluate.n)))
    for rep in range(repeats):
        best = tuple(search_rows[0]['best_subset'])
        cumulative_b = search_rows[0]['B']
        for search in search_rows[1:]:
            r, budget = search['r'], search['B']
            additions = comb(len(outside), r)
            shell_best = None
            before = len(evaluate.cache)
            total = search['shell_size']
            if total <= sys.maxsize:
                sampled = rng.sample(range(total), budget)
            else:
                # Floyd sampling supports combinatorial spaces larger than
                # Python's sequence length limit without materializing them.
                sampled = set()
                for upper in range(total-budget, total):
                    draw = rng.randrange(upper+1)
                    sampled.add(upper if draw in sampled else draw)
                sampled = sorted(sampled)
            for idx in sampled:
                remove = unrank_combination(list(range(evaluate.k)), r, idx // additions)
                add = unrank_combination(outside, r, idx % additions)
                subset = tuple(sorted(set(evaluate.baseline)-set(remove) | set(add)))
                if shell_best is None or evaluate(subset)['J'] < evaluate(shell_best)['J']:
                    shell_best = subset
                if evaluate(subset)['J'] < evaluate(best)['J']:
                    best = subset
            cumulative_b += budget
            rows.append(dict(repeat=rep, r=r, cutoff=cutoff, B=budget,
                             cumulative_B=cumulative_b,
                             new_forward_calls=len(evaluate.cache)-before,
                             J=evaluate(best)['J'], best_subset=best,
                             shell_J=evaluate(shell_best)['J'],
                             G=evaluate(evaluate.baseline)['J']-evaluate(best)['J']))
    return rows


def conditional_stats(gains, baseline_j, epsilon_num, relative=(0, .005, .01, .02)):
    """Practical threshold = max(numerical tolerance, q * abs(J0))."""
    if epsilon_num < 0 or any(q < 0 for q in relative):
        raise ValueError('Thresholds must be nonnegative')
    scene = dict(G1=max(0., float(gains.max())) if gains.size else 0.)
    columns = []
    for col in range(gains.shape[1]):
        values = gains[:, col]
        columns.append(dict(mean_gain=float(values.mean()), median_gain=float(np.median(values)),
                            max_gain=float(values.max())))
    for q in relative:
        threshold = max(epsilon_num, q * abs(baseline_j))
        name = f'P_beneficial_{q:g}'
        scene[name] = float((gains > threshold).mean()) if gains.size else None
        for col, row in enumerate(columns):
            row[name] = float((gains[:, col] > threshold).mean())
    return scene, columns
