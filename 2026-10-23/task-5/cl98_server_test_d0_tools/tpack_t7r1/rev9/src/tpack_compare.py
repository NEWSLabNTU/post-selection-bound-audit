#!/usr/bin/env python3
"""CL v0.98 T4-T6 comparison step: the existing compare_runs functions over run directories on the server, one JSON line out, exit 0 only with no difference.
runs: two independent runs (T4).  resume: a resumed run against the uninterrupted one from its first epoch on (T5, T6), with the main chain of the bound roots.
milestone: the step log and two saved states of one run across a learning-rate milestone: the rate a step used kept apart from the scheduler state after its step, not the epoch label.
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


def compare_milestone(spec, loader=None):
    """(differences, table, saved).  Expected values from the bound 2.6.6 sources (training_epoch_loop.py a423e932 lines 360-362 before line 375; fit_loop.py abdd453b lines 482-491):
    the epoch-interval step comes as the last batch finishes, before that batch's on_train_batch_end and before on_train_epoch_end; line 491's second call touches only plateau schedulers.
    So, for 1-based epoch E: rows before the last batch show the rate those steps used, and last_epoch E-1.  The last row, and the checkpoint saved at the end of E, show the scheduler
    after its step: last_epoch E and the rate of epoch E+1.  The last batch's own rate is in no row; no scheduler step comes between the row before it and its optimizer step.
    The interval is not assumed: a per-step or absent scheduler step shows here as a wrong last_epoch.  Not the epoch label alone: actual steps, rate and state."""
    rows = lines(spec['run_a'], 'step_log_rank0.jsonl')
    differences, table, saved = [], [], []
    per_epoch = spec['steps_per_epoch']
    if per_epoch < 2:
        differences.append({'path': 'steps', 'what': 'one step per epoch leaves no row with the rate actually used'})
    if [(r['epoch'], r.get('batch_idx')) for r in rows] != [(e, b) for e in range(1, spec['final_epoch'] + 1) for b in range(per_epoch)]:
        differences.append({'path': 'steps', 'what': 'not %d steps in each of %d epochs' % (per_epoch, spec['final_epoch'])})
    if [r.get('global_step') for r in rows] != list(range(rows[0].get('global_step', 0), rows[0].get('global_step', 0) + len(rows))) if rows else True:
        differences.append({'path': 'global_step', 'what': 'optimizer steps are not counted one by one'})
    base = None

    def rate_of(epoch):
        return base if epoch <= spec['milestone'] else base * spec['gamma']
    for row in rows:
        rates = {float.fromhex(x) for x in row['lr_hex']}
        states = row['scheduler_states']
        if len(rates) != 1 or len(states) != 1:
            differences.append({'path': 'lr_hex', 'what': 'not one rate and one scheduler', 'epoch': row['epoch']})
            continue
        rate = rates.pop()
        if base is None:
            base = rate
        after_step = row.get('batch_idx') == per_epoch - 1
        want = rate_of(row['epoch'] + 1 if after_step else row['epoch'])
        if rate != want:
            differences.append({'path': 'lr_hex', 'what': 'rate %r, expected %r' % (rate, want), 'epoch': row['epoch'], 'batch_idx': row.get('batch_idx')})
        want_state = row['epoch'] if after_step else row['epoch'] - 1
        if states[0].get('last_epoch') != want_state:
            differences.append({'path': 'scheduler_states', 'what': 'last_epoch %r, expected %d' % (states[0].get('last_epoch'), want_state), 'epoch': row['epoch'], 'batch_idx': row.get('batch_idx')})
        if row.get('batch_idx') == 0:
            table.append({'epoch': row['epoch'], 'global_step': row.get('global_step'), 'lr_used': row['lr_hex'][0], 'last_epoch_while_training': states[0].get('last_epoch')})
        elif after_step and table:
            table[-1].update(last_row_lr_after_step=row['lr_hex'][0], last_row_last_epoch=states[0].get('last_epoch'))
    paths = cr.checkpoint_paths_by_epoch(spec['lineage_a'])
    load = loader or cr._default_loader
    for epoch in spec['saved_state_epochs']:
        found = paths.get(epoch, [])
        if len(found) != 1 or base is None:
            differences.append({'path': 'saved_state', 'what': 'epoch %d: %d checkpoints' % (epoch, len(found))})
            continue
        state = load(found[0])
        meta, schedulers = state.get('cl89_meta') or {}, state.get('lr_schedulers') or []
        row = {'epoch': epoch, 'lr_after_step': meta.get('lr_hex'), 'last_epoch': meta.get('scheduler_last_epoch'),
               'lr_schedulers_last_epoch': [x.get('last_epoch') for x in schedulers], 'lr_schedulers_last_lr': [x.get('_last_lr') for x in schedulers]}
        saved.append(row)
        want = rate_of(epoch + 1)
        if row['last_epoch'] != [epoch] or row['lr_schedulers_last_epoch'] != [epoch]:
            differences.append({'path': 'saved_state', 'what': 'epoch %d saved last_epoch %r / %r, expected %d' % (epoch, row['last_epoch'], row['lr_schedulers_last_epoch'], epoch)})
        if row['lr_after_step'] != [want.hex()] or row['lr_schedulers_last_lr'] != [[want]]:
            differences.append({'path': 'saved_state', 'what': 'epoch %d saved rate %r / %r, expected %r' % (epoch, row['lr_after_step'], row['lr_schedulers_last_lr'], want)})
    return differences, table, saved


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
        differences, table, saved = compare_milestone(spec)
        result = {'differences': differences, 'lr_by_epoch': table, 'saved_states': saved, 'conclusion': 'seen on this one run; proves nothing about other batch sizes or epochs'}
    else:
        print(json.dumps({'error': 'unknown mode %r' % spec['mode']}))
        return 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, default=repr))
    return 0 if not result['differences'] else 1


if __name__ == '__main__':
    sys.exit(main())
