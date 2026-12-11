#!/usr/bin/env python3
"""CL v0.98 T8 read-back step: on the CPU, reading only, one JSON line out, exit 0 only with no problem.
First the saved state of epoch 1, through the entry's own recovery check: the fields a resume would need, the binding, the epoch.  No resume is made and nothing is loaded into a model.
Then the dataset order, replayed: the seed, then one shuffle per root of what file_list.pkl holds, the same call base_dataset line 528 makes, against the numpy states the run recorded and the record keys of its manifest.  This binds the order to the seed instead of taking the manifest's word for it."""
import argparse
import hashlib
import json
import pickle
import sys

import entry_checkpoint
import entry_determinism
import lineage_check


def source_digest(run_dir):
    with open(run_dir + '/run_record.json', encoding='utf-8') as handle:
        return hashlib.sha256(json.dumps(json.load(handle)['source_sha256'], sort_keys=True).encode()).hexdigest()


def check_state(torch, spec):
    """Returns (problems, facts).  Facts are names and counts, never tensors."""
    row, start = spec['checkpoint'], spec['run_start']
    expected = {'binding_config_sha256': start['binding_config_sha256'], 'manifest_sha256': start['manifest_sha256'], 'source_sha256': source_digest(spec['run_dir']), 'seed': spec['seed']}
    states = []

    def load(path):
        states.append(torch.load(path, map_location='cpu', weights_only=False))
        return states[-1]
    problems = list(entry_checkpoint.recovery_state_problems(load)(row['checkpoint_path'], row, expected))
    if lineage_check.sha256_file(row['checkpoint_path']) != row['checkpoint_sha256']:
        problems.append('the checkpoint differs from its completion line')
    state = states[-1]
    facts = {'keys': sorted(state), 'state_dict_entries': len(state.get('state_dict') or {}), 'optimizer_states': len(state.get('optimizer_states') or []), 'lr_schedulers': len(state.get('lr_schedulers') or []), 'epoch': state.get('epoch'), 'global_step': state.get('global_step')}
    rng = state.get('cl89_rng')
    facts['rng_sources'] = sorted(rng) if isinstance(rng, dict) else None
    want = set(spec['rng_sources'])
    if not isinstance(rng, dict) or set(rng) != want:
        problems.append('the saved RNG sources are %s, the GPU path saves %s' % (sorted(rng) if isinstance(rng, dict) else None, sorted(want)))
    meta = state.get('cl89_meta') or {}
    facts['meta'] = {k: meta.get(k) for k in ('epoch_completed', 'at_epoch_boundary', 'global_step', 'lightning_current_epoch', 'scheduler_last_epoch', 'lr_hex')}
    if meta.get('global_step') != row['global_step'] or state.get('global_step') != row['global_step']:
        problems.append('the saved global step differs from the completion line')
    if meta.get('run_id') != row['run_id'] or meta.get('root_id') != row['root_id']:
        problems.append('the saved identity differs from the completion line')
    return problems, facts


def replay_order(np, spec):
    """Returns (problems, facts).  One state before each shuffle and one after, against the trace; then the keys in order against the manifest."""
    with open(spec['run_dir'] + '/run_events.jsonl', encoding='utf-8') as handle:
        trace = [e for e in (json.loads(x) for x in handle) if e.get('kind') == 'shuffle_trace'][0]
    with open(spec['run_dir'] + '/sample_manifest.jsonl', encoding='utf-8') as handle:
        manifest = [json.loads(x)['record_key'] for x in handle]
    calls, problems, order = trace['calls'], [], []
    np.random.seed(spec['seed'])
    if entry_determinism.numpy_state_sha(np) != trace['numpy_state_before_build']:
        return ['the state after the seed differs from the state the build began with: the order cannot be replayed'], {'replayed': False}
    if len(calls) != len(spec['roots']):
        return ['%d shuffle calls for %d roots' % (len(calls), len(spec['roots']))], {'replayed': False}
    for i, root in enumerate(spec['roots']):
        with open(root['file_list'], 'rb') as handle:
            items = list(pickle.load(handle).items())
        if entry_determinism.numpy_state_sha(np) != calls[i]['state_before']:
            problems.append('%s: the state before its shuffle differs' % root['root_id'])
        np.random.shuffle(items)  # the same call on the same kind of list, base_dataset.py lines 527-528
        if entry_determinism.numpy_state_sha(np) != calls[i]['state_after']:
            problems.append('%s: the state after its shuffle differs' % root['root_id'])
        order.extend(key for key, _info in items)
    if order != manifest:
        where = next((p for p, (a, b) in enumerate(zip(order, manifest)) if a != b), min(len(order), len(manifest)))
        problems.append('the replayed order differs from the manifest first at position %d' % where)
    return problems, {'replayed': True, 'samples': len(order), 'roots': len(spec['roots']), 'order_equal': order == manifest}


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--spec', required=True)
    args = parser.parse_args(argv)
    spec = json.loads(args.spec)
    problems, out = [], {}
    import numpy as np
    import torch
    for name, fn in (('state', lambda: check_state(torch, spec)), ('order', lambda: replay_order(np, spec))):
        try:
            found, facts = fn()
        except Exception as exc:  # a read that fails is a failed check, with its reason
            found, facts = ['%s not read: %r' % (name, exc)], None
        problems.extend(found)
        out[name] = {'problems': found, 'facts': facts}
    print(json.dumps(dict(out, problems=problems), sort_keys=True, default=repr))
    return 0 if not problems else 1


if __name__ == '__main__':
    sys.exit(main())
