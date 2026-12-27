"""Shows, for the first two rows of one SYNTHETIC actions.jsonl written by my own PC walk (window ids 'fixture...'),
the id, slots, outside, the action keys and the length of action_ade, to check whether a cross-seed transfer (contract
r3 K3a/K3b) can be computed after the read from the private rows alone.  Refuses any file whose first row id does not
start with 'fixture'.  Prints no ADE value.  usage: row_keys_01.py <actions.jsonl> [<second seed's actions.jsonl>]"""
import json, sys

def rows(path):
    with open(path, 'rb') as f:
        out = [json.loads(f.readline()) for _ in range(2)]
    for r in out:
        assert str(r['id']).startswith('fixture'), 'not a synthetic file'
    return out

a = rows(sys.argv[1])
for r in a:
    print('id', r['id'], 'slots', r['slots'], 'outside', r['outside'])
    print('  actions', len(r['actions']), r['actions'][:8], '...')
    print('  action_ade length', len(r['action_ade']), 'same as actions:', len(r['action_ade']) == len(r['actions']))
if len(sys.argv) > 2:
    b = rows(sys.argv[2])
    for x, y in zip(a, b):
        print('seed pair, window', x['id'] == y['id'], 'same action keys', x['actions'] == y['actions'],
              'same slots', x['slots'] == y['slots'], 'same outside', x['outside'] == y['outside'])
