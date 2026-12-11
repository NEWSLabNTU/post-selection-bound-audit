# -*- coding: utf-8 -*-
"""CL107 formal v3, local index-level order audit.  Reads local evidence files only; no network, no write except the optional --out (exclusive).

Ruled 2026-11-08 (user): identity is not resolved here.  Exposure rows carry dataset indices only, so this audit checks indices, not identities:
  (1) each epoch's indices, concatenated in (batch_idx) order, are exactly 0..N-1 in sequence;
  (2) epoch 2 equals epoch 1 (and every later epoch equals epoch 1);
  (3) each index appears exactly once per epoch;
  (4) the sampler record in run_events.jsonl (sampler class, set_epoch, workers, drop_last, shuffle-related fields).
An epoch with fewer than N indices is reported as a prefix: (1) and (3) are checked on what is there, and it is marked incomplete.
That the index order equals the registered manifest 3ffda6be... rests only on the run's own dataset_built manifest_sha256, which is
reported, not proven here.
argv: audit_order_v3.py --exposure <exposure_rank0.jsonl> --events <run_events.jsonl> [--samples 705832] [--batch 128] [--out <json>]
Exit: 0 no problem found (a prefix may still be incomplete); 1 a problem; 2 argv or unreadable input."""
import argparse
import hashlib
import json
import sys

