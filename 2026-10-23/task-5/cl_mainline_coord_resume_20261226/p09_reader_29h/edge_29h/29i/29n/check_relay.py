"""PC-only, artificial registration and C5430 source behind separate processes."""
from dataclasses import asdict, replace
from multiprocessing import get_context
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE / 'records'
sys.path[:0] = [str(HERE), str(HERE.parent / '29l')]
import check_layers as toy
sys.path.insert(0, str(toy.W / '29l'))
import reservation29l
import relay29n as relay

files, reg, claims = toy.file29, toy.reg, toy.claim29i
send, recv, check = toy.send, toy.recv, toy.check


def identify(pin):
    info = pin.path.stat()
    return [info.st_dev, info.st_ino]


def writer(case, ch, pin, root):
    toy.OUT = OUT
    s = toy.SyntheticSession(case, ch)
    independent = toy.binding(case)
    send(ch, 'ready', os.getpid(), identify(pin))
    if recv(ch) != ['begin']:
        raise RuntimeError('not ready')
    acquire = reservation29l.bind(
        s.order, s.scope, mutex=pin.open_mutex(), source_root=root,
        observe=lambda: (independent, 'synthetic-writer', True),
        reserve=s.reserve, head=s.head, from_live=toy.live29j.from_live)
    run = toy.producer29i.Run(s)
    try:
        _, _, receipts = run.run_once(
            order=s.order, scope=s.scope, observed=independent, packs=s.packs, day=toy.DAY,
            services=None, acquire=acquire, current=lambda *_: True,
            reader=toy.RemoteReader(ch), host_budget=None, read_budget=None)
        outcome, rows = 'returned', [asdict(r) for r in receipts.values()]
    except files.Stop as exc:
        outcome, rows = str(exc), []
    send(ch, 'closed', outcome, rows, s.writer.pending, run.state, run.ownership,
         s.events.count('reserve'), s.events.count('take'), s.events[-2:])
    ch.close()


def directory(group, case):
    path = OUT / group / case
    path.mkdir()
    info = path.stat()
    return claims.Store(path, info.st_dev, info.st_ino)


def lockfile(root, name):
    path = root.directory / name
    files.once(path, b'X')
    info = path.stat()
    return relay.LockFile('toy-host', root, path, info.st_dev, info.st_ino)


def reject(action, why):
    try:
        action()
    except files.Stop as exc:
        check('refusal', str(exc), why)
        return
    raise AssertionError('expected ' + why)


