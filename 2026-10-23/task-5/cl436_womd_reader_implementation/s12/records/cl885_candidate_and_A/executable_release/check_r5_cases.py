"""Execute the approved r5 fabricated case checks inside the later 241 A."""
import argparse
from dataclasses import replace
import json
from pathlib import Path
import statistics
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

from a_exec_common import FROZEN, PKG, SEEDS, frozen, linux, load, path, ref, require, sha
from a_control import ChildInvocation, consume_refusal, inspect_root
from cl131 import scoring as canonical
from womdr import endpoints as EP, launch_history as LH, provider, release, scoring, seed_main
from womdr.arms import EndpointCollector, selected_rows
from womdr.common import Stop
from womdr.writers import Writer


def reject(fn, exc=(ValueError, Stop)):
    try:
        fn()
    except exc:
        return
    raise ValueError('negative_case_was_accepted')


def close(actual, expected, tol):
    require(abs(actual - expected) <= tol, 'numerical_case')


def compare(summary, expected, tol):
    require(summary['support'] == len(expected) and summary['unit'] == 'mm', 'scene_support_or_unit')
    close(summary['point'], statistics.mean(expected), tol)
    close(summary['se_mm'], statistics.stdev(expected) / len(expected)**0.5, tol)


def oracle(cases, tol):
    es = canonical.load_ego_scorer(str(PKG / 'scorer'))
    observed, expected = [], []
    for i, item in enumerate(cases['original']):
        last, early = item['last_mm'], item['first29_mm']
        n = len(last)
        kinds, slots, candidates = [0, 1, 2, 2][:n], [-1, 1, 1, 1][:n], [-1, -1, 0, 1][:n]
        traj = np.zeros((n, 6, 30, 2))
        traj[:, 0, :29, 0] = np.asarray(early)[:, None] / 1000
        traj[:, 0, 29, 0] = np.asarray(last) / 1000
        traj[:, 1:, :, 0] = traj[:, 0:1, :, 0] + cases['alternate_mode_offset_mm'] / 1000
        arr = dict(a_type=np.array(kinds), o_slot=np.array(slots), i_index=np.array(candidates),
                   traj=traj, probs=np.tile(cases['weights'], (n, 1)), top1=np.zeros(n, dtype=int))
        out = scoring.score_ledger_window(canonical, es, arr, f'A_CASE_{i}', ('ego', 'occupied'),
                                          ('a', 'b') if n == 4 else (), np.zeros((30, 2)),
                                          np.ones(30, dtype=bool), per_mode=True, endpoint_rows=observed)
        require(np.all(out['top1'] == 0), 'first_argmax')
        if i == 0:
            require(out['wrow']['best_swap'] == 2, 'different_ade_winner')
        expected.append(item['metrics_mm'])
        for x, y in zip(observed[-1], expected[-1]):
            close(x, y, tol)
    n = len(expected)
    summaries = {}
    for key, got, want in zip(EP.NATIVE, zip(*observed), zip(*expected)):
        cell = EP.scene_summary(got, n)
        compare(cell, want, tol)
        # The E witness provides nonzero dispersion for the denominator negatives.
        wrong = dict(cell, se_mm=statistics.stdev(want) / sum(len(r['last_mm']) for r in cases['original'])**0.5)
        reject(lambda: compare(wrong, want, tol))
        wrong_pop = dict(cell, se_mm=statistics.pstdev(want) / n**0.5)
        reject(lambda: compare(wrong_pop, want, tol))
        summaries[key] = cell
    # The first case separates frame 29, mode 1, ADE winner and FDE winner.
    for col, wrong in ((0, 31 + cases['original'][0]['last_mm'][0]),
                       (1, cases['original'][0]['last_mm'][0] - cases['original'][0]['last_mm'][2]),
                       (2, cases['original'][1]['last_mm'][0] - cases['original'][1]['last_mm'][1])):
        if col == 2:
            reject(lambda: close(wrong, expected[1][col], tol))
        else:
            reject(lambda: close(wrong, expected[0][col], tol))
    early = cases['original'][0]['first29_mm']
    reject(lambda: close(max(0, early[0] - min(early[2:])), expected[0][1], tol))
    reject(lambda: compare(EP.scene_summary([r[0] for j, r in enumerate(observed) if j != 1], n - 1),
                           [r[0] for r in expected], tol))
    return summaries


