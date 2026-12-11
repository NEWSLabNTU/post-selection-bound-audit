"""Read-only, label-free full key/content reconciliation after writer completion."""
import argparse
import hashlib
import json
import sqlite3
from collections import Counter
from pathlib import Path

import numpy as np


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(8 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def expected_actions(window, sample):
    base, outside = window['roster'], window['outside']
    yield 'S0', base, None, None
    slots = range(1, min(len(base), 2) if sample else len(base))
    for slot in slots:
        yield f'D:{slot}', base[:slot] + base[slot + 1:], base[slot], None
    for slot in slots:
        for index, actor in enumerate(outside[:1] if sample else outside):
            yield f'R:{slot}:{index}', base[:slot] + base[slot + 1:] + [actor], base[slot], actor
    for slot in slots:
        yield f'O:{slot}', base[:slot] + base[slot + 1:] + [base[slot]], base[slot], base[slot]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--ledger', type=Path, required=True)
    parser.add_argument('--index', type=Path, required=True)
    parser.add_argument('--model', required=True, choices=['ndpnet', 'densetnt'])
    parser.add_argument('--seed', type=int, required=True)
    parser.add_argument('--checkpoint-sha', required=True)
    parser.add_argument('--adapter-sha', required=True)
    parser.add_argument('--actions-sha', required=True)
    parser.add_argument('--sample', action='store_true')
    args = parser.parse_args()
    index_sha = sha(args.index)
    assert index_sha == '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
    windows = [json.loads(line) for line in args.index.read_text().splitlines()]
    assert len(windows) == len({w['window_id'] for w in windows}) == 5858
    if args.sample:
        windows = [next(w for w in windows if w['outside'] and len(w['roster']) > 2)]
    receipt = json.loads((args.ledger / 'receipt.json').read_text())
    database = args.ledger / 'predictions.sqlite'
    connection = sqlite3.connect(database.resolve().as_uri() + '?mode=ro', uri=True)
    connection.execute('PRAGMA query_only=ON')
    assert connection.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
    metadata = {k: json.loads(v) for k, v in connection.execute('SELECT key,value FROM metadata')}
    for key, value in dict(model=args.model, seed=args.seed,
                           checkpoint_sha256=args.checkpoint_sha,
                           adapter_sha256=args.adapter_sha,
                           action_code_sha256=args.actions_sha,
                           action_table_sha256=index_sha,
                           rehearsal=args.sample,
                           frame='WOMD world xy metres',
                           xy_dtype='<f8', xy_shape=[6, 60, 2], scores_dtype='<f8').items():
        assert metadata[key] == receipt[key] == value, key
    observed_windows = {row[0] for row in connection.execute('SELECT DISTINCT window_id FROM predictions')}
    assert observed_windows == {w['window_id'] for w in windows}
    counts = Counter()
    no_outside = 0
    for window in windows:
        expected = {key: (ids, outgoing, incoming) for key, ids, outgoing, incoming in expected_actions(window, args.sample)}
        seen = set()
        for row in connection.execute('SELECT model,seed,checkpoint_sha256,sdc_id,anchor,action,consumed_ids,outgoing,incoming,top_index,xy60,scores FROM predictions WHERE window_id=?', (window['window_id'],)):
            model, seed, checkpoint, sdc, anchor, action, ids, outgoing, incoming, top, xy, scores = row
            assert (model, seed, checkpoint, sdc, anchor) == (args.model, args.seed, args.checkpoint_sha, window['sdc_id'], 20)
            assert action not in seen and action in expected
            assert (json.loads(ids), outgoing, incoming) == expected[action]
            paths = np.frombuffer(xy, dtype='<f8').reshape(6, 60, 2)
            score = np.frombuffer(scores, dtype='<f8')
            assert score.shape == (6,) and np.isfinite(paths).all() and np.isfinite(score).all()
            assert top == int(score.argmax())
            seen.add(action)
            counts[action.split(':')[0]] += 1
        assert seen == set(expected), window['window_id']
        no_outside += not window['outside']
    if args.sample:
        assert counts == dict(S0=1, D=1, R=1, O=1)
    else:
        assert counts == dict(S0=5858, D=148468, R=2996460, O=148468)
        assert no_outside == 2611
    count = sum(counts.values())
    assert connection.execute('SELECT COUNT(*) FROM predictions').fetchone()[0] == count == receipt['predictions']
    connection.close()
    digest = sha(database)
    size = database.stat().st_size
    assert receipt['prediction_sha256'] == digest
    assert receipt['sqlite_bytes'] == size
    print(json.dumps(dict(result='PASS', model=args.model, seed=args.seed,
                          checkpoint_sha256=args.checkpoint_sha, sample=args.sample,
                          windows=len(windows), without_outside=no_outside,
                          counts=counts, predictions=count, sqlite_bytes=size,
                          sqlite_sha256=digest, index_sha256=index_sha)), flush=True)


if __name__ == '__main__':
    main()