def run(case, refusal=None):
    print('CASE', case, flush=True)
    objects = directory('objects', case)
    admin = directory('admin', case)
    source = directory('source', case)
    shared = directory('locks', case)
    pin = lockfile(shared, 'short')
    writer_pin = lockfile(shared, 'other') if case == 'wrong-lock' else pin
    a = toy.binding(case)
    oracle = toy.oracle(a)
    act = reg.Activation('toy-ref-' + case, a, objects.directory,
                         objects.device, objects.inode, 10, 20)
    ctx = get_context('spawn')
    pipe, child = ctx.Pipe()
    proc = ctx.Process(target=writer, args=(case, child, writer_pin,
                       (source.directory, source.device, source.inode)))
    proc.start()
    child.close()
    tag, pid, actual = recv(pipe)
    check('peer ready', (tag, pid, pid != os.getpid()), ('ready', proc.pid, True))
    check('file identity from both processes', (actual, identify(pin), actual == identify(pin)),
          ([writer_pin.device, writer_pin.inode], [pin.device,pin.inode], case != 'wrong-lock'))
    reader = relay.Process(os.getpid(), 'reader-instance')
    peer = relay.Process(proc.pid, 'writer-instance')
    issue = relay.Issue(act, pin, 'fixture-source-' + case, peer, reader)
    phase, purpose, polls = 'ISSUED', 'primary', []
    evidence, witnesses = [], []
    stale = replace(peer, incarnation='previous-instance')
    drift = replace(act, binding=replace(a, generation=18))

    def live():
        # Controlled external inputs. No grant is inferred from the reservation file.
        seen = issue
        if phase != 'ISSUED':
            seen = replace(issue, lock=writer_pin)
        if phase == 'HELD' and case == 'old-peer':
            seen = replace(seen, writer=stale)
        if phase == 'HELD' and case == 'wrong-reservation':
            seen = replace(seen, reservation='other')
        if phase == 'HELD' and case == 'generation':
            seen = replace(seen, activation=drift)
        if witnesses and case == 'late-generation':
            seen = replace(seen, activation=drift)
        polls.append(phase)
        return relay.View(seen, phase, reg.Snapshot(seen.activation, purpose, True, False))

    def returned():
        witnesses.append(1)
        origin = replace(issue, writer=stale) if case == 'old-return' else issue
        return origin, evidence[0]

    def status():
        return claims.status(store=admin, principal=a.reader_id, activation=act)

    def connect(current):
        return relay.load(issued=issue, principal=a.reader_id, store=admin,
                          live=current, returned=returned, receipt_type=toy.parent.Receipt,
                          clock=lambda: 15)

    if case == 'valid':
        def invalid_issue():
            return replace(live(), issue=replace(issue, reader=replace(reader, incarnation='retired')))
        reject(lambda: connect(invalid_issue), 'stale process')
        check('old reader not claimed', status(), 'UNCLAIMED')
    port, finish = connect(live)
    check('reader claimed before source', (status(), list(source.directory.iterdir())),
          ('UNCONFIRMED', []))
    send(pipe, 'begin')
    phase = 'HELD'
    early = case in ('wrong-lock', 'old-peer', 'generation', 'wrong-reservation')
    marker = source.directory / 'p09.source.reserved'
    compared = []
    for purpose in toy.KINDS:
        check('published', recv(pipe), ['committed', purpose])
        if purpose == 'primary':
            # Fixture controller only. The reader adapter never opens this file.
            check('source marker matches independent generation',
                  files.stable(marker) == files.token(a), True)
        send(pipe, 'continue')
        label, auth, requested = recv(pipe)
        check('lookup fields', (label, requested), ('lookup', purpose))
        request = toy.decode(auth)
        if early:
            reject(lambda: port.lookup(request, requested), refusal)
            send(pipe, 'refused', refusal)
            break
        seen, kind, ref, digest, body = port.lookup(request, requested)
        expected, receipt = oracle[purpose]
        check('independent receipt', (seen is a, kind, ref == receipt.reference,
              digest == receipt.digest, body == expected), (True,purpose,True,True,True))
        send(pipe, 'opened', asdict(seen), kind, ref, digest, body.hex())
        check('parent compared', recv(pipe), ['compared', purpose])
        compared.append(purpose)
        send(pipe, 'continue')

    tag, outcome, rows, pending, state, ownership, grants, takes, releases = recv(pipe)
    pipe.close()
    proc.join(30)
    check('worker and releases', (tag, proc.exitcode, ownership, grants, takes, releases),
          ('closed', 0, 'RELEASED', 1, 1, ['physical.release','source.release']))
    check('parent result', (outcome, pending, state, compared),
          (refusal,'primary','HOLD',[]) if early else ('returned',None,'RETURNED',list(toy.KINDS)))
    check('receipt projection exact before injection',
          rows == ([] if early else [asdict(oracle[k][1]) for k in toy.KINDS]), True)
    check('prior to final handoff', (status(), witnesses), ('UNCONFIRMED', []))
    if not early:
        phase = 'HELD' if case == 'no-release-evidence' else 'RETURNED'
        if case == 'incomplete':
            rows = rows[:-1]
        evidence.append({r['purpose']: toy.parent.Receipt(**r) for r in rows})
        if refusal:
            reject(finish, refusal)
        else:
            check('private finish', finish(), True)
    check('witness count', len(witnesses), 0 if early or case == 'no-release-evidence' else 1)
    check('distinct phases in order', list(dict.fromkeys(polls)),
          ['ISSUED','HELD'] if early or case == 'no-release-evidence' else ['ISSUED','HELD','RETURNED'])
    check('final state', status(), 'UNCONFIRMED' if refusal else 'CONFIRMED')
    check('spent markers persist', (marker.is_file(), sorted(p.suffix for p in admin.directory.iterdir())),
          (True, ['.taken'] if refusal else ['.ok','.taken']))


if __name__ == '__main__':
    print('controller', os.getpid(), sys.platform, sys.version, flush=True)
    for group in ('objects','admin','source','locks'):
        (OUT / group).mkdir()
    run('valid')
    run('wrong-lock', 'different lock')
    run('old-peer', 'stale process')
    run('wrong-reservation', 'different reservation')
    run('generation', 'different registration')
    run('no-release-evidence', 'reservation phase')
    run('old-return', 'stale process')
    run('late-generation', 'different registration')
    run('incomplete', 'confirmation order')
    print('RESULT: PASS', flush=True)