def selected_and_w(cases, native, work, tol):
    inp = cases['w']
    n = len(inp['rout_mm'])
    rout, corr = np.zeros((n, 30, 2)), np.zeros((n, 30, 2))
    rout[:, 29, 0], corr[:, 29, 0] = np.asarray(inp['rout_mm']) / 1000, np.asarray(inp['c6_mm']) / 1000
    acts = {}
    for k in range(n):
        values = np.zeros((4, 30, 2))
        values[2, 29, 0] = 0.08
        values[3, 29, 0] = inp['chosen_displacement_mm'][k] / 1000
        acts[k] = {'kind': np.array([0, 1, 2, 2]), 'Y': values}
    res = SimpleNamespace(acted={'S|F0': np.array(inp['acted'])}, s_choice=np.array(inp['submenu']))
    selected = selected_rows(res, acts, n, 2)
    require(selected.tolist() == inp['keys'], 'S_full_action_row')
    for row, number in ((0, inp['keys'][0] - 1), (1, 2)):
        mutated = selected.copy()
        mutated[row] = number
        reject(lambda: require(mutated.tolist() == inp['keys'], 'S_full_action_row'))

    collector = EndpointCollector()
    collector.update(Rout=rout, c6_out=corr, unused=acts)
    require(not np.shares_memory(collector.rout, rout) and not np.shares_memory(collector.correction, corr),
            'owned_frame_copies')
    paired = collector.paired(acts, selected, n)
    collector.clear()
    require(collector.rout is None and collector.correction is None, 'observer_cleanup')
    want = dict(zip(EP.PAIRS, (inp['w4_mm'], inp['w2_mm'])))
    for key, arr in want.items():
        compare(paired[key], arr, tol)
    c = inp['rout_mm']
    n6 = [a - b for a, b in zip(c, inp['c6_mm'])]
    s = [a + b if on else a for a, b, on in zip(c, inp['chosen_displacement_mm'], inp['acted'])]
    for key, (left, right) in zip(EP.PAIRS, ((c, n6), (n6, s))):
        wrong = (statistics.variance(left) + statistics.variance(right))**0.5 / n**0.5
        reject(lambda: compare(dict(paired[key], se_mm=wrong), want[key], tol))
    reject(lambda: compare(dict(paired['W4_FDE'], point=-paired['W4_FDE']['point']), want['W4_FDE'], tol))
    reject(lambda: compare(paired['W4_FDE'], want['W2_FDE'], tol))
    bad_support = dict(paired['W4_FDE'], support=n - 1)
    reject(lambda: compare(bad_support, want['W4_FDE'], tol))
    wrong_alignment = EP.scene_summary((a - b for a, b in zip(c, n6[1:] + n6[:1])), n)
    reject(lambda: compare(wrong_alignment, want['W4_FDE'], tol))

    # Bind the actual production pooling path with two and three unequal seed means.
    for count in (1, 2, 3):
        passers = SEEDS[:count]
        products = {s: dict(native) for s in SEEDS}
        for s, offset in zip(passers, inp['offsets_mm']):
            products[s].update({k: EP.scene_summary((v + offset for v in want[k]), n) for k in EP.PAIRS})
        pooled = EP.pool(products, passers, n)
        require(pooled.keys() == (set(EP.PAIRS) if count > 1 else set()), 'pooled_scope')
        for key, cell in pooled.items():
            close(cell['point'], statistics.mean(want[key]) + statistics.mean(inp['offsets_mm'][:count]), tol)
            require(set(cell) == {'point', 'unit', 'support'} and cell['support'] == n, 'pooled_fields')
            reject(lambda: Writer(work).endpoint_json('joint/ENDPOINT_AGGREGATES.json',
                   {**pooled, key: dict(cell, se_mm=1)}, n))
        if count < 3:
            reject(lambda: EP.pool(products, SEEDS, n))
    small = EP.scene_summary(inp['w4_mm'][:4], 4)
    require(small == {'support': 4, 'suppressed_small_cell': True}, 'small_cell')
    for k in ('point', 'se_mm'):
        reject(lambda: EP.check_cell(dict(small, **{k: 1}), se=True, support=4))
    reject(lambda: Writer(work).csv(f'seed/{SEEDS[0]}/original/actions.csv', ['action_FDE_mm'], [[1.0]], 'KJ'))


