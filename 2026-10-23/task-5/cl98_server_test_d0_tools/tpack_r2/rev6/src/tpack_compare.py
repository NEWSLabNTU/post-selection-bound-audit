#!/usr/bin/env python3
"""CL v0.98 T4-T6 comparison step: the existing compare_runs functions over run directories on the server, one JSON line out, exit 0 only with no difference.
runs: two independent runs (T4).  resume: a resumed run against the uninterrupted one from its first epoch on (T5, T6), with the main chain of the bound roots.
milestone: the step log of one run across a learning-rate milestone: actual optimizer steps, learning rate and scheduler state, not the epoch label.
A pass concludes only what compare_runs concludes: reproduced within this binding and this test range."""
import argparse
import json
import os
import sys

import compare_runs as cr
import lineage_check as lc


def lines(run_dir, name):
    with open(os.path.join(run_dir, name), encoding='utf-8') as handle:
        return [json.loads(x) for x in handle]


def compare_resume(spec, loader=None):
    """From spec['from_epoch'] on: every step row, every exposure row, every step's learning rate and scheduler state, and the final state.  The chain over the bound roots must run 1..final with no gap."""
    a, b, start, final = spec['run_a'], spec['run_b'], spec['from_epoch'], spec['final_epoch']
    differences = []
    steps_a, steps_b = lines(a, 'step_log_rank0.jsonl'), lines(b, 'step_log_rank0.jsonl')
    if [r for r in steps_a if r['epoch'] >= start] != [r for r in steps_b if r['epoch'] >= start]:
        differences.append({'path': 'step_log', 'what': 'resumed steps differ from the uninterrupted run'})
    differences.extend(cr.compare_lr_scheduler_by_step(steps_a, steps_b, from_epoch=start))
    if [r for r in lines(a, 'exposure_rank0.jsonl') if r['epoch'] >= start] != [r for r in lines(b, 'exposure_rank0.jsonl') if r['epoch'] >= start]:
        differences.append({'path': 'exposure', 'what': 'resumed sample sequence differs'})
    if not any(r['epoch'] >= start for r in steps_b):
        differences.append({'path': 'step_log', 'what': 'the resumed run has no step in the compared range'})
    rows = lc.load_bound_roots(spec['bound_roots'])['rows']
    differences.extend({'path': 'lineage', 'what': p} for p in lc.check_structure(rows))
    finals = [r for r in lc.checkpoints(rows) if r['epoch'] == final and r['root_id'] == spec['root_b']]
    if len(finals) != 1:
        differences.append({'path': 'lineage', 'what': 'the resumed root must register epoch %d once' % final})
        return differences
    chain = lc.main_chain(rows, finals[0]['checkpoint_sha256'])
    if [r['epoch'] for r in chain] != list(range(1, final + 1)):
        differences.append({'path': 'lineage', 'what': 'main chain epochs %s' % [r['epoch'] for r in chain]})
    differences.extend({'path': 'lineage', 'what': p} for p in lc.check_running_prefix(chain))
    theirs = cr.checkpoint_paths_by_epoch(spec['lineage_a']).get(final, [])
    if len(theirs) != 1:
        differences.append({'path': 'checkpoint', 'what': 'the uninterrupted run must register epoch %d once' % final})
        return differences
    load = loader or cr._default_loader
    differences.extend(cr.deep_compare(load(theirs[0]), load(finals[0]['checkpoint_path'])))
    return differences


def compare_milestone(spec):
    """(differences, table).  Every epoch has its steps, global_step counts them with no gap, the scheduler has stepped once per finished epoch, and the rate changes only after the milestone epoch, by exactly gamma.  A different result is a stop to look into, not a verdict on which side is wrong."""
    rows = lines(spec['run_a'], 'step_log_rank0.jsonl')
    differences, table = [], []
    per_epoch = spec['steps_per_epoch']
    if [r['epoch'] for r in rows] != [e for e in range(1, spec['final_epoch'] + 1) for _ in range(per_epoch)]:
        differences.append({'path': 'steps', 'what': 'not %d steps in each of %d epochs' % (per_epoch, spec['final_epoch'])})
    if [r.get('global_step') for r in rows] != list(range(rows[0].get('global_step', 0), rows[0].get('global_step', 0) + len(rows))) if rows else True:
        differences.append({'path': 'global_step', 'what': 'optimizer steps are not counted one by one'})
    base = None
    for row in rows:
        rates = {float.fromhex(x) for x in row['lr_hex']}
        states = row['scheduler_states']
        if len(rates) != 1 or len(states) != 1:
            differences.append({'path': 'lr_hex', 'what': 'not one rate and one scheduler', 'epoch': row['epoch']})
            continue
        rate = rates.pop()
        if base is None:
            base = rate
        want = base if row['epoch'] <= spec['milestone'] else base * spec['gamma']
        if rate != want:
            differences.append({'path': 'lr_hex', 'what': 'rate %r, expected %r' % (rate, want), 'epoch': row['epoch'], 'batch_idx': row.get('batch_idx')})
        if states[0].get('last_epoch') != row['epoch'] - 1:
            differences.append({'path': 'scheduler_states', 'what': 'last_epoch %r in epoch %d' % (states[0].get('last_epoch'), row['epoch'])})
        if row.get('batch_idx') == 0:
            table.append({'epoch': row['epoch'], 'global_step': row.get('global_step'), 'lr': row['lr_hex'][0], 'last_epoch': states[0].get('last_epoch')})
    return differences, table


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--spec', required=True)
    spec = json.loads(parser.parse_args(argv).spec)
    if spec['mode'] == 'runs':
        result = cr.compare_runs(spec['run_a'], spec['run_b'], spec['lineage_a'], spec['lineage_b'], spec['epochs'], spec.get('declared'))
    elif spec['mode'] == 'resume':
        differences = compare_resume(spec)
        result = {'differences': differences, 'excluded_paths': list(cr.VOLATILE_PATHS), 'conclusion': cr.CONCLUSION_PASS if not differences else cr.CONCLUSION_FAIL}
    elif spec['mode'] == 'milestone':
        differences, table = compare_milestone(spec)
        result = {'differences': differences, 'lr_by_epoch': table, 'conclusion': 'seen on this one run; proves nothing about other batch sizes or epochs'}
    else:
        print(json.dumps({'error': 'unknown mode %r' % spec['mode']}))
        return 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, default=repr))
    return 0 if not result['differences'] else 1


if __name__ == '__main__':
    sys.exit(main())
