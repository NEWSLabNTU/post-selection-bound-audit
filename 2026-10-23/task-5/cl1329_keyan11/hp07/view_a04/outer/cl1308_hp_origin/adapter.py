"""HP07-a04, origin operator only. No CLI, I/O, credentials, activation or launch.
Pass the already authenticated FD r2 origin_outer module as o. Input envelopes
come from the existing operator, never from guest assertions. Exceptions mean
LOCK, no retry. Only the unsigned projections returned by project may leave.
"""
import ast
import csv
import io
from types import SimpleNamespace as NS

PLAN = '3d3ce464775b7bee378d3aa7ac4b241452411aad9d5feed42f421bd66751e848'
FINAL = '0015160ab905b3dcacab73cd6f1eacc81e56f1ae9ff4a2f83083f028984bcde1'
SEEDS = (20261006, 20261007, 20261008)
GPU = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
SITE = ('target run state reviews host uid boot valid_from_ns valid_until_ns '
        'python_sha256 quota_basis runtime_basis domain_basis quota budget evidence').split()


def need(ok):
    if not ok:
        raise ValueError('HP07 LOCK')


def source(o, record):
    need(record.authenticated is True and record.run == o.RUN and record.grant == o.GRANT)


def rows(o, pre):
    source(o, pre)
    need(pre.manifest == o.MANIFEST and pre.plan_sha == PLAN == o.sha(pre.plan))
    o.positive(pre.activation)
    roles = (pre.original_holder, pre.combo_holder, pre.pc)
    need(all(type(s) is str and s.strip() for s in roles) and len(set(roles)) == 3)
    result = list(csv.DictReader(io.StringIO(pre.plan.decode('utf-8-sig')), delimiter='\t'))
    need(len(result) == len({r['item'] for r in result}) == 18)
    return result


def constant(data, name):
    node, = [s.value for s in ast.parse(data).body if isinstance(s, ast.Assign)
             and any(isinstance(t, ast.Name) and t.id == name for t in s.targets)]
    return ast.literal_eval(node)


def objects(o, plan, payload):
    # Before stage: resolve ledger.plan's public names from pinned source only.
    # No guest imports, path resolution, filesystem lookup or early weight access.
    pins = constant(payload['cl1307_hp_heldout/pins.py'], 'PINS')
    root = constant(payload['cl1307_hp_heldout/sources.py'], 'ROOT')
    private = root + '/private_ho7b_a1'
    paths = dict(attributes=root+'/inputs/window_attributes.csv', cache=root+'/cache',
                 common=private+'/common.npz')
    for s in SEEDS:
        paths[f'ledger_{s}'] = pins[s]['ledger_dir']
        paths[f'a1_{s}'] = f'{private}/system_{s}.npz'
        paths[f'fit_{s}'] = f'{root}/inputs/handoffs/s{s}.bin'
        paths[f'combo_{s}'] = f'{o.HOME}/prelabel/a1/prelabel_{s}.npz'
        paths[f'weight_{s}'] = f"/home/thsxw/cl131/formal_s{s}/ckpt/{pins[s]['checkpoint_filename']}"
    out = [[r['phase'], r['item'], paths[r['item']], r['historical_bindings'],
            int(r['members'])] for r in plan]
    need(o.sha(o.wire(out)) == o.OBJECTS)
    return out


def compose(o, pre, verified, archive):
    """In-domain only. pre is the authenticated activated PC projection without A.
    pre.pc_prelog is P of the immutable PC bytes, checked by the original
    operator. P belongs to the authenticated envelope, not its own byte input.
    verified is its independently verified site/acceptance evidence, not raw.
    Return raw and A. Only A is needed for the separate PC continuation.
    """
    plan = rows(o, pre)
    source(o, verified)
    prelog_sha = pre.pc_prelog
    need(not getattr(pre, 'admission_sha256', None))
    need(verified.executor == pre.original_holder and verified.target == '241')
    need(verified.state == 'ACTIVE_ONCE' and verified.reviews == o.REVIEWS + [FINAL])
    need(verified.boot and verified.host and verified.valid_from_ns < verified.valid_until_ns)
    for n in (verified.uid, verified.valid_from_ns, verified.valid_until_ns):
        o.positive(n)
    for d in (verified.quota_basis, verified.runtime_basis, verified.domain_basis):
        o.digest(d)
    e = verified.evidence
    need(set(e) == o.EVIDENCE and e['pc_prelog'] == prelog_sha)
    for d in e.values():
        o.digest(d)
    # origin_admission is the PRIOR holder acceptance, never A or a copy of P.
    need(e['origin_admission'] != prelog_sha)
    payload = o.check_payload(archive)
    need(verified.python_sha256 == constant(payload['hp07_fd.py'], 'PYHASH'))
    o.budget(verified.budget, verified.quota)
    raw = o.wire(dict(entry=str(o.CODE), manifest=o.MANIFEST, run=o.RUN, grant=o.GRANT,
                      tree=o.TREE, scope='AutoBot-unlabelled-pair-full-menu',
                      authority=o.REQUEST, python=o.PY, phases=['H','pair'],
                      operations=['cpu_once','gpu0_once'], host=verified.host,
                      uid=verified.uid, objects=objects(o, plan, payload), evidence=e,
                      python_sha256=verified.python_sha256, budget=verified.budget))
    a = o.sha(raw)
    need(a not in e.values())
    return raw, a