def boundary(work):
    first, second, third = SEEDS
    this = work / 'case_run'
    part = this / 'run'
    part.mkdir(parents=True)
    annotation = work / 'fabricated_annotation.bin'
    with annotation.open('xb') as f:
        f.write(b'A')
    grant = dict(identity='annotation', path=str(annotation), operation='exists_regular_file')
    h = LH.LaunchHistory(str(work / 'check.jsonl'), this, 'seed', first, 'real')
    LH.annotation_exists(str(annotation), grant, '7'*64, h)
    lines = [json.loads(row) for row in h.path.read_bytes().splitlines()]
    require([r['event'] for r in lines] == ['entry', 'existence_begin', 'existence_result'] and
            lines[-1]['regular_file'] is True, 'existence_order')
    with patch.object(LH, 'regular_file') as metadata:
        reject(lambda: LH.annotation_exists(str(annotation), dict(grant, path=str(work / 'other')), '7'*64, h))
        with patch.object(h, 'append', side_effect=OSError('fabricated_write')):
            reject(lambda: LH.annotation_exists(str(annotation), grant, '7'*64, h), OSError)
        metadata.assert_not_called()
    token = release.VerifiedRelease(release._TOKEN, {'release_sha256': '7' * 64}, str(this), {}, {}, {}, {})
    with patch.object(provider.RealProvider, '_prepare') as setup:
        obj = provider.RealProvider(token, {}, str(part))
        baseline = provider.Boundary.real_lookups
        with patch.object(provider.os, 'fsync', side_effect=OSError('fabricated_fsync')):
            reject(lambda: list(obj.scan(first, [{'scenario_id': 'case'}])))
        setup.assert_not_called()
        require(provider.Boundary.real_lookups == baseline, 'lookup_after_record_failure')
    require((part / f'ACCESS_{first}.jsonl').is_file(), 'occupied_uncertain_write')
    with patch.object(provider.RealProvider, '_prepare') as setup:
        obj = provider.RealProvider(token, {}, str(part))
        reject(lambda: list(obj.scan(first, [])))
        setup.assert_not_called()

    def after_record():
        lines = (part / f'ACCESS_{second}.jsonl').read_bytes().splitlines()
        require(len(lines) == 1 and json.loads(lines[0])['attempt'] == 1, 'record_before_setup')
        return None, None

    with patch.object(provider.RealProvider, '_prepare', side_effect=after_record) as setup:
        obj = provider.RealProvider(token, {}, str(part))
        require(list(obj.scan(second, [])) == [], 'fabricated_empty_scan')
        setup.assert_called_once()

    # D control tests use another fresh fabricated root and the unchanged controller.
    other = work / 'refusal'
    other.mkdir()
    before = inspect_root(other)
    inv = ChildInvocation(other, str(second), 'standin', 1, 4)
    ident = inv.history_identity()
    rec = work / 'refusal.jsonl'
    with rec.open('x', encoding='utf-8') as f:
        f.write(json.dumps(dict(ident, ordinal=1, event='entry')) + '\n')
        f.write(json.dumps(dict(ident, ordinal=2, event='exit', exit_code=4, state='stopped',
                                clean_refusal=True, category='seed_order')) + '\n')
    dispositions = []
    require(consume_refusal(inv, before, rec, False, dispositions.append) == 'invocation_refused_before_claim',
            'clean_refusal')
    require(consume_refusal(inv, before, rec, None, dispositions.append) == 'claim_or_evidence_uncertain',
            'unknown_registry')
    require(consume_refusal(inv, before, rec, True, dispositions.append) == 'occupied_evaluation',
            'known_prior_claim')
    require(consume_refusal(replace(inv, root=this), inspect_root(this), rec, False, dispositions.append)
            == 'stop_run_after_access', 'post_access_stop')
    empty = work / 'elsewhere'
    empty.mkdir()
    require(consume_refusal(replace(inv, root=empty), inspect_root(empty), rec, False, dispositions.append)
            == 'claim_or_evidence_uncertain', 'wrong_run_root')
    state = seed_main.run_seed(third, {}, 'standin', str(other))
    require(state['stop']['category'] == 'seed_order' and not (other / 'run/STOP.json').exists()
            and not (other / 'run/STATUS.json').exists(), 'early_refusal_mutated_state')


def frozen_case():
    present = {p: sha(PKG / p) for p in FROZEN}
    frozen(present)
    for p, digest in present.items():
        changed = ('0' if digest[0] != '0' else '1') + digest[1:]
        reject(lambda: frozen({**present, p: changed}))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('cases', type=Path)
    p.add_argument('sha256')
    p.add_argument('work', type=Path)
    args = p.parse_args()
    linux()
    case = load(args.cases, args.sha256, 'CL436-A-immutable-cases-r5')
    work = path(args.work)
    work.mkdir()
    tol = case['tolerance_mm']
    native = oracle(case, tol)
    selected_and_w(case, native, work, tol)
    boundary(work)
    frozen_case()
    print(json.dumps({'status': 'pass', 'cases': ref(args.cases), 'groups': ['original_fde', 'paired_fde',
                     'action_key', 'small_cell_and_retention', 'refusal_and_record_order', 'frozen_bytes']},
                     sort_keys=True))
