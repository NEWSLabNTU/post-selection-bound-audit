"""CL812 trusted top-level body. No standalone account or ticket creation."""
import hashlib
import json
import os
import sys
from threading import Lock

SEED = 20261006
EXE = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
RECEIPT_SHA = '63b86dad7f53469e8809493a1a415cf14f644b01af01a673cd2b29a57e313d3c'
BLOCK_SHA = '375b58313039463586ce17b9d5bb7dc5d32edbed7844e1a6a3c4cba44aa2d131'
ROUTE_SHA = '3903c4fbb5defb954898a18ae193d4129b8867dcb197c9498ce01f687506cff1'
HOST_LIVE = '590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d'
HOLDER = 'a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a'
PEER = 'b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632'


def need(ok):
    if not ok:
        raise RuntimeError('30I held')


def sha(x):
    need(type(x) is bytes)
    return hashlib.sha256(x).hexdigest()


def fields(mapping, names):
    need(type(mapping) is dict and set(mapping) == set(names.split()))
    return mapping.copy()


def require_api(obj, names):
    for key in names.split():
        need(callable(getattr(obj, key)))


def parent_inputs(data):
    # The authenticated manager retains the original control and witness independently.
    values = fields(data, 'plan prepared prior accepted control observer child_ids watch archive lifetime grace max_bytes review_delivery')
    forward = values.pop('review_delivery')
    need(type(values['plan']) is bytes and values['control'] is not values['observer'])
    need(json.loads(values['plan'])['profile'] == 'BOUND_DEV')
    require_api(values['control'], 'read active reserve commit')
    require_api(values['observer'], 'read')
    need(callable(values['accepted']))
    # None denotes prior acceptance. The original witness is still read exactly once
    # by supervise06, and the original _checked runs even in the prior-acceptance case.
    if forward is not None:
        need(callable(forward))
        reviewed = sys.modules['cl812_host30h_l'].review06(
            ROUTE, values['plan'], values['prepared'], values['prior'])
        need(type(reviewed) is bytes and reviewed == values['plan'])
        need(forward(reviewed) is None)
    return values


def child_inputs(data):
    values = fields(data, 'plan parent_ids lifetime binding_bytes proof provider witness take journal authority receive_seconds')
    need(type(values['plan']) is bytes and type(values['binding_bytes']) is bytes)
    plan = json.loads(values['plan'])
    first = plan['tickets'][0]
    need(plan['profile'] == 'BOUND_DEV' and first['seed'] == SEED and
         sha(values['binding_bytes']) == first['expected_sha256'])
    need(callable(values['take']) and values['provider'] is not values['witness'])
    require_api(values['provider'], 'admit acquire groups')
    require_api(values['witness'], 'reserved delivered paired')
    require_api(values['authority'], 'confirm projection')
    require_api(values['journal'], 'admission same_store whole_file mapping same_reader key begin same_pair complete closed end journal')
    return values


def enter(role, material, open_events):
    need(sha(RECEIPT) == RECEIPT_SHA and sha(BLOCK) == BLOCK_SHA and sha(ROUTE) == ROUTE_SHA)
    context = fields(material, 'software image live protected reads spools')
    live = fields(context['live'], 'runtime installation peer_receipt identities approved actual index files independent')
    need(sha(live['files']['live_q2.py']) == HOST_LIVE and
         sha(live['files']['holder_o.py']) == HOLDER and
         sha(live['independent'][1]['live_q2.py']) == PEER)
    context['live'] = live
    pid, parent = os.getpid(), os.getppid()
    need(callable(open_events) and (role == 'parent' or parent > 1))
    once, origin, take = Lock(), Lock(), Lock()
    events = None

    def loaded(raw):
        nonlocal events
        need(once.acquire(False) and type(raw) is bytes)
        state = sys.modules['cl812_limits30h']._STATE
        need(state == (pid, role, context['protected']) and os.getpid() == pid)
        record = json.loads(raw)
        need((record['role'], record['pid'], record['runtime']) == (role, pid, live['runtime']))
        # No provider, admission, opening or worker endpoints before the guard.
        events = fields(open_events(pid, parent, SEED), 'attest_loaded attest_origins inputs')
        need(all(callable(f) for f in events.values()))
        return events['attest_loaded'](raw)

    def origins(raw):
        need(events is not None and origin.acquire(False) and os.getpid() == pid)
        return events['attest_origins'](raw)

    def supply(seed):
        need(type(seed) is int and seed == SEED and take.acquire(False) and
             origin.locked() and os.getpid() == pid and os.getppid() == parent)
        data = events['inputs'](seed)
        return parent_inputs(data) if role == 'parent' else child_inputs(data)

    live.update(attest_loaded=loaded, attest_origins=origins)
    context.update(own=dict(supply=supply), role=role, receipt=RECEIPT,
                   approved_receipt_sha=RECEIPT_SHA, route_bytes=ROUTE)
    env = dict(__name__=__name__, p09i_context=context)
    exec(compile(BLOCK, 'activation.py', 'exec', dont_inherit=True), env)
    return env['p09i_result']


def start():
    need(sys.platform == 'linux' and sys.executable == EXE and
         sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site and
         sys.flags.utf8_mode and not sys.flags.optimize)
    need(not {'numpy', 'h5py', 'cl812_limits30h', 'cl812_host30h_l'}.intersection(sys.modules))
    if __name__ == '__main__':
        material, events = globals().pop('_cl812_parent')
        result = enter('parent', material, events)
        need(result == dict(seed=SEED, status='ACCOUNTED'))
        return result
    need(__name__ == '__mp_main__' and '_cl812_parent' not in globals())
    # Only the measured child-local software/policy handoff and real event opener.
    # Reached by SpawnProcess before target lookup. No inherited parent environment.
    space = {'__name__': 'cl812_worker_origin'}
    exec(compile(WORKER, 'worker_origin.py', 'exec', dont_inherit=True), space)
    material, events = space['child_surface'](os.getpid(), os.getppid(), SEED)
    need(enter('child', material, events) is None)
    return None


try:
    _cl812_result = start()
except BaseException:
    raise SystemExit(1) from None
