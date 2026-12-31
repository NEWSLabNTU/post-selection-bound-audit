"""Host connector for the approved spawn body. No discovery and no inherited grant."""
from hashlib import sha256
import json
import os
import sys
from threading import Lock
from types import ModuleType

LIMITS = {
    'cl812_limits30h.py': 'a37742ce7c49bc3b28331c319d74fe5b9a498039697c2681beddb341017e26ca',
    'host30h_l.py': '47b8bb5e1674feea26ad07ba928ea4b8f878374f3f3ca504414b72bd14d2301b',
    'parent30h_l.py': '9f7ef2f266922fbf747468a231a24527cc9c1356cbe716e44c2023932a01fa7f',
}
NINE = {
    'release06.py': 'f2166f51f91ee23c05e6db5bc99b48178429d5eadd35de3f33f98cbcc148e710',
    'mount06.py': 'e610748d28eb4f865c1f6ec7215fcbad0aa767acac98d375d1648b67c3942764',
    'p09_load06.py': '0c7bf3e89eef2c428190b72bac8c47d277d0e2e5ca69e42952c2a62cb2310ede',
    'program_q7.py': 'c1090301b954b08bef4f7a480372a53a906bd7159da579d506b7fc01471d1765',
    'link_q5.py': '7bf593e9c1fb8a652b02827d0ce2d5fee70362178ac11af1bdeff139641226d2',
    'routes_q3.py': '198ffcdd08489afceefa1110df749c1bc1eb36ee1717bd7ee010140faa4414a0',
    'CATALOG_Q7.json': '8d33364cbc553ba9e7b408b49133f13c0b0061352dc6382feea8c12e1e782f02',
    'realbind.py': '4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48',
    'REVIEW.tsv': '3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0',
}
ATTACH = '324734b1e8009dbdee74f3b85e56583cda30b35a75fb48698e3f3255a04761c1'
INDEX = 'e87c4dbb67ab91e2731505aa20572f73e149cdc13c2ff2837a2164e966d9b9e1'
PEER = '25d73dd3cb3e435a56e217916abfd01293cd949479bfa608d0cdf900ce8ebd03'
SW01 = '86470b8bc607e1ba74c756ab6f56c550a17f45bb165cab5881ddb0d64d7ba82b'
SW02 = '780303bdf619cdd8c17d4d7a77f8e63acc613d1103a07357eba2c3638d1631da'
EXTRA = ('local29p.py', 'bounded_q.py', 'linux_q.py', 'live_q2.py')
SEED = 20261006


def need(ok):
    if not ok:
        raise RuntimeError('P09 host handoff unavailable')


def digest(raw):
    need(type(raw) is bytes and raw)
    return sha256(raw).hexdigest()


def fields(obj, names):
    need(type(obj) is dict and obj.keys() == set(names.split()))
    return obj.copy()


def image(raw, pins):
    need(type(raw) is dict and raw.keys() == pins.keys())
    result = raw.copy()
    for name, pin in pins.items():
        need(digest(result[name]) == pin)
    return result


def module(name, raw, expected):
    need(digest(raw) == expected)
    unit = ModuleType(name)
    exec(compile(raw, name+'.py', 'exec', dont_inherit=True), vars(unit))
    return unit


def material(packet):
    # First two are the actual ordinary return values from the two software owners.
    row = fields(packet, 'software_owner independent limits runtime protected reads spools')
    need(type(row['software_owner']) is tuple and type(row['independent']) is tuple)
    nine, base = row['software_owner']
    live = fields(base, 'installation peer_receipt identities approved actual index files')
    need(digest(live['installation']) == SW01 and digest(live['peer_receipt']) == SW02
         and digest(live['index']) == INDEX)
    sw1, sw2 = json.loads(live['installation']), json.loads(live['peer_receipt'])
    expected = tuple(tuple(sw1[n])+(sw1['uid'],) for n in ('root','code')) + (tuple(sw2['identity']),)
    need(live['identities'] == expected and live['actual'] == live['approved'] == tuple(sw2['roots']))
    listing = json.loads(live['index'])['modules']
    live['files'] = image(live['files'], {name: h for name, size, h in listing})
    manifest, other = row['independent']
    need(digest(manifest) == PEER and type(other) is dict and set(EXTRA) <= other.keys())
    pins = {name: h for h, name in (line.split() for line in manifest.decode('ascii').splitlines())}
    for name in other.keys() - set(EXTRA):
        need(name in live['files'] and other[name] == live['files'][name] and
             digest(other[name]) == pins[name])
    view = image({n: other[n] for n in EXTRA}, {n: pins[n] for n in EXTRA})
    runtime = row['runtime']
    need(type(runtime) is str and len(runtime) == 64)
    live.update(independent=(manifest, view), runtime=runtime)
    dirs = {k: row[k] for k in ('protected', 'reads', 'spools')}
    need(len(dirs['protected']) == 4 and all(type(group) is tuple for group in dirs.values()))
    for group in dirs.values():
        for triple in group:
            need(type(triple) is tuple and len(triple) == 3 and type(triple[0]) is str
                 and all(type(n) is int and n > 0 for n in triple[1:]))
    # Original _policy and _enter perform the authoritative kernel checks.
    return dict(software=image(row['limits'], LIMITS), image=image(nine, NINE), live=live, **dirs)