def bind(o, pre, verified, archive, continuation):
    """Use the authenticated continuation (P,A) before any stage or invoke.
    Keep verified evidence stable, including JSON field order. Never amend P.
    """
    source(o, continuation)
    need(continuation.pc == pre.pc and continuation.pc_prelog == pre.pc_prelog)
    raw, a = compose(o, pre, verified, archive)
    need(continuation.admission_sha256 == a)
    site = {k: getattr(verified, k) for k in SITE}
    site.update(admission_sha256=continuation.admission_sha256,
                manifest=pre.manifest, objects_sha256=o.OBJECTS)
    site = o.decode(o.wire(site))
    o.binding(raw, site)
    return raw, site


def order(group):
    for r in group:
        key = r['item']
        if key == 'common':
            continue
        for i in range(int(r['members'])):
            if key == 'cache' and i == 2:
                yield 'common', 0
            yield key, i


def counter(o, group, events, pid, lower, upper, expected, tickets, claim=None):
    """Origin-only ordered administrative tuples from ledger.Counter.note.
    No file reader. No partial or inferred ticket on STOP, gaps or missing end.
    The open itself is bracketed by CONSUME and OK, not timed by CONSUME.
    """
    it = iter(events)
    chain, last = o.GRANT, lower

    def take(kind, key, index, seq):
        nonlocal chain, last
        t, who, op, item, idx, number, prev = next(it)
        for n in (t, who, idx, number):
            need(type(n) is int)
        need(last <= t <= upper and who == pid)
        need((op, item, idx, number, prev) == (kind, key, index, seq, chain))
        chain = o.sha(o.wire([t, who, op, item, idx, number, prev]))
        last = t
        return t

    take('START', '-', 0, 0)
    counts = {r['item']: [0, 0, 0] for r in group}
    for seq, (key, idx) in enumerate(order(group), 1):
        low = take('CONSUME', key, idx, seq)
        c = counts[key]
        c[0] += int(idx == 0)
        need(c == [1, idx, idx])
        if claim is not None:
            need(seq == 1 and chain == claim[1] and low <= claim[0])
        high = take('OK', key, idx, seq)
        if claim is not None:
            need(claim[0] <= high)
        if seq == 1:
            first = low, high
        # FD r2 issues OK only after verified() and descriptor context exit.
        c[1] += 1
        c[2] += 1
    closed = take('CLOSED', '-', 0, seq)
    end = object()
    need(next(it, end) is end and chain == expected)
    for r in group:
        k, n = r['item'], int(r['members'])
        need(k not in tickets and counts[k] == [1, n, n])
        a, v, c = counts[k]
        tickets[k] = NS(phase=r['phase'], bindings=r['historical_bindings'],
                        attempts=a, verified=v, closed=c, conflict=False)
    return first, closed


