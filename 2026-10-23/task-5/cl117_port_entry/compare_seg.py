"""CL117: compare the first N steps of two runs byte for byte: loss_dtype, loss_hex, lr_hex and each batch's sample identities.  No tolerance.

  python -B compare_seg.py --a-steps A_STEP_LOG --a-exposure A_EXPOSURE --a-manifest A_MANIFEST
                           --b-steps B_STEP_LOG --b-exposure B_EXPOSURE --b-manifest B_MANIFEST [--steps 123] --out OUT_PREFIX
A step log row is compared as it was written (the JSON fields named above, their JSON text compared exactly); the identity of a batch is the
list of manifest lines (root, artifact SHA, h5 name, record key) at the batch's dataset indices, compared as bytes.  Writes OUT_PREFIX.json and
OUT_PREFIX.md, exclusively; prints the verdict line.  Exit 0 when all N steps are identical, 1 when they differ, 2 when an input is short."""
import argparse
import hashlib
import json
import sys

FIELDS = ('loss_dtype', 'loss_hex', 'lr_hex')


def read_lines(path):
    with open(path, 'rb') as handle:
        return handle.read().split(b'\n')


def rows(path, n):
    out = [json.loads(x) for x in read_lines(path) if x.strip()]
    return out[:n], len(out)


def compare(a, b, n):
    a_steps, a_n = rows(a['steps'], n)
    b_steps, b_n = rows(b['steps'], n)
    a_exp, _ = rows(a['exposure'], n)
    b_exp, _ = rows(b['exposure'], n)
    a_man = [x for x in read_lines(a['manifest']) if x]
    b_man = [x for x in read_lines(b['manifest']) if x]
    short = [name for name, got in (('a steps', len(a_steps)), ('b steps', len(b_steps)), ('a exposure', len(a_exp)), ('b exposure', len(b_exp))) if got < n]
    table, first = [], None
    for k in range(min(len(a_steps), len(b_steps), len(a_exp), len(b_exp))):
        sa, sb, ea, eb = a_steps[k], b_steps[k], a_exp[k], b_exp[k]
        row = {'step': k + 1, 'epoch_batch_a': [sa.get('epoch'), sa.get('batch_idx')], 'epoch_batch_b': [sb.get('epoch'), sb.get('batch_idx')]}
        for f in FIELDS:
            row[f] = json.dumps(sa.get(f), sort_keys=True) == json.dumps(sb.get(f), sort_keys=True)
        row['indices'] = ea.get('indices') == eb.get('indices')
        try:
            ida = b'\n'.join(a_man[i] for i in ea['indices'])
            idb = b'\n'.join(b_man[i] for i in eb['indices'])
            row['identities'] = ida == idb
            row['identities_sha256'] = [hashlib.sha256(ida).hexdigest()[:16], hashlib.sha256(idb).hexdigest()[:16]]
        except (IndexError, KeyError, TypeError):
            row['identities'] = False
            row['identities_sha256'] = None
        row['loss_hex_a'], row['loss_hex_b'] = sa.get('loss_hex'), sb.get('loss_hex')
        row['same'] = all(row[f] for f in FIELDS) and row['indices'] and row['identities'] and row['epoch_batch_a'] == row['epoch_batch_b']
        if not row['same'] and first is None:
            first = {'step': k + 1, 'fields': [f for f in FIELDS + ('indices', 'identities') if not row[f]] + (['epoch_batch'] if row['epoch_batch_a'] != row['epoch_batch_b'] else []),
                     'a': {f: sa.get(f) for f in FIELDS}, 'b': {f: sb.get(f) for f in FIELDS}}
        table.append(row)
    same = not short and first is None and len(table) == n
    if short:
        verdict = 'inputs short: %s' % short
    elif same:
        verdict = '前 %d 步逐字节一致' % n
    else:
        verdict = '第 %d 步起不一致，字段为 %s' % (first['step'], '、'.join(first['fields']))
    return {'steps': n, 'verdict': verdict, 'identical': same, 'short': short, 'first_difference': first, 'rows_available': {'a': a_n, 'b': b_n},
            'differing_steps': [r['step'] for r in table if not r['same']], 'table': table}


def markdown(result, labels):
    out = ['# compare_seg：%s 对 %s，前 %d 步' % (labels[0], labels[1], result['steps']), '', '结论：' + result['verdict'], '',
           '| 步 | epoch/batch | loss_dtype | loss_hex | lr_hex | 样本下标 | 样本身份 | loss_hex（%s / %s） |' % labels, '|---|---|---|---|---|---|---|---|']
    for r in result['table']:
        mark = lambda v: '同' if v else '**异**'
        out.append('| %d | %s | %s | %s | %s | %s | %s | %s / %s |' % (r['step'], '%s/%s' % tuple(r['epoch_batch_a']), mark(r['loss_dtype']), mark(r['loss_hex']), mark(r['lr_hex']),
                                                                     mark(r['indices']), mark(r['identities']), r['loss_hex_a'], r['loss_hex_b']))
    return '\n'.join(out) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser()
    for side in ('a', 'b'):
        for kind in ('steps', 'exposure', 'manifest'):
            ap.add_argument('--%s-%s' % (side, kind), required=True)
        ap.add_argument('--%s-label' % side, default=side)
    ap.add_argument('--steps', type=int, default=123)
    ap.add_argument('--out', required=True)
    args = ap.parse_args(argv)
    side = lambda s: {k: getattr(args, '%s_%s' % (s, k)) for k in ('steps', 'exposure', 'manifest')}
    result = compare(side('a'), side('b'), args.steps)
    result['inputs'] = {s: {k: {'path': v, 'sha256': hashlib.sha256(open(v, 'rb').read()).hexdigest()} for k, v in side(s).items()} for s in ('a', 'b')}
    result['labels'] = [args.a_label, args.b_label]
    with open(args.out + '.json', 'x', encoding='utf-8', newline='\n') as handle:
        json.dump(result, handle, ensure_ascii=False, indent=1, sort_keys=True)
    with open(args.out + '.md', 'x', encoding='utf-8', newline='\n') as handle:
        handle.write(markdown(result, (args.a_label, args.b_label)))
    print(result['verdict'])
    return 2 if result['short'] else 0 if result['identical'] else 1


if __name__ == '__main__':
    sys.exit(main())