REGISTERED_MANIFEST = '3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e'
EXPECTED_SAMPLER = 'torch.utils.data.sampler.SequentialSampler'
EXPECTED_BATCH_SAMPLER = 'torch.utils.data.sampler.BatchSampler'


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def audit_exposure(path, n, batch):
    """One pass over the file.  Per epoch: next expected index, duplicates/out-of-order, a running digest for the epoch-to-epoch compare."""
    epochs = {}
    problems = []
    with open(path, 'rb') as fh:
        for line_no, raw in enumerate(fh, 1):
            if not raw.strip():
                continue
            try:
                row = json.loads(raw)
            except ValueError:
                problems.append('line %d: not JSON' % line_no)
                continue
            if row.get('rank') != 0:
                problems.append('line %d: rank %r, not 0' % (line_no, row.get('rank')))
            ep, b, idx = row.get('epoch'), row.get('batch_idx'), row.get('indices')
            if not isinstance(ep, int) or not isinstance(b, int) or not isinstance(idx, list) or not all(isinstance(i, int) for i in idx):
                problems.append('line %d: epoch/batch_idx/indices missing or not integers' % line_no)
                continue
            e = epochs.setdefault(ep, {'rows': 0, 'next_batch': 0, 'next_index': 0, 'count': 0, 'first_break': None, 'seen_out_of_range': 0,
                                       'short_batches': [], 'digest': hashlib.sha256(), 'first_line': line_no, 'last_global_step': None})
            if b != e['next_batch'] and e['first_break'] is None:
                e['first_break'] = {'line': line_no, 'what': 'batch_idx %d where %d was expected' % (b, e['next_batch'])}
            e['next_batch'] = b + 1
            if len(idx) != batch:
                e['short_batches'].append({'batch_idx': b, 'size': len(idx)})
            for i in idx:
                if not 0 <= i < n:
                    e['seen_out_of_range'] += 1
                if i != e['next_index'] and e['first_break'] is None:
                    e['first_break'] = {'line': line_no, 'batch_idx': b, 'what': 'index %d at position %d' % (i, e['count'])}
                e['next_index'] = i + 1
                e['count'] += 1
            e['digest'].update(json.dumps(idx, separators=(',', ':')).encode('ascii') + b'\n')
            e['rows'] += 1
            e['last_global_step'] = row.get('global_step')
    out = {}
    full_rows = -(-n // batch)
    for ep in sorted(epochs):
        e = epochs[ep]
        complete = e['count'] == n
        allowed_short = [s for s in e['short_batches'] if not (complete and s['batch_idx'] == full_rows - 1 and s['size'] == n - batch * (full_rows - 1))]
        p = []
        if e['first_break'] is not None:
            p.append('order: %s' % json.dumps(e['first_break']))
        if e['seen_out_of_range']:
            p.append('%d indices outside 0..%d' % (e['seen_out_of_range'], n - 1))
        if e['count'] > n:
            p.append('%d indices, more than N=%d' % (e['count'], n))
        if allowed_short:
            p.append('batches of another size than %d: %s' % (batch, allowed_short[:5]))
        # In-sequence 0..count-1 with no break means each index once: (1) implies (3) for the part that is there.
        once = e['first_break'] is None and not e['seen_out_of_range']
        out[ep] = {'rows': e['rows'], 'indices': e['count'], 'complete': complete, 'expected_rows_full': full_rows, 'last_global_step': e['last_global_step'],
                   'in_sequence_0_to_count_minus_1': e['first_break'] is None, 'each_index_once': once if complete else ('prefix_only' if once else False),
                   'digest_of_rows': e['digest'].hexdigest(), 'problems': p}
        problems += ['epoch %d: %s' % (ep, x) for x in p]
    return out, problems


def compare_epochs(per_epoch):
    """Epoch k against epoch 1.  Since each epoch must be exactly 0..N-1 in order, equal complete epochs have equal row digests."""
    res, problems = {}, []
    if 1 not in per_epoch:
        return {'note': 'no epoch 1 rows'}, []
    one = per_epoch[1]
    for ep, e in per_epoch.items():
        if ep == 1:
            continue
        if e['complete'] and one['complete']:
            same = e['digest_of_rows'] == one['digest_of_rows']
            res[ep] = {'equal_to_epoch_1': same}
            if not same:
                problems.append('epoch %d differs from epoch 1' % ep)
        else:
            # A partial epoch that is in sequence from 0 is a prefix of epoch 1 exactly when epoch 1 is in sequence too.
            pref = e['in_sequence_0_to_count_minus_1'] and one['in_sequence_0_to_count_minus_1']
            res[ep] = {'equal_to_epoch_1': 'not_decidable_incomplete', 'prefix_consistent_with_epoch_1': bool(pref)}
            if not pref:
                problems.append('epoch %d (partial) is not a prefix of epoch 1' % ep)
    if len(per_epoch) == 1:
        res['note'] = 'only epoch %d present; the epoch 2 = epoch 1 check needs epoch 2 rows' % next(iter(per_epoch))
    return res, problems


def sampler_record(path):
    rows = []
    with open(path, 'rb') as fh:
        for raw in fh:
            if raw.strip():
                rows.append(json.loads(raw))
    by_kind = {}
    for r in rows:
        by_kind.setdefault(r.get('kind'), []).append(r)
    problems = []
    sam = by_kind.get('sampler_record') or []
    built = by_kind.get('dataset_built') or []
    rec = sam[0] if len(sam) == 1 else None
    if rec is None:
        problems.append('sampler_record rows: %d, expected 1' % len(sam))
    else:
        if rec.get('sampler_class') != EXPECTED_SAMPLER:
            problems.append('sampler_class %r, expected %s' % (rec.get('sampler_class'), EXPECTED_SAMPLER))
        if rec.get('batch_sampler_class') != EXPECTED_BATCH_SAMPLER:
            problems.append('batch_sampler_class %r, expected %s' % (rec.get('batch_sampler_class'), EXPECTED_BATCH_SAMPLER))
        if rec.get('has_set_epoch') is not False:
            problems.append('has_set_epoch %r: an epoch-wise reshuffle hook is present' % rec.get('has_set_epoch'))
        if rec.get('loader_drop_last') is not False:
            problems.append('loader_drop_last %r, expected False' % rec.get('loader_drop_last'))
    manifest = [b.get('manifest_sha256') for b in built]
    if manifest != [REGISTERED_MANIFEST]:
        problems.append('dataset_built manifest_sha256 %r, registered %s' % (manifest, REGISTERED_MANIFEST))
    return {'sampler_record': rec, 'dataset_built': built, 'manifest_equals_registered': manifest == [REGISTERED_MANIFEST],
            'note': 'manifest equality is the run\'s own record; this audit does not read the manifest'}, problems


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--exposure', required=True)
    ap.add_argument('--events', required=True)
    ap.add_argument('--samples', type=int, default=705832)
    ap.add_argument('--batch', type=int, default=128)
    ap.add_argument('--out')
    a = ap.parse_args(argv)
    try:
        inputs = {'exposure': {'path': a.exposure, 'sha256': sha_file(a.exposure)}, 'events': {'path': a.events, 'sha256': sha_file(a.events)}}
        per_epoch, p1 = audit_exposure(a.exposure, a.samples, a.batch)
        cmp_res, p2 = compare_epochs(per_epoch)
        sam, p3 = sampler_record(a.events)
    except (OSError, ValueError) as exc:
        print('unreadable input: %r' % exc)
        return 2
    problems = p1 + p2 + p3
    report = {'tool': 'audit_order_v3.py', 'scope': 'index level only (ruled 2026-11-08); identities are not resolved', 'samples': a.samples, 'batch': a.batch, 'inputs': inputs,
              'epochs': {str(k): v for k, v in per_epoch.items()}, 'epoch_compare': {str(k): v for k, v in cmp_res.items()}, 'sampler': sam, 'problems': problems,
              'passed': not problems, 'complete_epochs': [k for k, v in per_epoch.items() if v['complete']]}
    text = json.dumps(report, indent=1, ensure_ascii=False, sort_keys=True)
    if a.out:
        with open(a.out, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(text + '\n')
    print(text)
    return 0 if not problems else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
