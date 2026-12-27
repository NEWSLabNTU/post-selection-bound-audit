"""CL253 / HP07-a04. Trusted original operator only. No I/O or issuance."""
from hashlib import sha256
from io import BytesIO

RUN = 'HP07-a04'
PLAN = '3d3ce464775b7bee378d3aa7ac4b241452411aad9d5feed42f421bd66751e848'
MANIFEST = '448e30a1b78857dbdeba5d935ee2d53c710c8b35967136b9925e0a0070031b5a'
GRANT = '694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6'
ITEMS = ('combo_20261006', 'combo_20261007', 'combo_20261008')


def need(ok):
    if not ok:
        raise ValueError('HP07 LOCK')


def _members(h):
    # The shared common member follows the two cache manifest members.
    for name, _, _, count in h:
        if name == 'common':
            continue
        for index in range(count):
            if name == 'cache' and index == 2:
                yield 'common', 0
            yield name, index


def witness(o, pc, initial, admission, obs, h_events, origin, outer):
    """After successful original adapter.project only. Return unsigned rows.

    h_events is inner['H.events'] from the sole collect that supplied obs.
    Never use obs.counters (spent) or origin.tickets to derive the rows.
    Authentication of the register and of P/PA remains external.
    """
    need(initial.authenticated is True and obs.authenticated is True)
    need(obs.original is True and obs.original_domain is True)
    need(origin.original_domain is True and outer.original is True)
    need(o.RUN == pc.RUN == initial.run == obs.run == origin.run == outer.run == RUN)
    need(o.GRANT == pc.GRANT == initial.grant == obs.grant == origin.grant == outer.grant == GRANT)
    need(o.MANIFEST == initial.manifest == origin.manifest == MANIFEST)
    need(initial.original_holder == obs.executor == origin.executor)
    need(len({initial.original_holder, initial.combo_holder, initial.pc}) == 3)
    need(initial.plan_sha == pc.PLAN == PLAN and type(initial.plan) is bytes)
    need(sha256(initial.plan).hexdigest() == PLAN)
    need(initial.admission_sha256 is None and initial.pc_prelog != admission)
    o.digest(initial.pc_prelog)
    o.digest(admission)
    need(obs.events['start'][2] == obs.events['bound'][1] == admission)
    need(outer.status == 'PENDING_PC' and type(outer.exit) is int and outer.exit == 0)
    need(origin.pending_sha == outer.proof == sha256(obs.pending).hexdigest())
    need(obs.denials == 0 and obs.reopened is False and obs.signal is None)
    need(type(h_events) is bytes and 0 < len(h_events) <= 16 * 1024**2)
    history, _, tree, upper = obs.cpu
    bound = obs.events['bound']
    lower, local = bound[2], bound[3][1]
    need(local == origin.pid and tree == o.TREE and upper == origin.cpu_complete)
    need(type(local) is int and local > 0 and type(lower) is type(upper) is int)
    need(o.decode(obs.pending)[:5] == [RUN, GRANT, history, obs.closed_sha, 'PENDING_PC'])
    h = pc.obligations(initial.plan)[:15]
    keys = tuple(name for name, phase, _, count in h if name.startswith('combo_'))
    need(keys == ITEMS)
    counts = {name: [0, 0, 0] for name in ITEMS}
    stream = BytesIO(h_events)
    chain, last = GRANT, lower

    def take(op, key, index, number):
        nonlocal chain, last
        line = stream.readline()
        need(line)
        event = o.decode(line)
        need(type(event) is list and len(event) == 7 and o.wire(event) == line)
        t, pid, action, item, i, n, prev = event
        need(all(type(x) is int for x in (t, pid, i, n)))
        need(last <= t <= upper and pid == local)
        need((action, item, i, n, prev) == (op, key, index, number, chain))
        chain, last = sha256(line).hexdigest(), t

    take('START', '-', 0, 0)
    for seq, (name, index) in enumerate(_members(h), 1):
        take('CONSUME', name, index, seq)
        if name in counts:
            counts[name][0] += 1
        take('OK', name, index, seq)
        if name in counts:
            # ledger.member writes OK only after verified and ExitStack closure.
            counts[name][1] += 1
            counts[name][2] += 1
    need(seq == 24104)
    take('CLOSED', '-', 0, seq)
    need(stream.read(1) == b'' and chain == history)
    rows = []
    for name, phase, binding, members in h:
        if name in counts:
            need(phase == 'H' and members == 1 and counts[name] == [1, 1, 1])
            rows.append((name, phase, binding, *counts[name], False))
    return tuple(rows)
