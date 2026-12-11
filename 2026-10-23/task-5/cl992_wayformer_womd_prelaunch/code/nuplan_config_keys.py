#!/usr/bin/env python3
"""Print the keys of the three nuPlan Wayformer formal configs recorded in a 142 stdout record (lines starting with CONFIG).

usage: nuplan_config_keys.py STDOUT_TXT
For each key: whether the three seeds hold the same value, and a shortened value per seed when they differ or when the value
names a path, identity, device, application, stop path, budget or seed.  Reads one file; writes nothing."""
import json
import sys

WATCH = ('path', 'dir', 'root', 'identity', 'device', 'application', 'stop', 'budget', 'seed', 'phase', 'ledger', 'lineage',
         'gpu', 'bus', 'domain', 'segment', 'coverage', 'max_data_num', 'starting_frame', 'env')


def short(value, width=160):
    text = json.dumps(value, sort_keys=True, ensure_ascii=False)
    return text if len(text) <= width else text[:width] + '...(%d chars)' % len(text)


def main(path):
    configs = {}
    with open(path, encoding='utf-8') as handle:
        for line in handle:
            if not line.startswith('CONFIG '):
                continue
            _tag, seed, cfg_path, sha, body = line.rstrip('\n').split(' ', 4)
            configs[seed] = {'path': cfg_path, 'sha256': sha, 'doc': json.loads(body)}
    seeds = sorted(configs)
    print('SEEDS', seeds)
    for seed in seeds:
        print('CONFIG', seed, configs[seed]['path'], configs[seed]['sha256'], 'top-level keys', len(configs[seed]['doc']))
    keys = sorted(set().union(*(configs[s]['doc'].keys() for s in seeds)))
    for key in keys:
        values = [configs[s]['doc'].get(key, '<absent>') for s in seeds]
        same = all(v == values[0] for v in values)
        watched = any(w in key.lower() for w in WATCH)
        print('KEY %-40s %s' % (key, 'same' if same else 'DIFFERS'))
        if not same or watched:
            for seed, value in zip(seeds, values):
                print('    %s %s' % (seed, short(value)))


if __name__ == '__main__':
    main(sys.argv[1])