def project(o, pre, site, obs):
    """After original exit. pre now carries the authenticated P -> A continuation.
    obs is the verified origin-only administrative view, never a PC input.
    events: exact unique decoded outer records without the run prefix.
    cpu: cpu.closed; children: process/exit/raw_wait/weight projections bound
    to closed_sha by the holder. counters: H and three decimal seed keys.
    pending: exact original pending.pc bytes at exclusive sign-off, in-domain
    only. The separately authenticated durable readback goes directly to PC.
    External observer supplies first content open, denials, reopened, signal and
    provenance. No event file or restricted summary is opened by this module.
    """
    plan = rows(o, pre)
    source(o, obs)
    need(obs.executor == pre.original_holder and obs.original is True)
    need(obs.original_domain is True and obs.signal is None and obs.reopened is False)
    need(type(obs.denials) is int and obs.denials == 0)
    a = pre.admission_sha256
    o.digest(a)
    need(a == site['admission_sha256'] and pre.pc_prelog == site['evidence']['pc_prelog'])
    ev = dict(obs.events)
    need(len(ev) == len(obs.events))
    run, manifest, ad, operator, start = ev.pop('start')
    need((run, manifest, ad) == (o.RUN, o.MANIFEST, a))
    o.positive(operator)
    o.positive(start)
    need(pre.activation < start and site['valid_from_ns'] <= start < site['valid_until_ns'])
    result = obs.result
    need(set(result) == {'run','pid','wrapper','status','exit','proof'})
    need(result['run'] == run and result['status'] == 'PENDING_PC')
    need(type(result['exit']) is int and result['exit'] == 0)
    proof = result['proof']
    o.digest(proof)
    stop = ev.pop('exit')
    o.positive(stop[5])
    need(type(stop[3]) is int and stop == [run, result['pid'], result['wrapper'], 0, proof, stop[5]])
    need(type(obs.pending) is bytes and o.sha(obs.pending) == proof)
    pending = o.decode(obs.pending)
    need(o.wire(pending) == obs.pending)
    history, refs, tree, cpu = obs.cpu
    for d in (history, obs.closed_sha):
        o.digest(d)
    need(pending == [run, o.GRANT, history, obs.closed_sha, 'PENDING_PC', pending[5]])
    need(tree == o.TREE and len(refs) == 3)
    for n in (obs.first_open, cpu, pending[5]):
        o.positive(n)
    need(start <= obs.first_open <= cpu <= pending[5] <= stop[5])

    def event(name):
        row = ev.pop(name)
        r, digest, stamp, fields = row
        need((r, digest) == (run, a))
        o.positive(stamp)
        return row

    bound = event('bound')
    host, local, birth, mount = bound[3]
    o.digest(mount)
    for n in (host, local, birth, result['wrapper'], result['pid']):
        o.positive(n)
    need(result['pid'] == host and host != result['wrapper'])
    need(start <= bound[2] <= obs.first_open)
    keys = {str(s) for s in SEEDS}
    need(set(obs.children) == keys and set(obs.counters) == keys | {'H'})
    tickets = {}
    (low, high), _ = counter(o, plan[:15], obs.counters['H'], local, bound[2], cpu, history, tickets)
    need(low <= obs.first_open <= high)
    passed, weights, exits = [], [], []
    guests, hosts = {local}, {host, result['wrapper']}
    last = cpu
    for i, (s, ref, row) in enumerate(zip(SEEDS, refs, plan[15:])):
        k = str(s)
        child = obs.children[k]
        need(child['process'] == ref and ref['grant'] == o.GRANT and ref['seed'] == s)
        need(ref['loaded_tree'] == tree and all(ref[x] == site[x] for x in ('host','uid','boot')))
        pid, born = ref['pid'], ref['birth']
        o.positive(pid)
        o.positive(born)
        need(pid not in guests)
        guests.add(pid)
        passed.append(s)
        lease, claim = event('lease'+k), event('claim'+k)
        need(lease[3] == [host, pid, born, history])
        parent, worker, guest, b, consumed = claim[3]
        o.positive(worker)
        o.digest(consumed)
        need((parent, guest, b) == (host, pid, born) and worker not in hosts)
        hosts.add(worker)
        g0, g1 = event('gpu'+k+'_0'), event('gpu'+k+'_1')
        need(g0[3] == g1[3] == [worker, born, GPU])
        need(last <= lease[2] <= claim[2] <= g0[2] <= g1[2] <= pending[5])
        if s == SEEDS[0]:
            gpu_start = lease[2]  # Start of permission, not time of first CUDA kernel.
        end = pending[5] if s == SEEDS[-1] else ev['lease'+str(SEEDS[i+1])][2]
        o.digest(child['weight'])
        need(row['item'] == 'weight_'+k)
        (_, ok), closed = counter(o, [row], obs.counters[k], pid, lease[2], end,
                                  child['weight'], tickets, (claim[2], consumed))
        need(ok <= g0[2] and g1[2] <= closed)
        weights.append(s)
        # Task.reconcile_terminal only completes after stream digest, EOF and waitpid.
        for x in ('exit', 'raw_wait'):
            need(type(child[x]) is int and child[x] == 0)
        exits.append(child['exit'])
        last = g1[2]
    need(not ev and len(tickets) == 18)
    heldout = NS(run=run, grant=o.GRANT, executor=obs.executor, manifest=manifest,
                 start=start, first_open=obs.first_open, cpu_complete=cpu,
                 gpu_start=gpu_start, pid=local, cpu_pass=passed, weights=weights,
                 exits=exits, denials=obs.denials, eof_count=len(exits),
                 pending_sha=o.sha(obs.pending), original_domain=obs.original_domain,
                 reopened=obs.reopened, tickets=tickets, cpu_receipts_bound=True,
                 process_checked=True, lease_verified=True)
    outer = NS(**result, grant=o.GRANT, bound=bound, stop=stop[5],
               signal=obs.signal, original=obs.original)
    # No .authenticated attribute. Existing trusted channels authenticate each
    # envelope. PC supplies pre, independent CL253 tickets and original readback
    # to pc_reconcile.disposition(pre, heldout, combination, outer, original_readback).
    return heldout, outer