def in_child(pid, ppid, seed):
    need(all(type(i) is int for i in (pid, ppid, seed)) and seed == SEED and
         pid == os.getpid() and ppid > 1 and ppid == os.getppid())


def guarded(pid, ppid, seed, roots):
    in_child(pid, ppid, seed)
    limits = sys.modules.get('cl812_limits30h')
    need(limits is not None and limits._STATE == (pid, 'child', roots)
         and 'cl812_host30h_l' in sys.modules)


def bind_spool(transfer, spools, guard):
    need(callable(transfer))
    spent = Lock()

    def take(address, entry):
        need(spent.acquire(False))
        guard()
        ready, pins = transfer(address, entry)
        root = pins['root']
        if type(root) is not tuple:
            root = (root.path, root.device, root.inode)
        need(root in spools)
        guard()
        return ready, pins
    return take


def child_fields(data, runtime, spools, guard):
    via = 'holder' in data
    keys = 'plan parent_ids lifetime binding_bytes proof witness journal authority receive_seconds '
    result = fields(data, keys + ('holder transfer' if via else 'provider take'))
    plan = json.loads(result['plan'])
    need(type(result['plan']) is bytes and plan['profile'] == 'BOUND_DEV'
         and plan['runtime'] == runtime and
         tuple(t['seed'] for t in plan['tickets']) == (SEED, SEED+1, SEED+2)
         and digest(result['binding_bytes']) == plan['tickets'][0]['expected_sha256'])
    need(result['journal'] is not result['authority'])
    if via:
        sock, peer, deadline, cap = result['holder']
        need(type(peer) is tuple and len(peer) == 3 and peer[0] not in (os.getpid(), os.getppid()))
        result['holder'] = (sock, peer, deadline, cap)
    else:
        need(result['provider'] is not result['witness'])
    key = 'transfer' if via else 'take'
    result[key] = bind_spool(result[key], spools, guard)
    return result


def delayed(pid, ppid, seed, roots, runtime, spools, client, attachment):
    # No import, resolving, constructing or authenticating an event client yet.
    once = Lock()

    def guard():
        guarded(pid, ppid, seed, roots)

    def open_events(p, q, s):
        need(once.acquire(False) and (p, q, s) == (pid, ppid, seed))
        in_child(p, q, s)
        guard()
        attach = module('attach30j', attachment, ATTACH)
        need(attach.require_state('child', pid, ppid, seed) == roots)
        # The independently reviewed controller client is embedded, never received over IPC.
        original = module('p09_child_events', *client)
        callbacks = fields(original.open_events(pid, ppid, seed),
                           'attest_loaded attest_origins inputs')
        need(all(callable(fn) for fn in callbacks.values()))

        def collect(member):
            guard()
            need(type(member) is int and member == SEED)
            data = callbacks['inputs'](member)
            guard()
            return child_fields(data, runtime, spools, guard)

        return attach.child_events(pid, ppid, seed, loaded=callbacks['attest_loaded'],
                                   origins=callbacks['attest_origins'], collect=collect)
    return open_events


def enter(pid, ppid, seed, boot, client, attachment):
    in_child(pid, ppid, seed)
    need('cl812_limits30h' not in sys.modules and 'cl812_host30h_l' not in sys.modules)
    ordinary = module('p09_child_policy', *boot)
    context = material(ordinary.packet(pid, ppid, seed))
    in_child(pid, ppid, seed)
    need(not {'numpy', 'h5py', 'cl812_limits30h', 'cl812_host30h_l'}.intersection(sys.modules))
    opener = delayed(pid, ppid, seed, context['protected'], context['live']['runtime'],
                     context['spools'], client, attachment)
    return context, opener
