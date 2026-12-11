"""Verify stage index leaves and context counts against an already bound A inventory."""
import argparse
import json
from pathlib import Path

from build_a_release import Inventory, sha


def check(binding, digest):
    if sha(binding) != digest:
        raise ValueError('binding digest')
    b = json.loads(binding.read_bytes())
    if b['purpose'] != 'CL436-A' or b['mode'] != 'standin':
        raise ValueError('A binding required')
    inv = Inventory(b)
    cfg_path = inv.require(b['config']['path'], b['config']['sha256'])
    inv.verify()
    cfg = json.loads(cfg_path.read_bytes())

    def relative(root, name, digest, group):
        rel = Path(name)
        if rel.is_absolute() or '..' in rel.parts:
            raise ValueError('stage leaf outside its index root')
        return inv.require(str(Path(root) / rel), digest, group)

    cache = cfg['cache']
    idx = relative(cache['dir'], 'WINDOWS.jsonl', cache['index_sha256'], 'cache')
    rows = [json.loads(line) for line in idx.read_bytes().splitlines()]
    ordered = sorted((r['superset_index'], r['scenario_id']) for r in rows)
    if len(ordered) != cache['expected_n'] or len(ordered) != len({r[1] for r in ordered}):
        raise ValueError('cache census')
    stage_path = relative(cfg['formal_root'], *cfg['stage0'], group='stage0')
    stage_rows = [json.loads(line) for line in stage_path.read_bytes().splitlines()]
    by_id = {r['scenario_id']: r for r in stage_rows}
    if len(by_id) != len(stage_rows):
        raise ValueError('stage0 duplicates')
    for row in rows:
        mutable = relative(cache['dir'], row['meta_file'], row['meta_sha256'], 'cache')
        relative(cache['dir'], row['npz_file'], row['npz_sha256'], 'cache')
        m = json.loads(mutable.read_bytes())
        scene = by_id[row['scenario_id']]
        if m['scenario_id'] != row['scenario_id'] or len(scene['context']) != m['n_occ']:
            raise ValueError('stage0 context length')
    shard_count = 0
    for s in ('20261006', '20261007', '20261008'):
        group = 'original_' + s[-2:]
        ledger = cfg['ledgers'][s]
        lidx = relative(ledger['dir'], 'INDEX.json', ledger['index_sha256'], group)
        relative(ledger['dir'], 'HEADER.json', ledger['header_sha256'], group)
        relative(ledger['dir'], 'ACTION_IDENTITIES.jsonl', ledger['identities_sha256'], group)
        ledger_rows = json.loads(lidx.read_bytes())
        if sorted((r['superset_index'], r['scenario_id']) for r in ledger_rows) != ordered:
            raise ValueError('original ledger census')
        for row in ledger_rows:
            relative(ledger['dir'], row['file'], row['sha256'], group)
        shard_count += len(ledger_rows)
    return {'status': 'pass', 'context_full_length_mismatches': 0, 'cached': len(rows),
            'original_index_rows': shard_count, 'inventory_files': len(inv.leaves)}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('binding', type=Path)
    p.add_argument('sha256')
    args = p.parse_args()
    try:
        print(json.dumps(check(args.binding, args.sha256), sort_keys=True))
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(json.dumps({'status': 'refused', 'category': type(e).__name__}))
        raise SystemExit(1)
