"""PC. Build the walk inventory, the walk release and the pump config.
usage: python make_config.py TAG     (TAG such as walk01)
Only roots change in the inventory. The release is marked WALK and is no authorization."""
import hashlib
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
tag = sys.argv[1]
n = tag[4:]
OLD = {'241': '/home/thsxw/wf_nuplan_7b_241_a01', '142': '/tmp3/thsxw_wf/wf1206'}
NEW = {'241': '/home/thsxw/wf_nuplan_7b_walk_' + n, '142': '/tmp3/thsxw_wf/wf1206_walk_' + n}
src = T5 / 'cl1330_keyan10/wf/approval22/preflight13/install01/FUTURE_INVENTORY.proposal.json'
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == '7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
inv = json.loads(raw)


def swap(x, host):
    if isinstance(x, dict):
        return {k: swap(v, host) for k, v in x.items()}
    if isinstance(x, list):
        return [swap(v, host) for v in x]
    if isinstance(x, str) and (x == OLD[host] or x.startswith(OLD[host] + '/')):
        return NEW[host] + x[len(OLD[host]):]
    return x


out = {h: swap(inv[h], h) for h in ('241', '142')}
box = HERE / tag
box.mkdir(exist_ok=True)


def put(name, obj):
    b = (json.dumps(obj, sort_keys=True, separators=(',', ':')) + '\n').encode()
    p = box / name
    if p.exists():
        assert p.read_bytes() == b, 'another %s is there' % name
    else:
        p.write_bytes(b)
    return hashlib.sha256(b).hexdigest()


pin = put('inventory.json', out)
print('inventory', pin)
print('changed paths', sum(json.dumps(out[h]).count(NEW[h]) for h in out), 'old left', sum(json.dumps(out[h]).count(OLD[h] + '/') for h in out))
if (box / 'built241.json').exists():
    b = json.loads((box / 'built241.json').read_text())
    G = 10 ** 9
    seeds = ('s20261006', 's20261007', 's20261008')
    rel = dict(scope='Wayformer-nuPlan-7b', kind='WALK', truth_join=False, root=NEW, drive_label=tag,
               owner='WALK-' + tag + '-development-data-no-authorization', signed_at=b['signed_at'],
               item13_sha256='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6', inventory_sha256=pin,
               accepted_comparison=b['accepted_comparison'], prior=b['prior'],
               coordinator_clearance='WALK, card free or shared within memory', minimum_free_MiB=12000,
               required_free_bytes={'241': 5 * G, '142': 5 * G}, required_inodes={'241': 10000, '142': 10000},
               transfer_limit_bytes=dict(project=1 * G, **{s: 4 * G for s in seeds}),
               phases={'241': ['send_history'] + ['receive_' + s for s in seeds],
                       '142': ['receive_history'] + list(seeds) + ['send_' + s for s in seeds]})
    print('release', put('release.json', rel))
    item = T5 / 'cl_mainline_operations_20261222/WF7B_ITEM13_20261222_r2.md'
    assert hashlib.sha256(item.read_bytes()).hexdigest() == rel['item13_sha256']
    extra = {'inventory.json': str(box / 'inventory.json'), 'authority/item13.md': str(item)}
    put('expect.json', dict(windows=b['windows'], actions=b['actions']))
    put('pump_r2.json', dict(expect=str(box / 'expect.json'), tag=tag, root=NEW, python={h: out[h]['python'] for h in out}, release=str(box / 'release.json'),
                          extra={'142': extra, '241': extra}))
    print('config', box / 'pump_r2.json')
