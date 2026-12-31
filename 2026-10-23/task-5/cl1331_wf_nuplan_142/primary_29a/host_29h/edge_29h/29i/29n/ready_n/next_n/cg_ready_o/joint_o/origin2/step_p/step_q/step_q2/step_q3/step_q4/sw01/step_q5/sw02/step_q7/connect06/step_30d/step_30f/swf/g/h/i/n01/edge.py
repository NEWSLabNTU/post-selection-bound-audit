"""Host connector for the approved spawn body. No discovery and no inherited grant."""
from hashlib import sha256
import json
import os
import sys
from threading import Lock
from types import ModuleType

LIMITS = {
    'cl812_limits30h.py': 'cdb9efccbbfa5bee809f76470e4b25767daafc88ce53d0581b7e4d2edeaef5df',
    'host30h_l.py': 'f4c221b80bc5eddd017c673183dcfea226b0bffd60ef27caa5cee843e93f2e28',
    'parent30h_l.py': '7698bfdb5cddfc3e5250dd3994c5b8d5da27c4f6e6305254e49a1e23ebc2d1b4',
}
NINE = {
    'release06.py': '7353cb447668d348270b340a0d7150d0fb1ecbf5c0265cef6d8da2c056453e32',
    'mount06.py': '26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656',
    'p09_load06.py': '5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80',
    'program_q7.py': '4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068',
    'link_q5.py': '4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a',
    'routes_q3.py': 'de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec',
    'CATALOG_Q7.json': 'ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55',
    'realbind.py': '4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48',
    'REVIEW.tsv': '3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0',
}
ATTACH = 'fc638c1ab20309833d61969c351a1fdd223dbd7713466c6e61dfc45cc1130cff'
INDEX = '47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542'
PEER = '09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f'
SW01 = '077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38'
SW02 = '193075c968d7e5adfbdfbfadd7d0078296e4d743494d2f5a9c9d54a3d4033d88'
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
